patients = {}


def get_patient(patient_id):

    if patient_id not in patients:
        patients[patient_id] = {
            "preferred_language": None,
            "last_doctor": None,
            "appointments": []
        }

    return patients[patient_id]


def save_preference(patient_id, language):

    patient = get_patient(patient_id)

    patient["preferred_language"] = language


def save_last_doctor(patient_id, doctor):

    patient = get_patient(patient_id)

    patient["last_doctor"] = doctor


def save_appointment(patient_id, doctor, date, time):

    patient = get_patient(patient_id)

    appointment = {
        "doctor": doctor,
        "date": date,
        "time": time
    }

    patient["appointments"].append(appointment)