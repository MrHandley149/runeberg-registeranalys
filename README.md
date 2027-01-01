# Runeberg registeranalys

En fristående, reproducerbar genomgång av möjliga luckor i Projekt Runebergs nordiska författarregister. Syftet är att hitta Nordens upphovspersoner som saknas under verifierade namn, komplettera felaktiga eller tomma dödsår och göra underlaget användbart för andra som vill fortsätta arbetet.

Det här är **inte Projekt Runebergs officiella repository** och ändrar inte Runebergs register.

## Resultat, 1 januari 2027

- Femårsanalysen: 11 belagda kandidater till nya registerposter och två dödsårskompletteringar.
- Hela 1950–1965: 1 148 person-år i det breda Wikidata-urvalet. De fyra ursprungliga fokusåren (1952, 1955, 1958, 1962) har inte konsekvent lägre registeröverlappning som grupp. 1958 skiljer sig däremot ut.
- 1958: 22 av 54 maskinella granskningskandidater granskade. 15 belagda nya i kön, två säkra registerkompletteringar och fem osäkra. Hans Christian Lyche är ytterligare en verifierad kandidat utanför det breda Wikidata-urvalet. 32 ej granskade kandidater återstår, plus källkontroll av de fem redan granskade osäkra fallen.

En maskinell miss är en ledtråd, inte en konstaterad registerlucka. Rapporterna skiljer mellan maskinell jämförelse, verifierade personer och populationstäckning; resultatet är inte en garanti om upphovsrätt.

## Börja här

1. Läs [HANDOVER.md](HANDOVER.md) för exakt arbetsläge, källkrav, intressemodell och nästa steg.
2. Öppna [1958 års granskningskö](data/Runeberg_1958_prioriterad_granskningsko.csv) och filtrera på `Ej granskad` eller `Källkontroll först`.
3. Sök i hela Runebergs register efter verifierade namn och alias, inte bara dödsåret. Dokumentera verk, levnadsår, identifierbar källhänvisning och om det är ny kandidat, komplettering, redan korrekt, felaktig träff eller osäker.
4. Vill du bidra? Läs [CONTRIBUTING.md](CONTRIBUTING.md), använd en issue eller pull request med tydliga källor.

Rapporter: [V1, fem år](rapporter/V1_registerluckor.md) · [V2, 16 år](rapporter/V2_registeroverlappning.md) · [1958, prioriterad granskning](rapporter/1958_prioriterad_granskning.md).
Data: [V1-kö](data/Runeberg_granskningsko_2027-01-01.csv) · [V2-kö](data/Runeberg_1950-1965_V2_granskningsko.csv) · [årsjämförelse](data/Runeberg_1950-1965_V2_arsjamforelse.csv).

## Reproducera

Python 3, inga externa paket. Antingen klona repot eller hämta det som ZIP via GitHubs Code-meny. Öppna en terminal i projektmappen.

```bash
python3 reproducera.py --output-dir ny_korning
```

På Windows där Python heter `python` eller `py` kan den användas i stället. Skriptet hämtar a.lst och gör en offentlig QLever-fråga, skriver en ny årstabell, preliminär granskningskö och snapshotmetadata. Lokala källkopior kan anges med `--a-lst` och `--wikidata-json`. Det skriver inte över befintliga resultat.

Kontrollera snapshot: Runeberg RCS 1.5113, 2027/01/01 05:05:16, SHA-256 `bdcb2276ff2f4f29df8337e3f19fdb18b92eb5ddb8c0059548771630d4a130be`. Den 1 januari reproducerades alla 16 årsrader och samtliga 1 148 maskinrader exakt från livekällorna. Källorna uppdateras: om kontrollsumman ändras är en senare körning en ny snapshot.

Den publika CSV-versionen utelämnar råa Runeberg-registerrader. Skriptet återskapar dessa endast i din lokala granskningskö; de ska inte checkas in. WRITER är delmängd av det breda urvalet. 1 148 QID-år motsvarar 1 144 unika QID; fyra har konfliktår flaggade.

## Källor och rättigheter

- [Projekt Runebergs nordiska författarregister](https://runeberg.org/authors/) och [a.lst](https://runeberg.org/authors/a.lst), [information om dataset](https://runeberg.org/admin/datasets.html).
- [Wikidata](https://www.wikidata.org/) och [Wikidatas strukturerade data (CC0)](https://www.wikidata.org/wiki/Wikidata:Licensing), frågad via [QLever](https://qlever.cs.uni-freiburg.de/api/wikidata).
- [Libris](https://libris.kb.se/), [SKBL](https://skbl.se/), [SNL](https://snl.no/), [Nasjonalbiblioteket](https://www.nb.no/), [Finna](https://www.finna.fi/) och andra namngivna bibliografiska källor i rapporterna.

[LICENSE](LICENSE) omfattar enbart projektets egen programkod. [NOTICE.md](NOTICE.md) förklarar data- och rättighetsgränsen. Inga upphovsrättsskyddade verk, fullständiga tredje parts databaser eller privata uppgifter ingår. Alla registerfynd är förslag till granskning, inte redan genomförda ändringar.

## Status och kvalitet

Rapporterna och den maskinella reproduktionen kontrollerades den 1 januari 2027. Inga ändringar på Runeberg har skickats eller gjorts. För varje nytt fynd krävs självständig källgranskning och kontroll av hela registret.
