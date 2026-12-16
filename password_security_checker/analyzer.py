import re


def analyze_password(password: str) -> dict:
    """Evaluate password strength and check for common weak patterns."""
    issues = []
    score = 0

    if not password:
        return {
            "score": 0,
            "rating": "Empty",
            "issues": ["No input provided."],
        }

    # 1. Length checks
    length = len(password)
    if length >= 12:
        score += 2
    elif length >= 8:
        score += 1
    else:
        issues.append(f"Too short ({length} characters); aim for 12+ characters.")

    # 2. Character variety checks
    has_lower = bool(re.search(r"[a-z]", password))
    has_upper = bool(re.search(r"[A-Z]", password))
    has_digit = bool(re.search(r"\d", password))
    has_symbol = bool(re.search(r"[^a-zA-Z0-9]", password))

    variety_count = sum([has_lower, has_upper, has_digit, has_symbol])
    score += variety_count

    if not has_upper:
        issues.append("Add uppercase letters (A–Z).")
    if not has_lower:
        issues.append("Add lowercase letters (a–z).")
    if not has_digit:
        issues.append("Add numbers (0–9).")
    if not has_symbol:
        issues.append("Add special characters (e.g., !, @, #, $).")

    # 3. Pattern checks
    lower_pw = password.lower()
    common_words = ["password", "admin", "qwerty", "letmein", "welcome", "abc123", "123456"]
    if any(word in lower_pw for word in common_words):
        score -= 2
        issues.append("Contains a common word or predictable sequence.")

    if re.search(r"(.)\1{2,}", password):
        score -= 1
        issues.append("Contains repeated characters in a row (like 'aaa' or '111').")

    if "123" in password or "abc" in lower_pw or "qwerty" in lower_pw:
        score -= 1
        issues.append("Contains sequential or keyboard-walk characters.")

    # Clamp score between 0 and 6
    score = max(0, min(6, score))

    if score <= 2:
        rating = "Weak"
    elif score <= 4:
        rating = "Moderate"
    else:
        rating = "Strong"

    if not issues:
        issues.append("No basic weaknesses or common patterns detected.")

    return {
        "score": score,
        "rating": rating,
        "issues": issues,
    }


if __name__ == "__main__":
    samples = ["password123", "Summer2026!", "Tr0ub4dor&3-Secure!"]
    for sample in samples:
        result = analyze_password(sample)
        print(f"Input: {sample!r} -> {result['rating']} ({result['score']}/6)")
        for item in result["issues"]:
            print(f"  - {item}")