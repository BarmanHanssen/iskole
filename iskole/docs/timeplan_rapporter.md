---
id: timeplan_rapporter
title: Rapporter
sidebar_label: Rapporter
---
 
Rapportene som kan tas ut henter data hovedsakelig fra det som er lagt inn via menyvalgene fra _Timeplan_, samt det som er registrert som elevenes valg av gruppefag.

De fleste rapportene kan tas ut både som PDF og som regneark. _Blokktimer klasse_ og _Matrise gruppefag_ finnes bare som PDF, og _Elevkollisjoner_ bare som regneark. Regneark er det beste valget hvis du vil bearbeide resultatet, for eksempel sortere innholdet selv.

Rapportene gjelder skoleåret som er valgt i nedtrekkslisten øverst i skjermbildet. Hver rapport har sin egen fane. Gjør utvalget i fanen, og klikk _Vis rapport_ med PDF- eller regnearkikonet. Rapporten åpnes i en ny fane i nettleseren.

## Blokktimer klasse
![Fanen Blokktimer klasse](/img/tp_rapporter_blokktimer.png 'Fanen Blokktimer klasse med valg av uke')

Rapporten viser dager og timer hvor noen av klassens elever har undervisning i gruppefag. Velg uke i nedtrekkslisten _Uke_ og klikk _Vis rapport_. Rapporten gjelder den valgte uken.

![Rapporten Blokktimer for klasser](/img/tp_rapporter_blokktimer_rapport.png 'Rapporten Blokktimer for klasser, med en linje per dag for hver klasse')

Rapporten har en linje per dag for hver klasse. Tallet i parentes viser hvor mange av klassens elever som har gruppefag i timen. Elever fra andre klasser er ikke regnet med. Datagrunnlaget er elevenes gruppefag (se _Elevadmin > Fag_) og gruppefagene som er timeplanlagt (se _Timeplan > Grupper_).

Rapporten viser ikke om det er ett eller flere gruppefag som inngår. Eksempel: Elevene i klassen er delt i matematikk (praktisk/teoretisk). Undervises gruppene parallelt i en time, viser tallet summen av elevene, uten at det går frem at det er to grupper.
Klassens timeplan (se _Mine sider > Timeplan > Klassetimeplan_) viser hvilke grupper som inngår i hver av timene.

## Matrise gruppefag {#matrise-gruppefag}
Vi kan her få oversikt over alle gruppefag med elever som har valgt faget. Og hvilke andre gruppefag hver av disse elevene også har valgt. 

Slik gjør du det:

1. Velg ett eller flere klassetrinn i _Velg klassetrinn_. Klassetrinnet er utdanningsprogram og trinn, for eksempel _ST1_. _Velg alle_ tar med alle klassetrinnene, _Fjern alle_ tømmer utvalget.
1. Klikk _Forhåndsvisning_. Matrisen vises i skjermbildet.
1. Klikk _Vis rapport_ for å få matrisen som PDF (_Konfliktmatrise for gruppefag_). PDF-filen lastes ned.

![Matrise gruppefag](/img/tp_rapporter_matrise.png 'Matrise gruppefag med elevene i ST2: SP2 1')

Tallet på diagonalen viser hvor mange elever som har valgt faget. Tallet der en rad og en kolonne krysser hverandre, viser hvor mange elever som har valgt begge fagene. Klikk på et tall for å få navnene på elevene i et eget vindu. Holder du musepekeren over et tall en liten stund, vises navnene også i en boble.

Merk at fagene med tallene markeres både vannrett og loddrett. 

Felt uten tall betyr at ingen elever går i begge grupper. Det betyr at disse gruppene kan timeplanlegges samtidig uten at noen av elevene får kollisjon på sin timeplan av den grunn. Men da vil timeplan for elevene i disse klasser bli utvidet...

## Sum undervisning {#sum-undervisning}

Under _Tidsrom_ angis perioden rapportene gjelder. Som standard er det hele skoleåret (1. august til 31. juli). Fanen har tre rapporter:

- _Vis rapport for fag_: timer til undervisning ifølge læreplanene, og hvor mange timer som er timeplanlagt i hvert fag. Beskrevet under.
- _Vis rapport for elever_: summerer undervisningen for hver elev i hvert av fagene eleven har.
- _Timelister_: timelister for alle lærerne i alle fag i perioden.

For de to første må du velge ett eller flere utdanningsprogram i _Velg utdanningsprogram_ (eller klikke _Velg alle_). Bare utdanningsprogram som har timeplanlagte timer i skoleåret står i listen.

![Sum undervisning](/img/tp_rapporter_sum_undervisning.png 'Fanen Sum undervisning')

Rapporten for fag summerer timene som er timeplanlagt fra _Grupper_ og _Klasser_ under menyvalget _Timeplan_. Timene telles opp uavhengig av om faget har elever eller lærer. Fag uten timeplanlagte timer i tidsrommet kommer ikke med.

