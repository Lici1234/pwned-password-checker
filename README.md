# Pwned Password Checker

Kontrollerar om ett lösenord finns i kända dataläckor, utan att lösenordet
lämnar datorn.

![Skärmdump av skriptet](skarmdump.png)

## Syfte och mål

Läckta lösenord används i attacker där angripare testar samma lösenord på många
tjänster. Skriptet automatiserar kontrollen mot Have I Been Pwned, så att
läckta lösenord kan bytas i tid.

## Så fungerar det

```mermaid
flowchart TD
    A[Start] --> B[Läs flaggor]
    B --> C{Rätt miljö?}
    C -- Nej --> X3[Felmeddelande, slutkod 3]
    C -- Ja --> F[Fråga efter lösenord, dold inmatning]
    F --> G{Finns indata?}
    G -- Nej --> X2[Felmeddelande, slutkod 2]
    G -- Ja --> H[Räkna ut SHA-1 lokalt]
    H --> I[Skicka 5 första tecknen till API:et]
    I --> J{Fick vi svar?}
    J -- Nej --> X4[Felmeddelande, slutkod 4]
    J -- Ja --> K[Jämför resterande 35 tecken lokalt]
    K --> L{Träff?}
    L -- Ja --> X1[LÄCKT, slutkod 1]
    L -- Nej --> X0[OK, slutkod 0]
```

Metoden kallas k-anonymitet: API:et får bara fem av hashens 40 tecken och svarar
med alla hashar som börjar så. Själva jämförelsen sker på din dator.

## Systemkrav

- Python 3.10 eller nyare
- En vanlig terminal (lösenordet kan inte skickas in via pipe)
- Internetanslutning

Testat på Windows 11 och Linux. Bör även fungera på macOS, eftersom skriptet bara använder Pythons standardbibliotek.

## Installation

```
git clone https://github.com/Lici1234/pwned-password-checker.git
cd pwned-password-checker
```

## Användning

Kontrollera ett lösenord (det syns inte när du skriver):

```
python pwned_checker.py
```

Se vad som skickas till API:et:

```
python pwned_checker.py --verbose
```

## Flaggor

| Flagga | Vad den gör |
| --- | --- |
| `-h`, `--help` | Visar hjälptext |
| `--version` | Visar version |
| `-v`, `--verbose` | Visar vilka fem tecken som skickas till API:et |
| `-q`, `--quiet` | Döljer rådet efter resultatet. Felmeddelanden visas fortfarande. |

## Slutkoder

| Kod | Betydelse |
| --- | --- |
| 0 | Lösenordet hittades inte i läckor |
| 1 | Lösenordet är läckt |
| 2 | Fel eller saknad indata |
| 3 | Fel miljö |
| 4 | Nätverksfel |
| 130 | Avbrutet av användaren |

## Säkerhet och integritet

- Lösenord skrivs aldrig ut, loggas eller sparas.
- Använd bara påhittade lösenord när du testar.
- Att ett lösenord inte hittas betyder inte att det är starkt.

## Tester

Skriptet är testat för hand med läckt och oläckt lösenord, tom indata, Ctrl+C,
avstängt wifi och inmatning via pipe. Testerna finns beskrivna i varje pull
request.

## Automatiska säkerhetskontroller

Tre kontroller körs med GitHub Actions vid varje pull request mot main och
efter varje merge:

| Kontroll | Vad den letar efter |
| --- | --- |
| Bandit | Vanliga säkerhetsbrister i Python-kod |
| Semgrep | Riskabla mönster i koden |
| Gitleaks | Lösenord och nycklar i Git-historiken |

Bandit och Semgrep varnade för SHA-1 och internetanropet i scriptet. Båda är
granskade falska larm: Have I Been Pwned kräver SHA-1 för sökningen, och
adressen är fast och använder https. Raderna är markerade med `nosec` och
`nosemgrep` eller `usedforsecurity=False`.

Kontrollerna finns i `.github/workflows/security.yml`.

## AI-användning

Claude har tagit fram kodförslag med förklaringar som jag tagit hjälp av/fått vägledning med när jag skapat min kod. GitHub Copilot har granskat
ändringar med projektets skills och byggde flaggan --quiet som agent. Så det har varit en blandning av hjälp från Claude med tips på kod samt allmänna frågor och funderingar jag haft, men även kodförslag samt granskning av min agent. Alla ändringar/förslag är testade, granskade och
mergade av mig. 

### Såhär har och arbetar min AI-agent

Agenten är GitHub Copilot i agentläge i VS Code. Den kan läsa filer, ändra kod
och köra kommandon, men frågar innan den ändrar något.

| Del | Vad den gör |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | Regler och projektkarta som agenten följer |
| [`security-review`](.github/skills/security-review/SKILL.md) | Checklista som letar efter säkerhetsbrister i en ändring |
| [`pr-verification`](.github/skills/pr-verification/SKILL.md) | Checklista som jämför ändringen med kraven i issuet |

Båda skills börjar med att läsa `AGENTS.md`. Om de säger olika gäller
`AGENTS.md`.

Så användes agenten:

- Den byggde flaggan `--quiet` från issue #15, i pull request #16.
- `security-review` upptäckte att skyddet Add-Padding hade försvunnit i pull
  request #14. Det lades tillbaka före merge.

Agenten får aldrig pusha till main eller merga. Jag granskar, testar och mergar
själv.

## Källa

Data kommer från [Have I Been Pwned](https://haveibeenpwned.com/Passwords).
