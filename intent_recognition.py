time_keywords = ["time", "timing", "clock"]

date_keywords = ["date", "today", "current date"]

def recognize_intent(command):
    command = command.lower()
    intents = []

    for keyword in time_keywords:
        if keyword in command:
            # Add "time" to intents
            intents.append("time")
            # Stop checking other time keywords
            break

    for keyword in date_keywords:
        if keyword in command:
            # Add "date" to intents
            intents.append("date")
            # Stop checking other date keywords
            break

    return intents
    