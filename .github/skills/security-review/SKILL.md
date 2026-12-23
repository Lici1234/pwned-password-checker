---
name: security-review
description: Granskar kodändringar i projektet efter säkerhetsbrister. Använd innan en pull request skapas eller när användaren ber om en säkerhetsgranskning.
---

# Säkerhetsgranskning

Ändra inga filer. Rapportera bara.

1. Läs `AGENTS.md`.
2. Kör `git diff main...HEAD` och läs ändringarna.
3. Kontrollera varje punkt och svara OK eller BRIST med fil och radnummer:
   - Inget lösenord och ingen hel hash skrivs ut, loggas eller sparas.
   - Bara fem tecken av hashen skickas till API:et.
   - All trafik går via https och har en timeout.
   - Felaktig indata ger ett felmeddelande och rätt slutkod.
   - Inga hemligheter eller riktiga personuppgifter finns i koden.
4. Kör `python -m bandit -r .` och visa resultatet.
5. Avsluta med en kort sammanfattning. Skriv "Osäkert" om du inte vet.