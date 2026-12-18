print("=" * 45)
print("Joud Phishing Email Detector")
print("=" * 45)

suspicious_words = ["verify", "urgent", "password", "click here", "suspended"]

while True:
    email = input("\nEnter the email message (or type 'exit' to quit): ").strip()

    if email.lower() == "exit":
        print("Exiting Joud Phishing Email Detector. Stay safe!")
        break

    email_lower = email.lower()
    found_words = []
    score = 0

    for word in suspicious_words:
        if word in email_lower:
            found_words.append(word)
            score += 1

    has_link = "http://" in email_lower or "https://" in email_lower or "www." in email_lower
    if has_link:
        score += 2

    print("\nAnalyzing the message...")

    if found_words:
        print("Suspicious words:", ", ".join(found_words))
    if has_link:
        print("Warning: Message contains a link!")

    if score >= 3:
        print("Result: HIGH RISK (Likely Phishing)")
        print("Advice: Do not click links or share credentials. Report and delete.")
    elif score >= 1:
        print("Result: MEDIUM RISK (Be careful)")
        print("Advice: Verify the sender through an official channel before acting.")
    else:
        print("Result: LOW RISK (Looks safe)")
        print("Advice: Still stay alert for unexpected requests.")