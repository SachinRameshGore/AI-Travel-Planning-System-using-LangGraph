import os
import airportsdata
import certifi
import requests
from dotenv import load_dotenv

load_dotenv()

os.environ.setdefault("SSL_CERT_FILE", certifi.where())
os.environ.setdefault("REQUESTS_CA_BUNDLE", certifi.where())

API_KEY = os.getenv("AVIATIONSTACK_API_KEY")
DEFAULT_ORIGIN_IATA = os.getenv("DEFAULT_ORIGIN_IATA", "PNQ")
BASE_URL = "https://api.aviationstack.com/v1/flights"
AIRPORTS = airportsdata.load("IATA")


def normalize_iata(value: str | None) -> str | None:
    if not value:
        return None
    code = value.strip().upper()
    return code if code in AIRPORTS else None


def format_flight(flight: dict):
    airline = (flight.get("airline") or {}).get("name") or "Unknown airline"
    flight_number = (flight.get("flight") or {}).get("iata") or "Unknown flight number"
    status = flight.get("flight_status") or "Unknown"

    dep = flight.get("departure", {}) or {}
    arr = flight.get("arrival", {}) or {}

    dep_airport = dep.get("airport") or "Unknown departure airport"
    dep_iata = dep.get("iata") or "Unknown"
    dep_terminal = dep.get("terminal") or "N/A"
    dep_gate = dep.get("gate") or "N/A"
    dep_scheduled = dep.get("scheduled") or "Unknown"
    dep_delay = dep.get("delay")
    dep_delay_text = f"{dep_delay} minutes" if dep_delay is not None else "N/A"

    arr_airport = arr.get("airport") or "Unknown arrival airport"
    arr_iata = arr.get("iata") or "Unknown"
    arr_terminal = arr.get("terminal") or "N/A"
    arr_gate = arr.get("gate") or "N/A"
    arr_scheduled = arr.get("scheduled") or "Unknown"
    arr_delay = arr.get("delay")
    arr_delay_text = f"{arr_delay} minutes" if arr_delay is not None else "N/A"

    return f"""
Airline: {airline}
Flight: {flight_number}
Status: {status}

Departure:
- Airport: {dep_airport}
- IATA: {dep_iata}
- Terminal: {dep_terminal}
- Gate: {dep_gate}
- Scheduled: {dep_scheduled}
- Delay: {dep_delay_text}

Arrival:
- Airport: {arr_airport}
- IATA: {arr_iata}
- Terminal: {arr_terminal}
- Gate: {arr_gate}
- Scheduled: {arr_scheduled}
- Delay: {arr_delay_text}
""".strip()


def search_flights(dep_iata: str, arr_iata: str, limit: int = 10) -> str:
    dep_iata = normalize_iata(dep_iata)
    arr_iata = normalize_iata(arr_iata)

    if not dep_iata or not arr_iata or dep_iata == arr_iata:
        return "Flight search skipped: valid, distinct airport codes are required."

    if not API_KEY:
        return "Flight API error: AVIATIONSTACK_API_KEY is missing."

    limit = max(1, min(limit, 100))
    params = {
        "access_key": API_KEY,
        "dep_iata": dep_iata,
        "arr_iata": arr_iata,
        "limit": limit,
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=30)
        data = response.json()
    except requests.exceptions.RequestException as exc:
        # Do not print exception URLs, which can contain the API key.
        return f"Flight API request failed: {type(exc).__name__}."
    except ValueError:
        return "Flight API returned invalid JSON."

    if not isinstance(data, dict):
        return "Flight API returned an unexpected response."

    if data.get("error"):
        error = data["error"]
        code = error.get("code", "Unknown") if isinstance(error, dict) else "Unknown"
        return f"Flight API error: {code}."

    if not response.ok:
        return f"Flight API error: HTTP {response.status_code}."

    route = f"{dep_iata} to {arr_iata}"
    note = ("AviationStack provides live flight/status data, "
            "not future ticket prices or confirmed availability.")
    flight_data = data.get("data") or []
    if not isinstance(flight_data, list):
        return "Flight API returned an unexpected flight list."

    formatted_flights = [
        format_flight(flight)
        for flight in flight_data[:limit]
        if isinstance(flight, dict)
    ]
    if not formatted_flights:
        return f"No live flight data found for {route}.\n\n{note}"

    return (
        f"Live flights from {route}\n\n{note}\n\n"
        + "\n\n---\n\n".join(formatted_flights)
    )
