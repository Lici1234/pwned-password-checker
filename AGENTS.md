# AGENTS.md

Regler och projektkarta för AI-agenter som arbetar i detta repo.

## Projektet

Ett Python-skript som kontrollerar om lösenord finns i kända dataläckor via
Have I Been Pwned (Pwned Passwords API) med k-anonymitet.

## Projektkarta

| Fil | Innehåll |
| --- | --- |
| `pwned_checker.py` | Hela skriptet |
| `test_pwned_checker.py` | Enhetstester |
| `semgrep-rules.yml` | Projektets egna säkerhetsregler |
| `.github/workflows/security.yml` | Automatiska kontroller vid pull request |
| `.github/skills/` | Agent Skills |
| `README.md` | Dokumentation för användare |
| `VISION.md` | Långsiktig målbild |

## Kommandon

- Kör skriptet: `python pwned_checker.py`
- Kör testerna: `python -m unittest -v`
- Säkerhetskontroll: `python -m bandit -r .`

## Kodstandard

- Python 3.10 eller nyare, bara standardbiblioteket.
- Funktionsnamn och variabler på engelska, texter till användaren på svenska.
- En funktion gör en sak. Kommentarer förklarar varför, inte vad.
- Fel ger ett tydligt meddelande och en slutkod, aldrig en krasch.

## Guardrails

- Skriv aldrig ut, logga eller spara ett lösenord eller en hel hash.
- Skicka aldrig mer än de fem första tecknen av hashen till API:et.
- Ta aldrig emot lösenord som argument på kommandoraden.
- Använd bara påhittade testlösenord.
- Lägg inte till externa paket utan att fråga.
- Pusha aldrig till `main` och merga aldrig en pull request.
- Fråga innan du ändrar filer eller kör kommandon som ändrar något.

## Arbetsflöde

- Ett issue, en branch och en pull request per ändring.
- Commits följer Conventional Commits på svenska, till exempel `feat: lägg till flagga`.
- AI-hjälp märks med `Assisted-by: <verktyg> (<modell>)` i commiten och
  etiketten `ai-assisted` på pull requesten.
- Om en skill säger emot den här filen gäller AGENTS.md.