appointments = []

def book_appointment(data):

    doctor = data["doctor"]
    date = data["date"]
    time = data["time"]

    for appt in appointments:
        if appt["doctor"] == doctor and appt["date"] == date and appt["time"] == time:
            return "Slot already booked. Available slots are 2PM and 4PM."

    appointments.append(data)

    return f"Appointment booked with {doctor} on {date} at {time}"

