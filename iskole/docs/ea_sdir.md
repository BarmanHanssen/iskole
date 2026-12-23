---
id: ea_sdir
title: SDIR
sidebar_label: SDIR
---

SDIR står for Sjøfartsdirektoratet. _Elevadmin > SDIR_ er for skoler med
maritime kurs der Sjøfartsdirektoratet skal ha beskjed om hvem som har
bestått. Her knytter du skolens kurs til Sjøfartsdirektoratets kurskoder,
fører hvem som har bestått, og sender resultatene til direktoratet.

Arbeidet går gjennom de tre fanene, fra venstre mot høyre:

1. [Kurs](#kurs): knytt kurset til en kurskode.
2. [Bestått](#bestatt): før hvem som har bestått kurset.
3. [Eksport](#eksport): send de beståtte til Sjøfartsdirektoratet.

Menyvalget er tilgjengelig for ansatte i brukergruppen _Sjøfartsdirektoratet_,
og for ansatte som har fått _Elevadmin > SDIR - full_ under _Ekstra menyvalg_
(se [Brukere](/docs/ms_tilgang#brukere)). Rektor og _Kontor -
elevadministrasjon_ får det ikke automatisk.

:::info Merk
Før import av kurskoder og eksport virker, må skolen være satt opp for
overføring til Sjøfartsdirektoratet. Oppsettet gjøres av iSkole. Feiler
importen eller eksporten fordi oppsettet mangler, tar du kontakt med support.
:::

## Kurs {#kurs}

Fanen viser skolens kurs i valgt skoleår. Et kurs er et gruppefag med fagkode
999999 som ikke er komponent av et annet fag. Det er de samme fagene som står
under fanen _999999-fag, ikke komponent_ i
[Grunnlagsdata › Fag](/docs/gd_fag#999999-fag-ikke-komponent). Deltagerne er
elevene i gruppen. De meldes på som i andre gruppefag (se
[Elevadmin › Fag](/docs/ea_fag#gruppefag)).

![Kurs](/img/ea_sdir_kurs.png 'Fanen Kurs: skolens kurs med antall elever, antall bestått, kurskode og sluttdato')

- _Fag_ viser utdanningsprogram og trinn, fagets korte navn og
  gruppenummeret, for eksempel _MA2: GSK 1_.
- _Elever_ er antall elever i gruppen, og _Bestått_ hvor mange av dem som har
  fått karakteren _B_.
- _Kurskode_ og _Kurs slutt_ er tomme til kurset er knyttet til en kurskode.

### Hent kurskodene {#hent-kurskodene}

_Importer kurskoder fra SDIR_ henter Sjøfartsdirektoratets liste over
kurskoder. Teksten til høyre for knappen viser hvor mange kurskoder som er
hentet. Gjør dette første gang du bruker siden, og igjen når du savner en
kurskode. Er listen tom, kan du ikke knytte kurs til kurskoder.

### Knytt kurset til en kurskode {#kurskode}

1. Marker kurset i listen.
2. Klikk _Kurskode…_
3. Velg _Kurskode_, og skriv datoen kurset avsluttes i _Kurs slutt_.
4. Klikk _Lagre_.

![Kurskode](/img/ea_sdir_kurskode.png 'Dialogen Kurskode: velg kurskode og sluttdato for kurset')

_Kurs slutt_ blir dato bestått når du senere fører at en deltager har
bestått. Du kan endre kurskoden og datoen ved å åpne dialogen på nytt.

_Fjern kurskode_ tar bort koblingen mellom kurset og kurskoden. Knappen er
bare aktiv når kurset har en kurskode og ingen av deltagerne har bestått.

## Bestått {#bestatt}

Fanen viser øverst kursene som har fått kurskode. Marker et kurs, og
deltagerne kommer frem under.

![Bestått](/img/ea_sdir_bestatt.png 'Fanen Bestått: kurset er valgt øverst, og deltagerne står under')

For hver deltager ser du _Karakter_ (_B_ for bestått, _IB_ for ikke bestått)
og _Dato bestått_. _Endret_ og _Endret av_ viser når raden sist ble endret, og
av hvem. _Eksportert_ viser hvem som er registrert hos Sjøfartsdirektoratet.

### Sett karakter {#sett-karakter}

1. Kryss av for deltagerne som skal ha samme karakter.
2. Klikk _Sett karakter…_
3. Velg _Bestått (B)_, _Ikke bestått (IB)_ eller _Fjern karakter_.
4. Klikk _Lagre_.

![Sett kurskarakter](/img/ea_sdir_karakter.png 'Dialogen Sett kurskarakter')

Når du setter _Bestått_, fyller iSkole ut _Dato bestått_ med datoen i _Kurs
slutt_. Har kurset ingen sluttdato, brukes dagens dato. Setter du _Ikke
bestått_ eller fjerner karakteren, tømmes datoen.

### Endre dato bestått {#endre-dato-bestatt}

Skal én deltager ha en annen dato enn resten, krysser du av for denne
deltageren alene og klikker _Endre dato bestått…_ Knappen er bare aktiv når
nøyaktig én deltager er valgt.

## Eksport {#eksport}

Fanen viser kursene med kurskode, og hvor langt eksporten er kommet for hvert
kurs. _Eksportert_ er antall deltagere som er registrert hos
Sjøfartsdirektoratet. _Status_ viser:

- _Komplett_: alle som har bestått, er eksportert.
- _Delvis_: noen av dem som har bestått, er eksportert.
- _Ikke eksportert_: noen har bestått, men ingen er eksportert.
- Tomt felt: ingen har bestått ennå.

![Eksport](/img/ea_sdir_eksport.png 'Fanen Eksport: to kurs er valgt, og listen under viser deltagerne som er klare for eksport')

### Eksporter til Sjøfartsdirektoratet {#eksporter}

1. Kryss av for kursene som skal eksporteres. Listen under fylles med
   deltagerne som er klare: de har bestått, har en dato bestått og er ikke
   eksportert før.
2. Se over listen.
3. Klikk _Eksporter valgte kurs til SDIR_.

For hver deltager sendes fødselsnummer, kurskode og dato bestått.

Etter eksporten viser _Resultat fra siste eksport_ hvordan det gikk:

- _Registrert hos SDIR_: deltagere som ble registrert nå.
- _Duplikater lenket opp_: deltagere Sjøfartsdirektoratet hadde registrert fra
  før. iSkole merker dem som eksportert.
- _Feil_: deltagere som ikke ble registrert. Listen under viser fødselsnummer,
  kurskode og en melding om hva som gikk galt.

Deltagerne som ble registrert, får _✓ Eksportert_ i fanen _Bestått_.

### Kontroller status mot SDIR {#kontroller-status}

_Kontroller status mot SDIR_ sender ingenting til Sjøfartsdirektoratet.
Kontrollen henter det direktoratet har registrert, og merker deltagere som
eksportert når direktoratet allerede har dem. Bruk den hvis du er usikker på
om en tidligere eksport kom frem. Kontrollen gjelder alle kursene i skoleåret,
uansett hvilke kurs du har krysset av.

_Resultat fra statuskontroll_ viser tallene _Lenket fra SDIR_ og _Ennå ikke
registrert hos SDIR_, og eventuelle feil.
