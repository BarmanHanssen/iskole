---
id: ea_kar_fam
title: Karakterer
sidebar_label: Karakterer
---

_Elevadmin > Karakterer_ brukes når kontoret skal føre det samme for mange
elever på én gang: en karakter og en fagmerknad til alle som mangler karakter
i et fag, eller en fagmerknad til mange elever. Her kan kontoret også føre
orden og oppførsel for en hel klasse.

For én elev gjør du det samme i
[Karakterdokumentasjon](/docs/ea_kardok#karakterer).

En fagmerknad (FAM) er en av Utdanningsdirektoratets faste merknader til et
fag på vitnemål og kompetansebevis, for eksempel _FAM01 Fritatt fra
opplæring_. Kodene står under
[Grunnlagsdata › Oppslagsdata](/docs/gd_oppslagsdata#fagmerknader).

Skjermbildet har fire faner:

- [Karakter for fagkode](#karakter-for-fagkode)
- [Fagmerknad for IV/D/GK/F/IM](#fagmerknad-for-iv)
- [Fagmerknad for fagkode](#fagmerknad-for-fagkode)
- [Orden og oppførsel](#orden-og-oppforsel)

De tre første gjelder videregående opplæring. Har skolen ingen videregående
klasser i skoleåret, vises bare _Orden og oppførsel_.

Rektor, rektors stedfortreder og ansatte i brukergruppen _Kontor -
elevadministrasjon_ har full tilgang automatisk. Elevinspektør har
lesetilgang. Andre ansatte får menyvalget av rektor under _Ekstra menyvalg_:
_Elevadmin > Karakterer/FAM - lese_ eller _- full_ (se
[Brukere](/docs/ms_tilgang#brukere)). Med lesetilgang ser du listene, men du
kan ikke lagre. Orden og oppførsel har en egen regel, se
[Hvem kan lagre](#hvem-kan-lagre).

## Karakter for fagkode {#karakter-for-fagkode}

Fanen gir mange elever samme karakter i et fag, med eller uten fagmerknad.

1. Velg faget i feltet _Fagkode_. Listen har fagkodene elevene ved skolen har
   i valgt skoleår.
2. Kryss av for elevene som skal ha karakteren.
3. Klikk _Legg til karakter og FAM…_

![Karakter for fagkode](/img/ea_karakterer_fagkode.png 'Fanen Karakter for fagkode: elevene som mangler karakter i faget')

Listen viser bare elevene som mangler karakter i faget: enten mangler de
karakter for 1. halvår, eller så mangler de både 2. halvår og standpunkt.
Elever som har karakter begge steder, er ikke med.

_Status_ er elevens fagstatus i faget. _1. halvår_, _2. halvår_ og _Stp_ viser
karakterene som er ført, og _Merknad_ og _Merknad-parameter_ fagmerknaden
eleven har fra før.

![Legg til karakter og FAM](/img/ea_karakterer_dialog.png 'Dialogen Legg til karakter og FAM')

I dialogen fyller du ut:

- _Termin_: _1. halvår_ eller _2. halvår / standpunkt_. Velger du det siste,
  avgjør iSkole om karakteren blir 2. halvårsvurdering eller standpunkt (se
  [Toterminsfag](/docs/gd_oppslagsdata#toterminsfag)).
- _Karakter_: listen har karakterene som kan brukes i faget. Feltet må fylles
  ut.
- _Merknad_: fagmerknaden. Har merknaden noe som skal fylles inn, for eksempel
  et årstall eller en fagkode, kommer feltet _Merknad-parameter_ frem. Det må
  da fylles ut.
- _Merknad 2_: en fagmerknad til, når faget skal ha to. Den kan bare brukes
  sammen med _Merknad_.

Klikk _Lagre_. Listen hentes på nytt, og elevene som nå har karakter for både
første halvår og 2. halvår/standpunkt, er borte fra den.

:::info Merk
Karakterer som allerede er ført, blir ikke overskrevet. Fagmerknaden blir
derimot erstattet: merknaden du velger, kommer i stedet for den eleven har i
faget fra før. Lar du _Merknad_ stå tom, fjernes merknaden eleven har. Se
derfor i kolonnen _Merknad_ før du lagrer.
:::

## Fagmerknad for IV/D/GK/F/IM {#fagmerknad-for-iv}

Fanen viser elevene som i valgt skoleår har fått IV, VO, D, GK eller F som
halvårsvurdering eller standpunkt, eller IM til eksamen. Her ser du raskt hvem
av dem som mangler fagmerknad. Klasser på fagskole er ikke med.

![Fagmerknad for IV/D/GK/F/IM](/img/ea_karakterer_fagmerknad.png 'Fanen Fagmerknad for IV/D/GK/F/IM med elevene som mangler fagmerknad')

_Utvalg_ styrer hvem som vises. _Kun elever uten FAM_ er valgt når du åpner
fanen. _Alle elever_ tar også med dem som har fagmerknad fra før.

Listen har én rad for hver elev og fagkode. En strek betyr at karakteren ikke
er ført.

1. Kryss av for radene som skal ha samme fagmerknad.
2. Klikk _Merknad…_
3. Velg _Merknad_. Fyll ut _Merknad-parameter_ hvis feltet kommer frem, og
   velg _Merknad 2_ hvis faget skal ha to merknader.
4. Klikk _Lagre_.

:::info Merk
Lagringen overskriver fagmerknaden eleven har i faget fra før. La _Utvalg_ stå
på _Kun elever uten FAM_ hvis du vil unngå det.
:::

## Fagmerknad for fagkode {#fagmerknad-for-fagkode}

Fanen gir samme fagmerknad til mange elever i ett fag. Velg faget i feltet
_Fagkode_, og bruk _Utvalg_ som i forrige fane.

Listen viser elevene som har fått en karakter i faget i valgt skoleår. Elever
som har fagmerknad uten å ha fått karakter, er også med. Kryss av for elevene,
klikk _Merknad…_ og fyll ut dialogen som beskrevet over. Også her overskrives
fagmerknaden eleven har fra før.

## Orden og oppførsel {#orden-og-oppforsel}

Fanen viser én klasse om gangen med karakterene i orden og oppførsel. Det er
den samme tabellen som kontaktlæreren har under
[Mine sider › Orden/oppførsel](/docs/ms_orden_atferd), men for hele klassen.

![Orden og oppførsel](/img/ea_karakterer_orden.png 'Fanen Orden og oppførsel i innføringsperioden for 1. halvår')

1. Velg klassen i feltet _Klasse_. Listen har klassene på 8.–10. trinn og de
   videregående klassene, med antall elever. Klasser på fagskole er ikke med.
2. Skriv G, N eller L i feltene _Orden høst_, _Oppførsel høst_, _Orden vår_
   og _Oppførsel vår_. Et tomt felt fjerner karakteren. Du kan flytte mellom
   feltene med piltastene.
3. Klikk _Lagre_.

_Orden vår_ og _Oppførsel vår_ er 2. halvårsvurdering eller standpunkt. iSkole
avgjør selv hvilken av dem eleven skal ha.

Merket _Ulagrede endringer_ viser at du har ført noe som ikke er lagret.
_Angre endringer_ henter klassen på nytt og forkaster det. Du må lagre eller
angre før du kan bytte klasse.

Kolonnene til høyre viser hvor mange ganger eleven har kommet for sent
(_Sent høst_ og _Sent vår_), og summen av anmerkningene i orden og oppførsel
hvert halvår. Kolonnene for høsten har oransje overskrift, og kolonnene for
våren grønn.

### Når feltene er åpne {#naar-feltene-er-aapne}

Feltene er bare åpne i innføringsperioden. Periodene står under tabellen,
merket _Åpen nå_ eller _Stengt_, sammen med datoene karakterene blir synlige
for elevene. Periodene og datoene settes under
[Tilgang › Karakterer](/docs/ms_tilgang#karakterer).

Er _Kan endre karakterer i innføringsperioden_ ikke slått på der, kan en
lagret karakter ikke endres. Feltet er da låst så snart karakteren er lagret.

### Hvem kan lagre {#hvem-kan-lagre}

Orden og oppførsel kan lagres av rektor, rektors stedfortreder,
karakteransvarlig og ansatte i brukergruppen _Kontor - elevadministrasjon_.
Elevens kontaktlærer kan også lagre. Andre ser tabellen, men får melding om
manglende rettigheter når de lagrer. Det gjelder også ansatte som bare har
fått _Elevadmin > Karakterer/FAM - full_ som ekstra menyvalg.
