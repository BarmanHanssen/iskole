---
id: timeplanlegging
title: Timeplanlegging i iSkole
sidebar_label: Timeplanlegging
---

<!-- Bygger på kompendiet «Timeplanlegging i iSkole», versjon 4 (november 2026). -->

## Forord
Dette er ment å være en lærebok for den som for første gang skal legge en skoletimeplan med iSkole som verktøy. Det forutsettes at leseren ikke er nybegynner som timeplanlegger.

Det diskuteres ikke hvordan fordelingen av enkelt- og dobbelttimer i et fag bør være, eller andre beslektede pedagogiske problemstillinger. Fokus er på hvordan man bygger en timeplan. Den ferdige timeplanen skal entydig vise hvor, når og hvem som er lærere i hvert fag, og hvilke elever som følger undervisningen i fagene gjennom hele skoleåret. Dag for dag, time for time.

Tenker man på alle varianter av elevsammensetninger, hvordan undervisningen kan variere med hvem som underviser, og at timetallet per uke kan variere, ser man raskt at det kan bli arbeidskrevende å få på plass en timeplan. Men når timeplanen er på plass, gir den alle involverte oversikt over skolens viktigste oppgave, nemlig hvor og når undervisningen foregår.

### Typografi
Tekst som refererer til noe i iSkole, er skrevet i _kursiv_. Eksempelvis: Fyll inn feltet _Navn_. Menyvalg skrives med modul og menyvalg adskilt med et større-enn-tegn, for eksempel _Timeplan > Klasser_. Har menyvalget en egen side i dokumentasjonen, er teksten også en lenke dit. Innholdsfortegnelsen for denne siden står i høyre marg, og hovedmenyen for dokumentasjonen i venstre marg.

### Skjermbildene
Skjermbildene er tatt fra iSkole høsten 2026 og viser data fra en videregående skole. Alle personnavn er byttet ut med norrøne navn, lærerinitialene er byttet ut med oppdiktede initialer, og eventuelle fødselsnumre er gjort uleselige. Klasser, fag og rom er som hos skolen. Bildene av _Timeplan > Klasser_ og _Timeplan > Grupper_ er tegnede eksempler fra en oppdiktet skole med klassene ST1A og ST1B, slik at de også viser det nyeste i disse skjermbildene. Skjermbildene i iSkole utvikles fortløpende, så det kan forekomme små forskjeller mellom bildene her og det du ser på skjermen.

### Rettigheter
iSkole er registrert varemerke i Norge og kan ikke benyttes til andre formål enn å referere til produktet iSkole. Alle som ønsker det, kan kopiere fra denne veiledningen og benytte materialet fritt i opplæringsøyemed. For alle andre produkter referert her gjelder de rettigheter og forbehold som eierne av produktene har definert.

### Innspill
Vi tar imot innspill om det er noe man mener burde utdypes, eller om det er noe som burde nedtones. Send gjerne innspill via _Brukerstøtte_ i iSkole. Brukerveiledningen for hvert enkelt menyvalg finner du i menyen til venstre.

## Innledning
Timeplanlegging kan defineres som en metode for å finne tid og sted for aktiviteter, slik at aktivitetene kan avvikles uten at deltakerne går glipp av andre aktiviteter på grunn av sammenfall i tid. I en aktivitet inngår et tema, en eller flere bidragsytere og tilhørere. Skolens timeplan skal til enhver tid gi entydig svar på all organisert undervisning ved skolen. Den skal kunne fortelle hvor lærerne og elevene er, og hvilket fag det undervises i.

iSkole kan benyttes som timeplanverktøy på skoler i alle størrelser. Det er ingen begrensning på hvor mange lærere som kan undervise i et fag, eller hvor mange elever det kan være i en undervisningsgruppe.

Timeplanen i iSkole er ukebasert. Hver uke kan ha sin egen timeplan, og både antall fag og antall timer i fagene kan variere fra uke til uke. Timeplanen legges vanligvis for én uke, gjerne skoleårets første, og kopieres deretter fremover i skoleåret. Siden timeplanen er knyttet til datoer, er det timeplanen som bestemmer hvilke timer det kan føres fravær på, hva lærere og elever ser på _Mine sider_, og hvor mange klokketimer hvert fag har fått i løpet av året.

:::info Nytt høsten 2026

