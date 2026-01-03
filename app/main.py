from fastapi import FastAPI
from app.mailer import send_incident_mail

app = FastAPI()


@app.on_event("startup")
def trigger_mail_on_startup():
    print("🚀 Server started — auto triggering mail")

    dummy_incident = {
        "incident_id": "AUTO-START-001",
        "severity": "High",
        "status": "Open",
        "reason": "Automatic startup trigger",
        "product_category": "Incident Monitoring",
        "organisation": "Meril Diagnostics",
        "incident_date": "2026-01-03 18:00",
        "last_modified": "2026-01-03 18:00"
    }

    send_incident_mail(dummy_incident)


@app.post("/incident")
def trigger_incident(payload: dict):
    send_incident_mail(payload)
    return {"status": "Mail sent"}
