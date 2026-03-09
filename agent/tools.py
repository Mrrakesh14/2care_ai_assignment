from scheduler.appointment_engine import *

def handle_tool(data):

    intent = data.get("intent")

    if intent == "book":
        return book_appointment(data)

    elif intent == "cancel":
        return cancel_appointment(data)

    elif intent == "reschedule":
        return reschedule_appointment(data)

    return "Sorry I didn't understand."
