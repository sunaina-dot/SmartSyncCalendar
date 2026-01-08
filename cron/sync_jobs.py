from services.ics_parser import parse_ics

def sync():
    parse_ics("uploads/calendar.ics")
