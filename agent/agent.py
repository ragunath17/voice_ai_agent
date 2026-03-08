from agent.tools import (
    checkAvailability,
    bookAppointment,
    cancelAppointment,
    rescheduleAppointment
)

from memory.session_memory import (
    get_session,
    update_session,
    clear_session
)

from memory.persistent_memory import (
    get_patient,
    save_preference,
    save_last_doctor,
    save_appointment
)


responses = {

    "greeting": {
        "English": "Hello! How can I help you with your appointment today?",
        "Hindi": "नमस्ते! मैं आपकी अपॉइंटमेंट में कैसे मदद कर सकता हूँ?",
        "Tamil": "வணக்கம்! உங்கள் நேரம் பதிவு செய்ய நான் எப்படி உதவலாம்?"
    },

    "ask_doctor": {
        "English": "Which doctor would you like to see?",
        "Hindi": "आप किस डॉक्टर से मिलना चाहते हैं?",
        "Tamil": "நீங்கள் எந்த மருத்துவரை பார்க்க விரும்புகிறீர்கள்?"
    },

    "ask_time": {
        "English": "What time would you prefer?",
        "Hindi": "आप किस समय आना चाहेंगे?",
        "Tamil": "நீங்கள் எந்த நேரத்தை விரும்புகிறீர்கள்?"
    },

    "booked": {
        "English": "Your appointment has been booked.",
        "Hindi": "आपकी अपॉइंटमेंट बुक हो गई है।",
        "Tamil": "உங்கள் நேரம் பதிவு செய்யப்பட்டது."
    },

    "repeat_doctor": {
        "English": "Would you like to see the cardiologist again?",
        "Hindi": "क्या आप फिर से कार्डियोलॉजिस्ट से मिलना चाहेंगे?",
        "Tamil": "மீண்டும் இதய மருத்துவரை பார்க்க விரும்புகிறீர்களா?"
    },

    "no_appointment": {
        "English": "You do not have any appointment to reschedule.",
        "Hindi": "आपके पास बदलने के लिए कोई अपॉइंटमेंट नहीं है।",
        "Tamil": "மாற்றுவதற்கு உங்களுக்கு எந்த நேரமும் இல்லை."
    }
}


intent_keywords = {

    "greeting": ["hello", "hi", "नमस्ते", "வணக்கம்"],

    "book": ["book", "अपॉइंटमेंट", "बुक", "நேரம்", "பதிவு"],

    "cancel": ["cancel", "रद्द", "ரத்து"],

    "reschedule": ["reschedule", "बदल", "மாற்ற"],

    "history": ["history", "appointments", "इतिहास", "வரலாறு"],

    "cardiologist": ["cardiologist", "कार्डियोलॉजिस्ट", "இதய"],

    "dermatologist": ["dermatologist", "त्वचा", "தோல்"],

    "neurologist": ["neurologist", "न्यूरो", "நரம்பியல்"]
}


def contains_keyword(text, keywords):

    for word in keywords:
        if word in text:
            return True

    return False


def detect_doctor(text):

    if contains_keyword(text, intent_keywords["cardiologist"]):
        return "cardiologist"

    if contains_keyword(text, intent_keywords["dermatologist"]):
        return "dermatologist"

    if contains_keyword(text, intent_keywords["neurologist"]):
        return "neurologist"

    return None


def process_user_request(text, language):

    text = text.lower()

    session_id = "session_1"
    patient_id = "patient_1"

    session = get_session(session_id)
    patient = get_patient(patient_id)

    save_preference(patient_id, language)


    
    if contains_keyword(text, intent_keywords["greeting"]):
        return responses["greeting"].get(language, responses["greeting"]["English"])


    if contains_keyword(text, intent_keywords["history"]):

        appointments = patient.get("appointments")

        if not appointments:
            return "You do not have any past appointments."

        return str(appointments)


    if contains_keyword(text, intent_keywords["book"]):

        update_session(session_id, "intent", "book")

        last_doctor = patient.get("last_doctor")

        if last_doctor:
            return responses["repeat_doctor"].get(language)

        return responses["ask_doctor"].get(language)


    doctor = detect_doctor(text)

    if doctor:

        update_session(session_id, "doctor", doctor)

        save_last_doctor(patient_id, doctor)

        return responses["ask_time"].get(language)


    if "10" in text or "10:00" in text:

        doctor = session.get("doctor")

        if doctor:

            availability = checkAvailability(doctor, "2026-03-10", "10:00")

            if availability["available"]:

                bookAppointment(
                    patient_id,
                    doctor,
                    "2026-03-10",
                    "10:00"
                )

                save_appointment(patient_id, doctor, "2026-03-10", "10:00")

                clear_session(session_id)

                return responses["booked"].get(language)

            else:
                return "That time slot is already booked."

        return "Please select a doctor first."


    if contains_keyword(text, intent_keywords["cancel"]):

        result = cancelAppointment(patient_id)

        clear_session(session_id)

        return result["message"]


    if contains_keyword(text, intent_keywords["reschedule"]):

        new_time = "11:00"

        result = rescheduleAppointment(patient_id, new_time)

        if result["status"] == "success":
            return f"Your appointment has been moved to {new_time}"

        if result["status"] == "conflict":
            return "That slot is already booked."

        return responses["no_appointment"].get(language)


    return "Sorry, I didn't understand your request."