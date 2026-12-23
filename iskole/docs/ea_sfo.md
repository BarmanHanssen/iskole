---
id: ea_sfo
title: SFO
sidebar_label: SFO
---

_Elevadmin > SFO_ gir oversikt over hvilke elever på 1.–4. trinn som har plass
i skolefritidsordningen, og hvor stor plass hver elev har. Her registrerer du
plassen i prosent, med en merknad om du vil. Du kan også ta ut elevlisten med
foreldrenes telefon og e-post.

Rektor, rektors stedfortreder og ansatte i brukergruppen _Kontor -
elevadministrasjon_ har full tilgang automatisk. Elevinspektør har
lesetilgang. Andre ansatte får menyvalget av rektor under _Ekstra menyvalg_:
_Elevadmin > SFO - lese_ eller _- full_ (se [Brukere](/docs/ms_tilgang#brukere)).
Med lesetilgang ser du listen, men du kan ikke lagre endringer.

![SFO](/img/ea_sfo.png 'SFO: elevene i klassen med plass i prosent, merknad og kontaktopplysninger til foreldrene')

## Elevlisten {#elevlisten}

Velg klasse i feltet _Klasse_. Listen har bare grunnskoleklassene på 1.–4.
trinn, og den første klassen er valgt når du åpner siden. Skoleåret velger du
øverst i skjermbildet. Plassen registreres for ett skoleår om gangen.

Listen viser elevene i klassen, sortert på navn. Elever som har sluttet, er
ikke med.

- _Prosent_ viser hvor stor plass eleven har i SFO. Elever uten plass står
  med 0.
- _Merknad_ er skolens egen tekst om plassen, for eksempel hvilke dager
  eleven går.
- _F1_ og _F2_ er forelder 1 og forelder 2 med navn, mobil og e-post, slik de
  er registrert på eleven (se [Elev](/docs/ea_elev#foreldre)).

## Registrere eller endre en plass {#endre}

1. Marker eleven i listen. Du kan markere flere elever og gi dem samme plass
   på én gang.
2. Klikk _Endre..._
3. Skriv plassen i _Prosent_, et tall fra 0 til 100. Skriv en _Merknad_ om du
   vil.
4. Klikk _OK_.

![Endre SFO](/img/ea_sfo_endre.png 'Dialogen Endre SFO')

Dialogen åpner med verdiene til den første eleven du markerte. Det du lagrer,
gjelder alle de markerte elevene, både prosenten og merknaden.

:::info Merk
Har du markert flere elever, får alle samme merknad. Har elevene ulike
merknader som skal beholdes, endrer du dem én og én.
:::

## Fjerne en plass {#fjerne}

Marker eleven, klikk _Endre..._, sett _Prosent_ til 0 og tøm _Merknad_. Da
fjernes registreringen, og eleven står igjen med 0 i listen. Lar du merknaden
stå, beholdes registreringen med 0 prosent.

## Rapport og regneark {#rapport-og-regneark}

- _Vis rapport_ åpner en PDF med elevlisten for klassen du har valgt.
- _Eksporter_ laster ned listen slik den står i skjermbildet, som filen
  `sfo_navneliste.csv`. Filen har de samme kolonnene som listen og kan åpnes i
  Excel.
