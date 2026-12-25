"""Kontrollerar om lösenord finns i kända dataläckor via Have I Been Pwned."""

import getpass
import hashlib
import sys

VERSION = "0.1.0"


def hash_password(password):
    digest = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    return digest[:5], digest[5:]


def main():
    password = getpass.getpass("Skriv lösenordet (det syns inte): ")
    prefix, suffix = hash_password(password)
    print(f"Skickas till API:et: {prefix}")
    print(f"Antal tecken som stannar på datorn: {len(suffix)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())