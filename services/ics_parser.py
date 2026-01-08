from icalendar import Calendar
from datetime import datetime
from dateutil.rrule import rrulestr

def parse_ics(file):
    cal = Calendar.from_ical(file.read())
    events = []

    for c in cal.walk("VEVENT"):
        title = str(c.get("summary", "Event"))
        start = c.get("dtstart").dt
        end = c.get("dtend").dt

        if not isinstance(start, datetime):
            start = datetime.combine(start, datetime.min.time())
        if not isinstance(end, datetime):
            end = datetime.combine(end, datetime.min.time())

        rrule = c.get("rrule")
        if rrule:
            rule = rrulestr(rrule.to_ical().decode(), dtstart=start)
            for d in rule[:10]:
                events.append({
                    "title": title,
                    "start": d,
                    "end": None
                })
        else:
            events.append({
                "title": title,
                "start": start,
                "end": None
            })

    return events
