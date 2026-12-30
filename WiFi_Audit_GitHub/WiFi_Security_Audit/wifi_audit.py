# Home Wi-Fi Security Audit
# Answer each question with y (yes) or n (no).

# Each item: (question, safe answer, how to fix)
checks = [
    ("Is your Wi-Fi password 12 or more characters and hard to guess?", "y",
     "Use a long password that is hard to guess."),
    ("Does your Wi-Fi use WPA2 or WPA3?", "y",
     "Change the security mode to WPA2 or WPA3."),
    ("Have you changed the router's default admin password?", "y",
     "Set a new admin password."),
    ("Is the router software (firmware) updated?", "y",
     "Update the firmware from the router settings."),
    ("Is WPS turned on?", "n",
     "Turn WPS off."),
    ("Are there unknown devices connected?", "n",
     "Remove them and change the Wi-Fi password."),
]

report = ["HOME WI-FI SECURITY AUDIT", "",
          "Aim: To check the security of my home Wi-Fi.", ""]
safe_count = 0

for question, safe_answer, fix in checks:
    answer = ""
    while answer not in ("y", "n"):
        answer = input(question + " (y/n): ").strip().lower()

    report.append(question)
    report.append("Answer: " + ("Yes" if answer == "y" else "No"))

    if answer == safe_answer:
        safe_count += 1
        report.append("Result: Safe")
    else:
        report.append("Result: Not safe")
        report.append("Fix: " + fix)
    report.append("")

report.append(f"Score: {safe_count} out of {len(checks)} checks are safe.")

if safe_count == len(checks):
    report.append("Conclusion: The Wi-Fi passed all the checks.")
else:
    report.append("Conclusion: The Wi-Fi needs the fixes listed above.")

text = "\n".join(report)
print("\n" + text)

with open("audit_report.txt", "w") as file:
    file.write(text)

print("\nReport saved as audit_report.txt")
