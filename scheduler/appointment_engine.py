appointments = []

doctor_schedule = {
    "cardiologist": ["10:00", "11:00", "14:00", "16:00"],
    "dermatologist": ["09:30", "12:00", "15:00"],
    "general": ["10:30", "13:00", "17:00"]
}


def check_availability(doctor, date):

    if doctor not in doctor_schedule:
        return {"status": "error", "message": "Doctor not found"}

    available_slots = doctor_schedule[doctor]

    booked_slots = [
        a["time"] for a in appointments
        if a["doctor"] == doctor and a["date"] == date
    ]

    free_slots = [slot for slot in available_slots if slot not in booked_slots]

    return {"status": "success", "available_slots": free_slots}


def book_appointment(patient_id, doctor, date, time):

    if doctor not in doctor_schedule:
        return {"status": "error", "message": "Doctor not found"}

    if time not in doctor_schedule[doctor]:
        return {"status": "error", "message": "Invalid time slot"}

    for appt in appointments:
        if appt["doctor"] == doctor and appt["date"] == date and appt["time"] == time:
            return {
                "status": "conflict",
                "message": "Slot already booked"
            }

    appointment = {
        "patient_id": patient_id,
        "doctor": doctor,
        "date": date,
        "time": time
    }

    appointments.append(appointment)

    return {
        "status": "success",
        "appointment": appointment
    }


def cancel_appointment(patient_id):

    global appointments

    for appt in appointments:
        if appt["patient_id"] == patient_id:
            appointments.remove(appt)
            return {"status": "success", "message": "Appointment cancelled"}

    return {"status": "error", "message": "No appointment found"}


def reschedule_appointment(patient_id, new_time):

    for appt in appointments:

        if appt["patient_id"] == patient_id:

            doctor = appt["doctor"]
            date = appt["date"]

            if new_time not in doctor_schedule[doctor]:
                return {"status": "error", "message": "Invalid time"}

            for other in appointments:
                if other["doctor"] == doctor and other["date"] == date and other["time"] == new_time:
                    return {"status": "conflict", "message": "Slot already booked"}

            appt["time"] = new_time

            return {
                "status": "success",
                "appointment": appt
            }

    return {"status": "error", "message": "Appointment not found"}