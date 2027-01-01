> Publik version: råa Runeberg-registerrader är utelämnade; se [käll- och rättighetsgräns](../NOTICE.md).

# Projekt Runeberg: registeröverlappning 1950–1965

*V2, 1 januari 2027. Kompletterar V1 utan att ersätta det.*

Huvudresultat: de fyra låga åren har som grupp inte konsekvent lägre överlappning med Wikidata än övriga år. 1958 sticker däremot ut med låg överlappning och många jämförelsepersoner. 1952 har ett mindre Wikidata-urval men relativt hög överlappning. Undersök därför 1958 först, inte alla fyra år som om de hade samma problem.

Samma faktiska a.lst (RCS 1.5113, 1 januari 2027 05:05:16), 36 819 poster, 11 405 utan dödsår, SHA-256 bdcb2276ff2f4f29df8337e3f19fdb18b92eb5ddb8c0059548771630d4a130be. [V1 rapport](V1_registerluckor.md) finns kvar. Inga ändringar i Runebergs register.

## 1. Samtliga år, direkt jämförbara siffror

Writer = exakt direkt P106 writer (samma V1), bred = writer, poet, translator, novelist, playwright. Kolumnerna visar antal i Wikidata-urvalet samt preliminär rätt-år-match / möjligt annat eller okänt år / ingen match. Procent = rätt år dividerat med urvalets antal. Fokusår markeras med *.

År | Runeberg alla | Writer n: rätt/annat/ingen (%) | Bred n: rätt/annat/ingen (%)

```
1950 | 194 | 55: 25/3/27 (45,5 %) | 66: 28/3/35 (42,4 %)
```

1951 | 178 | 55: 22/3/30 (40,0 %) | 69: 26/4/39 (37,7 %)

1952* | 165 | 42: 18/2/22 (42,9 %) | 57: 25/2/30 (43,9 %)

1953 | 173 | 55: 24/3/28 (43,6 %) | 66: 26/4/36 (39,4 %)

1954 | 216 | 45: 26/2/17 (57,8 %) | 66: 36/2/28 (54,5 %)

1955* | 166 | 55: 23/4/28 (41,8 %) | 65: 27/4/34 (41,5 %)

1956 | 185 | 54: 22/3/29 (40,7 %) | 75: 26/4/45 (34,7 %)

1957 | 217 | 66: 23/3/40 (34,8 %) | 80: 27/3/50 (33,8 %)

1958* | 162 | 69: 21/4/44 (30,4 %) | 77: 23/4/50 (29,9 %)

1959 | 191 | 51: 20/4/27 (39,2 %) | 62: 26/4/32 (41,9 %)

1960 | 179 | 64: 22/2/40 (34,4 %) | 77: 25/4/48 (32,5 %)

1961 | 191 | 61: 23/5/33 (37,7 %) | 75: 28/6/41 (37,3 %)

1962* | 163 | 53: 24/3/26 (45,3 %) | 69: 28/5/36 (40,6 %)

1963 | 172 | 68: 23/3/42 (33,8 %) | 86: 27/4/55 (31,4 %)

1964 | 183 | 66: 28/2/36 (42,4 %) | 78: 32/3/43 (41,0 %)

1965 | 190 | 65: 21/2/42 (32,3 %) | 80: 30/2/48 (37,5 %)

Totalt writer 924 QID-år (365 rätt år, 48 möjlig annan/okänd, 511 ingen maskinmatch), bred 1 148 QID-år (440, 58, 650). Bred inkluderar writer, inte ytterligare 1 148 personer. Maskinkategorierna är inte verifierade identiteter.

## 2. Vad skiljer fokusåren från de övriga?

Fokusåren 1952, 1955, 1958, 1962: Runeberg i genomsnitt 164 poster/år, övriga 12 år 189,1. Writer-urvalet i Wikidata: 54,8 mot 58,8 per år. Det externa urvalet är alltså också mindre i fokusgruppen, men skillnaden är mindre än i Runeberg. Bredare urval 67,0 mot 73,3 per år.

Writer: 86 av 219 rätt år (39,3 %) i fokusåren mot 279 av 705 (39,6 %) övriga. Striktare regel ger 38,8 % mot 38,7 %. Bred: 103/268 (38,4 %) mot 337/880 (38,3 %); striktare 37,7 % mot 37,3 %. Skillnaden i gruppöverlappningarna är liten och växlar tecken med metod. Ingen grund för påstående att just dessa fyra år generellt har sämre registertäckning.

En illustrativ Wilson-beräkning för writer-andelarna ger 33,0–45,9 % respektive 36,0–43,2 % (95 % under hypotetisk oberoende Bernoulli-modell). Detta är inte ett representativt konfidensintervall för verklig nordisk författarpopulation: källorna har systematiska urval, gemensamma underkällor och fokusåren valdes just eftersom Runebergs antal var låga. Beräkningen illustrerar endast osäkerhet vid de små nämnarna, inte ett formellt signifikanstest eller kausal slutsats.

