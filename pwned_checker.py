"""Kontrollerar om lösenord finns i kända dataläckor via Have I Been Pwned."""

import getpass
import hashlib
import sys
import urllib.request

VERSION = "0.1.0"
API_URL = "https://api.pwnedpasswords.com/range/"
TIMEOUT_SECONDS = 10

EXIT_SAFE = 0
EXIT_PWNED = 1


def hash_password(password):
    digest = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    return digest[:5], digest[5:]


def fetch_range(prefix):
    # Utfyllnad döljer hur många träffar prefixet har för den som avlyssnar trafiken.
    headers = {
        "User-Agent": f"pwned-password-checker/{VERSION}",
        "Add-Padding": "true",
    }
    request = urllib.request.Request(API_URL + prefix, headers=headers)
    with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        return response.read().decode("utf-8")


def count_leaks(suffix, response_text):
    for line in response_text.splitlines():
        candidate, _, count = line.partition(":")
        if candidate == suffix:
            return int(count)
    return 0


def check_password(password):
    prefix, suffix = hash_password(password)
    return count_leaks(suffix, fetch_range(prefix))


def show_result(label, count):
    if count > 0:
        print(f"[LÄCKT] {label} finns {count} gånger i kända dataläckor.")
    else:
        print(f"[OK] {label} hittades inte i kända dataläckor.")


def main():
    password = getpass.getpass("Skriv lösenordet (det syns inte): ")
    count = check_password(password)
    show_result("Lösenordet", count)
    if count > 0:
        print("Byt lösenordet överallt där du använder det.")
        return EXIT_PWNED
    print("Obs: det bevisar inte att lösenordet är starkt.")
    return EXIT_SAFE


if __name__ == "__main__":
    sys.exit(main())