from typing import Optional
from db import SessionLocal, Task, Note, Event
import datetime

def create_task(title: str, description: Optional[str] = None, due_date: Optional[str] = None):
    """Creates a new task in the database.
    Args:
        title: The name of the task.
        description: Optional details about the task.
        due_date: The date/time the task is due (e.g., 'ISO-8601 string' or 'tomorrow at 5pm').
    """
    import dateparser
    db = SessionLocal()
    task = Task(title=title, description=description)
    if due_date:
        parsed_date = dateparser.parse(due_date)
        if parsed_date:
            task.due_date = parsed_date
        else:
            # Fallback for ISO strings or if dateparser fails
            try:
                task.due_date = datetime.datetime.fromisoformat(due_date)
            except ValueError:
                pass
    db.add(task)
    db.commit()
    db.refresh(task)
    return {"id": task.id, "title": task.title, "status": task.status, "due_date": str(task.due_date)}

def list_tasks():
    """Lists all tasks from the database."""
    db = SessionLocal()
    tasks = db.query(Task).all()
    return [{"id": t.id, "title": t.title, "status": t.status, "due_date": str(t.due_date)} for t in tasks]

def create_note(title: str, content: str):
    """Creates a new note in the database."""
    db = SessionLocal()
    note = Note(title=title, content=content)
    db.add(note)
    db.commit()
    db.refresh(note)
    return {"id": note.id, "title": note.title}

def list_notes():
    """Lists all notes from the database."""
    db = SessionLocal()
    notes = db.query(Note).all()
    return [{"id": n.id, "title": n.title} for n in notes]

def schedule_event(title: str, event_datetime: str, location: Optional[str] = None):
    """Schedules an event in the calendar.
    Args:
        title: The name of the event.
        event_datetime: The date and time of the event (e.g., 'ISO-8601' or 'tomorrow at 10am').
        location: Optional location for the event.
    """
    import dateparser
    db = SessionLocal()
    parsed_dt = dateparser.parse(event_datetime)
    if not parsed_dt:
        try:
            parsed_dt = datetime.datetime.fromisoformat(event_datetime)
        except ValueError:
            return {"error": f"Could not parse event date: {event_datetime}"}

    event = Event(title=title, datetime=parsed_dt, location=location)
    db.add(event)
    db.commit()
    db.refresh(event)
    return {"id": event.id, "title": event.title, "datetime": event.datetime.isoformat()}

def list_events():
    """Lists all scheduled events."""
    db = SessionLocal()
    events = db.query(Event).all()
    return [{"id": e.id, "title": e.title, "datetime": e.datetime.isoformat()} for e in events]
