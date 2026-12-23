---
id: p_brukernavn
title: Brukernavn
sidebar_label: Brukernavn
---

For å få tilgang til iSkole må den ansatte være registrert som _Ansatt_, og en eventuell sluttdato må ikke være passert.

De ansatte logger inn med for eksempel Feide, ID-porten, lenke på e-post eller passnøkkel. Passord brukes ikke lenger.

Brukernavnet er navnet den ansatte har i skolens Feide-løsning. Når en ansatt logger inn med Feide, leter iSkole først etter personen på fødselsnummeret. Gir ikke det treff, brukes brukernavnet som er registrert her. Ansatte som logger inn på andre måter, trenger ikke brukernavn.

Skjermbildet har to arkfaner: _Ansatte uten brukernavn_ og _Alle ansatte_.

## Ansatte uten brukernavn

![Ansatte uten brukernavn](/img/p_brukernavn_uten.png 'Arkfanen Ansatte uten brukernavn med to ansatte valgt')

Til venstre bestemmer du hvordan brukernavnet skal settes sammen. Til høyre står de ansatte som mangler brukernavn.

1. Velg sammensetningen under _Generering av brukernavn_.
2. Huk av for én eller flere ansatte i tabellen _Ansatte uten brukernavn_. Avkrysningen i overskriften velger alle.
3. Klikk _Generer brukernavn for valgte ansatte_. Knappen er grå til du har valgt minst én ansatt.

De ansatte får brukernavn og forsvinner fra listen.

Brukernavnet settes sammen i denne rekkefølgen:

- _Prefix (valgfritt)_: inntil tre tegn som settes først.
- _Årstall (2 siffer)_: de to siste sifrene i inneværende år.
- _Antall bokstaver i fornavn_ og _Antall bokstaver i etternavn_: 0–7 bokstaver fra hvert navn. Forslaget er tre fra hvert.
- _Fødselsdato (2 siffer)_: dagen i måneden fra fødselsdatoen.

Brukernavnet får små bokstaver, og æ, ø og å byttes ut med a, o og a. Med tre bokstaver fra hvert navn, som i figuren, får Marit Ødegård brukernavnet _marode_. Et brukernavn kan bare vise til én person ved skolen. Er brukernavnet opptatt, legger iSkole til et løpenummer bakerst.

Brukernavnet, også et som er generert, kan endres i feltet _Brukernavn_ fra menyvalget _Ansatt_.

## Alle ansatte

![Alle ansatte](/img/p_brukernavn_alle.png 'Arkfanen Alle ansatte')

Arkfanen viser alle ansatte som ikke har sluttet, med _Timeplannavn_ og _Brukernavn_. _Timeplannavn_ er lærerens kortnavn, og det er dette som står på timeplanen. Ansatte uten brukernavn har et tomt felt i kolonnen _Brukernavn_.