1952: 42 writer-poster i WD (lägst), 42,9 % överlappning, bred 43,9 %. Färre personer även i oberoende urval är förenligt med en mindre faktisk årskull, men WD kan också ha registerluckor. 1955: 55, 41,8 %, nära normal nivå. 1962: 53, 45,3 %, högre än snittet. Inget belägg för särskilt låg täckning dessa tre.

1958: 69 writer (högst), 30,4 % rätt-år-match (lägst); bred 77, 29,9 % (också lägst), strikt bred 22/77 = 28,6 %. Detta är den starkaste signalen för extra granskning. Även 1963 (68 writer, 33,8 %) och 1957 (66, 34,8 % trots 217 Runeberg-poster) är relevanta kontrollår. Ett högt antal i Runeberg betyder inte automatiskt god överlappning.

## 3. Felrisk i matchningen och verkliga kontrollfall

Striktare variant utesluter kända födelseårskonflikter, kräver gemensamt förnamnsled vid efternamn+födelseår och behåller fullnamns-/anteckningsmatch utan konflikt. 28 av 924 writer-kategorier och 38 av 1 148 breda kategorier ändrades. Bred rätt-år-match minskade 440→429, annan/okänd 58→31, ingen 650→688. Det är känslighet för matchregeln, inte en uppmätt felfrekvens.

