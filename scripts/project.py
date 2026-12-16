from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def event_time(value, zone):
    local = datetime.fromisoformat(value)
    if local.utcoffset() is None:
        raise ValueError("event timestamps require an explicit UTC offset")
    converted = local.astimezone(zone)
    if converted.replace(tzinfo=None) != local.replace(tzinfo=None) or converted.utcoffset() != local.utcoffset():
        raise ValueError("timestamp does not match local clock and offset for the named zone")
    return converted.astimezone(timezone.utc)


def run(job, base):
    """Build a public event brief and a separate confirmation checklist."""
    title, address = job["title"], job["address"]
    if any(not isinstance(label, str) or not label.strip() for label in (title, address)):
        raise ValueError("title and address are required")
    zone = ZoneInfo(job["timezone"])
    starts = event_time(job["starts"], zone)
    ends = event_time(job["ends"], zone)
    if ends <= starts:
        raise ValueError("ends must be after starts")
    facts = job["facts"]
    if not isinstance(facts, dict):
        raise ValueError("facts must be an object")
    allowed = ("registration", "parking", "accessibility", "access_instructions", "contact")
    unknown = set(facts) - set(allowed)
    if unknown:
        raise ValueError(f"unknown fact keys: {sorted(unknown)}")
    public = {}
    for key, item in facts.items():
        if not isinstance(item, dict):
            raise ValueError("each fact must be an object")
        if type(item.get("approved")) is not bool or not isinstance(item.get("value"), str):
            raise ValueError("each fact requires a string value and a boolean approval")
        if item["approved"] and item["value"].strip():
            public[key] = item["value"].strip()
    return {"public_brief": {"title": title, "address": address, "timezone": zone.key,
                            "starts": job["starts"], "ends": job["ends"],
                            "starts_utc": starts.isoformat(), "facts": public},
            "needs_confirmation": [key for key in allowed if key not in public]}
