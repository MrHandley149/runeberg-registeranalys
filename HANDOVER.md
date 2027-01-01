# Handover: Projekt Runebergs nordiska författarregister
**Arbetsläge 1 januari 2027.** Detta är ett fristående överlämningspaket för en ny AI/chatt eller mänsklig redaktör. Ingen extern kontakt eller registerändring har genomförts.

## Läs detta först

Målet är att hitta och belägga saknade nordiska **upphovspersoner**, komplettera felaktiga eller tomma årtal och prioritera ett konkret redaktionellt arbete. Frågan började med ovanligt få namn för dödsåren 1952, 1955, 1958 och 1962. 1956 var Public Domain Day-jämförelse. V2 jämför hela 1950–1965.

**Viktig slutsats:** det finns verkliga registerluckor, men de fyra fokusåren visar inte konsekvent lägre överlappning med Wikidata som grupp. 1958 är ett motiverat förstahandsval: 21 av 69 writer-poster (30,4 %) överlappar preliminärt med rätt dödsår, lägst bland åren. Det breda urvalet ger 23/77 (29,9 %). 1952 har ett mindre jämförelseurval och relativt hög överlappning. Ingen kausal slutsats om verkliga årskullar kan dras av dessa två register.

**Begrepp:** en QID-år-rad är inte alltid en unik person; flera dödsår kan finnas för samma QID. En maskinell träff är inte en verifierad identitet. En maskinell miss är en granskningskandidat, inte en konstaterad registerlucka. En verklig registerlucka betyder i detta underlag ingen träff under verifierade namn/alias i hela a.lst, inte att alla tänkbara pseudonymer är uteslutna.

## Paketets filer

- `HANDOVER.md` – denna guide.
- `rapporter/V1_registerluckor.md` – första femårsrapport, 13 personverifierade fynd och källor.
- `rapporter/V2_registeroverlappning.md` – alla 16 år, två urval och två matchregler, osäkerhet, kontrollfall och intressemodell.
- `rapporter/1958_prioriterad_granskning.md` – samtliga 23 granskade personer, sex första prioriteringar, källor och rättighetsreservationer.
- `data/Runeberg_granskningsko_2027-01-01.csv` – V1, 278 rader (273 QID-år + 5 verifierade utanför urvalet).
- `data/Runeberg_1950-1965_V2_granskningsko.csv` – V2, 1 148 QID-år, båda matchreglernas statusar (råa källrader utelämnade i publik version), 17 personverifierade rader, konfliktdödsår flaggade.
- `data/Runeberg_1950-1965_V2_arsjamforelse.csv` – 16 år, två urval × två matchregler.
- `data/Runeberg_1958_prioriterad_granskningsko.csv` – hela kön om 54 + Hans Lyche utanför urvalet, 55 datarader med urvalsstratum, källor, prioritering, verifierat/okänt.
- `reproducera.py` – Python 3, standardbibliotek, hämta aktuell a.lst och QLever-data (eller läs egna lokala källkopior), räkna samma grupper och matchningar; genererar nya separata resultat i vald katalog, skriver inte över originaldata.
- `SHA256SUMS.txt` – SHA-256 för samtliga paketfiler utom manifestet självt.

CSV-filerna är UTF-8 med BOM och semikolon för svensk Excel. Markdown-rapporterna innehåller klickbara offentliga källor och relativa länkar till de andra rapporterna. Alla maskinella ursprungssiffror och verifierade källor är bevarade. Ingen privat molnåtkomst krävs. Publika datafiler utelämnar råa Runeberg-registerrader; lokala råresultat kan reproduceras med skriptet. Se [NOTICE.md](NOTICE.md).

## Var står arbetet?

