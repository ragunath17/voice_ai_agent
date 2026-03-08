from scheduler.appointment_engine import (
    check_availability,
    book_appointment,
    cancel_appointment,
    reschedule_appointment
)


def checkAvailability(doctor, date):

    return check_availability(doctor, date)


def bookAppointment(patient_id, doctor, date, time):

    return book_appointment(patient_id, doctor, date, time)


def cancelAppointment(patient_id):

    return cancel_appointment(patient_id)


def rescheduleAppointment(patient_id, new_time):

    return reschedule_appointment(patient_id, new_time)