# Home Wi-Fi Security Audit

A beginner Python project that checks six basic Wi-Fi security settings.
You check the router yourself and answer yes or no. The program marks each
answer Safe or Not safe, suggests fixes and saves a report.

It does not scan or change your router.

## Checks
- Strong Wi-Fi password
- WPA2 or WPA3
- Default admin password changed
- Firmware updated
- WPS turned off
- No unknown devices

## How to run
1. Install Python 3.
2. Run `python wifi_audit.py` (or open it in IDLE and press F5).
3. Answer each question with `y` or `n`.
4. Open `audit_report.txt` to see the results.

## Files
- `wifi_audit.py`: the program
- `how_to_check.txt`: where to find each setting
- `project_report.txt`: blank report template

## Note
Audit only a network you own or have permission to check.
Do not upload passwords or your own audit results.
