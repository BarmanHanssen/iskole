---
id: p_ansatt
title: Ansatt
sidebar_label: Ansatt
---
Fra _Personal > Ansatt_ registrerer og vedlikeholder du de ansatte ved skolen. Her ligger personopplysningene, ansettelsen og lønnsplasseringen, undervisningsfagene, fravær, permisjoner, personalmappen og budsjettkodene. Menyvalget er for dem som har tilgang til personaldelen av iSkole.

## Finn en ansatt {#finn-en-ansatt}

Skjermbildet åpner med listen over de ansatte ved skolen, sortert på etternavn. Kolonnen _Brukernavn_ viser kortnavnet.

![Ansattlisten med søkefelt, avkrysningen Inkluder sluttede og knappen Legg til ny ansatt](/img/p_ansatt_liste.png 'Ansattlisten')

- Skriv i søkefeltet for å korte ned listen. Søket treffer på etternavn, fornavn, kortnavn, e-postadresse og mobilnummer.
- Kryss av _Inkluder sluttede_ for å få med ansatte der sluttdatoen er passert.
- Klikk på en kolonnetittel for å sortere listen.
- Klikk på en rad for å åpne den ansatte. Pilen øverst til venstre på den ansatte tar deg tilbake til listen.

## Legg til ny ansatt {#ny-ansatt}

Klikk _Legg til ny ansatt..._ over listen.

![Dialogen Opprett ny ansatt, fylt ut for en ny ansatt](/img/p_ansatt_ny.png 'Opprett ny ansatt')

Alle feltene må fylles ut.

- _Brukernavn(kort)_: kortnavnet til den ansatte, inntil fem tegn. Det brukes blant annet på timeplanen, og skrives med store bokstaver. Kortnavnet må være unikt ved skolen. Er det opptatt, får du beskjed om hvem som har det.
- _Fødselsdato (dd.mm.åååå)_: skriv årstallet med fire siffer.
- _Type fødselsnr_: _Norsk fødselsnr/D-nummer, elleve siffer_ er forhåndsvalgt. De andre valgene er _Svensk fødselsnr_, _Spansk fødselsnr (DNI)_ og _Midlertidig fødselsnr_. Bruk _Midlertidig fødselsnr_ bare når personen ikke har fått fødselsnummer ennå, og legg inn det riktige nummeret så snart det er klart.
- _Fødselsnr_: iSkole kontrollerer at nummeret er gyldig for typen du har valgt.
- _Fornavn_ og _Etternavn_: feltene er låst til fødselsdatoen og et fødselsnummer på minst elleve tegn er skrevet inn.

:::info Merk
Når fødselsdatoen og fødselsnummeret er skrevet inn, sjekker iSkole om personen er registrert fra før. Har personen vært elev eller ansatt ved en skole som bruker iSkole, fylles for- og etternavn ut automatisk. Finnes ikke personen, åpnes feltene slik at du kan skrive inn navnet.
:::

Klikk _Lagre_. Den nye ansatte åpnes med en gang, slik at du kan fylle ut resten. Legg minst inn _E-post arbeid_ og _Mobil_ på personkortet, og kontroller _Startdato_, _Prosent_ og _Pedagogisk ansatt_ i fanen _Ansettelse_. Hvordan de ansatte logger inn, står under [_Personal > Brukernavn_](/docs/p_brukernavn).

## Personkortet {#personkortet}

Øverst på den ansatte står personkortet med navn, bilde og merkelappen _Pedagogisk ansatt_ eller _Merkantilt ansatt_. Hører den ansatte til en avdeling, står den også her. Under følger fire kolonner: _Personalia_, _Kontaktopplysninger_, _Pårørende_ og _Diverse_. Nederst ligger fanene.

![Personkortet til en ansatt med de fire kolonnene, og fanen Ansettelse under](/img/p_ansatt_personkort.png 'Personkortet og fanen Ansettelse')

Personkortet og hver fane lagres for seg.

### Rediger personopplysningene {#rediger}

Klikk _Rediger_ på personkortet. Feltene åpnes på grønn bakgrunn. Klikk _Lagre_ når du er ferdig, eller _Avbryt_ for å forkaste endringene.

![Personkortet i redigering, med feltene på grønn bakgrunn](/img/p_ansatt_rediger.png 'Personkortet i redigering')

