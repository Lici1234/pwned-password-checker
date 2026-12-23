# Vision

## Problemområde

Många återanvänder lösenord. När en tjänst blir hackad testar angripare samma
lösenord på andra tjänster (credential stuffing). Få vet om deras lösenord
redan finns i en läcka.

## Målbild

Vem som helst ska kunna kontrollera ett lösenord från terminalen utan att
lösenordet lämnar datorn.

## Målgrupp

- Privatpersoner och studenter som vill kontrollera ett lösenord.
- IT-personal som vill testa en lista med testlösenord mot en lösenordspolicy.

## Vad verktyget aldrig ska göra

- Spara, visa eller skicka lösenord i klartext.
- Användas mot andra personers riktiga lösenord utan tillåtelse.

## Framtida utveckling

1. Kontroll mot en nedladdad databas, så att verktyget fungerar utan internet.
2. Rapport som JSON, så att andra program kan läsa resultatet.
3. Kontroll av längd och mönster, eftersom ett oläckt lösenord ändå kan vara svagt.