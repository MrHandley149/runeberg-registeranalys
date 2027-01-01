# Arbetsinstruktioner

Läs README.md, HANDOVER.md, CONTRIBUTING.md och NOTICE.md före ändringar.

- Bevara tidigare snapshots. Verifiera källor, exakt a.lst-version och skillnad mellan maskinell och manuell matchning.
- Håll råa registerrader och lokala körresultat utanför Git. Lägg inte in skyddade verk, privata kontouppgifter, åtkomstkoder eller orelaterade personuppgifter.
- Förnya inte slutsatsen utan belägg och redaktionell kontroll. Ingen automatisk publicering till Runeberg eller ändring av extern katalog.
- Börja med människans behov och minst kompletta användarresan. Dokumentera ändringen, källor, mätbara krav och det verifierade resultatet.
- Vid kvalificerade ändringar: låt annan granskare försöka underkänna leveransen. Kontrollera radantal, dubbletter, källor, identitet/dödsår, reproducerbarhet och läsbarhet. Rätta och kontrollera igen.
- Kontroll: `python3 reproducera.py --output-dir ny_korning` skapar ny lokal snapshot. Kontrollera hash och jämför kategorier/år, inte jämförelse mellan olika källversioner som om de vore samma.
- Före delning: kontrollera att inget rått källmaterial eller privata länkar lagts i repot. Följ projektets skiljelinje mellan kodlicens och externa källor.