- **Personalia**: _Fornavn_, _Etternavn_, _Fødselsdato_, _Fødselsnr_ og _Brukernavn(kort)_ må være fylt ut. Kortnavnet kan endres så lenge det nye er ledig ved skolen. _Brukernavn_ er navnet den ansatte har i skolens Feide-løsning, se [_Personal > Brukernavn_](/docs/p_brukernavn). Brukernavnet må være unikt. Er det opptatt, lagres alt det andre, og du får beskjed. _Ansattnr_ deles ut av iSkole og kan ikke endres.
- **Kontaktopplysninger**: Når du skriver inn _Postnr_, henter iSkole poststedet. E-postadressene kontrolleres for gyldig format. Vi anbefaler at du minst fyller ut _E-post arbeid_ og _Mobil_.
- **Pårørende**: navn, adresse og telefon til den ansattes pårørende. Også her hentes poststedet fra postnummeret.
- **Diverse**:
  - _Inngår i eksport til evt. læringsplattform og Feide_: krysses av når den ansatte skal være med i eksporten til Feide og en eventuell læringsplattform.
  - _Inngår på jubileumslisten_: Ta bort krysset hvis den ansatte ikke ønsker å stå på jubileumslisten under [_Personal > Rapporter_](/docs/p_rapporter).
  - _Velg avdeling_: avdelingene den ansatte hører til. Du kan velge flere. Listen viser avdelingskode, navn og avdelingsleder.
  - _Velg forening_: fagforeningen den ansatte er medlem av.

Vil du bytte bilde, klikker du _Endre profilbilde_ eller slipper en bildefil (JPEG eller PNG) i feltet. Bildet lastes opp når du klikker _Lagre_. Skal mange bilder inn samtidig, bruker du [_Personal > Foto_](/docs/ms_foto).

### Slett en ansatt {#slett}

Klikk _Slett..._ på personkortet og bekreft. En ansatt som har satt spor i iSkole, kan ikke slettes. Det gjelder blant annet ansatte som har satt karakterer, ført fravær, vært kontaktlærer, hatt eller vært ansvarlig for klassefag eller gruppefag, arbeidet med IOP eller behandlet egenmeldinger, og ansatte som er ansvarlig for en gruppe eller avdeling. Da får du beskjed om grunnen. Sett i stedet _Sluttdato_ i fanen _Ansettelse_.

## Fanene på den ansatte {#fanene}

