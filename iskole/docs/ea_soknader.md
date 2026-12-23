---
id: ea_soknader
title: Søknader
sidebar_label: Søknader
---

Her behandler skolen søknadene elever og foresatte sender i iSkole, fra søknaden kommer inn til vedtaket er fattet og kunngjort.

:::info Under utvikling
Søknader er nytt i iSkole, og utviklingen fortsetter:

- Flere søknadstyper kommer til.
- Skolen skal kunne lage egne søknader.
- Søknadene om eksamen og permisjon, som i dag ligger andre steder i iSkole, flyttes over hit.
:::

Denne siden beskriver skjermbildene. Emnet [Søknader fra elever og foresatte](/docs/soknader) viser hele gangen, også hva eleven og de foresatte ser. Hvilke søknader skolen tar imot, settes opp under [Grunnlagsdata > Søknader](/docs/gd_soknader).

Rektor, rektors stedfortreder og ansatte i brukergruppen _Kontor - elevadministrasjon_ har full tilgang automatisk. Elevinspektør har lesetilgang, og ser søknadene uten å kunne behandle dem. Andre ansatte får menyvalget av rektor under _Ekstra menyvalg_: _Elevadmin > Søknader - lese_ eller _- full_ (se [Brukere](/docs/ms_tilgang#brukere)).

## Listen over søknader {#lista}

![Søknadene som er under arbeid](/img/ea_soknader_behandling.png 'Søknader')

Listen viser først _Aktive_, det vil si søknader som ikke er avgjort. Velg _Skoleår_ og _Søknadstype_, søk på navn eller klasse, eller klikk en status:

| Status | Søknader som |
|---|---|
| Ny | ingen har tatt til behandling ennå. |
| Under behandling | en saksbehandler har tatt. Merket _Utkast_ betyr at det er laget et utkast til vedtak. |
| Venter på søkeren | er sendt tilbake til søkeren. |
| Venter på foresatt | eleven har sendt, men som en foresatt må bekrefte. Skolen ser ikke innholdet ennå. |
| Varsel ikke frem | har et vedtak som ikke alle har fått varsel om. Klagefristen har ikke begynt. |
| Vedtak ikke åpnet | har et vedtak søkeren ikke har lastet ned. |
| Vedtatt | er avgjort. |
| Trukket | søkeren har trukket. |

Klikk mappen på raden for å åpne søknaden.

## Åpne og ta en søknad {#ta-til-behandling}

![En ny søknad](/img/ea_soknader_behandling_ny.png 'En ny søknad')

Linjen øverst viser hvor søknaden står. Under den står det som må gjøres nå, med knappene du trenger. Til høyre ser du hva som har skjedd, tidligere versjoner av søknaden, og om den er arkivert.

Klikk _Ta til behandling_. Du blir saksbehandler, og søkeren ser at søknaden er under behandling. Har en annen tatt søknaden, kan du ta over. Søkeren ser ikke at saksbehandleren er byttet.

### Ta imot uten bekreftelse fra foresatt {#ta-imot}

Har eleven ingen foresatt som kan bekrefte, eller svarer ingen, kan skolen likevel ta imot søknaden. Klikk _Ta imot uten bekreftelse …_ og skriv begrunnelsen. Søkeren ser at skolen har tatt imot søknaden, men ikke begrunnelsen.

## Be søkeren om mer {#send-tilbake}

Klikk _Send tilbake til søkeren …_ når noe mangler eller er uklart.

![Dialogen Send tilbake til søkeren](/img/ea_soknader_send_tilbake.png 'Dialogen Send tilbake til søkeren')

Søkeren får varsel, og ser teksten og svarfristen øverst i søknaden. Svaret kommer som en ny versjon av søknaden, og den går da tilbake til _Under behandling_. Under _Versjoner_ kan du se hva som er endret.

Svarfristen er valgfri, og ingenting skjer av seg selv når den går ut. Svarer ikke søkeren, klikker du _Fortsett behandlingen_. Skolen behandler da søknaden slik den sist ble sendt. Søkeren ser at behandlingen fortsatte, men ikke merknaden du skriver.

## Skrive vedtaket {#vedtak}

Klikk _Lag vedtak_. Vedtaket er et utkast til du fatter det, og søkeren ser det ikke.

![Utkast til vedtak om fritak fra opplæring i kroppsøving](/img/ea_soknader_vedtak_utkast.png 'Utkast til vedtak')

1. Velg _Utfall_: innvilget, delvis innvilget eller avslått.
2. Skriv _Begrunnelse_. Den kreves når ikke alt er innvilget. Skriv _Vilkår_ hvis vedtaket har det.
3. Fyll ut _Gjelder fra_ og _Gjelder til_ hvis vedtaket ikke gjelder hele skoleåret.
4. Fyll ut feltene fra vedtaksmalen under _Vedtaksdokumentet_.
5. Klikk _Forhåndsvis vedtaket_ for å se dokumentet slik søkeren får det. Utkastet lagres samtidig. Vil du fortsette senere, klikker du _Lagre utkast_.

Hjemmelen og klageinstansen hentes fra søknadstypen. Kommer det en ny versjon av søknaden mens du arbeider med utkastet, må du gå gjennom utkastet og lagre det på nytt før vedtaket kan fattes. _Forkast utkast …_ sletter utkastet.

### Tilrettelagt eksamen {#vedtak-tilrettelagt}

Et vedtak om særskilt tilrettelagt eksamen har én linje for hvert tiltak, under _Tiltakene_. iSkole foreslår linjer ut fra det søkeren har krysset av. Gå gjennom dem, og endre, ta bort eller legg til. Har søkeren beskrevet behovet med egne ord, legger du inn linjene selv.

Hver linje har tiltak, eksamensform, fag, eventuell tid og utfall. Utfallet av hele vedtaket regnes ut av linjene: er noen innvilget og noen avslått, blir vedtaket _Delvis innvilget_. Utvidet tid gis etter skolens norm eller med et bestemt antall minutter.

## Fatte og kunngjøre vedtaket {#fatte}

Klikk _Fatt og kunngjør vedtak …_. Dialogen viser alt som skjer når vedtaket fattes.

![Dialogen Fatt og kunngjør vedtaket](/img/ea_soknader_vedtak_fatt.png 'Fatt og kunngjør vedtaket')

- **Vedtaket**: Dokumentet lages fra malen. Har skolen skrevet vedtaket selv, velger du _Last opp eget vedtaksdokument (PDF)_. Filen kan være på høyst 15 MB.
- **Registrering på eleven** eller **Eksamen**: Det iSkole fører når vedtaket fattes (se [under](#registrering)).
- **Varsel**: Hvem som får varsel, og hvordan. Mangler en adresse, bør du legge den inn i _Elev_ før du fatter vedtaket.

:::warning Vedtaket kan ikke endres etterpå
Søkeren ser vedtaket med en gang det er fattet. Det kan ikke endres, og dokumentet kan ikke byttes. Åpne forhåndsvisningen, og les gjennom før du klikker _Fatt og kunngjør_.
:::

### Det iSkole fører for deg {#registrering}

| Vedtak | Føres når det er innvilget |
|---|---|
| Fritak fra opplæring i kroppsøving | Standpunkt _Fritatt_, merknaden FAM01 og fagstatus F på faget. |
| Fritak fra vurdering med karakter i kroppsøving | Standpunkt _Fritatt_ og merknaden FAM02 på faget. |
| Særskilt tilrettelagt eksamen | Tilretteleggingen føres på elevens eksamensoppmeldinger, også dem som kommer senere. |

Ved delvis innvilget fritak føres ingenting på eleven. Det gjør du for hånd i [Karakterer/FAM](/docs/ea_kar_fam).

Dialogen viser hva som står der fra før, og hva som endres. Skal det føres for hånd i stedet, fjerner du krysset. Står noe i veien for registreringen, sier dialogen hva som må rettes, og vedtaket blir ikke fattet før det er ordnet eller krysset er fjernet.

Tilrettelegging som står på en oppmelding fra før, blir ikke overskrevet. Vedtaket viser hva som er ført, og hva som må følges opp for hånd. _Før inn på nytt_ fører tilretteleggingen inn på nytt, for eksempel når oppmeldingen er rettet.

## Varselet og klagefristen {#varsel}

Når vedtaket er fattet, får disse varsel:

- eleven
- foresatte som kan logge inn i iSkole, når eleven er under 18 år

Varselet sendes på e-post og i appen. Kommer ikke e-posten frem, sendes SMS. Varselet sier at det er kommet et vedtak, og hvordan det kan leses. Har ingen lastet ned vedtaket etter én uke, sendes et nytt varsel.

Klagefristen begynner når varselet er kommet frem til alle. Da viser søknaden datoen fristen går ut, både for skolen og for søkeren.

### Når varselet ikke kommer frem {#varsel-ikke-fram}

![Varselet har ikke nådd en av de foresatte](/img/ea_soknader_vedtatt.png 'Vedtatt, men ikke alle er varslet')

Under _Varsel_ ser du hvem som ikke er nådd, hvorfor, og hva som må rettes.

![Varselet til hver mottaker](/img/ea_soknader_varsel.png 'Varselet til hver mottaker')

- **Rett adressen og send på nytt**: Rett e-posten eller mobilnummeret i _Elev_, og klikk _Send varselet på nytt …_. De som har fått varselet, får det ikke en gang til.
- **Underrettet på annen måte**: Har mottakeren fått vedtaket i posten eller på skolen, registrerer du måten og datoen det kom frem. For brev i posten er det dagen brevet kom frem, ikke dagen det ble sendt. Registreringen kan ikke endres etterpå.

## Arkiv {#arkiv}

Bruker skolen [iSkole Arkiv](/docs/ark_oversikt), arkiveres søknaden, vedleggene og vedtaket i elevens arkivmappe av seg selv. Under _Arkiv_ på søknaden ser du journalnummeret. Går arkiveringen ikke, står det hvorfor, og du kan prøve igjen.

## Tilrettelagt eksamen

Fanen viser alle søknader om tilrettelegging ved eksamen. Hver søknad kan
omfatte ett eller flere tiltak, og hvert tiltak behandles for seg:

- **Ekstra tid** (med antall minutter)
- **Tilpasset rom**
- **Opplest tekst**
- **Annet** (hjelpemidler o.l., med søkers egen beskrivelse)

Listen viser status per tiltak, hvilke fag som er innvilget, avslått og
ubehandlet, og hvem som er saksbehandler. Over listen kan du filtrere på
status, klasse, elev og fagkode — og **Eksporter til Excel** tar med seg
det filtrerte utvalget.

**Rediger** på en rad åpner dialogen *Behandle søknad om tilrettelegging*.
Der setter du status (**Til behandling / Innvilget / Avslått**) per tiltak,
med egen kommentar, og antall minutter for ekstra tid.

![Tilrettelagt eksamen](/img/ea_soknader_tilrettelagt.png 'Tilrettelagt eksamen-fanen med filterrad og søknader')

![Behandle søknad om tilrettelegging](/img/ea_soknader_tilrettelagt_dialog.png 'Behandlingsdialogen — status og kommentar per tiltak')

## Permisjon

Fanen har to underfaner: **Til behandling** og **Ferdig behandlet**, begge
med fritekstfilter på navn og klasse.

En permisjonssøknad viser perioden det søkes om, elevens begrunnelse og
søknadsdato. Fra raden kan du:

- **Godkjenne** eller **avslå** søknaden. Begge åpner en
  bekreftelsesdialog der du skriver **saksbehandlers uttalelse**, og kan
  krysse av for å **sende e-post** til elev og foresatte om at vedtaket
  kan leses i iSkole. Vedtaket lagres automatisk i elevmappen.
- **Laste ned søknaden** som PDF.

Under *Ferdig behandlet* ser du vedtaket (Godkjent/Avslått), vedtaksdato
og saksbehandler.

![Permisjon — til behandling](/img/ea_soknader_permisjon.png 'Permisjon-fanen med søknader til behandling')

![Vedtaksdialogen](/img/ea_soknader_permisjon_vedtak.png 'Vedtaksdialogen — saksbehandlers uttalelse og e-postvarsling')
