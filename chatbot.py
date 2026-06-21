from remedies import remedies

def get_response(user_input):

    user_input = user_input.lower()

    for symptom in remedies:
        if symptom in user_input:
            return (
                f"🌿 Remedy:\n{remedies[symptom]['remedy']}\n\n"
                f"⚠️ Precaution:\n{remedies[symptom]['precaution']}"
            )

    return "Sorry, I don't have information about that symptom."