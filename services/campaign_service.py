import datetime

patients = [
    {"name": "Ravi", "phone": "1234567890", "appointment": "2026-03-10 10:00"}
]

def appointment_reminder():
    reminders = []

    for p in patients:
        reminders.append(
            f"Hello {p['name']}, reminder for your appointment at {p['appointment']}"
        )

    return reminders