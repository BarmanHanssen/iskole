---
id: eks_prover
title: Prøver
sidebar_label: Prøver
---
Under _Eksamen > Prøver_ setter du opp prøvepartier for prøvene i skolens prøveplan fra PAS, legger elever til i partiene og melder dem på i PAS.

Prøver skiller seg fra eksamen ved at resultatene ikke skal tilbake til iSkole. Skjermbildet er derfor enklere enn det for [eksamenspartier](/docs/eks_oppmelding), men følger samme lest: partiene står øverst, og deltagerne i partiet du har markert, står nederst.

Menyvalget er tilgjengelig for rektor/administrator og brukergruppen _Eksamensinspektør_.

![Prøver](/img/eks_prover_partier.png 'Prøvepartiene øverst og deltagerne i det valgte partiet nederst')

## Hent prøveplanen fra PAS
Før du kan opprette partier, må skolens prøveplan være hentet fra PAS. Klikk _PAS_ og velg _Importer prøveoversikt_. Når importen er ferdig, får du beskjed om hvor mange prøver som ble hentet.

Prøveplanen gjelder skoleåret du har valgt øverst til høyre. Hent den på nytt hvis PAS har lagt til eller endret prøver.

:::info Merk
Prøveplanen er tilpasset hver skole ut fra skolens organisasjonsnummer. Se [PAS](/docs/eks_pas) for hva som må være på plass før iSkole kan hente fra og sende til PAS.
:::

## Legg til prøveparti
Et prøveparti er en gruppe elever som skal ta samme prøve. Du kan ha flere partier for samme prøve, for eksempel ett per klasse.

1. Klikk _Legg til..._. Vinduet _Legg til prøveparti_ viser prøvene i prøveplanen, med tidsrom for gjennomføring og påmelding og hvilke trinn prøven gjelder.
2. Marker prøven. Feltet _Filtrer..._ søker i listen.
3. Velg _Dato for gjennomføring av prøven_ hvis du vet den.
4. Skriv eventuelt et _Valgfritt navn på prøven_, for eksempel klassen partiet gjelder.
5. Klikk _OK_.

![Legg til prøveparti](/img/eks_prover_legg_til.png 'Velg prøve fra prøveplanen, og sett dato og navn på partiet')

Partiet får neste ledige partinummer for prøven. Skriver du ikke noe navn, får det navnet _Parti_ og partinummeret.

## Endre eller slette prøveparti
Marker partiet og klikk _Endre..._ for å rette navnet eller datoen.

For å slette markerer du partiet og klikker _Slett_.

:::caution Merk
Partiet slettes med en gang, uten spørsmål om bekreftelse, og deltagerne i partiet slettes sammen med det. iSkole sletter ikke påmeldingen i PAS. Er partiet alt sendt til PAS, må du rette påmeldingen der.
:::

## Prøvedeltagere
Marker et parti i den øvre tabellen. Den nedre tabellen viser deltagerne i partiet, og overskriften viser hvilket parti de hører til. Kolonnen _Antall oppmeldte_ i den øvre tabellen viser hvor mange deltagere hvert parti har.

### Legg til deltagere
1. Marker partiet og klikk _Legg til deltagere..._.
2. Marker én eller flere elever. Feltet _Filtrer..._ søker i listen.
3. Klikk _OK_.

![Legg til prøvedeltagere](/img/eks_prover_deltagere.png 'Elevene på prøvens trinn som ikke alt er med i et parti for prøven')

Listen viser grunnskoleelevene på trinnene prøven gjelder for. Elever som har sluttet, og elever som alt er med i et parti for samme prøve, vises ikke. Er listen tom, finnes det ingen aktuelle elever på prøvens trinn.

### Slett deltager
Marker deltageren i den nedre tabellen og klikk _Slett_. Har du alt sendt partiet til PAS, må du også rette påmeldingen der.

## Send prøvepartiene til PAS
1. Klikk _PAS_ og velg _Eksporter prøvepartier..._.
2. Marker partiene du vil sende. Du kan markere flere.
3. Klikk _OK_.

iSkole sender én prøvegruppe til PAS for hvert parti, med skolens PAS-ansvarlige som prøvegruppeansvarlig. PAS-ansvarlig velges under _Mine sider > Tilgang > Nøkkelpersoner_ (se [Tilgang](/docs/ms_tilgang)). Mangler skolen PAS-ansvarlig, blir ingenting sendt.

Partier uten deltagere sendes ikke. Du får beskjed om hvor mange elever og prøvegrupper som ble sendt, og om noen av de valgte partiene ble holdt tilbake.

### Følg opp innsendingen
PAS behandler påmeldingen i bakgrunnen. Etter eksporten åpnes vinduet _Innsendinger til PAS_. Du finner det også senere under _PAS > Innsendinger til PAS..._.

![Innsendinger til PAS](/img/eks_prover_innsendinger.png 'Påmeldingene som er sendt til PAS i skoleåret')

Vinduet har én linje for hver innsending i skoleåret. iSkole sjekker status hos PAS med jevne mellomrom:

- _Venter på PAS_: PAS har ikke behandlet påmeldingen ennå.
- _Ferdig_: PAS har behandlet påmeldingen. _Påmeldt_ viser hvor mange elever som ble meldt på, og _Avvik_ hvor mange PAS ikke tok imot.
- _Feilet_: Påmeldingen ble ikke behandlet. Kolonnen _Melding_ viser hvorfor.
- _Ikke ferdig (gitt opp)_: PAS har ikke svart innen to døgn, og iSkole har sluttet å sjekke. Prøv _Hent status nå_ senere, eller sjekk påmeldingen i PAS.

Marker en linje og klikk _Hent status nå_ for å sjekke med en gang. _Vis avvik_ viser hvem PAS ikke meldte på, med prøve og årsak. _Oppdater_ henter listen på nytt.

:::info Merk
iSkole sender ikke avgiverskole til PAS. Meldingen «påmeldt uten avgiverskole» er derfor normal. Avgiverskole kan registreres i PAS i etterkant.
:::