![Rapporten for fag](/img/tp_rapporter_sum_fag.png 'Rapporten for fag i Sum undervisning')

I eksempelet står gruppen _ST1: TY1 2_ med 0 elever, men med timer på timeplanen. Det kan tyde på at elevene ikke er lagt inn i gruppen, eller at gruppen ikke er satt i gang og bør fjernes.

Alle timetallene er i klokketimer.

- **_Elever_** er antall elever i faget.
- **_Omfang_** er gitt via fagkoden. Fag med fagkode 999999 skal ikke være med på kompetansebevis eller vitnemål og har omfang 0.
- **_Timeplan_** er sum timeplanlagte klokketimer i tidsrommet.
- **_Avlyst_** og **_Fradrag_** er korrigeringer faglæreren gjør i løpet av skoleåret.
- **_Sum_** er _Timeplan_ minus _Avlyst_ og _Fradrag_.
- **_Avvik_** er _Sum_ minus _Omfang_. Et negativt tall betyr at faget har færre timer enn omfanget tilsier.

Komponentfag står med lysegrønn bakgrunn. De har fagkode 999999 og omfang 0, så hele summen står som avvik. Eieren har hele omfanget, men bare en del av timene. Se derfor eieren og komponentene samlet når du vurderer avviket.

Dersom noen fag er delt (altså har komponenter), vises en oversikt helt til slutt, etter linjen med totalsummene. Totalsummene er avrundet til hele timer.

![Fag med komponenter](/img/tp_rapporter_sum_komponenter.png 'Slutten av rapporten, med totalsummer og oversikten Fag med komponenter')

Eieren av faget har offisiell fagkode, og komponentene har fagkode 999999. Se [Fag med flere komponenter](/docs/gd_fag#fag-med-flere-komponenter) for nærmere forklaring.

## Timeplanlagte timer uten rom
Fanen heter _Timer uten rom_. Rapporten lister opp fagene som har timeplanlagte timer uten rom, og hvilke uker det gjelder. Bare timer fra og med i dag er med. Uker som er passert, vises ikke.

![Timeplanlagte timer uten rom](/img/tp_rapporter_uten_rom.png 'Rapporten Timeplanlagte timer uten rom')

## Timeplanlagte timer uten lærer
Fanen heter _Timer uten lærer_. Rapporten lister opp fagene som har timeplanlagte timer uten lærer, og hvilke uker det gjelder. Også her er bare timer fra og med i dag med.

![Timeplanlagte timer uten lærer](/img/tp_rapporter_uten_laerer.png 'Rapporten Timeplanlagte timer uten lærer')

I eksempelet er rapporten tatt ut i uke 42. Gruppen _ST1: TY1 2_ mangler lærer i alle ukene frem til jul, mens _ST1B NAT_ mangler lærer i tre uker.

Merk at de to rapportene bare gir mening i inneværende skoleår. I et tidligere skoleår er alle timene passert, og rapportene blir tomme.

## Prøver
Her fås oversikt over alle prøver som er registrert, forutsatt at publiseringsdatoen ikke setter stopp for visningen.
Det er faglærer som registrerer prøver i sine fag. Faglærer får oversikt over prøver i sine fag fra _Mine sider > Vurderinger_.

Velg ett eller flere utdanningsprogram i _Velg utdanningsprogram_ (eller _Velg alle_), og velg _Sortering_: _Fagkode, dato_ eller _Dato, fagkode_. Velg deretter rapport.

![Prøver](/img/tp_rapporter_prover.png 'Fanen Prøver')

#### Heldagsprøver
Her fås prøver som er lagt inn med varighet på en dag, eller mer.

#### Prøveoversikt
Her fås alle prøver som er registrert, også heldagsprøver.

## Elevkollisjoner {#elevkollisjoner}
I utgangspunktet skal timeplanen legges slik at det ikke forekommer kollisjoner på en elevs timeplan.
Det er imidlertid åpnet for å kunne timeplanlegge med kollisjoner på elevens timeplan. Det er timeplanlegger som eventuelt kan godkjenne en kollisjon. Rapporten viser dato og tid og hvilke fag på elevens timeplan som er timeplanlagt på samme tid. Dersom kollisjon må det avtales med eleven hvilket fag som skal følges.

Velg ett utdanningsprogram i _Velg utdanningsprogram_. Klikk _Forhåndsvisning_ for å se kollisjonene i skjermbildet: klasse, elevens navn, dato og de to fagene (med klokkeslett) som går samtidig. Antallet kollisjoner står i overskriften. _Last ned rapport_ gir den samme listen som regneark.

![Elevkollisjoner](/img/tp_rapporter_elevkollisjoner.png 'Elevkollisjoner i LA')