| Fane | Innhold |
| --- | --- |
| [_Ansettelse_](#ansettelse-og-ansiennitet) | Start- og sluttdato, stillingsprosent, stilling og lønnsplassering. |
| [_Undervisningsfag_](#undervisningsfag) | Fagkodene den ansatte kan undervise i. |
| [_Fravær_](#fravaer) | Fraværet til den ansatte i inneværende skoleår. |
| [_Permisjon_](#permisjon) | Permisjonssøknader og behandlingen av dem. |
| [_Mappe_](#mappe) | Personalmappen med dokumenter om den ansatte. |
| [_Merknad_](#merknad) | Et fritekstfelt. |
| [_Budsjettkoder_](#budsjettkoder) | Fordelingen av stillingen på budsjettkoder. |

## Ansettelse {#ansettelse-og-ansiennitet}

Fanen viser ansettelsen, stillingen og lønnsplasseringen i fire kolonner. Klikk _Rediger_ for å endre, og _Lagre_ når du er ferdig.

![Fanen Ansettelse i redigering, med de fire kolonnene Ansettelse, Stilling, Funksjonstillegg og Lønnsplassering](/img/p_ansatt_ansettelse_rediger.png 'Fanen Ansettelse i redigering')

### Ansettelse {#ansettelse-felt}

- _Startdato_: første dag i stillingen. Feltet må fylles ut. En ny ansatt får dagens dato, så rett den om nødvendig.
- _Sluttdato_: kan stå tom. Når datoen er passert, mister den ansatte tilgangen til iSkole, og vises bare i ansattlisten når _Inkluder sluttede_ er krysset av.
- _Prosent_: stillingsstørrelsen i hele prosent, fra 0 til 100.
- _Pedagogisk ansatt_: krysses av når den ansatte skal kunne settes på fag i time- og fagfordelingen.
- _Lønnsansiennitet fra dato_: datoen lønnsansienniteten regnes fra.
- _Permisjon_: vises bare når den ansatte har en permisjon som gjelder i dag. Opplysningen hentes fra fanen _Permisjon_ og kan ikke endres her.

### Stilling {#stilling}

_Stillingskode_, _Tilsettingskode_, _Utdanningskode_ og _Hjemmel_ velges fra faste lister. Stillingskodene og tilsettingskodene finner du under [_Personal > Oppslagsdata_](/docs/p_oppslagsdata).

### Funksjonstillegg (kr/år) {#funksjonstillegg}

_Rådgiver_, _Samlingsstyrer_ og _Systemansvar IKT_ er årsbeløp i kroner. Tilleggene lagres for skoleåret som er valgt øverst i skjermbildet.

### Lønnsplassering (kr/år) {#lonnsplassering}

- _Grunnlønn_: For pedagogisk ansatte med en stillingskode som følger lønnstabellen, for eksempel adjunkt og lektor, regner iSkole ut grunnlønnen. Den hentes fra den nyeste lønnstabellen under [_Personal > Oppslagsdata_](/docs/p_oppslagsdata), etter stillingskoden og _Lønnsansiennitet fra dato_. Feltet er låst når _Pedagogisk ansatt_ er krysset av. For andre ansatte skriver du inn beløpet.
- _Personlig tillegg_ og _Andre tillegg_ skriver du inn.
- _Årslønn_, _Sum funksjonstillegg_ og _Brutto årslønn_ regnes ut:
  - _Årslønn_ = _Grunnlønn_ + _Personlig tillegg_
  - _Sum funksjonstillegg_ = _Rådgiver_ + _Samlingsstyrer_ + _Systemansvar IKT_
  - _Brutto årslønn_ = _Årslønn_ + _Sum funksjonstillegg_ + _Andre tillegg_

I eksempelet over har en adjunkt med ti års lønnsansiennitet 647 900 kr i grunnlønn. Med et personlig tillegg på 12 000 kr blir årslønnen 659 900 kr. Rådgivertillegget på 20 000 kr gir en brutto årslønn på 679 900 kr.

## Undervisningsfag {#undervisningsfag}

Her registrerer du fagkodene den ansatte har kompetanse til å undervise i.

![Fanen Undervisningsfag med knappen Legg til, filterfelt og tabellen over fagkoder](/img/p_ansatt_undervisningsfag.png 'Fanen Undervisningsfag')

- Klikk _Legg til..._ for å åpne dialogen _Legg til undervisningsfag_. Søk på fagkode eller navn og klikk _Søk_. Klikk på faget i listen, skriv eventuelt en _Merknad_, og klikk _Lagre_. _Nullstill søk_ tømmer søkefeltene. En fagkode kan bare stå én gang på hver ansatt.
- Blyanten på en rad åpner merknaden slik at du kan endre den. Søppelbøtten fjerner faget fra den ansatte.
- Filterfeltet korter ned tabellen når den ansatte har mange fag.
- _Gyldig til_ viser når fagkoden slutter å gjelde. Datoen er rød når fagkoden er utgått.

Undervisningsfagene gjør det lettere å finne en lærer med riktig kompetanse. I [_Time- og fagfordeling > Klassefag_](/docs/tf_klassefag) og [_Gruppefag_](/docs/tf_gruppefag) kan lærerlisten begrenses til lærere som har fagkoden som undervisningsfag, eller som alt underviser i den. Fagene begrenser ikke hvilke fag læreren kan settes på.

## Fravær {#fravaer}

Fanen viser fraværet til den ansatte fra og med starten av inneværende skoleår, med _Fradato_, _Tildato_, _Årsak_, _Registrert_, _Merknad_ og _Sykemelding_.

![Fanen Fravær med knappen Legg til og tabellen over fraværet](/img/p_ansatt_fravaer.png 'Fanen Fravær')

Klikk _Legg til..._ for å registrere nytt fravær.

![Dialogen Registrer nytt fravær](/img/p_ansatt_fravaer_ny.png 'Registrer nytt fravær')

- _Fradato_ og _Tildato_: første og siste dag i fraværet. Begge er satt til dagens dato når dialogen åpnes.
- _Årsak_: velg fra listen, for eksempel _Syk_, _Sykt barn_ eller _Velferdspermisjon_.
- _Merknad_: utfyllende opplysninger, inntil 300 tegn.
- _Sykemelding_: datoen sykemeldingen ble lagt frem. Feltet kan stå tomt.

Det kan bare ligge ett fravær på hver fradato. Blyanten på en rad åpner fraværet for endring. Da er _Fradato_ låst. Søppelbøtten sletter fraværet etter at du har bekreftet.

Den ansatte kan også registrere fravær selv fra _Mine sider > Eget fravær_. Fraværet til alle ansatte samlet finner du under [_Personal > Fravær_](/docs/p_fravaer).

## Permisjon {#permisjon}

Her legger du inn permisjonssøknader for den ansatte, og behandler dem.

![Fanen Permisjon med fire søknader: én som ikke er behandlet, og tre som er behandlet og har fått grønn, gul og rød bakgrunn](/img/p_ansatt_permisjon.png 'Fanen Permisjon')

### Legg inn en søknad {#permisjon-soknad}

Klikk _Legg til..._ for å åpne dialogen _Permisjonssøknad_.

- _Prosent_: hvor stor del av stillingen permisjonen gjelder, fra 0 til 100.
- _Fradato_ og _Tildato_: første og siste dag i permisjonen.
- _Tekst_: en kort begrunnelse.
- _Med lønn_: krysses av når det søkes om permisjon med lønn.
- _Permisjonskode_: typen permisjon, for eksempel _Foreldrepermisjon_, _Utdanningspermisjon_ eller _Velferdspermisjon_.

Klikk _Lagre_. Søknaden legger seg i tabellen som _Ikke behandlet_. To permisjoner for samme ansatt kan ikke overlappe hverandre.

### Behandle en søknad {#permisjon-behandling}

Klikk blyanten på raden. Dialogen åpnes på nytt. Søknaden er låst, og under den står delen _Behandling_.

![Dialogen Permisjonssøknad under behandling, med søknaden øverst og delen Behandling under](/img/p_ansatt_permisjon_behandling.png 'Behandling av en permisjonssøknad')

- _Avgjørelse_: _Ikke behandlet_, _Avslått_, _Innvilget m/lønn_ eller _Innvilget u/lønn_. Velger du _Ikke behandlet_, lagres kommentaren og eksportvalget, men søknaden står fortsatt som ubehandlet.
- _Eksporter til Feide/LMS_: krysses av når den ansatte skal eksporteres til Feide og en eventuell læringsplattform i permisjonsperioden.
- _Kommentar_: begrunnelsen for avgjørelsen.

Når du klikker _Lagre_, viser tabellen datoen i _Behandlet_, navnet ditt i _Behandlet av_ og avgjørelsen i _Innvilget_. Fargen på raden viser utfallet:

| Farge | Betydning |
| --- | --- |
| Ingen | Søknaden er ikke behandlet. |
| Grønn | Innvilget slik det ble søkt, med eller uten lønn. |
| Gul | Innvilget, men med lønn der det ble søkt uten, eller uten lønn der det ble søkt med. |
| Rød | Avslått. |

Søppelbøtten sletter søknaden etter at du har bekreftet.

## Mappe {#mappe}

I personalmappen lagrer skolen dokumenter som angår den ansatte, for eksempel søknadspapirene, arbeidsavtalen og attester.

![Fanen Mappe med feltet Last opp dokument og tabellen Dokumenter](/img/p_ansatt_mappe.png 'Fanen Mappe')

- Klikk _Last opp dokument_ under _Opplasting_, eller slipp filen i feltet. I dialogen som åpnes, kan du gi dokumentet en _Tittel_ og en _Ingress_. Står _Tittel_ tom, brukes filnavnet. Klikk _Last opp_.
- Tabellen _Dokumenter_ viser tittel, resymé, filnavn, filstørrelse, når dokumentet ble lagt inn, og hvem som la det inn.
- Pilen på en rad laster ned dokumentet. Søppelbøtten sletter det etter at du har bekreftet.

## Merknad {#merknad}

Et fritekstfelt på inntil 4000 tegn for opplysninger som ikke hører hjemme andre steder. Klikk _Lagre_ under feltet når du har skrevet.

## Budsjettkoder {#budsjettkoder}

Her fordeler du stillingen til den ansatte på budsjettkoder. Fordelingen brukes i rapporten _Fordeling KOSTRA 230_ under [_Personal > Rapporter_](/docs/p_rapporter).

![Fanen Budsjettkoder med to koder og prosentfordelingen mellom dem](/img/p_ansatt_budsjettkoder.png 'Fanen Budsjettkoder')

- Klikk _Legg til..._, velg en _Budsjettkode_ og skriv inn _Prosent_, fra 1 til 100. Listen viser bare koder som ikke alt står på den ansatte.
- Blyanten på en rad åpner _Endre budsjettkode_, der du kan endre prosenten.
- Søppelbøtten fjerner koden fra den ansatte.
