import json
import os
from collections import Counter
from datetime import datetime

from database import create_database, insert_alert


LOG_FILE = "logs/security_logs.json"


def load_logs():

    if not os.path.exists(LOG_FILE):
        return []

    with open(LOG_FILE, "r") as file:

        try:
            return json.load(file)

        except:
            return []


def determine_severity(score):

    if score >= 80:
        return "CRITICAL"

    elif score >= 60:
        return "HIGH"

    elif score >= 30:
        return "MEDIUM"

    else:
        return "LOW"


def detect_threats():

    logs = load_logs()

    if not logs:
        print("No logs found.")

        return

    failed_logins = Counter()

    request_count = Counter()

    suspicious_ips = set()

    for log in logs:

        ip = log.get("ip", "unknown")

        event = log.get("event", "")

        if event == "LOGIN_FAILED":
            failed_logins[ip] += 1

        if event in [
            "LOGIN_PAGE",
            "LOGIN_SUCCESS",
            "LOGIN_FAILED",
            "ADMIN_ACCESS",
            "SUSPICIOUS_REQUEST",
            "404_ERROR"
        ]:
            request_count[ip] += 1

        if event == "SUSPICIOUS_REQUEST":
            suspicious_ips.add(ip)

    # -------------------------
    # Brute Force Detection
    # -------------------------

    for ip, count in failed_logins.items():

        if count >= 5:

            score = 30

            if count >= 10:
                score += 30

            severity = determine_severity(score)

            insert_alert(
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                ip,
                "admin",
                "LOGIN_FAILED",
                "Possible Brute Force Attack",
                severity,
                score
            )

            print(
                f"[ALERT] {ip} -> "
                f"Possible Brute Force Attack "
                f"({count} failed logins)"
            )

    # -------------------------
    # Suspicious Request
    # -------------------------

    for ip in suspicious_ips:

        score = 40

        severity = determine_severity(score)

        insert_alert(
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            ip,
            "",
            "SUSPICIOUS_REQUEST",
            "Suspicious Request",
            severity,
            score
        )

        print(
            f"[ALERT] {ip} -> "
            "Suspicious Request"
        )

    # -------------------------
    # Excessive Requests
    # -------------------------

    for ip, count in request_count.items():

        if count >= 20:

            score = 70

            severity = determine_severity(score)

            insert_alert(
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                ip,
                "",
                "EXCESSIVE_REQUESTS",
                "Excessive Requests",
                severity,
                score
            )

            print(
                f"[ALERT] {ip} -> "
                f"Excessive Requests ({count})"
            )


if __name__ == "__main__":

    create_database()

    print("Running threat detection...")

    detect_threats()

    print("Threat detection completed.")