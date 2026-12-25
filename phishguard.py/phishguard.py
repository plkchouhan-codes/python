
import re
import json
import ipaddress
from urllib.parse import urlparse
from datetime import datetime


class PhishGuard:

    def __init__(self):
        self.suspicious_words = [
            "login", "verify", "update", "secure",
            "banking", "password", "account",
            "free", "bonus", "confirm"
        ]

        self.history_file = "scan_history.json"

    # 1. Validate URL
    def validate_url(self, url):

        url = url.strip()

        if not url:
            return None

        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        try:
            parsed = urlparse(url)

            if parsed.scheme not in ("http", "https"):
                return None

            if not parsed.hostname:
                return None

            # Validate hostname syntax
            if any(char.isspace() for char in parsed.hostname):
                return None

            return parsed

        except ValueError:
            return None

    # 2. Analyze URL
    def analyze_url(self, url):

        parsed = self.validate_url(url)

        if parsed is None:
            print("\nInvalid URL! Please enter a valid URL.")
            return

        score = 0
        findings = []

        domain = parsed.hostname.lower()

        # Check HTTPS
        if parsed.scheme != "https":
            score += 2
            findings.append("HTTPS is not used")

        # Check URL length
        if len(url) > 75:
            score += 1
            findings.append("Unusually long URL")

        # Check suspicious keywords
        for word in self.suspicious_words:
            if word in url.lower():
                score += 1
                findings.append(
                    "Suspicious keyword found: " + word
                )

        # Check IP address as hostname
        try:
            ipaddress.ip_address(domain)
            score += 3
            findings.append("IP address used instead of domain name")

        except ValueError:
            pass

        # Check multiple subdomains
        if len(domain.split(".")) > 3:
            score += 1
            findings.append("Multiple subdomains detected")

        # Classify risk
        if score <= 1:
            risk = "LOW"
        elif score <= 4:
            risk = "MEDIUM"
        else:
            risk = "HIGH"

        # Display report
        report = {
            "URL": url,
            "Domain": domain,
            "HTTPS": parsed.scheme == "https",
            "Risk Score": score,
            "Risk Level": risk,
            "Findings": findings,
            "Scan Time": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        }

        self.display_report(report)
        self.save_history(report)

    # 3. Display report
    def display_report(self, report):

        print("\n" + "=" * 45)
        print("          PHISHGUARD SCAN REPORT")
        print("=" * 45)

        for key, value in report.items():
            print(f"{key}: {value}")

        print("=" * 45)

        print("Note: This is an indicator-based estimate.")
        print("It does not guarantee website safety.")

    # 4. Save scan history
    def save_history(self, report):

        try:
            try:
                with open(self.history_file, "r") as file:
                    history = json.load(file)

                if not isinstance(history, list):
                    history = []

            except (FileNotFoundError, json.JSONDecodeError):
                history = []

            history.append(report)

            with open(self.history_file, "w") as file:
                json.dump(history, file, indent=4)

            print("\nScan history saved successfully!")

        except OSError:
            print("Unable to save scan history.")

    # 5. View previous scans
    def view_history(self):

        try:
            with open(self.history_file, "r") as file:
                history = json.load(file)

            print("\n========== SCAN HISTORY ==========")

            for item in history:
                print("\nURL:", item["URL"])
                print("Risk:", item["Risk Level"])
                print("Score:", item["Risk Score"])

        except FileNotFoundError:
            print("\nNo scan history found.")

        except (json.JSONDecodeError, OSError):
            print("\nUnable to read scan history.")

    # 6. Main menu
    def run(self):

        while True:

            print("\n========== PHISHGUARD ==========")
            print("1. Scan a URL")
            print("2. View Scan History")
            print("3. Exit")

            choice = input("\nEnter your choice: ")

            if choice == "1":

                url = input("Enter website URL: ")
                self.analyze_url(url)

            elif choice == "2":

                self.view_history()

            elif choice == "3":

                print("\nThank you for using PhishGuard!")
                break

            else:

                print("\nInvalid choice! Try again.")


# Main program
if __name__ == "__main__":

    try:
        scanner = PhishGuard()
        scanner.run()

    except KeyboardInterrupt:
        print("\nProgram stopped by user.")
