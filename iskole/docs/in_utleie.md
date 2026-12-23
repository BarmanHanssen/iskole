---
id: in_utleie
title: Utleie
sidebar_label: Utleie
---

Under _Internat > Utleie_ registrerer du hvilke elever som bor på hvilke rom, og i hvilken periode. Utleien gjelder skoleåret du har valgt øverst til høyre. Internatene og rommene legger du inn under [Internat](/docs/in_internat).

Rektor, rektors stedfortreder og ansatte i brukergruppene _Kontor - elevadministrasjon_ og _Kontor - personaladministrasjon_ har full tilgang automatisk. Andre ansatte får menyvalget av rektor under _Ekstra menyvalg_: _Internat > Utleie - lese_ eller _- full_ (se [Brukere](/docs/ms_tilgang#brukere)). Med lesetilgang ser du utleien uten å kunne endre den.

## Tidslinjen
Velg først _Internat_. Tidslinjen viser en rad for hvert rom i internatet og en kolonne for hver måned i skoleåret. Hver beboer vises som et blått felt med navn og periode. Et rom uten blått felt er ledig.

![Tidslinjen for utleie](/img/in_utleie.png 'Tidslinjen med rommene i det valgte internatet')

Med glidebryteren over tidslinjen velger du hvor detaljert den skal være. Helt til venstre viser den hele skoleåret måned for måned. Drar du bryteren mot høyre, blir månedene bredere, og deretter vises uker og dager.

Beboerne registreres for en periode i skoleåret. Slik kan du planlegge rombytter frem i tid, og du beholder historikken over hvem som har bodd på rommet.

## Registrere en beboer
1. Dobbeltklikk i tidslinjen til rommet, på en dato eleven skal bo der.
2. Vinduet _Registrer utleie_ viser elevene som ikke har rom den datoen du klikket på. Feltet _Filtrer på etternavn, fornavn, klasse..._ søker i listen.
3. Marker eleven og klikk _Lagre_.

Du velger ikke datoer når du registrerer. iSkole gir eleven rommet for en så lang periode som mulig rundt datoen du klikket på:

- Perioden starter på elevens startdato ved skolen. Har eleven hatt et annet rom tidligere i skoleåret, starter den dagen etter at eleven flyttet ut derfra. Har rommet hatt en annen beboer, starter den dagen etter at den forrige beboeren flyttet ut.
- Perioden varer til elevens sluttdato. Har eleven et annet rom senere i skoleåret, eller kommer det en ny beboer på rommet, slutter den dagen før.

I eksempelet under har Jonas Dahl rom 103 til 18.12.2026. Vi dobbeltklikker i tidslinjen til rom 103 i februar. Mari Eide er en av elevene uten rom 10.02.2027. Vi markerer henne og klikker _Lagre_. Hun får rommet fra 19.12.2026 og ut skoleåret, slik tidslinjen over viser.

![Registrer utleie](/img/in_utleie_registrer.png 'Elevene uten rom den datoen du klikket på')

iSkole lagrer ikke hvis eleven alt har rom resten av skoleåret, eller hvis rommet ikke er ledig for eleven rundt datoen du klikket på. Du får da en melding om årsaken.

## Endre perioden
Passer ikke perioden iSkole foreslo, retter du den etterpå. Det kan du gjøre på tre måter:

- Dobbeltklikk på det blå feltet. Vinduet _Endre utleie_ viser datoene _Fra_ og _Til_. Rett dem og klikk _Lagre_.
- Dra i spakene i endene av det blå feltet.
- Dra hele det blå feltet sidelengs langs tidslinjen.

Når du drar, lagres endringen med en gang.

![Endre utleie](/img/in_utleie_endre.png 'Vinduet Endre utleie')

_Til_ er dagen eleven flytter ut. Rommet er ledig for en ny beboer fra dagen etter.

iSkole kontrollerer perioden før den lagres:

- _Fra_ kan ikke være senere enn _Til_.
- Hele perioden må ligge mellom elevens start- og sluttdato ved skolen.
- Rommet kan ikke ha en annen beboer i perioden.
- Eleven kan ikke ha et annet rom i perioden, verken i dette eller et annet internat.

Stemmer ikke perioden, får du en feilmelding, og tidslinjen viser perioden slik den var.

## Bytte rom
Du kan ikke dra en beboer fra ett rom til et annet. Slik flytter du en elev:

1. Dobbeltklikk på det blå feltet til eleven. Sett _Til_ til dagen eleven flytter ut av rommet, og klikk _Lagre_.
2. Dobbeltklikk i tidslinjen til det nye rommet, på en dato etter utflyttingen.
3. Marker eleven og klikk _Lagre_. Eleven får det nye rommet fra dagen etter utflyttingen, eller fra den dagen rommet blir ledig.

## Slette en utleie
Dobbeltklikk på det blå feltet og klikk _Slett beboer_.

:::caution Merk
Utleien slettes med en gang, uten spørsmål om bekreftelse. Har eleven flyttet ut, bør du heller rette _Til_. Da beholder du historikken.
:::

## Se også
- [Rapporter](/docs/in_rapporter) gir blant annet romoversikt, navnelister og liste over elever uten internatplass.
- [Internat på Mine sider](/docs/ms_internat) viser beboerne for internatverter og rektor/administrator.