| Leverans | Verifierat | Återstår |
|---|---|---|
| V1 (1952, 1955, 1956, 1958, 1962) | 11 nya registerkandidater, 2 dödsårskompletteringar, 273 QID-år. Av 165 annan/ingen match ingår 8 verifierade. | 157 maskinella kandidater ej manuellt granskade i V1. |
| V2 (1950–1965) | Writer 924 QID-år; bred 1 148 QID-år (1 144 unika QID). Writer strikt/rätt år 358; V1-regel/rätt år 365. Bred 429 respektive 440. | Den breda maskinella kön är inte en verifierad personlista. 4 QID har två dödsår vardera och är flaggade. |
| Fördjupning 1958 | 22/54 granskade + Hans Lyche utanför urvalet. 15 välbelagda nya i kön + Lyche, 2 säkra rättelser, 5 osäkra. | 32 ej granskade i kön + 5 osäkra behöver vidare källkontroll. De fem ingår redan i de 22 granskade. |

Räkna inte V1, V2 och 1958 som separata personer. De överlappar. I V2 finns 9 av V1:s 13 verifierade, fyra finns utanför det breda Wikidata-urvalet. I 1958-rapporten är 3 granskningar från V1 och 19 nya; Hans Lyche var också redan identifierad i V1 men är utanför kön.

### Föreslagna första redaktionella åtgärder

