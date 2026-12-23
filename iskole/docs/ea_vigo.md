---
id: ea_vigo
title: VIGO
sidebar_label: VIGO
---

VIGO er fylkeskommunenes felles system for inntak til og rapportering fra
videregående opplæring. Skolen rapporterer ved å ta ut en fil fra iSkole og
levere den til mottakeren. Filen inneholder elevene med program, fag,
karakterer og fravær for skoleåret. Friskoler leverer den samme filen til
Utdanningsdirektoratet gjennom WIS.

Fristene får skolen fra mottakeren. Vanligvis er det én leveranse om høsten
og én etter skoleårets slutt, når karakterene og fullførtkodene er på plass.
Du kan ta ut filen så mange ganger du vil. Hver fil er et nytt, fullstendig
uttrekk for skoleåret.

Menyvalget _VIGO_ i Elevadmin samler alt som hører til: kontroll av
dataene, retting av enkeltelever, selve eksporten og importen av nye elever
før skolestart.

:::tip Skoleår
Alt du ser og gjør under _VIGO_, gjelder skoleåret som er valgt øverst på
siden. Kontroller at riktig skoleår er valgt før du tar ut en fil eller
importerer elever.
:::

Tilgangen til menyvalget styres med brukergruppene i
_Mine sider > Tilgang > Brukere_. For å lagre endringer og ta ut eksportfilen
trenger du skrivetilgang.

## VIGO-siden {#vigo-siden}

![VIGO-siden med de åtte kortene](/img/ea_vigo_startside.png 'VIGO-siden: ett kort for hver funksjon')

Siden har ett kort for hver funksjon. Hver underside har en pil øverst til
venstre som tar deg tilbake hit.

