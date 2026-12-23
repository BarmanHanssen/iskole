---
id: ut_bibliotek
title: Bibliotek
sidebar_label: Bibliotek
---
For å kunne administrere biblioteksystemet må man være **Bibliotekar**, se _Mine sider > Tilgang > Brukergrupper_.

Registrering av bøker kan gjøres raskt og effektivt, og det samme gjelder utlån og innleveringer. Har man en strekkodeleser vil det spare brukeren for å taste inn kodene som benyttes. Skjermbildet «Bibliotek» består av fire arkfaner:

- Bokregister
- Utlån
- Innlevering
- Purring

### Bokregister

I dette skjermbildet kan man registrere nye bøker, søke opp registrerte bøker
og eksemplarer og redigere disse. I tillegg gir bokregisteret oversikt over alle
bøker og utlån.

#### Legge til bøker

Bokregisteret er designet for at man effektivt skal kunne registrere nye bøker.
For å registrere en ny bok gjøres følgende:
1. Klikk på «Legg til tittel».
2. Skann boken eller skriv inn ISBN-nummer og trykk Søk. iSkole gjør et
oppslag mot Alma biblioteksystem hos Bibsys (https://sikt.no/tjenester/alma-biblioteksystem).
3. Hvis boken finnes i Alma, fylles informasjonen om boken automatisk inn. Om ønskelig kan teksten endres. Hvis boken ikke finnes i Alma, må feltene fylles inn manuelt.
4. Oppgi antall eksemplarer av boken og trykk på knappen «Lagre».
5. Skriv ut merkelapper og klistre dem på bøkene. Se avsnitt Utskrift av merkelapper lenger ned i teksten.

Etter at data er lest fra Alma, eller man har fylt inn informasjonen selv, gjenstår det å fylle inn antall eksemplarer man ønsker å legge inn i 

![bilde](/img/utl_bibliotek_bokregister_legg_til_boktittel_2.png)

#### Søk etter en bok
Etter hvert som det blir mange bøker, kan det være nyttig å bruke søkefunksjonen
for å finne boktittelen man er ute etter.
1. Sett markøren i tekstfeltet over knapperaden over tabellen.
2. Skann ISBN-nummeret eller skriv inn nummeret og trykk på entertasten.

![bilde](/img/utl_bibliotek_bokregister_sok_etter_boktittel.png)

#### Endre bokinformasjon
1. Finn boken i tabellen og trykk på knappen «Endre».
2. Et nytt vindu vises og lar deg endre bokinformasjonen.

#### Legg til nye eksemplarer
Hvis man har fått nye eksemplarer av en bok man allerede har registrert, så kan man raskt legge dem inn ved først å søke opp boktittelen og markere den i listen, og deretter trykke på knappen «Legg til eksemplarer» . I dialogen som kommer frem blir man bedt om å oppgi det hvor mange nye eksemplarer man har. Skriv inn antallet og trykk på «Lagre».

#### Merknad på et eksemplar
Man kan skrive en merknad på hvert enkelt eksemplar, for eksempel «Forside mangler» eller «Litt vannskadet». Da er skader som var der fra før notert, og låneren får ikke skylden for dem når boken leveres inn.

1. Velg boken i den øverste tabellen.
2. Kryss av for eksemplaret i tabellen _Eksemplarer_ og trykk på knappen «Endre» over tabellen.
3. Skriv merknaden og trykk på «Lagre». Merknaden kan ha inntil 250 tegn.

Merknaden vises i kolonnen _Merknad_ i tabellen _Eksemplarer_, og den kommer med når man laster ned eksemplarene som Excel eller CSV med knappen «Eksporter». Den vises også når boken leveres inn, se avsnittet [Innlevering](#innlevering).

Krysser man av for flere eksemplarer før man trykker på «Endre», får alle den samme merknaden. Har eksemplarene ulike merknader fra før, er feltet tomt når vinduet åpnes, og merknadene blir erstattet når man lagrer.

For å fjerne en merknad lar man feltet stå tomt og trykker på «Lagre».

#### Utskrift av merkelapper
Det er to måter å produsere merkelapper på, enten utskrift på en vanlig skriver som har ark med klistrelapper i format 3x8, eller utskrift på en etikettskriver.

##### Utskrift på en vanlig skriver
Velg boken i den øverste tabellen og trykk på knappen «Merkelapper (3x8)». Sørg for å ha A4-ark med klistrelapper i skriveren. Utskriften inneholder merkelappene for alle de registrerte eksemplarene av boken.

##### Utskrift på en etikettskriver
Man kan velge om man vil skrive ut alle klistrelappene, eller enkeltvis. For å skrive ut alle velger man boken i tabellen _Titler_ og trykker på knappen «Etikett 29x90mm». Ønsker man kun å skrive ut én, så kan man velge hvilket eksemplar man vil skrive ut for ved å markere det i tabellen _Eksemplarer_ og så trykke på knappen «Etikett 29x90mm» over tabellen. Man må huske å velge etikettskriveren, og hvis den ikke er stillt inn på 29x90mm, må man gjøre det før man sender etikettene til skriveren. Det holder vanligvis å gjøre denne innstillingen én gang. 

Skjermbildene under viser innstillingene for en vanlig etikettskriver.
![bilde](/img/utl_bibliotek_skriverinnstillinger_1.jpeg)
![bilde](/img/utl_bibliotek_skriverinnstillinger_2.jpeg)


### Utlån
Bøker kan lånes ut til både elever og ansatte. Hvis elev- eller ansattbevis med strekkode er skrevet ut fra iSkole, kan disse benyttes for å søke opp låntageren. Ellers kan man søke ved å skrive inn deler av fornavnet eller etternavnet. 

1. Sett markøren i søkefeltet øverst på siden.
2. Skann strekkoden på skole-/ansattbevis. Bilde og informasjon om personen vises.
3. Trykk på knappen «Registrer utlån» — et vindu for å registrere utlån dukker opp.
4. Ulån av bøker blir automatisk registrert ved skanning av etiketten, skrevet ut fra iSkole og klistret på boken. Hvis man ønsker å registrere en innleveringsdato eller en merknad, må denne fylles inn før boken skannes.
5. Sett markøren i feltet _Bokeksemplar_ og skann etiketten. (Alternativt tast inn nummeret og trykk på entertasten.) 
6. Boken legges til med oppgitt innleveringsdato og eventuell merknad og en bekreftelse vises nedenfor. Boken vil bli lagt til listen _Historikk_ for [låntagerens navn].
7. Punkt 5 kan gjentas.

![bilde](/img/utl_bibliotek_utlaan_finn_person.png)

![bilde](/img/utl_bibliotek_utlaan_registrere.png)

:::info Merk:
Hvis markøren står i feltet _Bokeksemplar_ og man skanner et skole-/ansattbevis så endres automatisk personen. Man kan da fortsette å skanne bøker til utlån.
:::

Siden man i denne arkfanen kan se alle bøkene en person har registrert lånt, er det også mulig å gjøre en innlevering herfra uten å skanne strekkoden
på boken.

![bilde](/img/utl_bibliotek_utlaan_endre_utlaan.png)

### Innlevering

1. Velg arkfanen Innlevering.
2. Kryss av Automatisk innlevering ved skanning om man ønsker det.
3. Sett markøren i tekstfeltet Eksemplar# og skann boken. Alternativt skriv inn eksemplarnummeret fra etiketten og trykk på entertasten.
4. Informasjon om boken og hvem den er utlånt til vil vises. Boken blir registrert som innlevert om man har valgt automatisk innlevering i punkt 2.

![bilde](/img/utl_bibliotek_innlevering_bokiformasjon.png)

Har eksemplaret en merknad, står den uthevet nederst i feltet _Eksemplar_. Da ser man hvilke skader som var notert på boken før den ble lånt ut, se avsnittet [Merknad på et eksemplar](#merknad-på-et-eksemplar). Merknaden i feltet _Utlånt til_ gjelder selve utlånet, og er den man skrev da boken ble lånt ut.

En bok som allerede er levert inn, blir ikke levert inn på nytt, selv om automatisk innlevering er valgt. Da vises i stedet hvem som lånte boken sist, og når den ble levert.

#### Informasjon om en bok
1. Gå til fanen Innlevering
2. La krysset Automatisk innlevering ved skanning være umarkert
3. Sett markøren i feltet Eksemplar# og skann boken. Alternativt skriv inn eksemplarnummeret fra etiketten og trykk på entertasten
4. Informasjon om boken og hvem som eventuelt har lånt den vil vises

#### Utvide lånetiden
Følg beskrivelsen i forrige punkt. Trykk så på knappen Endre. Avtalt innlevering og merknad kan da endres. Man kan også velge å manuelt innlevere
boken ved å klikke på knappen Innlever.

### Purring
I arkfanen _Purring_ personer som har lånt bøker og ikke levert dem tilbake til avtalt dato. 

![bilde](/img/utl_bibliotek_purring_oversikt.png)

Man kan sende en påminnelse ved å krysse av for den boken man vil sende ut påminnelse for, og så trykke på knappen «Send påminnelse til valgte...». Man får da vist en dialog og hvis skolen har bestemt at man også skal kunne sende påminnelser via sms, så vil det komme til syne en avkrysningsboks for det.

![bilde](/img/utl_bibliotek_purring_send.png)
