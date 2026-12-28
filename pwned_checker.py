"""Kontrollerar om ett lösenord finns i kända dataläckor via Have I Been Pwned."""

import argparse
import getpass
import hashlib
import http.client
import sys
import urllib.error
import urllib.request

VERSION = "0.4.1"
API_URL = "https://api.pwnedpasswords.com/range/"


def hash_password(password):
    digest = hashlib.sha1(password.encode("utf-8"), usedforsecurity=False).hexdigest().upper()  # nosemgrep
    return digest[:5], digest[5:]


def fetch_range(prefix):
    headers = {"User-Agent": "pwned-password-checker", "Add-Padding": "true"}
    request = urllib.request.Request(API_URL + prefix, headers=headers)
    with urllib.request.urlopen(request, timeout=10) as response:  # nosec B310 nosemgrep
        return response.read().decode("utf-8")


def count_leaks(suffix, response_text):
    for line in response_text.splitlines():
        candidate, _, count = line.partition(":")
        if candidate == suffix:
            return int(count)
    return 0


def main():
    parser = argparse.ArgumentParser(description="Kontrollera om ett lösenord har läckt.")
    parser.add_argument("--version", action="version", version=VERSION)
    parser.add_argument("-v", "--verbose", action="store_true", help="visa vad som skickas")
    parser.add_argument("-q", "--quiet", action="store_true", help="dölj rådet efter resultatet")
    args = parser.parse_args()

    if sys.version_info < (3, 10):
        print("FEL: Du behöver Python 3.10 eller nyare.")
        return 3
    if not sys.stdin.isatty():
        print("FEL: Skriv lösenordet för hand i terminalen. Det kan inte skickas in via pipe.")
        return 3

    try:
        password = getpass.getpass("Skriv lösenordet (det syns inte): ")
        if not password:
            print("FEL: Du skrev inget lösenord.")
            return 2
        prefix, suffix = hash_password(password)
        if args.verbose:
            print(f"Skickar bara {prefix} till API:et.")
        count = count_leaks(suffix, fetch_range(prefix))
    except (KeyboardInterrupt, EOFError):
        print("FEL: Avbrutet av användaren.")
        return 130
    except urllib.error.HTTPError as error:
        print(f"FEL: API:et svarade med fel {error.code}. Försök igen om en stund.")
        return 4
    except (OSError, http.client.HTTPException):
        print("FEL: Kunde inte nå API:et. Kontrollera internetanslutningen.")
        return 4

    if count > 0:
        print(f"[LÄCKT] Lösenordet finns {count} gånger i kända dataläckor.")
        if not args.quiet:
            print("Byt lösenordet överallt där du använder det.")
        return 1
    print("[OK] Lösenordet hittades inte i kända dataläckor.")
    if not args.quiet:
        print("Obs: det bevisar inte att lösenordet är starkt.")
    return 0


if __name__ == "__main__":
    sys.exit(main())