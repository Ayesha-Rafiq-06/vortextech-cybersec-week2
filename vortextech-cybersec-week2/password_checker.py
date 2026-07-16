# Simple Password Strength Evaluator
# VortexTech Week 2

common_passwords = ["123456", "password", "qwerty", "12345678", "admin", "welcome"]

def check_password_strength(password):
    if password.lower() in common_passwords:
        print("Rating  : Very Weak")
        print("Feedback: This is a common password! Pick something unique.\n")
        return

    length_ok = len(password) >= 8
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    special_characters = "!@#$%^&*()_+-=[]{}|;:,.<>/?"

    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif char in special_characters:
            has_special = True

    score = 0
    feedback = []

    if length_ok:
        score += 1
    else:
        feedback.append("Make it at least 8 characters long.")

    if has_upper:
        score += 1
    else:
        feedback.append("Add an uppercase letter.")

    if has_lower:
        score += 1
    else:
        feedback.append("Add a lowercase letter.")

    if has_digit:
        score += 1
    else:
        feedback.append("Add a number.")

    if has_special:
        score += 1
    else:
        feedback.append("Add a special character (like @, #, $).")

    if score == 5:
        rating = "Strong"
    elif score >= 3:
        rating = "Medium"
    else:
        rating = "Weak"

    print(f"Rating  : {rating}")
    if feedback:
        print("Feedback: " + ", ".join(feedback))
    else:
        print("Feedback: Great job! Password meets all criteria.")
    print()

if __name__ == "__main__":
    print("=== PASSWORD EVALUATOR TEST ===\n")
    test_cases = [
        "123456",
        "hello",
        "Hello123",
        "P@ssword2026!"
    ]

    for pwd in test_cases:
        print(f"Testing Password: {pwd}")
        check_password_strength(pwd)