Falsk positiv kandidat: Gudrun Augusta Larsen (1905–1957), Levebrød (1932). V1 matchar till Svend Larsen (1905–1964); helt annan person. Strikt regel avvisar. [SNL: Gudrun Augusta Larsen](https://snl.no/Gudrun_Augusta_Larsen). Falsk negativ strikt match: Trygve (Tryggve i Runeberg) Gulbranssen (1894–1962), Og bakom synger skogene (1933), samma person trots stavning. [SNL: Trygve Gulbranssen](https://snl.no/Trygve_Gulbranssen). Därför sparas båda utfallen; råa källrader kan reproduceras lokalt för mänsklig granskning men publiceras inte här.

Oberoende DA använde samma a.lst och lexikonen, även utanför de fyra fokusåren. 1950 [Karen Sofie Hanssen](https://snl.no/Karen_Sofie_Hanssen), Nicolette (1879–1950), Sivfløiten (1930), ingen rätt namnträff; [Sverre Vegenor](https://snl.no/Sverre_Vegenor), Sverre Nicolaisen (1886–1950), inga träffar under verifierade namn, andra alias kan finnas. 1957 Gudrun Augusta Larsen saknar rätt namnträff. 1960 [Finn Halvorsen](https://snl.no/Finn_Halvorsen) (1893–1960), I skriftestolen (1918), finns med födelseår 1893 men saknat dödsår, register-ID [halvofin](https://runeberg.org/authors/halvofin.html). Komplettera dödsår, inte ny person.

Positiva kontrollfall: [Sofie Christie/Nora Nor](https://snl.no/Sofie_Christie) 1890–1954, [Sigurd Hoel](https://snl.no/Sigurd_Hoel) 1890–1960, [Harald Alfred Petersen Bergstedt](https://lex.dk/Harald_Bergstedt) 1877–1965, [Anna Greta Wide](https://skbl.se/sv/artikel/AnnaGretaWide) 1920–1965, [Jeanna Oterdahl](https://skbl.se/sv/artikel/JeannaOterdahl) 1879–1965, alla rätt år i Runeberg. De här handplockade exemplen visar att båda feltyperna finns – inte hur vanliga de är. Källor: SNL, NBL, Lex och SKBL (länkar vid namnen).

## 4. Reproducerbar metod och källbegränsning

[QLever Wikidata API](https://qlever.cs.uni-freiburg.de/api/wikidata), 1 januari 2027. Samma direkt medborgarskapsurval SE/NO/DK/FI/IS och engelska etiketter som V1. 1 450 rader före deduplicering av yrken, 1 148 unika QID/dödsår, motsvarande 1 144 unika QID. Fyra QID har två dödsår i urvalet (åtta rader), uttryckligen flaggade i CSV; dödsårskonflikter ska verifieras manuellt. Ett QID-år hade flera födelsevärden, noll flera namn; där flera väljs första lexikografiskt. WDQS tidsgräns överskreds i V1; QLever svarade. Query:

```sparql
PREFIX wd: <http://www.wikidata.org/entity/>
```

PREFIX wdt: <http://www.wikidata.org/prop/direct/>

PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT DISTINCT ?person ?name ?b ?d ?occupation WHERE {

 VALUES ?country {wd:Q34 wd:Q20 wd:Q35 wd:Q33 wd:Q189}

 VALUES ?occupation {wd:Q36180 wd:Q49757 wd:Q333634 wd:Q6625963 wd:Q214917}

 ?person wdt:P27 ?country; wdt:P106 ?occupation;

 wdt:P570 ?d; rdfs:label ?name.

 FILTER(LANG(?name) = "en")

 FILTER(YEAR(?d) >= 1950 && YEAR(?d) <= 1965)

 OPTIONAL {?person wdt:P569 ?b}

}

Hämta [a.lst från Runeberg](https://runeberg.org/authors/a.lst). ISO-8859-1, skippa kommentarer/tomrader, dela med |, normalisera NFKD, casefold, ø→o, æ→ae, behåll alfanumeriska tecken. V1-match: fullnamn=förnamn+efternamn, eller sista namnled=efternamn och samma icke-tomma födelseår, eller hela normaliserade namn (>6 tecken) i anteckningsfält. Rätt år om någon kandidat har samma dödsår, annars annan/okänd om kandidat finns, annars ingen. V2 strikt: exkludera om båda födelseåren finns men skiljer sig; vid efternamn+födelseår krävs minst ett gemensamt normaliserat förnamnsord på minst två tecken. Samtliga V1-årstal reproduceras i writer-urvalet.

Källbias: WD:s direkta P106 och P27 ger inte universell täckning, engelska etiketter gynnar vissa personer, övriga nordiska områden kan sakna egen representation och personer som har en smalare underkategori missas. Medborgarskap ≠ nordiskspråkigt författarskap. Lexikon kan ha gemensamma källor med Wikidata och Runeberg, varför de inte är statistiskt oberoende. Författardöd kan dessutom variera demografiskt mellan år, men total dödlighet eller antal verksamma författare per årskull har inte mätts här. Den sanna populationen och sannolikheten att hamna i respektive register är okända.

## 5. Nästa steg, om redaktionen vill gå vidare

Prioritera 1958, sedan kontrollår 1963 och 1957. För att faktiskt skatta matchfel: dra ett reproducerbart slumpurval ur rätt-år-, annan/okänd- och ingen-match-grupper för både fokus och övriga år, exempelvis 20 per grupp. Granska oberoende via bibliografiska kataloger och nationella lexikon, alias och födelse/dödsår, dokumentera verkligt facit. Använd stratifierad jämförelse per land/yrke och fler källor med likvärdig täckning; gör inte anspråk på full population eller kausalitet. Kontrollera varje enskilt verk/utgåva för eventuell upphovsrätt.

Bilagor: Runeberg_1950-1965_V2_arsjamforelse.csv (16 år, 2 yrkesurval × 2 matchregler, kategorier och andelar) och Runeberg_1950-1965_V2_granskningsko.csv (1 148 QID-år, båda matchstatusar (råa registerrader utelämnade i publik version), 17 manuellt verifierade märkta). Nio av de 13 verifierade V1-fynden ingår i det breda urvalet; fyra ligger utanför och finns kvar i V1. Åtta ytterligare kontroller finns i V2-kön; övriga kontrollfall beskrivs här. Ingen dubbelräkning. Båda CSV-filer är UTF-8 BOM, semikolon, läsbara i svensk Excel.

## 6. Vem är en intressant person?

Inklusion: en belagd upphovsperson med koppling till Norden, identifierad genom namn, levnadsår och minst ett verifierat verk eller dokumenterat författarskap. Det är ett sakligt grundkrav, inte en popularitetspoäng. För övriga yrken i Runebergs bredare personregister gäller dess egen redaktionella avgränsning.

Prioritering: bedöm separat fyra kriterier, 0–2 poäng vardera: (1) belagda verk och bibliografisk identifierbarhet, (2) litterär, historisk eller lokal kulturbetydelse i sakkunniga källor, (3) förbisedda röster, språklig/geografisk bredd eller felaktigt saknat dödsår, (4) möjlig konkret digital nytta (verifierad tillgång eller belagd möjlighet till digitalisering efter rättighetskontroll). Okänd uppgift = okänt, inte noll. Rangordna först när underlaget är jämförbart; kändisskap är inte ett krav.

Exempel: [Anna Lisa Andersson](https://www.skbl.se/sv/artikel/AnnaLisaAndersson) (1958, Huglek), dokumenterat författarskap och pionjär inom journalistik enligt SKBL, verklig namn-/aliaslucka i fokusår. [Christina Nilsson](https://skbl.se/sv/artikel/ChristinaNilsson1) (1962), elva skönlitterära verk enligt SKBL och folklivsskildringar av Skånes torpare och fattigbönder; rätt dödsår skulle omedelbart förbättra registret. [Rasmus Rasmussen](https://snl.no/Rasmus_Rasmussen_-_forfatter) (1962, Regin í Líð), första färöiska romanen Bábelstornið (1909) enligt SNL, språklig bredd. [Louis Osborne Kvalstad](https://snl.no/Louis_Kvalstad) (1952), lyrik och namdalsk kultur enligt SNL; norska nationalbibliotekets titelsida till Magnhild är länkad där, men full digital tillgång/rättigheter är inte bekräftade. [Gudrun Augusta Larsen](https://snl.no/Gudrun_Augusta_Larsen) (1957), fyra namngivna romaner enligt SNL och ett verkligt exempel på missad identitet i kontrollår.

Arbeta med hög prioritet för 1958 men behåll urvalskriterierna över alla år. Inga enskilda rättighetsbeslut eller antaganden om full digital tillgång ingår i denna rangordning.

Arbetsstandard: tidigare V1 och gemensamma arbetsstandarder används; separat V2, oberoende DA kontrollerade verklig registerversion, positiva och negativa kontrollfall. Maskinell screening och verifierade personer hålls åtskilda.