1. **Rudolf Söderberg** 1881–1958 – Runebergs register anger 1951. [Samtida dödsruna i Runebergs egen SvD årsbok](https://runeberg.org/svda/1958/0278.html) och [Libris](https://libris.kb.se/bib/528306) bekräftar 1958.
2. **Sigurd Mathiesen** 1871–1958, pseudonym Leo Lønn – [SNL](https://snl.no/Sigurd_Mathiesen) bekräftar år och alias; a.lst har blankt dödsår.
3. **Gunvor Fossum** 1893–1958 – [SNL](https://snl.no/Gunvor_Fossum), norsk barnboksförfattare och organisationsgrundare; felaktig maskinmatch till dansk person.
4. **Anna Lisa Andersson (Huglek)** – [SKBL](https://www.skbl.se/sv/artikel/AnnaLisaAndersson), verifierat författarskap och journalistik.
5. **Ivar Digernes** – [SNL](https://snl.no/Ivar_Digernes), norsk-sovjetisk kulturförmedling och översättningar.
6. **Jaakko Eeli Hyötyniemi** – [Kansallisbiografia](https://kansallisbiografia.fi/papisto/henkilo/743), utbildningshistoria, bok i finsk nationalbibliografi.

### Fortsatt handläggning (gör detta först)

1. Öppna 1958-CSV:n. Filtrera `Granskningsstatus=Ej granskad`: det finns **32** rader. Granska samtliga systematiskt i filens ordning, eller bevara ny förhandsbestämd ordning via hash av QID, och dokumentera exakt vilka som kontrollerats.
2. Separat: filtrera `Prioritetsnivå=Källkontroll först` (5). **Anders J:son Zaffner** (Libris saknar dödsår, lokal källa anger 1958), **Knut Vikrot** (Libris endast födelseår; sök oberoende dödsnotis), **Annikki Piukka/Edla Paajanen** (författarskap/alias säkra, dödsår ej oberoende belagt), **Alexander Faragó** och **Nils Vilhelm Messel** (motstridiga 1957/1958). Vid konflikt sök samtida dödsnotis, officiell grav-/folkbokföringskälla eller nationalbibliotekets auktoritetsuppgift med källproveniens.
3. För varje person: säkra identitet, båda levnadsår, nordisk anknytning, minst ett verk, alias/namnändring. Sök alla belagda varianter genom **hela** a.lst, inte endast valt dödsår. Klassificera: ny kandidat, komplettering, felaktig match/identitet, redan korrekt, osäker. Anteckna register-ID, länk eller en egen beskrivning av matchningen och källor; behåll råregisterrad lokalt. Kontrollera inte bara samma födelseår/efternamn.
4. Ta en självständig stratifierad stickprovskontroll också av `rätt år`, `fel/saknat år` och `ingen match` från andra år. Förslag: 20 per grupp, fokus/övriga, som förhandsbestäms före kontroll. Redovisa resultat per strata och sök källstyrka, inte en obefogad totalpopulationsskattning. Prioritera 1963 och 1957 som kontrollår efter 1958.
5. Lägg resultaten i en **ny version** av CSV och rapport. Behåll tidigare artefakter och dokumentera diff, exakta rader och osäkerheter. Redaktören beslutar om någon registerändring eller kontakt; inga ändringar skickas automatiskt.

## Reproduktion från källor

### Snapshot

- Runeberg: https://runeberg.org/authors/a.lst (ISO-8859-1, `|`-separerade rader, `#` kommentar).
- RCS: `$Id: a.lst,v 1.5113 2027/01/01 05:05:16 aronsson Exp $`
- 2 089 388 byte, SHA-256 `bdcb2276ff2f4f29df8337e3f19fdb18b92eb5ddb8c0059548771630d4a130be`; 36 819 poster, 11 405 utan dödsår.
- Ingen kopia av hela a.lst har bundlats. Hämta originalet, jämför checksumma. Om ändrad, behandla ny körning som en ny snapshot, inte som en exakt reproduktion. Räkna exakt fält 2; fältordning: födelseår, dödsår, efternamn, förnamn, landkod, anteckning/yrke, register-ID.
- QLever: https://qlever.cs.uni-freiburg.de/api/wikidata; standard WDQS https://query.wikidata.org/sparql tidsgräns i första körningen. QLever är ett index av Wikidata, inte separat oberoende faktakälla.
- V2-frågan står i rapporten och skriptet. Direkt P27 för Sverige, Norge, Danmark, Finland, Island; direkt P106 writer (Q36180), poet (Q49757), translator (Q333634), novelist (Q6625963), playwright (Q214917); engelskspråkig etikett; dödsår 1950–1965. V1 är writer-delmängd med år 1952, 1955, 1956, 1958, 1962.
- QLever returnerade 1 450 rader före deduplicering av yrken; 1 148 unika QID/dödsår; 1 144 QID. Flera dödsår förekommer och måste källkontrolleras. Ett QID-år med flera födelsevärden. Välj första lexikografiskt i maskinregeln, flagga för manuell kontroll.

### Kör skriptet

```bash
python3 reproducera.py --output-dir ny_korning
```

Man kan också ange `--a-lst /sökväg/a.lst` och `--wikidata-json /sökväg/resultat.json` för att använda egna hämtade källor. Skriptet sparar inte hela databasen som standard. Internetåtkomst behövs endast för källor som inte ges lokalt. Det skapar rå maskinell granskningskö och årsstatistik – inte manuella verifieringar. Jämför mot paketets CSV; för manuella fynd, använd dess källor och verifierade statusfält. Uppdaterad QLever-indexering kan förändra rader.

**Genomfört reproduktionstest 1 januari 2027:** skriptet kördes från offentliga källor. a.lst SHA stämde, QLever gav 1 450 rader och rå JSON-hash `7613ad83d3d65595222db6071cd62cf45ed6a86337aca762d254fe5a35723499`. Alla 16 års rader och samtliga 1 148 maskinella granskningsrader matchade den interna verifierade arbetsversionen exakt (undantag: manuella verifieringskolumner). Den publika CSV-versionen utelämnar råa Runeberg-rader men har kvar samma statusar. Detta är ett faktiskt kört test, inte ett simulerat exempel. Om källorna ändras kan hash och resultat ändras.

### Matchregel och kontroll

Normalisera NFKD, casefold, ø→o, æ→ae, behåll alfanumeriska tecken. V1: exakt fullnamn (förnamn+efternamn), efternamn + samma icke-tomma födelseår, eller hela namn (>6 tecken) i anteckningsfältet. Status rätt år om någon kandidat har samma dödsår; annars annan/okänd, annars ingen. Strikt variant utesluter kända födelseårskonflikter och kräver gemensamt normaliserat förnamnsord på minst två tecken för efternamn+födelseår-match. Striktare regel missar ibland riktiga stavningsvarianter (Trygve/Tryggve Gulbranssen). V1 matchar ibland annan person (Gudrun Augusta Larsen → Svend Larsen). Bevara båda maskinstatusarna och råa rader i den lokala körningen; enbart statusar publiceras. Kontrollera också svenska/finska namnformer, författarnamn, gift/födelsenamn, patronymikon.

1958-hashurval: alla fyra V1 annan/okänt år + 16 av 48 ej tidigare verifierade ingen-match-rader efter stigande SHA-256 av UTF-8 `Runeberg1958V2` + QID; plus två tidigare verifierade ingen-match. 22 totalt.

## Intressanta personer: inklusion och prioritering

Inklusion först: belagd upphovsperson, nordisk anknytning, identifierade levnadsår och verk/författarskap. Det är inte en tävling i kändisskap. För övriga yrken i Runebergs bredare personregister gäller redaktionens avgränsning.

Prioritera separat med 0–2 om belagt för var och en: A dokumenterade verk/identifierbar bibliografi; B historisk/litterär/lokal kulturrelevans; C förbisedda röster, språklig/geografisk bredd eller fel/saknat år; D konkret digital nytta (metadata om digitaliserad utgåva, även begränsad åtkomst, eller belagt fysiskt bestånd). Okänd uppgift = **?**, aldrig automatisk nolla. Sätt inte totalranking på ofullständig kunskap. Källkontroll före prioritering vid konflikt. Se 1958-rapporten för konkreta motiveringar och poäng.

## Källor, bias och rättighetsgräns

- Primära bibliografiska kataloger: [Libris](https://libris.kb.se/), [Nasjonalbiblioteket](https://www.nb.no/), [Finna](https://www.finna.fi/) och [Finto/KANTO](https://finto.fi/finaf/en/). Sakkunniga lexikon: [SKBL](https://skbl.se/), [SNL](https://snl.no/), [NBL](https://nbl.snl.no/), [Lex](https://lex.dk/), [Kansallisbiografia](https://kansallisbiografia.fi/), med källproveniens; samtida dödsruna/officiellt arkiv när möjligt. Wikidata och Wikipedia är ledtrådar, inte ensamma bevis för dödsår, identitet eller rättighet.
- QLever och Runeberg har egna urvalsbias; även de biografiska lexikonen kan dela källor. WD-medborgarskap, direkt yrkesklassificering, engelska etiketter och kända författare missar andra. Det finns ingen känd totalpopulation i materialet. Små årskullar, demografi och varierande katalogisering kan samverka. Använd **registeröverlappning**, inte total täckningsgrad.
- 1958 års lista innehåller både upphovspersoner och exempel på bredare kultur-/facklitteratur. Välj medvetet vilka som passar redaktionens syfte, utan att förväxla med skönlitterära författare.
- Nationalbibliotekets digitaliseringsmetadata är inte fri fulltext, och en katalogpost är inte en rättighetslicens. Kontrollera exakt verk, utgåva, eventuella medförfattare, översättare, illustrationer, jurisdiktion, licens och andra skydd. Inget skyddat innehåll har hämtats i handover. Ingen individuell upphovsrättsfrihetsgaranti ges.
- Granskning: tidigare leveranser hade oberoende faktakontroller (DA 9/10) av faktiska registerversioner, rader, källor och dokument. För nya fynd ska en annan granskare försöka underkänna klassificeringen och verifiera slutfilens antal, länkar, dubbletter och osäkra fall före eventuell extern delning.

## Snabb instruktion till den som tar över

> Fortsätt 1958-listans 32 ogranskade kandidater och de fem osäkra fallen. Följ urvalet och källkraven ovan; jämför hela a.lst med verifierade namnvarianter. Uppdatera en ny CSV-version med källor, register-ID eller egen faktabeskrivning, status, verk och A–D-poäng. Markera osäkerhet och verifiera resultatet oberoende. Avsluta med de viktigaste konkreta redaktionella rättelserna och nya posterna, inte råa maskinmissar. Gör inga registerändringar eller externa utskick utan redaktionellt godkännande.
