from flask import Blueprint, render_template, jsonify, request, redirect
from flask_login import login_required, current_user
from models.event import Event
from models import db
from datetime import datetime
from services.ics_parser import parse_ics

calendar_bp = Blueprint("calendar", __name__)

@calendar_bp.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html")

@calendar_bp.route("/events")
@login_required
def events():
    events = Event.query.filter_by(user_id=current_user.id).all()
    return jsonify([{
        "id": e.id,
        "title": e.title,
        "start": e.start.isoformat(),
        "end": e.end.isoformat() if e.end else None,
        "color": e.color
    } for e in events])

@calendar_bp.route("/add-event", methods=["POST"])
@login_required
def add_event():
    d = request.json
    e = Event(
        title=d["title"],
        start=datetime.fromisoformat(d["start"]),
        end=None,
        color=d["color"],
        category=d.get("category", "default"),
        user_id=current_user.id
    )
    db.session.add(e)
    db.session.commit()
    return jsonify({"ok": True})

@calendar_bp.route("/update-event", methods=["POST"])
@login_required
def update_event():
    d = request.json
    e = Event.query.get(d["id"])
    e.title = d.get("title", e.title)
    e.start = datetime.fromisoformat(d["start"])
    e.end = None
    e.color = d.get("color", e.color)
    db.session.commit()
    return jsonify({"ok": True})

@calendar_bp.route("/delete-event", methods=["POST"])
@login_required
def delete_event():
    d = request.json
    e = Event.query.get(d["id"])
    db.session.delete(e)
    db.session.commit()
    return jsonify({"ok": True})

@calendar_bp.route("/upload-ics", methods=["POST"])
@login_required
def upload_ics():
    file = request.files["ics"]
    if not file.filename.endswith(".ics"):
        return redirect("/dashboard")

    events = parse_ics(file)
    for ev in events:
        db.session.add(Event(
            title=ev["title"],
            start=ev["start"],
            end=None,
            color="#f59e0b",
            category="ics",
            user_id=current_user.id
        ))
    db.session.commit()
    return redirect("/dashboard")