| Kort | Brukes til |
|---|---|
| **[Import](#import)** | Hente inn nye elever fra inntaksfilen fra VIGO eller fra et regneark. |
| **[Avvikende årstimetall for programmer](#arstimetall)** | Føre skolens eget årstimetall for et program. |
| **[Fullførtkoder og rettstyper](#fullfortkoder)** | Sette fullførtkode og rettstype for mange elever om gangen. |
| **[Elever](#elever)** | Avgiverskole, skoletilhørighet og elever på særskilt grunnlag, §12 eller omvalg. |
| **[Oversikt](#oversikt)** | Rapporter som viser hva skolen har registrert. |
| **[Kontroll](#kontroll)** | Kontroller som finner feil og mangler før du eksporterer. |
| **[Program- og faglogg](#faglogg)** | Se og rette programmene og fagene som sendes for én elev. |
| **[Eksport](#eksport)** | Ta ut filen. |

### Arbeidsgangen før en leveranse {#arbeidsgang}

1. Åpne **Kontroll** og se hvilke kontroller som har avvik.
2. Rett avvikene. Det meste rettes i **Program- og faglogg**, resten under
   **Elever**, **Fullførtkoder og rettstyper** eller på elevens side.
3. Åpne **Eksport** og se over fanen _Elever som ikke kan eller ikke skal
   overføres_. Står det elever der som skulle vært med, retter du årsaken.
4. Klikk _Generer eksport_ og lever filen.
5. Melder mottakeren om feil, retter du dem i iSkole og tar ut filen på nytt.

## Programloggen er grunnlaget {#programloggen}

For hver elev fører iSkole en logg over programmene eleven har gått på i
skoleåret, og fagene eleven har hatt i hvert program, med start- og
sluttdato. Det er denne loggen som eksporteres.

iSkole fører loggen selv:

- Programmet legges inn når eleven registreres i en klasse.
- Fag legges til og avsluttes når eleven får eller mister klasse- og
  gruppefag.
- Programmet avsluttes når eleven slutter.

Du trenger derfor normalt ikke å føre noe selv. Loggen og virkeligheten kan
likevel komme i utakt, for eksempel når noe er registrert i ettertid.
Kontrollene finner slike avvik, og i [Program- og faglogg](#faglogg) retter
du dem.

## Kontroll {#kontroll}

![Kontroll-listen](/img/ea_vigo_kontroll.png 'Kontrollene med antall avvik. Røde rader har en rapport bak PDF-ikonet')

Listen viser kontrollene iSkole gjør av dataene, og hvor mange avvik hver
kontroll har funnet. En grønn rad har ingen avvik. En rød rad har avvik, og
PDF-ikonet til høyre åpner en rapport som viser hvilke elever det gjelder.

De fleste kontrollene teller bare elever som inngår i eksporten. Noen
kontroller gir naturlig treff underveis i skoleåret. Fullførtkode og
karakterer i orden og oppførsel kommer for eksempel ikke på plass før mot
slutten av skoleåret.

| Kontrollen gjelder | Her retter du |
|---|---|
| Fag utenom listen til VIGO, og fag der undervisningen og loggen ikke stemmer overens | [Program- og faglogg](#faglogg), fanen _Avvik_ |
| Samme program flere ganger, flere aktive programmer, eller feil aktivt program i loggen | [Program- og faglogg](#faglogg): rett eller avslutt programlinjen |
| Elever uten programkode, eller med utgått programkode | Elevens side, _Skolegang og utdanning_ (se [Elev](/docs/ea_elev#skolegang-og-utdanning)) |
| Ugyldig fødselsnummer | Elevens side, personalia |
| Utgåtte fagkoder | Se rapporten, og bytt til en gyldig fagkode |
| Elever uten fullførtkode, eller med fullførtkode som ikke stemmer med karakterene | [Fullførtkoder og rettstyper](#fullfortkoder), eller rett karakterene |
| Fullførtkode S uten sluttårsakskode | [Program- og faglogg](#faglogg): legg inn _Sluttkode_ på programmet |
| Elever uten karakter i orden eller oppførsel | Føres av kontaktlærer i Mine sider, se [Orden/atferd](/docs/ms_orden_atferd) |
| Avvik i skolenummer mellom eleven og programloggen | [Skoletilhørighet](#skoletilhorighet), eller _Skolenr eksport VIGO_ på programmet |
| Program der startdato er etter sluttdato | [Program- og faglogg](#faglogg): rett datoene. Eleven eksporteres ikke før det er gjort |

## Program- og faglogg {#faglogg}

Loggen gjelder én elev. Har du allerede en elev fremme i Elevadmin, åpnes
loggen for den eleven. Ellers kommer du til elevsøket først. Navnet på
eleven står i en brikke øverst på siden. Klikk på navnet for å velge en annen
elev fra søket ditt, eller bla med pilene ved siden av.

Siden har tre faner. Tallet ved _Avvik_ viser hvor mange avvik eleven har.

### Program og fag til VIGO {#program-og-fag}

![Program- og faglogg for én elev](/img/ea_vigo_faglogg.png 'Programmet med fagene under. Eleven har byttet fra matematikk 1T til 1P i oktober')

Tabellen viser programmene eleven har i skoleåret. Klikk på pilen foran et
program for å se fagene som hører til. Marker en rad for å bruke knappene:

- **Legg til program…** legger inn et nytt program med _Programkode_,
  _Startdato_, og om det trengs _Sluttdato_, _Sluttkode_, _Fullførtkode_
  og _Fritekst_.
- **Legg til fag…** legger et fag inn under programmet du har markert, med
  _Fagkode_ og _Startdato_.
- **Endre…** endrer raden du har markert. På et program kan du også velge
  _Skolenr eksport VIGO_. På et fag kan du sette _Ekskluder_.
- **Slett** fjerner raden du har markert fra loggen.

Disse reglene gjelder når du lagrer:

- Startdato må fylles ut, og sluttdato kan ikke være før startdato.
- Et program som varer ut skoleåret, skal ikke ha sluttdato. Sluttdato
  brukes bare når eleven slutter før 1. juni, og en sluttdato i juni eller
  juli blir ikke godtatt.
- _Sluttkode_ krever sluttdato. Velger du sluttkoden IM (ikke møtt), settes
  programmet til å slutte samme dag som det startet, uansett hvilken
  sluttdato du har skrevet inn.
- Når du setter sluttdato på et program, får fagene i programmet den samme
  sluttdatoen. Fag som alt er avsluttet tidligere, beholder sin dato.
- Fjerner du sluttdatoen fra et program, fjernes sluttkoden også.
- Et fag kan ikke starte før programmet starter, og ikke slutte etter at
  programmet er slutt.
- Det samme faget kan stå flere ganger i et program, for eksempel når eleven
  har sluttet i faget og begynt igjen. Radene må da ha ulik startdato.
  Endring og sletting gjelder bare raden du har markert.

:::info Merk
**Ekskluder** holder et fag utenfor eksporten, også når faget har karakter.
Bruk det for fag som står på eleven i iSkole, men som ikke skal rapporteres.
:::

Kolonnen _Skolenr_ viser hvilket skolenummer programmet eksporteres med.
Står det bare et nummer, er det valgt på programmet. Står det «(elevkortet)»
bak, kommer nummeret fra elevens [skoletilhørighet](#skoletilhorighet), og
«(skolen)» betyr skolens eget skolenummer.

### Avvik {#avvik}

![Avviksfanen i Program- og faglogg](/img/ea_vigo_faglogg_avvik.png 'De tre avvikslistene, med knappene som retter dem')

Fanen sammenligner loggen med fagene eleven faktisk har undervisning i, og
viser tre lister. Hver liste har knapper som retter alle radene i listen:

1. **Mottar undervisning, men står som avsluttet i listen over fag til
   VIGO.** Eleven har faget, men loggen sier at faget er avsluttet.
   - _Slett sluttdato i programloggen_ gjør faget aktivt igjen i loggen.
     Bruk denne når eleven fortsatt skal ha faget.
   - _Slett undervisningsfagene fra eleven_ tar eleven ut av faget i
     iSkole. Bruk denne bare når det er loggen som er riktig, og eleven
     ikke lenger skal ha faget.
2. **Mottar ikke undervisning, men står som aktiv i listen over fag til
   VIGO.** Loggen har et aktivt fag som eleven ikke har.
   - _Slett fra programloggen_ fjerner faget fra loggen.
3. **Mottar undervisning, men står ikke i listen over fag til VIGO.**
   Eleven har faget, men det mangler i loggen.
   - _Legg til fagene i programloggen_ legger fagene inn under elevens
     nyeste program, med programmets start- og sluttdato. Har eleven
     begynt i faget senere, retter du startdatoen i fanen _Program og fag
     til VIGO_ etterpå. Har eleven ikke noe program i loggen, legges
     elevens program inn først.

:::caution Se over før du retter
Knappene gjelder alle radene i listen, og _Slett undervisningsfagene fra
eleven_ fjerner eleven fra faget i hele iSkole, ikke bare i loggen. Finn ut
hva som er riktig for eleven før du velger.
:::

### Fag hvor eleven følger undervisning eller har karakter {#elevens-fag}

Den siste fanen viser fagene eleven har i iSkole, med karakterene for
1. halvår, 2. halvår, standpunkt og eksamen. Bruk den som fasit når du
vurderer om loggen er riktig.

## Elever {#elever}

Siden har tre faner med opplysninger om elevene som følger med i
rapporteringen.

### Avgiverskole {#avgiverskole}

Avgiverskolen er skolen eleven kom fra. Elever som gikk på en annen skole
med iSkole forrige skoleår, kommer inn i listen av seg selv. Andre legger
du inn med _Legg til…_: søk frem eleven, og fyll ut _Skolenr_, _Skoleår_
(for eksempel 2025-26), _Skolenavn_ og _Org.nr_. _Endre…_ og _Slett_
gjelder raden du har markert. Du kan bare slette rader skolen selv har lagt
inn.

### Skoletilhørighet {#skoletilhorighet}

![Skoletilhørighet](/img/ea_vigo_skoletilhorighet.png 'To elever flyttes til skolenummeret for en underlagt skole')

Noen skoler har flere skolenummer, for eksempel en avdeling med egen
godkjenning. Skoletilhørigheten sier hvilket skolenummer hver elev
rapporteres under. Uten egen skoletilhørighet rapporteres eleven under
skolens eget skolenummer.

Kryss av for elevene, klikk _Rediger…_ og velg skolen. Du kan filtrere
listen på klasse, navn, program og skolenummer. Skolenumrene du kan velge
mellom, er skolens eget og de som er lagt inn under _Skoler underlagt_ i
Grunnlagsdata, se [Skole](/docs/gd_skole#skoler-underlagt).

Kolonnene til høyre viser tre skolenummer:

- **Skolenr** er elevens skoletilhørighet.
- **Skolenr VIGO** er skolenummeret på elevens aktive program i
  programloggen.
- **Skolenr skole** er skolens eget skolenummer.

Er _Skolenr_ og _Skolenr VIGO_ ulike, stemmer ikke loggen med
skoletilhørigheten. Velg eleven og lagre riktig skole på nytt.

:::info Merk
Når en elev bytter skoletilhørighet midt i skoleåret, avslutter iSkole
programmet under det gamle skolenummeret og starter det på nytt under det
nye. Eleven kommer da med i filene for begge skolenumrene.
:::

### Elever på særskilt grunnlag, §12 eller omvalg {#sarskilt}

Her markerer du elever som er tatt inn på særskilt grunnlag, etter §12 eller
som har gjort omvalg. Kryss av for elevene, klikk _Rediger…_ og slå
bryterne _Særskilt_, _§12_ og _Omvalg_ av eller på. Markeringen følger med
eleven i eksporten.

## Fullførtkoder og rettstyper {#fullfortkoder}

Velg _Klasse_, kryss av for elevene og klikk _Endre fullførtkode…_ eller
_Endre rettstype…_. Alle elevene du har krysset av, får koden du velger.
Listen viser også program, antall strykkarakterer og bevistype, slik at du
ser hvem som skal ha hvilken kode.

- **Fullførtkoden** forteller om eleven har fullført programmet, for
  eksempel B for bestått, I for ikke bestått, M for mangler vurdering og S
  for sluttet. Den settes ved skoleslutt, eller når eleven slutter. Koden
  lagres både på eleven og på elevens program i programloggen.
- **Rettstypen** er U (ungdomsrett), V (voksenrett), F (fullføringsrett)
  eller I (ikke rett).

Begge kan også settes for én elev om gangen på elevens side, se
[Elev](/docs/ea_elev#skolegang-og-utdanning).

## Avvikende årstimetall for programmer {#arstimetall}

Hvert program har et standard årstimetall. Gir skolen et annet timetall i
et program, fører du det her, og det er skolens tall som eksporteres.
Listen viser programmene skolens elever går på. Marker programmet, klikk
_Endre…_ og fyll ut _Årstimer justert_. _Slett_ fjerner justeringen, slik at
standardtallet gjelder igjen.

## Oversikt {#oversikt}

Oversikt-siden har rapporter som viser hva som er registrert. De er nyttige
både som kontroll før eksport og som svar når mottakeren spør:

- **Oversikt:** _Alle klasser_, _Alle elever_ og _Elever ekskludert fra
  eksport_.
- **Programbytte:** _Programbytte_ og _Elever med annen programkode enn
  klassen_.
- **Heltidsandel:** _Elever og heltidsandel_.
- **Språkopplæring:** _Elever med språkopplæring_.
- **Andre:** _Elever i innføringstilbud_ og _Elever sluttet i fag_.

Alle kan tas ut som PDF, og flere av dem også som regneark.

## Eksport {#eksport}

![Eksport](/img/ea_vigo_eksport.png 'Elever klare til eksport. Knappen Generer eksport har ett valg for hvert skolenummer')

Eksport-siden deler elevene i to faner:

- **Elever klare til eksport** er elevene som kommer med i filen.
- **Elever som ikke kan eller ikke skal overføres** er resten.

En elev er klar når alt dette stemmer:

- _Inngår i eksport til VIGO_ er krysset av på elevens side.
- Eleven har et program.
- Ingen av elevens programmer har startdato etter sluttdato.
- Eleven har minst ett fag i programloggen, eller minst én karakter.

I fanen med elevene som ikke overføres, ser du hva som mangler. Kolonnen
_Eksport til VIGO_ viser om eleven er tatt ut med vilje, _Ant. prog._ og
_Ant. fag_ viser hva eleven har i programloggen, _Ant. kar._ antall
karakterer, og _Datofeil prog._ antall programmer med startdato etter
sluttdato. _Elev andre skoler_ og _Andre skoler_ viser om eleven også er
registrert ved en annen skole som bruker iSkole.

:::info Merk
Elever i fagskoleklasser sendes ikke til VIGO. Fag med fagkode 999999 er
heller ikke med. Skal en enkelt elev holdes utenfor, fjerner du krysset
_Inngår i eksport til VIGO_ på elevens side.
:::

### Ta ut filen {#generer-eksport}

Klikk _Generer eksport_ og velg skolenummer. Filen lastes ned til
datamaskinen din med navnet `16c` fulgt av skolenummeret, for eksempel
`16c99999.txt`.

Har skolen flere skolenummer, tar du ut én fil for hvert. En elev som har
hatt program under to skolenummer i skoleåret, kommer med i begge filene,
med hvert program i sin fil.

For hver elev inneholder filen personopplysninger, programmene med start-
og sluttdato, fullførtkode og fravær, fagene med karakterer, og merknader
og vedlegg som hører til. Disse reglene er greie å kjenne til:

- Bare fag som står i programloggen, er med. Fag som er markert med
  _Ekskluder_, er ikke med.
- Karakteren for 1. halvår er med når eleven gikk i programmet da
  1. halvår ble avsluttet.
- Karakterer for 2. halvår og standpunkt er med når eleven har gått i
  programmet frem til 1. juni.

### Grunnskole og avgangselever {#grunnskole}

Har skolen både videregående trinn og grunnskole, har Eksport-siden én fane
for hvert skoleslag øverst. Fanen _Grunnskole_ viser elevene på 10. trinn
og fungerer på samme måte.

Grunnskolen har i tillegg fanen **Avgangselever**. Den lager en egen, enkel
fil med elevene på 10. trinn som ikke har sluttet, med klasse,
fødselsnummer og navn. _Frisk opp_ henter listen på nytt, og _Generer
eksport_ laster ned filen.

## Import {#import}

Import-siden har to faner: **Importer inntaksfil** for elever som er tatt
inn gjennom VIGO, og **Importer elever fra regneark** for elever skolen har
i en egen liste. Elever som har søkt gjennom iSkoles søkerportal, plasserer
du i klasse fra [Søkere](/docs/ea_sokere).

:::caution Velg riktig skoleår først
Nye elever hører som regel til neste skoleår. Velg det i skoleårsvelgeren
før du importerer.
:::

### Importer inntaksfil {#inntaksfil}

![Import av inntaksfil](/img/ea_vigo_import.png 'Inntaksfilen er lest inn, og oversikten viser inntaket så langt')

Arbeidet følger fanene fra venstre mot høyre:

1. **Inntaksfil.** Dra filen fra VIGO til feltet, eller klikk for å velge
   den. Filen må være en tekstfil (.txt) i VIGO-formatet, versjon 1.4.0.0
   eller 1.4.1.0. Når filen er lest, ser du hvor mange søkere, inntak og
   ventelisteplasser den inneholder. Klikk _Importer fra inntaksfil_ for å
   lagre innholdet. _Oversikt inntak_ nederst viser tallene for skolen.
2. **Programliste.** Listen viser programmene i filen med antall klasser og
   antall elever. Hvert program må ha minst én klasse, ellers blir ikke
   elevene på programmet tatt inn. Klassene får program i
   [Grunnlagsdata > Klasse](/docs/gd_klasse).
3. **Inntak ordinært.** Listen viser elevene på inntakslisten. Klikk
   _Kjør inntak_ for å ta dem inn. Hver elev blir plassert i en klasse med
   elevens program, og får med seg navn, adresse og foresatte fra filen.
4. **Inntak venteliste.** Marker en søker og klikk _Ta inn_ for å plassere
   søkeren i en klasse, eller _Takket nei_ for å registrere at søkeren har
   takket nei, med dato.
5. **Bytt klasse.** Velg klasse, kryss av for elevene og klikk _Bytt
   klasse…_ for å fordele elevene mellom parallellklasser.

Tallene over listene viser hvor mange som står på inntakslisten og
ventelisten, og hvor mange som er tatt inn fra hver av dem, flyttet opp fra
forrige skoleår, direkte plassert eller tatt inn fra søkerportalen.

### Importer elever fra regneark {#regneark}

1. Klikk _Last ned importfil-mal_ for å få en tom fil med riktige
   kolonneoverskrifter.
2. Fyll ut én linje for hver elev, og lagre som CSV-fil med semikolon mellom
   kolonnene. Kolonnene _Navn_, _Klasse_, _Programkode_ og _Fnr_ må finnes i
   filen, og hver elev må ha klasse og programkode. Resten er valgfritt:
   kontaktopplysninger, adresse, rettstype og opplysninger om to foresatte.
3. Dra filen til feltet. Du får en forhåndsvisning av radene. Kolonnen
   _Feil_ viser hva som må rettes, for eksempel «Klassen finnes ikke ved
   skolen», «Formatfeil programkode» eller «Duplikat fnr». Rett feilene i
   regnearket og last opp filen på nytt.
4. Velg hvordan navnene står i filen for eleven og for hver av de foresatte:
   _Etternavn, fornavn_ eller _Fornavn, etternavn_.
5. Kryss av for _Lagre kun når den er ulik foresatte 1 sin adresse_ hvis
   elevens adresse bare skal lagres når eleven bor et annet sted enn
   foresatt 1.
6. Klikk _Importer_. Du må skrive inn skoleåret for å bekrefte at du
   importerer til riktig skoleår.

_Importer_ blir først tilgjengelig når ingen rader har feil. Programkoden
skal ha ti tegn, for eksempel `STUSP1----`, og klassen må finnes ved skolen
i det valgte skoleåret.

### Kontrollfil {#kontrollfil}

_Last ned kontrollfil_ nederst i fanen _Importer elever fra regneark_ gir
deg skolens nåværende elever i det samme formatet som importfilen. Bruk den
til å sammenligne det som står i iSkole med listene fra VIGO.

## Vanlige spørsmål og feil {#feil}

**En elev mangler i filen.** Se etter eleven i fanen _Elever som ikke kan
eller ikke skal overføres_ på Eksport-siden. Som regel mangler eleven
program eller fag i programloggen, _Inngår i eksport til VIGO_ er ikke
krysset av, eller et program har startdato etter sluttdato. Har skolen
flere skolenummer, kan eleven også ligge i filen for et annet skolenummer.

**En elev kommer med i to filer.** Eleven har program under to skolenummer i
skoleåret. Det er riktig når eleven har byttet skoletilhørighet. Er det
feil, retter du _Skolenr eksport VIGO_ på programmet i
[Program- og faglogg](#faglogg), eller elevens
[skoletilhørighet](#skoletilhorighet).

**Et fag eller en karakter mangler i filen.** Sjekk at faget står i
programloggen under riktig program, at det ikke er markert med _Ekskluder_,
og at datoene stemmer. Fanen _Avvik_ viser fag eleven har, men som mangler
i loggen.

**Et fag eleven har sluttet i, står fortsatt som aktivt.** Bruk fanen
_Avvik_, eller sett sluttdato på faget med _Endre…_.

**«Kan ikke ha sluttkode uten sluttdato eller sluttdato før 1. juni».** Du
har valgt sluttkode uten sluttdato, eller satt en sluttdato i juni eller
juli. Et program som varer ut skoleåret, skal stå uten sluttdato og uten
sluttkode. Eleven får fullførtkode i stedet.

**«Faget kan ikke ha startdato før programmets startdato».** Rett
startdatoen på faget, eller flytt startdatoen på programmet hvis det er den
som er feil. Tilsvarende gjelder for sluttdato etter programmets sluttdato.

**«Faget står allerede i programmet med samme startdato».** Faget er lagt
inn fra før. Skal faget stå to ganger, må den nye raden ha en annen
startdato.

**Mottakeren melder om feil i filen.** Rett det tilbakemeldingen peker på i
iSkole, og ta ut filen på nytt. Kontrollene på
[Kontroll-siden](#kontroll) fanger de vanligste årsakene.

**En feilmelding med et tall i hakeparentes.** Tallet forteller iSkole hvor
lagringen stoppet. Ta med hele meldingen når du kontakter brukerstøtte.