- [_Timeplan > Klasser_](/docs/timeplan_timeplanlegge_klasse) og [_Timeplan > Grupper_](/docs/timeplan_blokknr_gruppefag) er bygget om med ny kalender. Et klikk på et ledig felt legger timen rett inn, og en handlingsrad over timeplanen samler det man kan gjøre med valgt fag eller lærer.
- _Grupper_ viser alle gruppefagene og lærerne deres i én ukematrise, og gruppefag med blokkid kan planlegges med blokkens tider i én operasjon.
- Kollisjoner vises før man klikker: timer der læreren er opptatt, er skravert, og grå felt viser om det er læreren, rommet eller elevene som er opptatt.
- Skolen kan ha flere _tidskjemaer_, for eksempel ett for vanlige uker og ett for prøveuker.
- Kopiering av timeplanen flytter fravær som alt er ført i ukene det kopieres til, over på de nye timene i stedet for å slette det.
- Vikarer og reservasjoner kan registreres på flere timer samtidig ved å markere timene med Skift-tasten.
- Fag- og lærerradene i _Klasser_ og _Grupper_ har fått en chip som viser hvor mange klokketimer som er timeplanlagt i hele skoleåret, og hvor mange faget skal ha. Chipen blir grønn når faget har fått timene sine, og oransje når det er timeplanlagt mer enn 5 % for mye (se [Årstimer på fag- og lærerradene](#årstimer-på-radene)).

:::

## Sentrale begreper
Vi starter med å se på sentrale begreper som benyttes i denne veiledningen.

### Skoleår og skolerute
Skoleåret spenner fra 1. august til og med 31. juli året etter. Skoleruten angir hvilke dager i skoleåret som er skoledager, planleggingsdager eller aktivitetsdager. Øvrige dager er fridager. Skoleruten lages når skoleåret opprettes ([_Grunnlagsdata > Skoleår_](/docs/gd_planperiode)), ut fra første og siste skoledag og feriene, og kan siden justeres fra [_Grunnlagsdata > Skolerute_](/docs/gd_skolerute). Det er bare dager som er skoledager, som kan timeplanlegges. Lørdager og søndager kan også gjøres til skoledager, for eksempel ved ekskursjoner.

Endres en skoledag til fridag etter at timeplanen er lagt, vises ikke timeplanen for denne dagen. Endres en fridag til skoledag, kommer timeplanen frem igjen.

### Tid: timer og tidskjema
Timene for hver dag registreres fra [_Timeplan > Timer_](/docs/timeplan_time). Hver time har et klokkeslett for når den starter, og når den slutter. Timelengden er vanligvis 45 eller 60 minutter, men kan variere fra time til time og fra dag til dag. Et vanlig oppsett har sju–åtte timer per dag med samme start- og sluttider alle ukedagene.

Timene er en _mal_. Når en time i et fag timeplanlegges, får den start- og sluttiden fra malen, men timeplanleggeren kan endre både start- og sluttiden på den enkelte timen etterpå. Endres malen, påvirker det ikke timer som alt er timeplanlagt.

Et sett med timer kaller vi et [_tidskjema_](/docs/timeplan_time#tidskjema). De fleste skoler klarer seg med ett, _Standard_. Har skolen behov for et annet oppsett i enkelte perioder, for eksempel i prøveuker eller på kortdager, kan det opprettes flere tidskjemaer. Når skolen har mer enn ett, får skjermbildene _Timer_, _Reserver_, _Blokk_, _Grupper_ og _Klasser_ en velger for tidskjema, og de ledige timene følger det valgte skjemaet. Det samme gjelder [_Romtimeplan_](/docs/ms_timeplan#romtimeplan) i _Mine sider_.

Ut fra den lagte timeplanen kan iSkole beregne hvor mange klokketimer hvert fag har fått i løpet av skoleåret. Skolens timeplan kan derfor være dokumentasjon for omfanget av undervisningen i det enkelte fag.

### Rom
Rom registreres fra [_Grunnlagsdata > Rom_](/docs/gd_rom), med romnummer på inntil fire tegn. Rom er ikke knyttet til skoleår, så de samme rommene kan brukes alle år. Romtype og antall plasser kan angis, men begrenser ikke bruken: alle rom kan settes inn på timeplanen.

### Lærer
Ansatte registreres fra [_Personal > Ansatt_](/docs/p_ansatt). For å kunne settes på et fag i time- og fagfordelingen må den ansatte være markert som pedagogisk ansatt. Stillingsprosenten som registreres her, brukes til å følge med på hvor stor del av stillingen læreren har fått av undervisning og andre oppgaver.

### Elev
Elever tas inn via inntaket eller [_Søkerportalen_](/docs/sp_oversikt), eller registreres direkte fra [_Elevadmin > Elev_](/docs/ea_elev). En elev må være registrert i én, og bare én, klasse for å være elev ved skolen. Eleven får automatisk klassens fag, og kan i tillegg ha gruppefag (se [_Elevadmin > Fag_](/docs/ea_fag)).

### Skolens tilbudsstruktur
Skolens tilbudsstruktur er den undervisningen skolen tilbyr. Undervisningen er delt i utdanningsprogrammer med trinn. For grunnskolen er det ett utdanningsprogram. I videregående opplæring er det flere, for eksempel _studiespesialisering_ med trinnene vg1, vg2 og vg3. Utdanningsprogrammer og trinn legges inn fra [_Grunnlagsdata > Utdanning_](/docs/gd_utdanningsprogram).

### Klasse
En klasse samler elever som følger et bestemt utdanningsprogram på et trinn. Klassen settes opp med de fagene alle elevene i klassen følger sammen. Klassens navn består av koden for utdanningsprogrammet, trinnet og en fritt valgt bokstav, for eksempel ST1A. Elevene kan ha avvikende programkode i forhold til klassen. Det settes i [_Elevadmin > Elev_](/docs/ea_elev).

Hvor mange elever en klasse har, er i utgangspunktet uten betydning for timeplanleggeren. Klassen setter heller ingen begrensning på hvilke fag eleven kan ha: eleven får alle klassens fag, men kan tas ut av et klassefag, og fagkretsen kan utvides med gruppefag.

### Fagkode
Alle fag som skal på karakterdokumentasjonen, må ha en fagkode. Fagkodene i _Kunnskapsløftet_ starter med tre bokstaver etterfulgt av fire siffer. Det er noen få unntak fra denne regelen. Blant annet har Steinerskolen bokstavene _RS_ i fjerde og femte posisjon. Fagkoden gir også fagets omfang, det vil si årstimetallet i klokketimer.

Timeplanleggeren forholder seg til fagets kortnavn, vanligvis tre tegn, og kan i prinsippet legge timeplanen uten å kjenne fagkodene. Gjelder faget undervisning som ikke skal på karakterdokumentasjonen, eller er det en komponent av et annet fag, har det fagkoden «999999». Når lærerne skal føre vurderinger, må riktig fagkode være på plass.

:::tip Merk
En elev kan ikke være registrert i to fag med samme fagkode i samme skoleår.
:::

### Fag
Alle fag som skal timeplanlegges, må først defineres i [_Grunnlagsdata > Fag_](/docs/gd_fag), enten som klassefag eller som gruppefag. Dette er relativt statiske opplysninger som følger med fra ett skoleår til det neste. Et fag har tre sett med egenskaper:

- **Timeplandata.** Kortnavn på tre tegn og et tekstlig navn. Kortnavnet brukes i timeplanleggingen og på timeplanene. Videre angir man _Timer per uke_, det vil si hvor mange undervisningsøkter faget normalt skal ha i uken (øktenes lengde er ikke av betydning her), og eventuelt et foretrukket rom, for eksempel gymsalen for kroppsøving.
- **Karakterdokumentasjon.** Fagkoden fra Utdanningsdirektoratet. Den åpner for karakterføring og gir fagets omfang.
- **Ressurs til faglærer.** Brøken _årstimer/årsramme_ gir hvor stor del av en hel stilling det er å undervise i faget. Årstimene oppgis i klokketimer og settes lik fagets omfang.

### Karakterdokumentasjon
Med karakterdokumentasjon menes i første rekke vitnemål og kompetansebevis, men også andre karakterutskrifter. Fagene som inngår, har alle en fagkode. På vitnemål og kompetansebevis kan et fag bare være oppført én gang.

### Klassefag og gruppefag
Vi skiller mellom to typer fag. Begge defineres på samme måte, men de skiller lag når undervisningsgruppene opprettes og timeplanlegges.

**Klassefag** er fag som alle elevene i klassen følger sammen. Faget legges inn i klassen fra [_Grunnlagsdata > Klasser_](/docs/gd_klasse), og alle elever i klassen får faget. Skal en elev ikke følge faget, kan eleven tas ut av det.

**Gruppefag** er fag som samler elever fra flere klasser, eller en del av elevene i en klasse. Typisk er fag eleven kan velge, altså fag som ikke er obligatoriske for programmet eleven følger. Et eksempel er _Biologi 1_, som kan velges av elever fra både vg2 og vg3 og fra flere klasser. Gruppefagene som skal tilbys i år, får et gruppenummer i [_Grunnlagsdata > Grupper_](/docs/gd_grupper). Et gruppefag kan ha flere grupper, for eksempel når mange elever har valgt faget.

### Gjesteklasser
I noen tilfeller er det aktuelt å slå sammen to eller flere klasser i et fag. Er det alle elevene i klassene som skal følge faget, er det enklest å la én klasse være _moderklasse_ og de andre _gjesteklasser_ i faget. Faget ligger da bare i moderklassen, og gjesteklassene knyttes til faget fra [_Grunnlagsdata > Gjesteklasser_](/docs/gd_fagklasse). Gjesteklassen skal ikke samtidig ha faget som eget klassefag.

Et typisk eksempel er kroppsøving, der to mindre klasser slås sammen. På timeplanen får elevene i gjesteklassen faget med moderklassens kortnavn. Det er en god idé å timeplanlegge moderklassen før gjesteklassene.

### Komponentfag
Har to fag sammenfallende innhold i en del av faget, kan det være ønskelig å slå sammen denne undervisningen. Eksempel: Ett fag har fire økter i uken og et annet ni, og de skal gå sammen i fire økter. Da defineres firetimersfaget som vanlig med sin fagkode, mens resten defineres som et fag med fagkode «999999» og som _komponent_ av firetimersfaget. Elevene som skal ha ni økter, får begge fagene, mens de som skal ha fire, bare får det ene. Fravær i komponenten slås sammen med fraværet i faget som eier komponenten.

Komponenter brukes også når en gruppe skal undervises samlet i noen timer og delt i andre, for eksempel i språkfag der elevene har ulike forkunnskaper.

### Blokk og blokkid {#blokk-og-blokkid}
Mange skoler setter av faste tider til gruppefagene. Da er elevene løst fra klassene og deltar i undervisning på tvers av klasser. Tiden deles opp i det vi kaller _blokker_, og hver blokk har et nummer, _blokkid_. Fag med samme blokkid går parallelt. Det gir tre regler:

- En elev kan ikke velge, eller tildeles, to fag med samme blokkid.
- En lærer kan ikke tildeles to fag med samme blokkid.
- To fag med samme blokkid skal timeplanlegges på samme tid.

Blokkens tider legges inn fra [_Timeplan > Blokk_](/docs/timeplan_definer_blokknr). Når en gruppe har blokkid og blokken er timeplanlagt, kan alle gruppens timer planlegges med ett klikk. Det er forhåndsdefinert ti blokker. En videregående skole bruker vanligvis fem til sju.

### Uketimer, omfang og timeplanlagte timer
Tre tall går igjen i timeplanarbeidet:

- **Uketimer** er hvor mange timer faget, eller læreren i faget, skal ha på timeplanen en bestemt uke. Utgangspunktet er _Timer per uke_ fra fagdefinisjonen, men timeplanleggeren kan justere tallet for hver uke.
- **Omfang** er fagets årstimetall i klokketimer, gitt av fagkoden.
- **Timeplanlagt** er summen av klokketimene som faktisk er lagt på timeplanen gjennom året, beregnet ut fra hver times lengde.

Timeplanleggeren må påse at det som er timeplanlagt for hele skoleåret, er i samsvar med fagets omfang. I _Timeplan > Klasser_ og _Timeplan > Grupper_ står de to tallene på hver rad, som _timeplanlagt / timer i faget_, og fargen viser om faget har fått timene sine (se [Årstimer på fag- og lærerradene](#årstimer-på-radene)). Rapporten [_Timeplan > Rapporter > Sum undervisning_](/docs/timeplan_rapporter#sum-undervisning) gir kontrollen samlet for alle fag (se [Kontroll av timeplanen](#kontroll-av-timeplanen)).

### Kollisjoner {#kollisjoner}
En kollisjon betyr at en elev, en lærer eller et rom får to aktiviteter på samme tid. iSkole kontrollerer dette hver gang en time lagres:

- **Elevkollisjon** varsles med hvem og hva som kolliderer, men kan tillates. Skolen må da ha godkjent elevens fagvalg, og eleven må avtale hvilket fag som følges i de timene fagene går samtidig.
- **Lærerkollisjon** tillates ikke. Det gjelder også mot lærerens vikartimer og reservasjoner.
- **Romkollisjon** tillates ikke. Man kan velge et annet rom, eller _overta rommet_, slik at timen som hadde rommet, står uten rom. Et reservert rom kan ikke overtas.

## Modulene {#modulene}
Det er en del forarbeid før man kan begynne å fordele undervisningen på timeplanen. Grunnlagsdata må ligge på plass for at man skal ha noe å timeplanlegge. Time- og fagfordelingen bør være klar for at timeplanen kan legges med kontroll av lærerkollisjoner, og elevenes valg av gruppefag bør også være klart. Man kan godt plassere timer før time- og fagfordelingen er ferdig, men risikerer da kollisjoner når lærerne legges inn etterpå.

Skjematisk kan timeplanleggingen ses som en prosess i tre moduler: _Grunnlagsdata_, _Time- og fagfordeling_ og _Timeplan_. Prosessen er sjelden lineær. Det dukker gjerne opp behov og hindringer underveis, slik at man går frem og tilbake mellom modulene flere ganger, som vist i figuren under.

![Tre moduler: Grunnlagsdata, Time- og fagfordeling og Timeplan, med piler frem og tilbake](/img/timeplanlegging_prosess.png)

_Timeplanleggingen går frem og tilbake mellom de tre modulene._

### Grunnlagsdata
Det meste av grunnlagsdataene legges inn én gang og gjenbrukes år for år. Kommer det til et nytt fag, går man hele veien fra grunnlagsdata via time- og fagfordelingen til timeplanen. Endrer man bare fagets navn, trengs ingen endring i de to andre modulene. Endrer man _Timer per uke_ på et fag, påvirker det ikke uketimene som alt er gitt, siden de kan justeres uke for uke.

Menyvalgene i _Grunnlagsdata_ som har betydning for timeplanen:

- **[Skoleår](/docs/gd_planperiode) og [Skolerute](/docs/gd_skolerute).** Nytt skoleår opprettes med første og siste skoledag, feriene og halvårsskillet. Skoleruten lages ut fra dette, og planleggingsdager og andre endringer legges inn etterpå. Baser alltid det nye skoleåret på et tidligere skoleår, slik at klasser og fag (og eventuelt grupper og andre ressurser) følger med.
- **[Rom](/docs/gd_rom).** Alle rom som skal kunne brukes i timeplanen.
- **[Utdanning](/docs/gd_utdanningsprogram).** Utdanningsprogrammene og trinnene skolen har.
- **[Fag](/docs/gd_fag).** Klassefag og gruppefag med kortnavn, uketimer, rom, fagkode og ressurs.
- **[Klasser](/docs/gd_klasse).** Klassene med sitt klasserom og sine klassefag. Rommet som settes på klassen, blir forhåndsvalgt når klassen timeplanlegges.
- **[Gjesteklasser](/docs/gd_fagklasse).** Sammenslåing av klasser i enkeltfag.
- **[Grupper](/docs/gd_grupper).** Gruppefagene som skal tilbys i år, med gruppenummer og eventuelt blokkid.
- **[Oppslagsdata](/docs/gd_oppslagsdata).** Under fanen [_Fagkoderegister_](/docs/gd_oppslagsdata#fagkoderegister) finnes alle fagkodene. Har Utdanningsdirektoratet kommet med nye fagkoder, hentes de med _Oppdater fagkoderegisteret_.

:::warning Merk
Tar man et fag ut av en klasse etter skolestart, mister alle elevene i klassen faget, faget mister læreren i time- og fagfordelingen, og de timeplanlagte timene slettes. iSkole viser hva som står på spill før noe slettes.
:::

### Time- og fagfordeling
I denne modulen legges lærerne inn i undervisningsgruppene, fra [_Time- og fagfordeling > Klassefag_](/docs/tf_klassefag) og [_Time- og fagfordeling > Gruppefag_](/docs/tf_gruppefag). Nedtrekkslisten med lærere viser i utgangspunktet pedagogisk ansatte som har fagkoden i sin fagkrets, eller som alt underviser i faget. Skal man velge blant alle, fjerner man avkrysningen for å vise kun lærere med fagkoden.

For hver lærer i faget angis ressurs, årstimer og _uketimer_. Uketimene har ikke noe tidsbegrep knyttet til seg, de er antall økter læreren skal ha i faget en vanlig uke. Et fag kan ha flere lærere som deler timene, eller som er sammen i noen av dem. Den første som legges til, blir _fagansvarlig_. Fagansvarlig kan alltid føre karakter i faget, og andre lærere kan gis karaktertilgang.

Ved å klikke på blyanten ved lærerens uketimer får man en tabell med alle ukene i skoleåret. Der kan uketimene justeres for hver uke. Tabellen har også to valg for de ukene man markerer: _Slett timeplanen for de valgte ukene_ og _Bytt lærer for valgte uker_ (se [Bytte av lærer i et fag](#bytte-av-lærer-i-fag)).

[_Time- og fagfordeling > Andre ressurser_](/docs/tf_andre_ressurser) brukes til ressurser som ikke er undervisning, og [_Time- og fagfordeling > Stillingsstørrelser_](/docs/tf_stillingsstorrelser) viser for hver ansatt summen av undervisning og andre ressurser sammenlignet med stillingsprosenten.

### Timeplan
I timeplanmodulen gis fagene tider på timeplanen innenfor rammene fra grunnlagsdataene og time- og fagfordelingen. Tabellen viser menyvalgene. Skoleåret velges i velgeren øverst i skjermbildet.

| Menyvalg | Brukes til |
|---|---|
| [_Timer_](/docs/timeplan_time) | Ringetidene: når hver time starter og slutter, i ett eller flere tidskjemaer. |
| [_Reserver_](/docs/timeplan_reserver) | Holde av tid for lærere (møter og lignende) og rom, slik at det ikke legges undervisning der. |
| [_Blokk_](/docs/timeplan_definer_blokknr) | Legge blokkenes tider på timeplanen og knytte gruppefag til blokkid. |
| [_Grupper_](/docs/timeplan_blokknr_gruppefag) | Timeplanlegge gruppefagene i en ukematrise. |
| [_Klasser_](/docs/timeplan_timeplanlegge_klasse) | Timeplanlegge klassefagene for én klasse om gangen. |
| [_Vikarer_](/docs/timeplan_vikar_i_fag) | Sette inn vikar i enkelttimer. |
| [_Kopiering_](/docs/timeplan_kopiering) | Kopiere hele skolens timeplan fra én uke til andre uker, eller slette en ukes timeplan. |
| [_Rapporter_](/docs/timeplan_rapporter) | Kontrollere timeplanen: sum undervisning, timer uten rom eller lærer, elevkollisjoner og mer. |

### Andre moduler
Noen menyvalg utenfor de tre modulene har også betydning for timeplanen:

- [_Personal > Ansatt_](/docs/p_ansatt): pedagogisk ansatt og stillingsprosent.
- [_Elevadmin > Fag_](/docs/ea_fag): elevenes gruppefag. [_Elevadmin > Oppflytting_](/docs/ea_oppflytting): elevene flyttes opp til neste skoleår.
- [_Mine sider > Tilgang_](/docs/ms_tilgang): når timeplanen blir synlig for ansatte og elever, når elevene kan velge gruppefag for neste år, og hvilke ansatte som kan reservere rom.
- [_Mine sider > Timeplan_](/docs/ms_timeplan): timeplanene slik lærere og andre ansatte ser dem (se [Timeplanen for brukerne](#timeplanen-for-brukerne)).

## Før timeplanarbeidet starter {#før-timeplanarbeidet-starter}
Det beste utgangspunktet for å gjøre timeplanarbeidet raskt og effektivt er at

1. skoleåret og skoleruten er på plass ([_Grunnlagsdata > Skoleår_](/docs/gd_planperiode) og [_Skolerute_](/docs/gd_skolerute)),
1. alle klassene er registrert med sine fag ([_Grunnlagsdata > Klasser_](/docs/gd_klasse)),
1. gjesteklassene er satt opp ([_Grunnlagsdata > Gjesteklasser_](/docs/gd_fagklasse)),
1. årets gruppefag er registrert med gruppenummer og eventuelt blokkid ([_Grunnlagsdata > Grupper_](/docs/gd_grupper)),
1. alle rom det skal undervises i, er registrert ([_Grunnlagsdata > Rom_](/docs/gd_rom)),
1. start- og sluttidene for timene er på plass ([_Timeplan > Timer_](/docs/timeplan_time)),
1. lærerne er satt på fagene ([_Time- og fagfordeling > Klassefag_](/docs/tf_klassefag) og [_Gruppefag_](/docs/tf_gruppefag)),
1. elevene er registrert i klassene sine og med sine gruppefag ([_Elevadmin > Fag_](/docs/ea_fag)).

Er punktene 1, 2 og 6 på plass, kan timeplanen for klassene legges, også uten rom, lærere og elever. Men det er sjelden lurt å starte så tidlig. Lærerdekningen og elevenes valg av gruppefag vil begrense timeplanleggerens valgmuligheter, og kollisjonene blir først synlige når lærere og elever er registrert.

:::tip Skjerm timeplanen mens den legges
Fra [_Mine sider > Tilgang_](/docs/ms_tilgang#stenging) kan rektor eller rektors stedfortreder fjerne haken for at timeplanen er synlig for ansatte hele skoleåret, og sette datoen _Timeplanen er synlig for ansatte fra_, for eksempel til første skoledag. Da kan timeplanleggeren arbeide uforstyrret til timeplanen er ferdig. Rektor, rektors stedfortreder og timeplanleggeren har tilgang hele tiden. Tilsvarende kan man bestemme når neste års elever får tilgang.
:::

## Planlegging av neste skoleår {#planlegging-av-neste-skoleår}
Arbeidet med neste års timeplan kan starte tidlig, gjerne allerede i januar. Nytt skoleår opprettes fra [_Grunnlagsdata > Skoleår_](/docs/gd_planperiode) og bør bygge på inneværende skoleår, som iSkole foreslår. Da får det nye skoleåret en kopi av klassene og klassenes fag, og eventuelt gruppene og andre ressurser.

### Elevenes valg av gruppefag
Det er en utfordring for skolen å bestemme hvilke gruppefag som skal tilbys. Viktige faktorer er skolens størrelse, hvilke programområder skolen tilbyr, elevenes ønsker og lærernes kompetanse. Man kan godt tilby flere fag enn det som blir satt i gang. Får et fag for få elever, kan det tas bort, og elevene må velge på nytt blant de andre.

Elevene kan selv velge neste års gruppefag i iSkole. Fremgangsmåten er:

1. Opprett neste skoleår ([_Grunnlagsdata > Skoleår_](/docs/gd_planperiode)).
1. Flytt opp elevene som skal fortsette ([_Elevadmin > Oppflytting_](/docs/ea_oppflytting)).
1. Opprett gruppene for neste år med blokkid ([_Grunnlagsdata > Grupper_](/docs/gd_grupper)). Nye fag legges først inn under [_Grunnlagsdata > Fag_](/docs/gd_fag).
1. Angi hvilke trinn som kan velge fra hver blokk, med _Rediger trinn for blokkid_ i [_Timeplan > Blokk_](/docs/timeplan_definer_blokknr).
1. Åpne for valget i [_Mine sider > Tilgang > Elevers valg av gruppefag_](/docs/ms_tilgang#elevers-valg-av-gruppefag).

Trinnene er beskrevet nærmere i [Valg av programfag neste skoleår](/docs/valg_programfag).

Vi skiller mellom to strategier for hvordan valget settes opp:

1. Gruppene settes opp i et _blokkskjema_, slik at elevene bare kan velge ett fag fra hver blokk.
1. Elevene velger fritt fra listen over gruppefag.

**Blokkskjema.** Tabellen under viser et eksempel. Her skal fransk og matematikk gå samtidig (blokk 1), tysk, spansk og fysikk samtidig (blokk 2), og kjemi og biologi samtidig (blokk 3). Matematikk, tysk og biologi er et mulig valg, mens biologi og kjemi, eller tysk og spansk, ikke kan kombineres.

| Blokk 1 | Blokk 2 | Blokk 3 |
|---|---|---|
| Fransk | Tysk | Kjemi |
| Matematikk | Spansk | Biologi |
| | Fysikk | |

_Et enkelt blokkskjema. Eleven velger ett fag fra hver blokk._

Timeplanen for blokkene trenger ikke være bestemt når elevene velger. Men den må legges slik at klassenes timeplaner også kan legges uten at elevene får kollisjoner. Velger en elev matematikk, fysikk og kjemi med til sammen 15 timer, og skoleuken skal være 30 timer, kan ikke klassefagene for elevens klasse kreve mer enn 15 timer.

**Fritt valg.** Da kan enhver kombinasjon velges (med unntak av fag som bygger på andre fag, som Fysikk 2). Det blir da krevende å finne ut hvilke grupper som kan gå parallelt. Først må sannsynligvis noen grupper utgå, og berørte elever velge på nytt. Deretter må man finne hvilke grupper som kan timeplanlegges samtidig, slik at elevenes timeplan holder seg innenfor en akseptabel ramme. Resultatet skal til slutt kunne settes opp som et blokkskjema.

### Matrise gruppefag
Til hjelp i dette arbeidet har iSkole rapporten [_Timeplan > Rapporter > Matrise gruppefag_](/docs/timeplan_rapporter#matrise-gruppefag), også kalt konfliktmatrise. Velg klassetrinn og klikk _Forhåndsvisning_. Gruppene står både bortover og nedover, og diagonalen viser hvor mange elever som har valgt hvert fag. Tallet i en celle viser hvor mange elever som har valgt begge fagene. Er cellen tom, har ingen valgt begge, og de to gruppene kan gå parallelt uten at noen elev får kollisjon. Klikker man på et tall, vises elevene det gjelder.

<div style="max-width: 420px">

![Rapporten Matrise gruppefag](/img/timeplanlegging_matrise.png)

</div>

_Matrise gruppefag viser hvor mange elever som har valgt hvert par av gruppefag. Her er bare diagonalen fylt ut: ingen elever har to av gruppene, så alle kan gå parallelt._

### Blokktimer klasse
Når elevenes gruppefag er registrert og gruppefagene timeplanlagt, gir rapporten [_Timeplan > Rapporter > Blokktimer klasse_](/docs/timeplan_rapporter#blokktimer-klasse) en oversikt over hvilke timer noen av klassens elever har gruppefag. Tallet i parentes viser hvor mange av klassens elever som deltar. Viser rapporten at sju timer dekker klassens gruppefag, og klassefagene krever 23 timer, får klassen til sammen 30 timer. Den enkelte elevs timeplan kan ha færre, avhengig av valgene.

## Timeplanlegging {#timeplanlegging}
Formålet med en timeplan kan kort formuleres som å vise når og hvor fag har undervisning, og hvilke elever og lærere som deltar. Timeplanen er komplett først når all organisert undervisning for hele skoleåret er registrert. Ut fra timeplanen skal man kunne finne ut hvor en elev eller lærer er i en bestemt time i en bestemt uke.

### Arbeidsgang
Siden timeplanen kan variere fra uke til uke, legges den for en valgt uke. Det anbefales å starte med skoleårets første uke, også om den ikke har skoledager hele uken. Timer kan bare legges på skoledager, men når uken er ferdig, kopieres den fremover, og på fri- og planleggingsdager er timeplanen blank. Den første uken blir dermed en testuke der man kan eksperimentere. Har skolen to vekslende uketimeplaner, legges to uker etter hverandre som mal.

En god rekkefølge er:

1. Legg ringetidene ([_Timer_](#timer)), reservasjonene ([_Reserver_](#reservering-av-lærere-og-rom)) og blokkenes tider ([_Blokk_](#blokk)).
1. Timeplanlegg gruppefagene ([_Grupper_](#timeplanlegge-gruppefag)), siden de har elever på tvers av klassene.
1. Timeplanlegg klassefagene i moderklassene, deretter de øvrige klassene ([_Klasser_](#timeplanlegge-klassefag)).
1. Kontroller med rapportene, og kopier uken fremover i skoleåret ([_Kopiering_](#kopiering-av-skolens-timeplan)).
1. Juster de ukene som avviker. Chipene på fag- og lærerradene viser hvilke fag som har fått for få eller for mange timer i skoleåret (se [Årstimer på fag- og lærerradene](#årstimer-på-radene)). Har andre halvår en annen timeplan, kopierer man bare frem til halvårsskillet og legger andre halvår på samme måte.

Utfordringen er å få en så kompakt timeplan som mulig med best mulig utnyttelse av lærerkreftene. Det er timeplanleggerens ansvar å fordele enkelt- og dobbelttimer fornuftig og spre timene over uken på en pedagogisk forsvarlig måte. Rekkefølgen er likevel timeplanleggerens valg. iSkole avdekker kollisjoner uansett.

### Timer {#timer}
[_Timeplan > Timer_](/docs/timeplan_time) viser timene i det valgte tidskjemaet som en ukekalender, se bildet under. Dra i en tom flate for å legge til en time, klikk på en time for å endre start- og sluttid eller slette den, og dra en time for å flytte den. Når en ny time legges til, kan man velge _Hele uken (mandag–fredag)_, slik at samme time legges på alle ukedagene.

Med _Legg til tidskjema_ opprettes et nytt tidskjema. Det starter uten timer, og timene legges inn på samme måte. Når skolen har flere tidskjemaer, vises en velger for tidskjema, og endringene gjelder det valgte skjemaet. Ved siden av velgeren kan tidskjemaet gis nytt navn (blyanten) eller slettes (søppelbøtten). Før et tidskjema slettes, viser iSkole hva som forsvinner sammen med det: timene i skjemaet og blokkenes tider på dem. Timer som alt er timeplanlagt, og reservasjoner, har egne tider og berøres ikke. Det opprinnelige tidskjemaet, _Standard_, kan ikke slettes.

![Timeplan > Timer](/img/timeplanlegging_timer.png)

_Timeplan > Timer med skolens timer i ukekalenderen. Skolen har bare ett tidskjema, så velgeren for tidskjema vises ikke._

:::tip Merk
Timene her er en mal. Endrer eller sletter man en time, blir timer som alt er timeplanlagt, stående med sine tider. En slettet time kan bare ikke velges når nye timer timeplanlegges. Vil man fjerne friminuttet i en dobbelttime, gjøres det på den timeplanlagte timen i _Klasser_ eller _Grupper_.
:::

### Reservering av lærere og rom {#reservering-av-lærere-og-rom}
Fra [_Timeplan > Reserver_](/docs/timeplan_reserver) kan man holde av tid for lærere og rom. En reservert lærer kan ikke få undervisning i tidsrommet, og et reservert rom kan ikke brukes. Slik kan man legge inn faste møtetider før timeplanen legges, eller sperre et rom som skal pusses opp. Alle ansatte kan reserveres, ikke bare lærere.

**Reservere lærer.** Under fanen _Lærer_ velger man lærer og uke. Lærerens timeplan vises med ledige timer i grønt. Klikk på en ledig time, eller dra i en tom flate for å reservere et eget tidsrom. I skjemaet kan man endre teksten (_Grunn_) og tidene, og lagre med _Lagre lærerreservasjon_. Skal reservasjonen gjelde flere uker, kopieres den til ukene man krysser av for. Med Skift-tasten nede kan man markere flere timer og reservere alle med _Reserver N timer_.

**Reservere rom.** Under fanen _Rom_ velges et rom på samme måte. En romreservasjon kan også knyttes til en eller flere lærere med _Legg til lærere_. Da er både rommet og lærerne opptatt, og reservasjonen vises på timeplanen til både rommet og lærerne. Dette passer godt for møter med flere deltakere, for eksempel et seksjonsmøte.

![Timeplan > Reserver](/img/timeplanlegging_reserver.png)

_Timeplan > Reserver med en lærers timeplan for uken. Klassefagene er blå, og ledige timer er grønne._

Reservasjoner flyttes ved å dra dem, og lengden endres ved å dra i kanten. Under fanen _Lærer_ kan man også holde _Delete_ eller _S_ nede og klikke på en reservasjon for å slette den direkte. Fanen _Oversikt_ lister reservasjonene for lærere og rom i den valgte uken.

:::tip Merk
En endring av en reservasjon gjelder bare uken man åpnet den fra. Skal endringen gjelde andre uker, må reservasjonen kopieres til dem. Rektor kan gi ansatte rett til å reservere utvalgte rom fra _Mine sider_. Timeplanleggeren kan slette en reservasjon gjort av en lærer, men ikke omvendt.
:::

### Blokk {#blokk}
[_Timeplan > Blokk_](/docs/timeplan_definer_blokknr) brukes til å legge blokkenes tider på timeplanen, se [Blokk og blokkid](#blokk-og-blokkid). Velg en blokkid i tabellen til venstre og klikk på tidspunktene i timeplanen. En timeplanlagt blokkid slettes ved å klikke på den. Eksempel: Blokkid 2 skal ha fem uketimer, med en dobbelttime mandag og onsdag og en time fredag. Klikk på blokkid 2 og deretter på de fem timene.

Under fanen _Blokkfag_ vises alle fag som har blokkid, og blokkid kan legges til eller endres med _Legg blokkid til fag_. Fanen _Blokktider klasse_ viser timene der minst én av elevene i den valgte klassen har gruppefag.

![Timeplan > Blokk](/img/timeplanlegging_blokk.png)

_Timeplan > Blokk. Blokkidene står til venstre med hver sin farge, og hver time i uken kan tildeles en blokkid._

:::tip Merk
Blokkenes tider er en mal for timeplanleggingen av gruppefagene. Endres malen, påvirker det ikke gruppefag som alt er timeplanlagt. Det er først når en blokkid er timeplanlagt, at man får gevinsten i _Grupper_.
:::

### Timeplanlegge gruppefag {#timeplanlegge-gruppefag}
[_Timeplan > Grupper_](/docs/timeplan_blokknr_gruppefag) viser alle gruppefagene i én _ukematrise_: hvert gruppefag er en rad med lærerne sine på egne rader under seg (↳), og ukens dager og timer går bortover. Fagene hentes fra [_Time- og fagfordeling > Gruppefag_](/docs/tf_gruppefag). Telleren til høyre på raden viser fremdriften, for eksempel _2 av 4_ timeplanlagte uketimer. Oransje tall betyr at linjen mangler timer. Chipen rett etter navnet viser klokketimene for hele skoleåret (se [Årstimer på fag- og lærerradene](#årstimer-på-radene)).

![Timeplan > Grupper](/img/timeplanlegging_grupper.png)

_Timeplan > Grupper: alle gruppefagene med lærere i én ukematrise. Bildet er fra en uke i november, når timeplanen er kopiert ut skoleåret. Gruppen i tysk (TY1) mangler to timer denne uken._

#### Fargene {#fargene-grupper}

<span style="white-space: nowrap; margin-right: 1.5em"><span style="display: inline-block; width: 0.85em; height: 0.85em; margin-right: 0.35em; border-radius: 2px; background: #3B82F6"></span>Time med lærer</span>
<span style="white-space: nowrap; margin-right: 1.5em"><span style="display: inline-block; width: 0.85em; height: 0.85em; margin-right: 0.35em; border-radius: 2px; background: #F59E0B"></span>Time uten lærer</span>
<span style="white-space: nowrap; margin-right: 1.5em"><span style="display: inline-block; width: 0.85em; height: 0.85em; margin-right: 0.35em; border-radius: 2px; background: #FBBF24"></span>Vikartime</span>
<span style="white-space: nowrap; margin-right: 1.5em"><span style="display: inline-block; width: 0.85em; height: 0.85em; margin-right: 0.35em; border-radius: 2px; background: #A16207"></span>Reservasjon</span>
<span style="white-space: nowrap; margin-right: 1.5em"><span style="display: inline-block; width: 0.85em; height: 0.85em; margin-right: 0.35em; border-radius: 2px; background: #A78BFA"></span>Elevenes klassefag (dempet)</span>
<span style="white-space: nowrap; margin-right: 1.5em"><span style="display: inline-block; width: 0.85em; height: 0.85em; margin-right: 0.35em; border-radius: 2px; background: #94A3B8"></span>Elevenes andre gruppefag (dempet)</span>

Ledige timer for valgt linje vises som grønne, stiplede felt, og oransje stiplede felt viser fagets timer som valgt lærer kan legges på.

#### Søk, filter og visning
Skriv i søkefeltet for å avgrense til bestemte fag eller lærere. _Kun ikke ferdig_ viser bare fag som mangler timer. Øyeknappen _Annen undervisning_ viser eller skjuler de dempede markeringene av elevenes og lærernes øvrige undervisning. Forstørrelsesglassene zoomer matrisen i fem nivåer, og _Dagvis_ legger dagene nedover med én dags timer bortover, slik at hele uken får plass uten at man må rulle sidelengs. Velg uke øverst til høyre. Pilknappene går til forrige og neste uke.

#### Velge linje og timeplanlegge
Klikk på en rad for å velge den. Da skjer tre ting:

1. Ledige timer vises som grønne, stiplede felt på linjen. På en _faglinje_ er det timene der verken faget eller elevene er opptatt. På en _lærerlinje_ vises feltet når læreren er ledig, også om elevene har annen undervisning da. Ledige felt vises bare når linjen har _ledig kvote_, det vil si uketimer som ennå ikke er timeplanlagt. Er faget ferdig, må timetallet økes først med _Juster timetall_.
1. Handlingsraden vises over matrisen: _Blokk_, _Kopier uke_, _Juster timetall_, _Bytt rom_, _Kalender_ og _Tøm uke_ for et fag, og _Legg på fagets timer_, _Blokk_, _Juster timetall_, _Kalender_ og _Fjern_ for en lærer.
1. Romvelgeren stiller seg på fagets rom, eller husker forrige valg.

Klikk på et ledig felt, og timen legges rett inn med rommet fra romvelgeren. Det kommer ingen bekreftelse, så man kan klikke seg raskt gjennom uken. Et feilklikk rettes like raskt ved å klikke på timen og slette den. Planlegger man på en lærerlinje, legges timen på faget og læreren samtidig. Trykk _Esc_ for å nullstille valget.

![Et valgt gruppefag i Grupper](/img/timeplanlegging_grupper_valgt.png)

_Et valgt gruppefag med ledige timer som grønne, stiplede felt og handlingsraden over matrisen. Ingenting er timeplanlagt ennå, så chipene viser 0 timer._

#### Blokkid: alle timene i én operasjon
Har faget blokkid, og er blokken timeplanlagt, åpner _Blokk_ en planlegger med blokkens tider for uken. Timer som alt er planlagt, har hake, kollisjoner er merket per tid, og kollisjonsfrie tider er forhåndsvalgt opp til fagets kvote. Velg rom, kryss av og planlegg alle med ett klikk. Resultatet vises, for eksempel «4 av 5 planlagt», med forklaring på det som eventuelt stoppet. Fag uten blokkid kan få en direkte i samme dialog.

#### Lærere på fagets timer
På en lærerlinje gir _Legg på fagets timer_ en liste over fagets timer som læreren ikke står på og er ledig til. Timene er forhåndsvalgt opp til lærerens timetall. _Fjern_ tar læreren av alle fagets timer i uken, etter en bekreftelse. Timene blir stående, det er bare læreren som fjernes. Et gruppefag kan planlegges uten lærer, med én eller med flere lærere, og flere lærere kan dele timer eller fordele dem ulikt fra uke til uke.

#### Juster timetall, Kalender og Tøm uke
_Juster timetall_ endrer uketimene for faget i den valgte uken, og på en lærerlinje også uketimene for læreren. Timetallet kan ikke settes lavere enn det som alt er timeplanlagt. _Kalender_ viser den valgte linjen som en ukekalender under matrisen, og skillet mellom matrisen og kalenderen kan dras opp og ned. _Tøm uke_ sletter alle fagets timer i uken, også lærerne på dem, etter en bekreftelse.

#### Elevenes andre undervisning {#elevenes-andre-undervisning-grupper}
Klikk på et dempet felt for elevenes klassefag eller andre gruppefag på en valgt faglinje. En dialog viser hvilke elever i gruppen som har undervisningen, gruppert per fag og tidsrom. Har faget ledig kvote, tilbyr dialogen _Planlegg likevel_: fagets time legges i tidsrommet med tillatt elevkollisjon. Lærere legges ikke på ved slik planlegging, de legges til etterpå på vanlig måte.

#### Bytt rom på flere timer
_Bytt rom_ gir en liste over fagets timer i uken. Velg nytt rom øverst, og listen viser med en gang hvilke timer rommet er opptatt i. De står umarkert og må velges aktivt om man vil overta rommet. Kryss av og bytt rom på alle valgte i én operasjon.

#### Endre, flytte og slette timer {#endre-flytte-og-slette-timer-grupper}
Klikk på en planlagt time for å åpne _Endre time_. Her justeres start- og sluttid (for eksempel for å fjerne friminuttet i en dobbelttime), rommet byttes, lærere på timen fjernes, eller timen slettes. Har timen fraværsregistreringer, får man varsel. Fraværet følger timen ved endring og slettes sammen med den. Timer kan også dras til et nytt tidspunkt eller strekkes i endene. Den nye tiden bekreftes og kan finjusteres i dialogen før lagring.

#### Kopiere gruppefag
Kopieringsknappen i verktøylinjen kopierer ett eller flere fag til andre uker. _Kopier uke_ i handlingsraden åpner den samme dialogen med det valgte faget forhåndsvalgt. Bare fremtidige uker med skoledager tilbys. Fag som stopper på lærer- eller romkollisjon, listes med forklaring, og elevkollisjoner kan tillates med egen avkrysning.

### Timeplanlegge klassefag {#timeplanlegge-klassefag}
[_Timeplan > Klasser_](/docs/timeplan_timeplanlegge_klasse) timeplanlegger én klasse om gangen. Velg klasse og uke i verktøylinjen. Til venstre står klassens fag med lærerne under (↳), og til høyre ukens timeplan for klassen. Når en lærer velges, åpnes lærerens fulle timeplan nederst.

![Timeplan > Klasser med et valgt klassefag](/img/timeplanlegging_klasser.png)

_Timeplan > Klasser med et valgt klassefag i skoleårets første uke. Fagets timer er rosa, og ledige timer er grønne._

#### Fargene {#fargene-klasser}

<span style="white-space: nowrap; margin-right: 1.5em"><span style="display: inline-block; width: 0.85em; height: 0.85em; margin-right: 0.35em; border-radius: 2px; background: #A9C555"></span>Ledig</span>
<span style="white-space: nowrap; margin-right: 1.5em"><span style="display: inline-block; width: 0.85em; height: 0.85em; margin-right: 0.35em; border-radius: 2px; background: #FFC0CB"></span>Valgt fag</span>
<span style="white-space: nowrap; margin-right: 1.5em"><span style="display: inline-block; width: 0.85em; height: 0.85em; margin-right: 0.35em; border-radius: 2px; background: #ADE1F6"></span>Klassefag</span>
<span style="white-space: nowrap; margin-right: 1.5em"><span style="display: inline-block; width: 0.85em; height: 0.85em; margin-right: 0.35em; border-radius: 2px; background: #C1FFC6"></span>Gruppefag</span>
<span style="white-space: nowrap; margin-right: 1.5em"><span style="display: inline-block; width: 0.85em; height: 0.85em; margin-right: 0.35em; border-radius: 2px; background: #B290D1"></span>Gjesteklasse</span>
<span style="white-space: nowrap; margin-right: 1.5em"><span style="display: inline-block; width: 0.85em; height: 0.85em; margin-right: 0.35em; border-radius: 2px; background: #E8E8E8"></span>Opptatt</span>

Timer uten lærer har oransje kant. Når en lærer er valgt, har valgt lærers timer rød kant, og fagets timer der læreren er opptatt med annen undervisning, er skravert. Grå felt viser presist hva som er opptatt: _Lærer opptatt_, _Rom opptatt_ eller _Elever opptatt_.

#### Faglisten
Telleren på hver rad viser fremdriften, for eksempel _5 av 6_ timeplanlagte uketimer. Oransje tall betyr at linjen mangler timer, og et gult merke viser timer som står uten lærer. Chipen rett etter navnet viser klokketimene for hele skoleåret (se [Årstimer på fag- og lærerradene](#årstimer-på-radene)). Fag med gjesteklasse har gjestene som merkelapp på raden. Øyeknappen i verktøylinjen viser eller skjuler lærere som har 0 timer i valgt uke.

#### Timeplanlegge
Klikk på en rad for å velge fag eller lærer. Fagets timer fremheves i rosa, ledige felt vises i grønt, og handlingsraden vises over timeplanen: _Juster timetall_, _Bytt rom_, _Legg til lærer_, _Kopier_ og _Tøm uke_ for et fag, og _Legg på fagets timer_, _Juster timetall_ og _Fjern_ for en lærer. Klikk på et grønt felt, og timen legges rett inn. Rommet hentes fra romvelgeren, som er forhåndsstilt til klassens rom fra [_Grunnlagsdata > Klasser_](/docs/gd_klasse). Velger man et annet rom, viser timeplanen med en gang når rommet er opptatt. Planlegger man fra en lærerlinje, legges timen på faget og læreren samtidig.

#### Lærer på timen
Med en lærer valgt legger ett klikk på en av fagets timer læreren rett på timen. Står læreren alt på timen, åpnes endringsdialogen i stedet. _Legg på fagets timer_ og _Juster timetall_ virker som i _Grupper_. _Fjern_ viser lærerens timer i faget denne uken, og læreren fjernes fra dem man lar stå avkrysset. _Legg til lærer_ åpner _Time- og fagfordeling_ i en ny fane, stilt på faget og med dialogen for å legge til lærer åpen.

![En valgt lærer i Klasser](/img/timeplanlegging_klasser_laerer.png)

_En valgt lærer i Klasser. Timene der læreren underviser i en annen klasse, står som Lærer opptatt, og lærerens fulle timeplan vises nederst._

#### Vis timeplanen for disse ansatte
Kalenderen nederst viser den valgte lærerens fulle timeplan, med alle fag, vikartimer og reservasjoner. Flere ansatte kan legges til i velgeren, og skillet mellom øvre og nedre kalender justeres med håndtaket. Slik får man oversikt over flere lærere samtidig.

#### Elevenes andre undervisning {#elevenes-andre-undervisning-klasser}
Klikk på et dempet felt (gruppefag, gjesteklasse, annet klassefag eller et grått _Elever opptatt_-felt) med et fag eller en lærer valgt. En dialog viser hvilke av fagets elever som har undervisningen, med klassens elever og gjestene hver for seg. Tallet i parentes i _Elever opptatt_ er hvor mange elever det gjelder. Har faget ledig kvote, tilbyr dialogen _Planlegg likevel_ med tillatt elevkollisjon. Dekker feltet flere skoletimer, krysser man av hvilke som skal planlegges.

#### Endre, flytte og slette timer {#endre-flytte-og-slette-timer-klasser}
Som i _Grupper_ åpner et klikk på en av fagets timer _Endre time_. Timer kan dras til en ny tid samme dag. Skal timen til en annen dag, slettes den og legges på nytt på riktig dag. _Bytt rom_ bytter rom på flere av fagets timer i én operasjon.

#### Kopiere klassens timeplan
Kopieringsknappen i verktøylinjen kopierer klassens timeplan til andre uker. Alle skoledager er forhåndsvalgt (hele uken), og man fjerner dager for å kopiere enkeltdager. Bare fremtidige uker med skoledager tilbys. Kopieringen kontrollerer først lærer-, rom- og elevkollisjoner i ukene det kopieres til, og viser funnene. Elevkollisjoner kan tillates med _Kopier likevel_, mens lærer- og romkollisjoner stopper kopieringen. _Kopier_ på fagraden kopierer bare det ene fagets uke.

<div style="max-width: 420px">

![Kopiering av klassens timeplan](/img/timeplanlegging_klasser_kopier.png)

</div>

_Kopiering av klassens timeplan til andre uker._

#### Tøm uke
_Tøm uke_ på fagraden sletter fagets timer i valgt uke, og lærerne følger timene. Søppelbøtten i verktøylinjen tømmer hele klassens timeplan for uken. Begge bekrefter med antall timer først og kan ikke angres.

### Årstimer på fag- og lærerradene {#årstimer-på-radene}
I både _Grupper_ og _Klasser_ står det en chip rett etter navnet på hver fag- og lærerrad, for eksempel _117,50 / 140 t_. Det første tallet er klokketimene som er timeplanlagt i hele skoleåret, og det andre er klokketimene faget skal ha. Telleren til høyre på raden gjelder bare den valgte uken. Chipen viser dermed fortløpende om faget får timene sine, uten at man må ta ut en rapport.

![Faglisten i Klasser med chiper for årstimer](/img/timeplanlegging_aarstimer.png)

_Faglisten i Klasser når timeplanen er kopiert ut skoleåret. Chipen viser timeplanlagte klokketimer i skoleåret og timene faget skal ha._

#### Tallene i chipen
- **Timeplanlagt** er summen av alle timene faget har på timeplanen i skoleåret, regnet om til klokketimer ut fra hver times lengde. Fem timer på 45 minutter gir 3,75 klokketimer.
- **Timer i faget** er fagets omfang, som følger av fagkoden. Har fagkoden ikke omfang, for eksempel et fag med fagkode «999999», brukes fagets _Årstimer_ fra [_Grunnlagsdata > Fag_](/docs/gd_fag), regnet om til klokketimer med _Timelengde årstimer og årsramme_. Mangler også årstimene, står det en strek i stedet for tallet.
- På en **lærerrad** er det første tallet timene læreren står på, og det andre lærerens del av fagets timer. Delen følger av lærerens _Årstimer_ i [_Time- og fagfordeling_](/docs/tf_klassefag): Har læreren 112 av fagets 140 årstimer, skal læreren ha 112 av fagets 140 klokketimer. Har læreren ikke årstimer i faget, står det en strek.

Hele tall vises uten desimaler, andre tall med to desimaler.

#### Fargene {#fargene-årstimer}

- <span style="display: inline-block; font-size: 0.8em; line-height: 1.5; padding: 0 0.6em; margin-right: 0.3em; border-radius: 0.9em; border: 1px solid #d9d9d6; background: #f1f1f1; color: #6b7280; white-space: nowrap">55,50 / 56 t</span> **Grå:** Det er timeplanlagt færre timer enn faget skal ha, eller det mangler et tall for hva faget skal ha.
- <span style="display: inline-block; font-size: 0.8em; line-height: 1.5; padding: 0 0.6em; margin-right: 0.3em; border-radius: 0.9em; border: 1px solid #c9e5d1; background: #f1f8f3; color: #4a7c59; white-space: nowrap">141,75 / 140 t</span> **Grønn:** Faget har fått timene sine. Det er timeplanlagt minst så mange timer som faget skal ha, og ikke mer enn 5 % over.
- <span style="display: inline-block; font-size: 0.8em; line-height: 1.5; padding: 0 0.6em; margin-right: 0.3em; border-radius: 0.9em; border: 1px solid #efd6bb; background: #fcf5ed; color: #a3622f; white-space: nowrap">60 / 56 t</span> **Oransje:** Det er timeplanlagt mer enn 5 % over. Skal faget ha 140 timer, går grensen ved 147.

På lærerradene måles fargen mot lærerens egne timer. Hold musepekeren over chipen for å se tallene i klartekst, hvor timene i faget er hentet fra (omfang fra Udir eller årstimer), og eventuelt hvor grensen på 5 % går.

#### Slik brukes chipene
Mens den første uken legges, teller chipen bare timene i den uken. Er fire norsktimer på 45 minutter lagt, viser den _3 / 113 t_. Når uken er kopiert ut skoleåret, viser chipen summen for hele året, og da ser man raskt hvilke fag som har fått for få eller for mange timer. Fridagene i skoleruten treffer ukedagene ulikt, så to fag med like mange uketimer kan ende med ulikt antall klokketimer. I bildet over mangler geografi en halv klokketime fordi begge timene ligger på onsdag, som har færrest skoledager dette skoleåret, mens kroppsøving har fått to timer ekstra og ligger mer enn 5 % over.

Avvikene rettes i de ukene det passer: Øk eller senk timetallet for uken med _Juster timetall_, og legg til eller slett timer. Chipene følger med etter hvert som timer legges til og slettes.

:::tip Merk
Chipen teller alle timene som ligger på timeplanen. Gjøres en skoledag om til fridag etter at timeplanen er lagt, telles timene den dagen fortsatt med i chipen, mens rapporten [_Sum undervisning_](/docs/timeplan_rapporter#sum-undervisning) holder dem utenfor. Rapporten trekker også fra avlyste timer og fradrag som faglæreren fører i løpet av året.
:::

## Kontroll av timeplanen {#kontroll-av-timeplanen}
Rapportene i [_Timeplan > Rapporter_](/docs/timeplan_rapporter) henter data fra det som er timeplanlagt og fra elevenes valg av gruppefag. Alle kan tas ut som PDF, og noen også som regneark. Regneark er best om man vil sortere eller bearbeide resultatet selv. Underveis i arbeidet viser chipene på fag- og lærerradene i _Klasser_ og _Grupper_ om hvert fag får timene sine i skoleåret (se [Årstimer på fag- og lærerradene](#årstimer-på-radene)).

- **Blokktimer klasse** viser dager og timer der noen av klassens elever har gruppefag, med antall elever i parentes (se [Planlegging av neste skoleår](#planlegging-av-neste-skoleår)).
- **Matrise gruppefag** viser hvor mange elever som har valgt hvert par av gruppefag.
- **Sum undervisning** summerer de timeplanlagte timene i klokketimer for hvert fag, og sammenligner med omfanget. _Timer_ er sum timeplanlagte klokketimer, _Avlyst/Fradrag_ er korrigeringer faglæreren gjør i løpet av året, _Sum_ er Timer minus Avlyst og Fradrag, og _Avvik_ er Sum minus Omfang. Rapporten tar hensyn til skoleruten, slik at fri- og planleggingsdager ikke telles med. Delte fag vises samlet til slutt. Under samme fane finnes _Timelister_ for alle lærerne i alle fag i perioden.
- **Timer uten rom** lister fag som mangler rom i noen av de timeplanlagte timene, fra og med denne uken.
- **Timer uten lærer** lister timer i fag som er timeplanlagt uten lærer, fra valgt uke og ut skoleåret.
- **Prøver** gir oversikt over heldagsprøver og alle prøver faglærerne har registrert.
- **Elevkollisjoner** viser dato, tid og fag for alle elever som har tillatte kollisjoner på timeplanen.

:::tip Før timeplanen kopieres
Ta gjerne ut _Timer uten lærer_, _Timer uten rom_ og _Elevkollisjoner_ for uken som skal kopieres. Feil som rettes før kopieringen, slipper man å rette i alle de andre ukene etterpå.
:::

## Kopiering av skolens timeplan {#kopiering-av-skolens-timeplan}
Når timeplanen for både gruppe- og klassefag er ferdig for en uke, kopieres hele skolens timeplan fremover fra [_Timeplan > Kopiering_](/docs/timeplan_kopiering). Velg uken som skal kopieres, og deretter ukene som skal få den samme timeplanen. Det er også mulig å kopiere én dag. Kopieringen kan gjennomføres selv om timeplanen ikke er komplett.

![Timeplan > Kopiering](/img/timeplanlegging_kopiering.png)

_Timeplan > Kopiering: uken som kopieres, og ukene den kopieres til._

Kopieringen erstatter alle timeplanlagte klassefag, gruppefag og vikartimer i ukene det kopieres til. Reservasjoner blir stående, bortsett fra dem som kolliderer med en kopiert time (samme lærer eller rom på samme tid). Med _Kopier reserveringer_ tas også reservasjonene i uken med. Man kan bare kopiere bakover i tid til en uke som ikke har noe timeplanlagt.

:::tip Fravær flyttes til de nye timene
Fravær og elevmeldinger som alt er ført på timer i ukene det kopieres til, flyttes til de kopierte timene på samme tid. Timefravær flyttes til timer i samme fag, og elevmeldinger (for eksempel oppkjøring) til elevens timer på samme tid uansett fag. Det som ikke får noen ny time på samme tid, slettes og logges. Heldagsfravær legges inn på nytt på de kopierte timene. Det er likevel lurt å kopiere før skolestart, eller før fraværet føres i de ukene det gjelder.
:::

_Slett timeplan_ sletter timeplanen for den valgte uken: klassefag, gruppefag, reservasjoner og vikartimer. Timefravær og elevmeldinger på timene i uken slettes også (og logges), mens heldagsfraværet beholdes og føres på timene igjen når uken får ny timeplan. Skal flere uker slettes, kan man kopiere en tom uke til dem.

:::tip Tips
Det er fullt mulig å kopiere en enkelt klasses timeplan fra _Klasser_, eller enkelte gruppefag fra _Grupper_. Kontrollene må da gjøres mot alle timeplaner som alt er lagt, og kopieringen stopper ved lærer- eller romkollisjoner. Når hele skolens timeplan er ferdig for en uke, er _Kopiering_ den enkleste veien.
:::

## Endringer underveis i skoleåret {#endringer-underveis-i-skoleåret}
Det vil alltid være behov for å endre timeplanen underveis. Er det små endringer, for eksempel noen timer en dag fordi en lærer er borte, settes det inn vikar. Ved lengre fravær, permisjon, eller når en lærer slutter, er det naturlig at en annen lærer overtar faget for perioden.

Skal timeplanen justeres, går man rett inn på uken det gjelder og endrer der, før man eventuelt kopierer endringen fremover. Husk at fraværsføringen er knyttet til de timeplanlagte timene: slettes en time, slettes fraværet som er ført på den.

### Vikar
I [_Timeplan > Vikarer_](/docs/timeplan_vikar_i_fag) velger man først uke og læreren som skal ha vikar. Bryteren _Vis bare ansatte med vikarbehov for valgt uke_ begrenser listen. Lærerens timeplan vises med klassefag og gruppefag. Klikk på en time for å få frem lærerne som er ledige i timen. Velg vikar, marker om timen _Utbetales_ eller _Utbetales ikke_, og lagre. Med _Send varsel_ får vikaren en melding i iSkole.

Kan vikaren ta flere timer, holder man Skift-tasten nede og klikker på timene, og trykker deretter _Vikar for N timer_. _Tøm_ fjerner markeringen. Holder man _Delete_ eller _S_ nede og klikker på en time med vikar, slettes vikaren direkte.

![Timeplan > Vikarer](/img/timeplanlegging_vikarer.png)

_Timeplan > Vikarer med lærerens timeplan for uken._

Vikartimen vises straks på timeplanen til klassen, faglæreren, vikaren og elevene, og vikaren kan føre fravær i timen. Timer som ikke utbetales, legges til vikarens ressurs, slik at undertid kan dekkes inn med vikartimer.

### Bytte av lærer i et fag {#bytte-av-lærer-i-fag}
Skal en ny lærer overta et fag for resten av skoleåret, gjøres det fra time- og fagfordelingen:

1. Finn faget i [_Time- og fagfordeling > Klassefag_](/docs/tf_klassefag) eller [_Gruppefag_](/docs/tf_gruppefag), og klikk på blyanten ved uketimene til læreren som slutter.
1. Kryss av for ukene den nye læreren overtar.
1. Velg den nye læreren i listen _Lærer_, og trykk _Bytt lærer for valgte uker_.
1. Juster årstimer og ressurs for begge lærerne (blyanten foran navnet), slik at summen stemmer med fagets. Flytt eventuelt fagansvaret til den nye læreren.

Ikke legg til den nye læreren i faget først. Listen viser bare lærere som ikke allerede står i faget, og læreren legges til i faget når byttet gjennomføres. Ikke slett læreren som slutter. Da fjernes læreren fra alle fagets timer i hele skoleåret, også ukene som er gått.

iSkole kontrollerer om den nye læreren kan overta. Er det mulig, gjennomføres byttet. Hvis ikke, vises kollisjonene som hindrer det, og ingen av ukene byttes. Den nye læreren legges til i faget med samme årstimer og ressurs som den forrige, og får uketimene som var timeplanlagt for den forrige. Uketimene til den forrige settes til 0 i de valgte ukene.

Enkeltuker kan også endres direkte i _Klasser_ og _Grupper_, med _Legg på fagets timer_ og _Fjern_ på lærerlinjene.

### Fravær og endringer i timeplanen
Fraværet føres på de timeplanlagte timene. Det har noen konsekvenser:

- Endres tiden eller rommet på en time, følger fraværet med.
- Slettes en time, slettes fraværet som er ført på den. iSkole varsler før timer med fravær slettes.
- Ved kopiering flyttes fravær i ukene det kopieres til, til de nye timene på samme tid (se [Kopiering av skolens timeplan](#kopiering-av-skolens-timeplan)).
- Har en elev fravær for hele dagen, får eleven automatisk fravær også i timer som legges inn den dagen i ettertid.
- Fravær kan føres frem i tid, for eksempel når eleven har dokumentert at det blir fravær. Det er derfor lurt å legge timeplanen så langt frem som mulig, og å gjøre store endringer før fraværet føres.

## Timeplanen for brukerne {#timeplanen-for-brukerne}
Når timeplanen er lagt og gjort synlig, finner de ansatte den under [_Mine sider > Timeplan_](/docs/ms_timeplan):

- **Min timeplan** viser egne timer med fag og rom. Vikartimer er gule og reservasjoner oransje. Timeplanen kan lastes ned som PDF, eksporteres til en kalender, eller abonneres på med en iCal-lenke.
- **Lærertimeplan** viser timeplanen til alle lærere ved skolen.
- **Elevtimeplan** viser timeplanen til en elev, med eventuelt fravær markert i farger.
- **Klassetimeplan** viser klassefagene i blått og gruppefag med elever fra klassen i grønt.
- **Romtimeplan** viser rommenes timeplan og lar ansatte med tilgang reservere rom.

Elevene og de foresatte ser elevens timeplan i [elevportalen](/docs/elev) og [foreldreportalen](/docs/forelder). Er timeplanen for skoleåret ikke gjort synlig ennå, vises datoen den blir synlig fra.

## Etterord
Timeplanen er skolens viktigste plan. Den bestemmer hvor lærere og elever skal være, den er grunnlaget for fraværsføringen, og den dokumenterer undervisningen skolen har gitt. Veiledningen har vist hvordan iSkole hjelper timeplanleggeren: grunnlagsdataene og time- og fagfordelingen gir rammene, blokkene og tidskjemaene gir struktur, og kollisjonskontrollen sørger for at ingen lærer eller rom får to aktiviteter samtidig.

Kort oppsummert:

1. Få grunnlagsdataene, time- og fagfordelingen og elevenes gruppefag på plass (se [Før timeplanarbeidet starter](#før-timeplanarbeidet-starter)).
1. Legg timer, reservasjoner og blokker (se [Timer](#timer), [Reservering av lærere og rom](#reservering-av-lærere-og-rom) og [Blokk](#blokk)).
1. Timeplanlegg gruppefagene, deretter klassefagene, i skoleårets første uke (se [Timeplanlegge gruppefag](#timeplanlegge-gruppefag) og [Timeplanlegge klassefag](#timeplanlegge-klassefag)).
1. Kontroller med rapportene, og kopier uken fremover (se [Kontroll av timeplanen](#kontroll-av-timeplanen) og [Kopiering av skolens timeplan](#kopiering-av-skolens-timeplan)).
1. Gjør timeplanen synlig, og hold den oppdatert med vikarer og lærerbytter gjennom året (se [Endringer underveis i skoleåret](#endringer-underveis-i-skoleåret)).

Brukerveiledningen for hvert enkelt menyvalg finner du i menyen til venstre. Der finnes også de siste endringene i skjermbildene for timeplanlegging.
