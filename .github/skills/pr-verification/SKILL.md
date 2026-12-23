---
name: pr-verification
description: Kontrollerar att en branch är redo för pull request. Använd när användaren vill skapa eller verifiera en pull request.
---

# Verifiering av pull request

Pusha och merga aldrig. Det gör människan.

1. Läs `AGENTS.md` och det issue som ändringen gäller.
2. Kör `git status` och `git diff main...HEAD --stat`.
3. Jämför ändringen med varje acceptanskriterium i issuet: uppfyllt eller inte.
4. Kör `python -m unittest -v` om testfilen finns.
5. Kör `python pwned_checker.py --help` om flaggor finns.
6. Kontrollera att README stämmer med hur skriptet fungerar.
7. Föreslå text till pull requesten med syfte, ändringar, AI-användning och
   vilka tester som faktiskt kördes. Hitta aldrig på testresultat.