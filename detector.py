email = "You are selected! Pay the registration fee today to confirm."

warning_signs = {
    "registration fee": "Asks for money",
    "otp": "Asks for an OTP",
    "today": "Creates pressure",
}

for word, reason in warning_signs.items():
    if word in email.lower():
        print("[WARNING]", reason, "-", word)