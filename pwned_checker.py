"""Kontrollerar om lösenord finns i kända dataläckor via Have I Been Pwned."""

import argparse
import getpass
import hashlib
import http.client
import logging
import platform
import sys
import urllib.error
import urllib.request

VERSION = "0.3.0"
API_URL = "https://api.pwnedpasswords.com/range/"
TIMEOUT_SECONDS = 10
MIN_PYTHON = (3, 10)
SUPPORTED_SYSTEMS = ("Windows", "Linux", "Darwin")

EXIT_SAFE = 0
EXIT_PWNED = 1
EXIT_USAGE = 2
EXIT_ENVIRONMENT = 3
EXIT_NETWORK = 4
EXIT_CANCELLED = 130


def print_error(message):
    print(f"FEL: {message}", file=sys.stderr)


def find_environment_problem():
    if sys.version_info < MIN_PYTHON:
        return "Python 3.10 eller nyare krävs."
    if platform.system() not in SUPPORTED_SYSTEMS:
        return f"Operativsystemet stöds inte: {platform.system()}"
    if not sys.stdin.isatty():
        return "Skriptet måste köras i en interaktiv terminal."
    return None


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
    logging.debug("Skickar bara hashprefixet %s till API:et", prefix)
    response_text = fetch_range(prefix)
    logging.debug("Fick %d rader i svar", len(response_text.splitlines()))
    return count_leaks(suffix, response_text)


def show_result(label, count):
    if count > 0:
        print(f"[LÄCKT] {label} finns {count} gånger i kända dataläckor.")
    else:
        print(f"[OK] {label} hittades inte i kända dataläckor.")


def parse_arguments():
    parser = argparse.ArgumentParser(
        prog="pwned_checker.py",
        description="Kontrollera om lösenord finns i kända dataläckor.",
        epilog="Slutkoder: 0 = inte läckt, 1 = läckt, 2 = fel indata, "
        "3 = fel miljö, 4 = nätverksfel, 130 = avbrutet.",
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {VERSION}"
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="visa vad skriptet gör"
    )
    return parser.parse_args()


def main():
    args = parse_arguments()
    level = logging.DEBUG if args.verbose else logging.WARNING
    logging.basicConfig(level=level, format="%(levelname)s: %(message)s")

    problem = find_environment_problem()
    if problem:
        print_error(problem)
        return EXIT_ENVIRONMENT

    try:
        password = getpass.getpass("Skriv lösenordet (det syns inte): ")
    except (KeyboardInterrupt, EOFError):
        print_error("Avbrutet av användaren.")
        return EXIT_CANCELLED
    if not password:
        print_error("Du skrev inget lösenord.")
        return EXIT_USAGE

    try:
        count = check_password(password)
    except KeyboardInterrupt:
        print_error("Avbrutet av användaren.")
        return EXIT_CANCELLED
        
    except urllib.error.HTTPError as error:
        if error.code == 429:
            print_error(
                "API:et är upptaget just nu (för många anrop). "
                "Försök igen om en stund."
            )
        else:
            print_error(
                f"API:et svarade med ett fel (HTTP {error.code}). "
                "Försök igen senare."
            )
        return EXIT_NETWORK
    except (OSError, http.client.HTTPException) as error:
        logging.debug("Teknisk orsak: %s", error)
        print_error("Kunde inte nå API:et. Kontrollera internetanslutningen.")
        return EXIT_NETWORK

    show_result("Lösenordet", count)
    if count > 0:
        print("Byt lösenordet överallt där du använder det.")
        return EXIT_PWNED
    print("Obs: det bevisar inte att lösenordet är starkt.")
    return EXIT_SAFE


if __name__ == "__main__":
    sys.exit(main())
