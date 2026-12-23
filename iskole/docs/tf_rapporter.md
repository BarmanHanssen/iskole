---
id: tf_rapporter
title: Rapporter
sidebar_label: Rapporter
---

Alle rapportene gjelder skoleåret som er valgt øverst på siden. _Vis rapport_ med PDF-ikon gir PDF, og med Excel-ikon gir den regneark. Rapporten åpnes i en ny fane.

## Stillingsoversikt

![Stillingsoversikt](/img/tf_rapporter_stillingsoversikt.png 'Stillingsoversikt med to ansatte markert')

Marker de ansatte rapporten skal gjelde, i tabellen (avkrysningsboksen i overskriftsraden markerer alle), og klikk _Vis rapport_. Tabellen viser de samme tallene som [Stillingsstørrelser](/docs/tf_stillingsstorrelser).

_Beskjeftigelse %_ er summen av undervisningsressurs og andre ressurser. Ressurs for eventuelle vikartimer tas ikke med i denne rapporten.
Den enkelte lærer får frem sin stillingsoversikt fra [Mine sider > Timeplan > Min timeplan](/docs/ms_timeplan#stillingsoversikt), fanen _Stillingsoversikt_.

## Kontaktlærer
Rapporten viser kontaktlærerne ved skolen og ressursen de får som kontaktlærer. Du kan ta den ut som PDF eller regneark.

![Rapporten for kontaktlærere](/img/tf_rapporter_kontaktlaerer.png 'Rapporten Klassers kontaktlærere med kontaktlærerressurs')

Rapporten har én linje for hver kontaktlærer. _Klasse_ viser klassen eller klassene kontaktelevene går i, og _Ant. elever_ hvor mange kontaktelever læreren har. Har en klasse flere kontaktlærere, står klassen på flere linjer. Elever som har sluttet, telles ikke med.

_Ressurs_ er kontaktlærerressursen i prosent. Den beregnes slik:

Ressurs = konstantledd + tillegg per elev × antall kontaktelever

Konstantleddet og tillegget per elev setter du under [Grunnlagsdata > Kontaktlærer](/docs/gd_ressurs_kontaktlaerer). Elevene knyttes til kontaktlærer under [Elevadmin > Kontaktlærer](/docs/ea_kontaktlaerer).

Skolen kan også legge kontaktlærerressurs direkte på den enkelte lærer som en annen ressurs. Den ressursen kommer ikke med her, men i rapporten _Andre ressurser_.

## Andre ressurser
Rapporten viser ressursene de ansatte har fått utenom undervisning, for eksempel for rektor og inspektør. Kontaktlærerressursen som er beregnet ut fra antall kontaktelever, kommer også med her, på en egen linje for hver kontaktlærer. Ressursene registreres under [Andre ressurser](/docs/tf_andre_ressurser).

## Fagoversikt
Rapporten viser fagansvarlig lærer i hvert fag. Alle klasse- og gruppefag med fagkode forskjellig fra 999999 listes her ut på et regneark. Utlistingen er sortert på fag. Rapporten finnes bare som regneark, så du kan selv sortere på valgfri kolonne.

## Undervisningsressurser

![Undervisningsressurser](/img/tf_rapporter_undervisningsressurser.png 'Rapportene for klassefag, gruppefag og vikartimer')

### Klassefag/Gruppefag
Rapportene viser alle fagene som er oppført under menyvalgene _Klassefag_ og _Gruppefag_, med lærerne i hvert fag. De sammenligner timene som er planlagt, med timene som faktisk står på timeplanen.

Hvert fag har en linje med faget, fagkoden og fagnavnet, og under den en linje for hver lærer. Fag med fagkode 999999 står uten fagkode. Det kan være fag uten offisiell fagkode, eller fag som er komponent til et fag med offisiell fagkode.

_Klassefag_ kan tas ut som PDF eller regneark. _Gruppefag_ gir PDF: velg ett eller flere trinn i _Velg klassetrinn_ og klikk _Vis rapport_, eller klikk _Vis rapport: Alle klassetrinn_.

![Rapporten for klassefag](/img/tf_rapporter_klassefag.png 'Rapporten for klassefag, med en linje for faget og en linje for hver lærer')

##### Timetall
Alle timetallene er i klokketimer.

- _Planlagt_ er på faglinjen fagets omfang, som er bestemt av fagkoden. På lærerlinjen er det årstimene læreren har fått i faget.
- _Gitt_ er timene som er timeplanlagt på årets timeplan.
- _Avvik_ er _Gitt_ minus _Planlagt_. Et negativt tall betyr at det er timeplanlagt færre timer enn planlagt. Et positivt tall betyr at det er timeplanlagt flere.

##### Ressurs
Ressursen er oppgitt i prosent av full stilling.

- _Gitt_ er ressursen læreren har fått tildelt i faget, altså årstimene i forhold til årsrammen for faget.
- _Undervist_ er beregnet på samme måte, men ut fra timene som er timeplanlagt.

_Elever_ er antall elever i faget.

### Vikartimer
Rapportene samler inn data i det oppgitte tidsrommet.
Tidsrom spesifiseres ved å angi _Fradato_ og _Tildato_. Når du åpner siden, står forrige måned der (i august: august).
Registrering av vikartimer gjøres fra _Timeplan > Vikarer_.

### Oppgjørsskjema
Genererer oppgjørsskjema for valgte vikarer i perioden. _Velg vikar_ viser vikarene som har vikartimer i tidsrommet, med antall timer i parentes. Velg én eller flere og klikk _Vis rapport_, eller klikk _Vis rapport: Alle vikarer_. Rapporten er en PDF.

### Vikaroversikt
Gir oversikt over vikarbruk ved skolen i det gitte tidsrommet. Velg _Sortering_ (_Vikar for_ eller _Vikar_), og velg _Vis detaljert rapport_ eller _Vis summert rapport_, som PDF eller regneark.
