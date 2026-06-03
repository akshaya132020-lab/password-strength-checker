import re

def check_password_strength(password):
    strength = "Weak"
    reasons = []

    if len(password) < 8:
        reasons.append("Password is too short (minimum 8 characters).")

    if not re.search(r"[A-Z]", password):
        reasons.append("Add at least one uppercase letter.")

    if not re.search(r"[a-z]", password):
        reasons.append("Add at least one lowercase letter.")

    if not re.search(r"[0-9]", password):
        reasons.append("Add at least one number.")

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        reasons.append("Add at least one special character.")

    if len(reasons) == 0:
        strength = "Strong"
    elif len(reasons) <= 2:
        strength = "Medium"

    return strength, reasons


# Run program
password = input("Enter your password: ")
strength, reasons = check_password_strength(password)

print("\nPassword Strength:", strength)

if reasons:
    print("\nSuggestions:")
    for reason in reasons:
        print("-", reason)