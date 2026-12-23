#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tegner skjermbildene til siden Personal > Ansatt (iskole/docs/p_ansatt.md).

Figurene er etterligninger av skjermbildene i iSkole, tegnet i HTML og tatt med hodeløs Chrome
i dobbel oppløsning. Skolen er øvingsskolen Mønsterskolen. Alle personer, fødselsnumre, adresser,
telefonnumre og e-postadresser er oppdiktet (fødselsnumrene har med vilje feil kontrollsiffer).

Kilder: kildekoden til Personal (src/ts/views/ansatt.html og viewModels/ansatt.ts: ledetekster,
oppsett og farger), lest 23.12.2026. Byggeklossene er kopiert fra figurskriptet til kompendiet om
personalmodulen. Kodelistene (fraværsårsaker, permisjonskoder, budsjettkoder) er de iSkole bruker.

Bruk:  python3 figurer/lag_figurer_personal_ansatt.py iskole/static/img [figurnavn ...]
Krever Google Chrome. Ikonene er Font Awesome Free 6.5.1 (CC BY 4.0) og ligger i skriptet.
Sett BEHOLD_HTML=1 for å beholde HTML-filene.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# Font Awesome Free 6.5.1 (CC BY 4.0): navn -> (viewBox, sti)
IKONER = {
    "arrow-left": ("0 0 448 512",
        "M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l160 160c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L109.2 288 416 288c17.7 0 32-14.3 32-32s-14.3-32-32-32l-306.7 0L214.6 118.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-160 160z"),
    "bars": ("0 0 448 512",
        "M0 96C0 78.3 14.3 64 32 64H416c17.7 0 32 14.3 32 32s-14.3 32-32 32H32C14.3 128 0 113.7 0 96zM0 256c0-17.7 14.3-32 32-32H416c17.7 0 32 14.3 32 32s-14.3 32-32 32H32c-17.7 0-32-14.3-32-32zM448 416c0 17.7-14.3 32-32 32H32c-17.7 0-32-14.3-32-32s14.3-32 32-32H416c17.7 0 32 14.3 32 32z"),
    "briefcase": ("0 0 512 512",
        "M184 48H328c4.4 0 8 3.6 8 8V96H176V56c0-4.4 3.6-8 8-8zm-56 8V96H64C28.7 96 0 124.7 0 160v96H192 320 512V160c0-35.3-28.7-64-64-64H384V56c0-30.9-25.1-56-56-56H184c-30.9 0-56 25.1-56 56zM512 288H320v32c0 17.7-14.3 32-32 32H224c-17.7 0-32-14.3-32-32V288H0V416c0 35.3 28.7 64 64 64H448c35.3 0 64-28.7 64-64V288z"),
    "chalkboard-user": ("0 0 640 512",
        "M160 64c0-35.3 28.7-64 64-64H576c35.3 0 64 28.7 64 64V352c0 35.3-28.7 64-64 64H336.8c-11.8-25.5-29.9-47.5-52.4-64H384V320c0-17.7 14.3-32 32-32h64c17.7 0 32 14.3 32 32v32h64V64L224 64v49.1C205.2 102.2 183.3 96 160 96V64zm0 64a96 96 0 1 1 0 192 96 96 0 1 1 0-192zM133.3 352h53.3C260.3 352 320 411.7 320 485.3c0 14.7-11.9 26.7-26.7 26.7H26.7C11.9 512 0 500.1 0 485.3C0 411.7 59.7 352 133.3 352z"),
    "circle-info": ("0 0 512 512",
        "M256 512A256 256 0 1 0 256 0a256 256 0 1 0 0 512zM216 336h24V272H216c-13.3 0-24-10.7-24-24s10.7-24 24-24h48c13.3 0 24 10.7 24 24v88h8c13.3 0 24 10.7 24 24s-10.7 24-24 24H216c-13.3 0-24-10.7-24-24s10.7-24 24-24zm40-208a32 32 0 1 1 0 64 32 32 0 1 1 0-64z"),
    "coins": ("0 0 512 512",
        "M512 80c0 18-14.3 34.6-38.4 48c-29.1 16.1-72.5 27.5-122.3 30.9c-3.7-1.8-7.4-3.5-11.3-5C300.6 137.4 248.2 128 192 128c-8.3 0-16.4 .2-24.5 .6l-1.1-.6C142.3 114.6 128 98 128 80c0-44.2 86-80 192-80S512 35.8 512 80zM160.7 161.1c10.2-.7 20.7-1.1 31.3-1.1c62.2 0 117.4 12.3 152.5 31.4C369.3 204.9 384 221.7 384 240c0 4-.7 7.9-2.1 11.7c-4.6 13.2-17 25.3-35 35.5c0 0 0 0 0 0c-.1 .1-.3 .1-.4 .2l0 0 0 0c-.3 .2-.6 .3-.9 .5c-35 19.4-90.8 32-153.6 32c-59.6 0-112.9-11.3-148.2-29.1c-1.9-.9-3.7-1.9-5.5-2.9C14.3 274.6 0 258 0 240c0-34.8 53.4-64.5 128-75.4c10.5-1.5 21.4-2.7 32.7-3.5zM416 240c0-21.9-10.6-39.9-24.1-53.4c28.3-4.4 54.2-11.4 76.2-20.5c16.3-6.8 31.5-15.2 43.9-25.5V176c0 19.3-16.5 37.1-43.8 50.9c-14.6 7.4-32.4 13.7-52.4 18.5c.1-1.8 .2-3.5 .2-5.3zm-32 96c0 18-14.3 34.6-38.4 48c-1.8 1-3.6 1.9-5.5 2.9C304.9 404.7 251.6 416 192 416c-62.8 0-118.6-12.6-153.6-32C14.3 370.6 0 354 0 336V300.6c12.5 10.3 27.6 18.7 43.9 25.5C83.4 342.6 135.8 352 192 352s108.6-9.4 148.1-25.9c7.8-3.2 15.3-6.9 22.4-10.9c6.1-3.4 11.8-7.2 17.2-11.2c1.5-1.1 2.9-2.3 4.3-3.4V304v5.7V336zm32 0V304 278.1c19-4.2 36.5-9.5 52.1-16c16.3-6.8 31.5-15.2 43.9-25.5V272c0 10.5-5 21-14.9 30.9c-16.3 16.3-45 29.7-81.3 38.4c.1-1.7 .2-3.5 .2-5.3zM192 448c56.2 0 108.6-9.4 148.1-25.9c16.3-6.8 31.5-15.2 43.9-25.5V432c0 44.2-86 80-192 80S0 476.2 0 432V396.6c12.5 10.3 27.6 18.7 43.9 25.5C83.4 438.6 135.8 448 192 448z"),
    "envelope": ("0 0 512 512",
        "M48 64C21.5 64 0 85.5 0 112c0 15.1 7.1 29.3 19.2 38.4L236.8 313.6c11.4 8.5 27 8.5 38.4 0L492.8 150.4c12.1-9.1 19.2-23.3 19.2-38.4c0-26.5-21.5-48-48-48H48zM0 176V384c0 35.3 28.7 64 64 64H448c35.3 0 64-28.7 64-64V176L294.4 339.2c-22.8 17.1-54 17.1-76.8 0L0 176z"),
    "file-signature": ("0 0 576 512",
        "M64 0C28.7 0 0 28.7 0 64V448c0 35.3 28.7 64 64 64H320c35.3 0 64-28.7 64-64V428.7c-2.7 1.1-5.4 2-8.2 2.7l-60.1 15c-3 .7-6 1.2-9 1.4c-.9 .1-1.8 .2-2.7 .2H240c-6.1 0-11.6-3.4-14.3-8.8l-8.8-17.7c-1.7-3.4-5.1-5.5-8.8-5.5s-7.2 2.1-8.8 5.5l-8.8 17.7c-2.9 5.9-9.2 9.4-15.7 8.8s-12.1-5.1-13.9-11.3L144 381l-9.8 32.8c-6.1 20.3-24.8 34.2-46 34.2H80c-8.8 0-16-7.2-16-16s7.2-16 16-16h8.2c7.1 0 13.3-4.6 15.3-11.4l14.9-49.5c3.4-11.3 13.8-19.1 25.6-19.1s22.2 7.8 25.6 19.1l11.6 38.6c7.4-6.2 16.8-9.7 26.8-9.7c15.9 0 30.4 9 37.5 23.2l4.4 8.8h8.9c-3.1-8.8-3.7-18.4-1.4-27.8l15-60.1c2.8-11.3 8.6-21.5 16.8-29.7L384 203.6V160H256c-17.7 0-32-14.3-32-32V0H64zM256 0V128H384L256 0zM549.8 139.7c-15.6-15.6-40.9-15.6-56.6 0l-29.4 29.4 71 71 29.4-29.4c15.6-15.6 15.6-40.9 0-56.6l-14.4-14.4zM311.9 321c-4.1 4.1-7 9.2-8.4 14.9l-15 60.1c-1.4 5.5 .2 11.2 4.2 15.2s9.7 5.6 15.2 4.2l60.1-15c5.6-1.4 10.8-4.3 14.9-8.4L512.1 262.7l-71-71L311.9 321z"),
    "money-bill-wave": ("0 0 576 512",
        "M0 112.5V422.3c0 18 10.1 35 27 41.3c87 32.5 174 10.3 261-11.9c79.8-20.3 159.6-40.7 239.3-18.9c23 6.3 48.7-9.5 48.7-33.4V89.7c0-18-10.1-35-27-41.3C462 15.9 375 38.1 288 60.3C208.2 80.6 128.4 100.9 48.7 79.1C25.6 72.8 0 88.6 0 112.5zM288 352c-44.2 0-80-43-80-96s35.8-96 80-96s80 43 80 96s-35.8 96-80 96zM64 352c35.3 0 64 28.7 64 64H64V352zm64-208c0 35.3-28.7 64-64 64V144h64zM512 304v64H448c0-35.3 28.7-64 64-64zM448 96h64v64c-35.3 0-64-28.7-64-64z"),
    "user": ("0 0 448 512",
        "M224 256A128 128 0 1 0 224 0a128 128 0 1 0 0 256zm-45.7 48C79.8 304 0 383.8 0 482.3C0 498.7 13.3 512 29.7 512H418.3c16.4 0 29.7-13.3 29.7-29.7C448 383.8 368.2 304 269.7 304H178.3z"),
    "user-group": ("0 0 640 512",
        "M96 128a128 128 0 1 1 256 0A128 128 0 1 1 96 128zM0 482.3C0 383.8 79.8 304 178.3 304h91.4C368.2 304 448 383.8 448 482.3c0 16.4-13.3 29.7-29.7 29.7H29.7C13.3 512 0 498.7 0 482.3zM609.3 512H471.4c5.4-9.4 8.6-20.3 8.6-32v-8c0-60.7-27.1-115.2-69.8-151.8c2.4-.1 4.7-.2 7.1-.2h61.4C567.8 320 640 392.2 640 481.3c0 17-13.8 30.7-30.7 30.7zM432 256c-31 0-59-12.6-79.3-32.9C372.4 196.5 384 163.6 384 128c0-26.8-6.6-52.1-18.3-74.3C384.3 40.1 407.2 32 432 32c61.9 0 112 50.1 112 112s-50.1 112-112 112z"),
}

# =====================================================================================
# Eksempel (alt er oppdiktet)
# =====================================================================================
SKOLEAR = "2026-27"
FORNAVN, ETTERNAVN, KORTNAVN = "Ragnhild", "Nordvik", "RANO"
FODSELSDATO, FODSELSNR = "14.03.1984", "14038499007"
TYPE_FNR = "Norsk fødselsnr/D-nummer, elleve siffer"
STARTDATO = "01.08.2018"
ANSIENNITET_FRA = "01.08.2016"          # 10 hele år høsten 2026
STILLINGSKODE = "Adjunkt (7962)"
TILSETTINGSKODE = "Fast ansatt (FA)"
UTDANNINGSKODE = "Utdanning som gir adjunktkompetanse, bygd på lærerutdanning"
HJEMMEL = "Pedagogisk personal (10114)"
GRUNNLONN = 647900                      # Adjunkt, 10 år, lønnstabellen 2026
PERSONLIG_TILLEGG = 12000
RADGIVER, SAMLINGSSTYRER, IKT = 20000, 0, 0
ANDRE_TILLEGG = 0
SUM_FUNKSJON = RADGIVER + SAMLINGSSTYRER + IKT
ARSLONN = GRUNNLONN + PERSONLIG_TILLEGG
BRUTTO = ARSLONN + SUM_FUNKSJON + ANDRE_TILLEGG

# Ansattlisten: (etternavn, fornavn, kortnavn)
ANSATTE = [
    ("Berge", "Ingrid", "INBE"), ("Dahl", "Sigurd", "SIDA"), ("Eide", "Sunniva", "SUEI"),
    ("Haugen", "Astrid", "ASHA"), ("Lien", "Gunnar", "GULI"), ("Moen", "Solveig", "SOMO"),
    ("Nordvik", "Ragnhild", "RANO"), ("Solberg", "Eirik", "EISO"), ("Strand", "Liv", "LIST"),
    ("Vik", "Håkon", "HAVI"),
]

# Ledetekster som ble rettet i appen 23.12.2026 (før: «Avjørelse» og «Tildato (f.o.m.)»).
TEKST_AVGJORELSE = "Avgjørelse"
TEKST_TILDATO = "Tildato (t.o.m.)"


def kr(v):
    """Beløp slik skjermbildet viser dem: mellomrom som tusenskille."""
    return ("{:,}".format(v)).replace(",", "&nbsp;")


# =====================================================================================
# Byggeklosser
# =====================================================================================
def ik(navn_, h=16, farge="currentColor", stil=""):
    """Font Awesome-ikon som innebygd SVG."""
    vb, d = IKONER[navn_]
    b = float(vb.split()[2])
    return ('<svg class="ik" style="height:%gpx;width:%.1fpx;%s" viewBox="%s"><path fill="%s" d="%s"/></svg>'
            % (h, h * b / 512.0, stil, vb, farge, d))


def strek_ikon(innhold, b=22, h=22, farge="#161513", tykk=2.0):
    return ('<svg class="ik" style="width:%gpx;height:%gpx" viewBox="0 0 24 24" fill="none" stroke="%s" stroke-width="%g" '
            'stroke-linecap="round" stroke-linejoin="round">%s</svg>' % (b, h, farge, tykk, innhold))


GRONN, ROD, ORANSJE = "#3b7d27", "#b3261e", "#ac630c"


def i_blyant(s=16):
    return strek_ikon('<path d="M3 21l1.2-5.2L16.6 3.4a2 2 0 0 1 2.8 0l1.2 1.2a2 2 0 0 1 0 2.8L8.2 19.8 3 21z"/>'
                      '<path d="M14.5 5.5l4 4"/>', s, s, ORANSJE, 2)


def i_soppel(s=16):
    return strek_ikon('<path d="M3 6h18"/><path d="M9 6V3.2h6V6"/><path d="M5 6l1 15h12l1-15"/>'
                      '<path d="M9.7 10v7M12 10v7M14.3 10v7"/>', s, s, ROD, 2)


def i_kryss(s=16, farge=ROD):
    return strek_ikon('<path d="M5 5l14 14M19 5L5 19"/>', s, s, farge, 2.4)


def i_lagre(s=16, farge="#fff"):
    return strek_ikon('<path d="M4 4h12.5L20 7.5V20H4z"/><path d="M7.5 4v5h8V4"/><rect x="8" y="13" width="8" height="5"/>',
                      s, s, farge, 2.2)


def i_pluss(s=17):
    return strek_ikon('<path d="M12 4v16M4 12h16"/>', s, s, GRONN, 2.6)


def i_last_ned(s=16):
    return strek_ikon('<path d="M12 3.5v11.5M7 10.5l5 5 5-5"/><path d="M4 16.5V20h16v-3.5"/>', s, s, GRONN, 2.2)


def i_last_opp(s=16, farge="#161513"):
    return strek_ikon('<path d="M12 15.5V4M7 8.5l5-5 5 5"/><path d="M4 16.5V20h16v-3.5"/>', s, s, farge, 2.2)


def i_hake(s=16):
    return strek_ikon('<path d="M4.5 12.5l5 5 10-11"/>', s, s, GRONN, 2.8)


def i_kalender(s=18):
    return strek_ikon('<rect x="3.5" y="5" width="17" height="15.5" rx="1.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
                      s, s, "#161513", 1.8)


def hake(paa=True):
    """Haken (eller krysset) i lesevisningen."""
    if paa:
        return strek_ikon('<path d="M4.5 12.5l5 5 10-11"/>', 15, 15, GRONN, 2.8)
    return i_kryss(14)


def boks(paa=True):
    """Avkrysningsboks."""
    if not paa:
        return '<span class="cb av"></span>'
    return ('<span class="cb"><svg viewBox="0 0 16 16"><path d="M3.5 8.4l3 3 6-6.6" fill="none" stroke="#fff" '
            'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>')


def radio(paa=False):
    return '<span class="radio%s"></span>' % (" paa" if paa else "")


def knapp(tekst, ikon, klasse=""):
    return '<span class="knapp %s">%s<b>%s</b></span>' % (klasse, ikon, tekst)


def linje(etikett, verdi, klasse=""):
    return '<div class="ln %s">%s: <b>%s</b></div>' % (klasse, etikett, verdi)


def kolonne(ikon, tittel, innhold):
    return ('<div class="kol"><div class="koltittel">%s%s</div>%s</div>'
            % (ik(ikon, 17, "#0572ce", "margin-right:8px;vertical-align:-2px"), tittel, innhold))


def felt(etikett, verdi, klasse="", ekstra=""):
    """Tekstfelt med ledeteksten inni. Uten verdi står ledeteksten alene, slik et tomt felt gjør."""
    if verdi:
        inn = '<span class="et">%s</span><span class="v">%s</span>' % (etikett, verdi)
    else:
        inn = '<span class="hint">%s</span>' % etikett
    return '<div class="felt %s"><span class="inn">%s</span>%s</div>' % (klasse, inn, ekstra)


def velger(etikett, verdi, klasse=""):
    return felt(etikett, verdi, "velg " + klasse, '<span class="pil"></span>')


def dato(etikett, verdi, klasse=""):
    return felt(etikett, verdi, klasse, '<span class="kal">%s</span>' % i_kalender())


def tekstomrade(etikett, verdi, hoyde=84, klasse=""):
    if verdi:
        inn = '<span class="et">%s</span><span class="v fler">%s</span>' % (etikett, verdi)
    else:
        inn = '<span class="hint">%s</span>' % etikett
    return ('<div class="felt omrade %s" style="height:%dpx"><span class="inn">%s</span></div>' % (klasse, hoyde, inn))


def tabell(kolonner, rader, klasse="", radklasser=None):
    """kolonner: (tittel, bredde eller None, klasse). rader: lister med celleinnhold (HTML).

    Sorteringspilene er ikke tegnet: tabellene viser dem først når pekeren står over en kolonnetittel."""
    d = ['<table class="ojt %s"><colgroup>%s</colgroup><tr>'
         % (klasse, "".join('<col style="width:%gpx">' % k[1] if k[1] else '<col>' for k in kolonner))]
    for k in kolonner:
        d.append('<th class="%s"><div class="hd"><span>%s</span></div></th>' % (k[2], k[0]))
    d.append('</tr>')
    for i, rad in enumerate(rader):
        rk = radklasser[i] if radklasser else ""
        d.append('<tr class="%s">%s</tr>' % (rk, "".join(
            '<td class="%s">%s</td>' % (kolonner[j][2], c) for j, c in enumerate(rad))))
    d.append('</table>')
    return "".join(d)


def valg(*ikoner):
    """Ikonknappene i kolonnen Valg."""
    return '<span class="valg">%s</span>' % "".join('<span class="ikn">%s</span>' % i for i in ikoner)


CSS = """
* { box-sizing: border-box; }
html, body { margin: 0; background: #fff; }
body { font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif; color: #161513; font-size: 16px; }
#ramme { position: relative; background: #f5f4f2; overflow: hidden; }
svg { display: block; }
svg.ik { display: inline-block; vertical-align: middle; flex: 0 0 auto; }
b { font-weight: 700; }
.apphode { position: relative; display: flex; align-items: center; justify-content: space-between; height: 60px;
  padding: 0 34px 0 30px; border-bottom: 4px solid #d5dde0; background: #fff; }
.apphode .tittel { position: absolute; left: 0; right: 0; text-align: center; font-size: 26px; font-weight: 700; }
.apphode .hoyre { display: flex; align-items: center; gap: 22px; }
.arvelger { display: inline-flex; align-items: center; justify-content: space-between; width: 136px; height: 44px;
  border: 1px solid #8b8d8f; border-radius: 4px; background: #fff; padding: 0 14px; font-size: 16px; }
.pil { width: 0; height: 0; border-left: 5px solid transparent; border-right: 5px solid transparent;
  border-top: 6px solid #161513; flex: 0 0 auto; }
.flate { padding: 16px; }
.panel { background: #fff; border: 1px solid #e3e1de; border-radius: 6px; box-shadow: 0 3px 8px rgba(0,0,0,.10);
  padding: 16px; }
.panel + .panel { margin-top: 16px; }
.personkort { border-left: 4px solid #0572ce; }
.hoderad { display: flex; align-items: center; gap: 16px; margin-bottom: 16px; }
.avatar { width: 64px; height: 64px; border-radius: 8px; background: #6b6560; color: #fff; font-size: 24px; font-weight: 600;
  display: flex; align-items: center; justify-content: center; flex: 0 0 auto; }
.navneblokk { flex: 1 1 auto; }
.navneblokk h2 { margin: 0; font-size: 24px; font-weight: 700; line-height: 1.2; }
.chips { display: flex; gap: 6px; margin-top: 6px; }
.chip { display: inline-flex; align-items: center; padding: 3px 12px; border-radius: 14px; font-size: 12.8px; font-weight: 500;
  line-height: 1.4; white-space: nowrap; }
.chip svg { margin-right: 6px; opacity: .85; }
.chip.info { background: #e3f2fd; color: #0d47a1; }
.knapp { display: inline-flex; align-items: center; gap: 8px; height: 36px; padding: 0 14px; border: 1px solid #8b8d8f;
  border-radius: 4px; background: #fff; font-size: 13.75px; white-space: nowrap; flex: 0 0 auto; }
.knapp.cta { background: #312d2a; border-color: #312d2a; color: #fff; }
.knapp.lg { height: 44px; padding: 0 16px; font-size: 16px; }
.knapp.md { height: 40px; font-size: 15px; }
.kol4 { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; }
.koltittel { font-size: 16px; font-weight: 700; margin-bottom: 8px; }
.ln { font-size: 13.75px; line-height: 1.5; }
.ln.stor { margin-top: 4px; }
.ln.stor b { font-size: 16px; }
.faner { display: flex; gap: 4px; border-bottom: 1px solid #dedcd9; margin-bottom: 12px; }
.fane { display: flex; align-items: center; height: 46px; padding: 0 16px; font-size: 16px; font-weight: 600; color: #6f6d6a;
  white-space: nowrap; }
.fane.valgt { color: #161513; box-shadow: inset 0 -3px 0 #161513; }
.verktoy { display: flex; justify-content: flex-end; gap: 8px; margin-bottom: 12px; }
.redigerkort { background: #e4f1e1; border: 1px solid #d3e5cf; border-left: 4px solid #4caf50; border-radius: 6px;
  padding: 16px; box-shadow: 0 1px 4px rgba(0,0,0,.08); }
.felt { position: relative; display: flex; align-items: center; justify-content: space-between; height: 52px;
  border: 1px solid #8b8d8f; border-radius: 4px; background: #fff; padding: 0 12px; margin-bottom: 16px; }
.felt:last-child { margin-bottom: 0; }
.felt .inn { display: flex; flex-direction: column; justify-content: center; line-height: 1.25; min-width: 0; flex: 1 1 auto; }
.felt .et { font-size: 12px; font-weight: 600; color: #5c5a57; white-space: nowrap; }
.felt .v { font-size: 16px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.felt .v.fler { white-space: normal; line-height: 1.35; }
.felt .hint { font-size: 16px; color: #6f6d6a; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.felt .kal { margin-left: 10px; flex: 0 0 auto; }
.felt.velg .pil { margin-left: 10px; }
.felt.laast { background: #eceae7; border-color: #d1cecb; }
.felt.laast .et, .felt.laast .v, .felt.laast .hint { color: #8d8b88; }
.felt.les { background: transparent; border-color: transparent; padding-left: 0; }
.felt.omrade { align-items: flex-start; padding-top: 8px; }
.felt.omrade .inn { justify-content: flex-start; }
.felt.omrade .hint { padding-top: 6px; }
.avkryss { position: relative; display: flex; align-items: center; gap: 10px; min-height: 36px; margin-bottom: 16px;
  font-size: 16px; line-height: 1.3; }
.cb { display: inline-flex; width: 18px; height: 18px; border-radius: 3px; background: #161513; flex: 0 0 auto; }
.cb.av { background: #fff; border: 2px solid #5c5a57; }
.cb svg { width: 100%; height: 100%; }
.radio { display: inline-block; width: 18px; height: 18px; border-radius: 9px; border: 2px solid #5c5a57; background: #fff;
  flex: 0 0 auto; }
.radio.paa { border: 6px solid #161513; }
/* Ansattlisten */
.sideark { background: #fff; padding: 16px 24px 24px 24px; }
.rad { display: flex; align-items: center; gap: 12px; margin-bottom: 10px; }
.rad .felt { margin-bottom: 0; }
table.ojt { border-collapse: collapse; table-layout: fixed; width: 100%; font-size: 16px; }
table.ojt th { text-align: left; font-weight: 600; padding: 6px 12px; height: 44px; vertical-align: middle;
  border-top: 1px solid #d9d9d6; border-bottom: 1px solid #d9d9d6; border-right: 1px solid #ececea; }
table.ojt th .hd { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
table.ojt th .hd span { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
table.ojt td { padding: 0 12px; height: 34px; border-bottom: 1px solid #e4e4e2; border-right: 1px solid #ececea;
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
table.ojt th:last-child, table.ojt td:last-child { border-right: none; }
table.ojt tr.valgt td { background: #e4f0fa; }
table.ojt.liten { font-size: 13.75px; }
table.ojt.liten th { padding: 6px 8px; }
table.ojt.liten td { height: 40px; padding: 0 8px; }
table.ojt td.utgaatt { color: #b3261e; }
table.ojt tr.gronn td { background: #d6efd0; }
table.ojt tr.rod td { background: #ffe4df; }
table.ojt tr.gul td { background: #fdf0c8; }
.valg { display: inline-flex; gap: 14px; align-items: center; padding-left: 4px; }
.ikn { display: inline-flex; }
.deltittel { font-size: 16px; font-weight: 700; margin: 0 0 8px 0; }
.slipp { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; width: 300px;
  height: 104px; border: 1px dashed #8b8d8f; border-radius: 6px; background: #fbfaf9; text-align: center; }
.slipp b { font-size: 16px; }
.slipp span { font-size: 13.75px; color: #5c5a57; }
.slipp.liten { width: 300px; height: 64px; flex: 0 0 auto; }
.slipp.liten b { font-size: 14px; }
.slipp.liten span { font-size: 12px; }
/* Dialoger */
.dialogflate { padding: 22px; }
.dialog { background: #fff; border: 1px solid #d9d7d4; border-radius: 6px; box-shadow: 0 8px 26px rgba(0,0,0,.22);
  margin: 0 auto; }
.dtittel { display: flex; align-items: center; justify-content: space-between; padding: 18px 22px 10px 22px;
  font-size: 20px; font-weight: 700; }
.dkropp { padding: 6px 22px 6px 22px; }
.dfot { display: flex; justify-content: flex-end; gap: 8px; padding: 14px 22px 18px 22px; }
.dundertittel { font-size: 18px; font-weight: 700; margin: 4px 0 10px 0; }
.dboks { border: 1px solid #e3e1de; border-radius: 6px; padding: 14px; }
.dboks + .dboks { margin-top: 14px; }
.lesefelt { display: flex; flex-direction: column; line-height: 1.3; margin: 0 28px 12px 0; }
.lesefelt .et { font-size: 12px; font-weight: 600; color: #5c5a57; }
.lesefelt .v { font-size: 16px; }
.flyt { display: flex; flex-wrap: wrap; align-items: flex-start; }
.radiosett { margin-bottom: 14px; }
.radiosett .et { font-size: 12px; font-weight: 600; color: #5c5a57; margin-bottom: 6px; }
.radiosett .valgene { display: flex; flex-direction: column; gap: 10px; }
.radiosett .v { display: flex; align-items: center; gap: 10px; font-size: 16px; }
.hjelp { font-size: 12px; color: #5c5a57; margin: -10px 0 14px 2px; }
"""


def apphode(tittel):
    hjelp = ('<svg class="ik" style="width:26px;height:26px" viewBox="0 0 26 26"><circle cx="13" cy="13" r="12" fill="#0572ce"/>'
             '<text x="13" y="19" text-anchor="middle" font-size="17" font-weight="700" fill="#fff" '
             'font-family="Helvetica, Arial, sans-serif">?</text></svg>')
    return ('<div class="apphode">%s<span class="tittel">%s</span><span class="hoyre">'
            '<span class="arvelger">%s<span class="pil"></span></span>%s</span></div>'
            % (ik("bars", 21), tittel, SKOLEAR, hjelp))


def side(tittel, innhold, bredde):
    return ('<!DOCTYPE html><html lang="nb"><head><meta charset="utf-8"><title>%s</title><style>%s</style></head>'
            '<body><div id="ramme" style="width:%gpx">%s</div><script>var r=document.getElementById("ramme").getBoundingClientRect();'
            'document.title=Math.ceil(r.width)+"x"+Math.ceil(r.height);</script></body></html>' % (tittel, CSS, bredde, innhold))


def ta_bilde(html, filnavn, ut, arbeid):
    """Skriver HTML-en til arbeidsmappen, måler rammen og tar bildet i dobbel oppløsning."""
    ut = os.path.abspath(ut)
    kilde = os.path.join(os.path.abspath(arbeid), filnavn + ".html")
    with open(kilde, "w", encoding="utf-8") as f:
        f.write(html)
    # Egen profilmappe, slik at flere figurskript kan tegne samtidig.
    felles = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
              "--user-data-dir=" + os.path.join(os.path.abspath(arbeid), "chrome-profil")]
    dom = subprocess.run(felles + ["--dump-dom", "file://" + kilde], capture_output=True, text=True).stdout
    m = re.search(r"<title>(\d+)x(\d+)</title>", dom)
    if not m:
        raise SystemExit("fant ikke størrelsen for " + filnavn)
    b, h = int(m.group(1)), int(m.group(2))
    png = os.path.join(ut, filnavn + ".png")
    subprocess.run(felles + ["--force-device-scale-factor=2", "--window-size=%d,%d" % (b, h),
                             "--screenshot=" + png, "file://" + kilde], capture_output=True)
    print("%-36s %4d x %4d" % (filnavn + ".png", b, h))


BREDDE = 1120
FANER = ["Ansettelse", "Undervisningsfag", "Fravær", "Permisjon", "Mappe", "Merknad", "Budsjettkoder"]


def fanerad(valgt):
    return '<div class="faner">%s</div>' % "".join(
        '<div class="fane%s">%s</div>' % (" valgt" if n == valgt else "", n) for n in FANER)


def fanepanel(valgt, innhold, bredde=BREDDE):
    """Bare panelet med fanene, uten personkortet over."""
    panel = '<div class="panel">%s%s</div>' % (fanerad(valgt), innhold)
    return side("Ansatt", '<div class="flate">' + panel + '</div>', bredde)


def dialog(tittel, kropp, fot, bredde):
    d = ('<div class="dialog" style="width:%dpx"><div class="dtittel"><span>%s</span>%s</div>'
         '<div class="dkropp">%s</div><div class="dfot">%s</div></div>'
         % (bredde, tittel, i_kryss(16, "#161513"), kropp, fot))
    return side(tittel, '<div class="dialogflate">' + d + '</div>', bredde + 44)


def avbryt_lagre(lagre="Lagre"):
    return knapp("Avbryt", i_kryss(), "lg") + knapp(lagre, i_lagre(17, GRONN), "lg")


# =====================================================================================
# Ansattlisten
# =====================================================================================
def fig_liste():
    sok = felt("Søk på ansattnr, etternavn, fornavn, brukernavn(kort)...", "", "", "")
    rad = ('<div class="rad"><div style="width:420px">%s</div>'
           '<span class="avkryss" style="margin:0 6px 0 4px">%sInkluder sluttede</span>%s</div>'
           % (sok, boks(False), knapp("Legg til ny ansatt...", i_pluss(), "lg")))
    kol = [("Etternavn", None, ""), ("Fornavn", None, ""), ("Brukernavn", None, "")]
    rader = [[e, f, k] for e, f, k in ANSATTE]
    ark = '<div class="sideark">%s%s</div>' % (rad, tabell(kol, rader))
    return side("Ansatt", apphode("Ansatt") + ark, 1000)


# =====================================================================================
# Dialogen «Opprett ny ansatt»
# =====================================================================================
def fig_ny():
    kropp = "".join([
        felt("Brukernavn(kort)", "SUEI"),
        dato("Fødselsdato (dd.mm.åååå)", "23.05.1991"),
        velger("Type fødselsnr", TYPE_FNR),
        felt("Fødselsnr", "23059199912"),
        felt("Fornavn", "Sunniva"),
        felt("Etternavn", "Eide"),
    ])
    return dialog("Opprett ny ansatt", kropp, avbryt_lagre(), 400)


# =====================================================================================
# Personkortet og fanen Ansettelse
# =====================================================================================
def personkort_hode(rediger=False):
    if rediger:
        knapper = knapp("Avbryt", i_kryss()) + knapp("Lagre", i_lagre(), "cta")
        slipp = ('<div class="slipp liten"><b>Endre profilbilde</b>'
                 '<span>Velg eller slipp bildefil her (JPEG/PNG)</span></div>')
    else:
        knapper = knapp("Rediger", i_blyant()) + knapp("Slett...", i_soppel())
        slipp = ""
    return ('<div class="hoderad">%s<div class="avatar">%s%s</div>%s<div class="navneblokk"><h2>%s %s</h2>'
            '<div class="chips"><span class="chip info">%sPedagogisk ansatt</span></div></div>%s</div>'
            % (ik("arrow-left", 18, "#161513", "margin:0 6px"), FORNAVN[0], ETTERNAVN[0], slipp, FORNAVN, ETTERNAVN,
               ik("chalkboard-user", 12), knapper))


def personkort():
    personalia = "".join([
        linje("Fornavn", FORNAVN), linje("Etternavn", ETTERNAVN), linje("Fødselsdato", FODSELSDATO),
        linje("Fødselsnr", FODSELSNR), linje("Brukernavn(kort)", KORTNAVN),
        linje("Brukernavn", "ragnhild.nordvik"), linje("Ansattnr", "104233")])
    kontakt = "".join([
        linje("Adresse", "Storgata 12"), linje("Postnr", "0155"), linje("Poststed", "Oslo"),
        linje("E-post privat", "ragnhild@example.no"), linje("E-post arbeid", "rano@example.no"),
        linje("Mobil", "12 34 56 78"), linje("Tlf arbeid", "")])
    parorende = "".join([
        linje("Navn", "Olav Nordvik"), linje("Adresse", "Storgata 12"), linje("Postnr", "0155"),
        linje("Poststed", "Oslo"), linje("Tlf arbeid", ""), linje("Mobil", "12 34 56 70")])
    diverse = ('<div class="ln">Eksport: %s</div><div class="ln">Inngår jubileum: %s</div>%s%s'
               % (hake(), hake(), linje("Avdelinger", ""), linje("Forening", "Utdanningsforbundet")))
    return ('<div class="panel personkort">%s<div class="kol4">%s%s%s%s</div></div>'
            % (personkort_hode(), kolonne("user", "Personalia", personalia),
               kolonne("envelope", "Kontaktopplysninger", kontakt),
               kolonne("user-group", "Pårørende", parorende), kolonne("circle-info", "Diverse", diverse)))


def ansettelse_les():
    ansettelse = "".join([
        linje("Startdato", STARTDATO), linje("Sluttdato", ""), linje("Prosent", "100 %"),
        '<div class="ln">Pedagogisk ansatt: %s</div>' % hake(), linje("Lønnsansiennitet fra", ANSIENNITET_FRA)])
    stilling = "".join([
        linje("Stillingskode", STILLINGSKODE), linje("Tilsettingskode", TILSETTINGSKODE),
        linje("Utdanningskode", UTDANNINGSKODE), linje("Hjemmel", HJEMMEL)])
    funksjon = "".join([
        linje("Rådgiver", kr(RADGIVER)), linje("Samlingsstyrer", kr(SAMLINGSSTYRER)), linje("Systemansvar IKT", kr(IKT))])
    lonn = "".join([
        linje("Grunnlønn", kr(GRUNNLONN)), linje("Personlig tillegg", kr(PERSONLIG_TILLEGG)), linje("Årslønn", kr(ARSLONN)),
        linje("Sum funksjonstillegg", kr(SUM_FUNKSJON)), linje("Andre tillegg", kr(ANDRE_TILLEGG)),
        linje("Brutto årslønn", kr(BRUTTO), "stor")])
    return ('<div class="verktoy">%s</div><div class="kol4">%s%s%s%s</div>'
            % (knapp("Rediger", i_blyant()),
               kolonne("file-signature", "Ansettelse", ansettelse), kolonne("briefcase", "Stilling", stilling),
               kolonne("coins", "Funksjonstillegg (kr/år)", funksjon),
               kolonne("money-bill-wave", "Lønnsplassering (kr/år)", lonn)))


def fig_personkort():
    fane = '<div class="panel">%s%s</div>' % (fanerad("Ansettelse"), ansettelse_les())
    return side("Ansatt", apphode("Ansatt") + '<div class="flate">' + personkort() + fane + '</div>', BREDDE)


def fig_rediger():
    """Personkortet i redigering."""
    personalia = "".join([
        felt("Fornavn", FORNAVN), felt("Etternavn", ETTERNAVN), dato("Fødselsdato", FODSELSDATO),
        velger("Type fødselsnr", TYPE_FNR), felt("Fødselsnr", FODSELSNR), felt("Brukernavn(kort)", KORTNAVN),
        felt("Brukernavn", "ragnhild.nordvik")])
    kontakt = "".join([
        felt("Adresse", "Storgata 12"), felt("Adresse 2", ""), felt("Postnr", "0155"), felt("Poststed", "Oslo", "les"),
        felt("E-post privat", "ragnhild@example.no"), felt("E-post arbeid", "rano@example.no"),
        felt("Mobil", "12 34 56 78"), felt("Tlf arbeid", "")])
    parorende = "".join([
        felt("Pårørende navn", "Olav Nordvik"), felt("Pårørende adresse", "Storgata 12"),
        felt("Pårørende postnr", "0155"), felt("Pårørende poststed", "Oslo", "les"),
        felt("Pårørende tlf arbeid", ""), felt("Pårørende mobil", "12 34 56 70")])
    diverse = "".join([
        '<div class="avkryss">%s<span>Inngår i eksport til evt. læringsplattform og Feide</span></div>' % boks(),
        '<div class="avkryss">%s<span>Inngår på jubileumslisten</span></div>' % boks(),
        velger("Velg avdeling", ""), velger("Velg forening", "Utdanningsforbundet")])
    kort = ('<div class="redigerkort"><div class="kol4">%s%s%s%s</div></div>'
            % (kolonne("user", "Personalia", personalia), kolonne("envelope", "Kontaktopplysninger", kontakt),
               kolonne("user-group", "Pårørende", parorende), kolonne("circle-info", "Diverse", diverse)))
    panel = '<div class="panel personkort">%s%s</div>' % (personkort_hode(rediger=True), kort)
    return side("Ansatt", '<div class="flate">' + panel + '</div>', BREDDE)


def fig_ansettelse_rediger():
    """Fanen Ansettelse i redigering."""
    ansettelse = "".join([
        dato("Startdato", STARTDATO), dato("Sluttdato", ""), felt("Prosent", "100"),
        '<div class="avkryss">%sPedagogisk ansatt</div>' % boks(),
        dato("Lønnsansiennitet fra dato", ANSIENNITET_FRA)])
    stilling = "".join([
        velger("Stillingskode", STILLINGSKODE), velger("Tilsettingskode", TILSETTINGSKODE),
        velger("Utdanningskode", UTDANNINGSKODE), velger("Hjemmel", HJEMMEL)])
    funksjon = "".join([
        felt("Rådgiver", kr(RADGIVER)), felt("Samlingsstyrer", "0"), felt("Systemansvar IKT", "0")])
    lonn = "".join([
        felt("Grunnlønn", kr(GRUNNLONN), "laast"), felt("Personlig tillegg", kr(PERSONLIG_TILLEGG)),
        felt("Årslønn", kr(ARSLONN), "les"), felt("Sum funksjonstillegg", kr(SUM_FUNKSJON), "les"),
        felt("Andre tillegg", "0"), felt("Brutto årslønn", kr(BRUTTO), "les")])
    kort = ('<div class="redigerkort"><div class="kol4">%s%s%s%s</div></div>'
            % (kolonne("file-signature", "Ansettelse", ansettelse), kolonne("briefcase", "Stilling", stilling),
               kolonne("coins", "Funksjonstillegg (kr/år)", funksjon),
               kolonne("money-bill-wave", "Lønnsplassering (kr/år)", lonn)))
    verktoy = '<div class="verktoy">%s%s</div>' % (knapp("Avbryt", i_kryss()), knapp("Lagre", i_lagre(), "cta"))
    return fanepanel("Ansettelse", verktoy + kort)


# =====================================================================================
# Fanene Undervisningsfag, Fravær, Permisjon, Mappe og Budsjettkoder
# =====================================================================================
def fig_undervisningsfag():
    rad = ('<div class="rad">%s<div style="width:480px">%s</div></div>'
           % (knapp("Legg til...", i_pluss(), "lg"), felt("Filtrer på fagkode, fagnavn...", "")))
    kol = [("Valg", 96, ""), ("Fagkode", 130, ""), ("Gyldig til", 130, ""), ("Fagnavn", 330, ""), ("Merknad", None, "")]
    v = valg(i_blyant(), i_soppel())
    fag = [
        ("ENG1002", "31.07.2021", "Engelsk", "", True),
        ("ENG1007", "", "Engelsk", "60 studiepoeng", False),
        ("NOR1260", "", "Norsk", "", False),
        ("NOR1267", "", "Norsk hovedmål, skriftlig", "Mastergrad i nordisk", False),
        ("NOR1268", "", "Norsk sidemål, skriftlig", "", False),
        ("NOR1269", "", "Norsk, muntlig", "", False),
    ]
    rader = [[v, kode, '<span style="color:%s">%s</span>' % (ROD if utgaatt else "inherit", til), navn, merknad]
             for kode, til, navn, merknad, utgaatt in fag]
    return fanepanel("Undervisningsfag", rad + tabell(kol, rader, "liten"))


def fig_fravaer():
    rad = '<div class="rad">%s</div>' % knapp("Legg til...", i_pluss(), "lg")
    kol = [("Valg", 96, ""), ("Fradato", 110, ""), ("Tildato", 110, ""), ("Årsak", 150, ""), ("Egenmelding", 126, ""),
           ("Registrert", 110, ""), ("Merknad", None, ""), ("Sykemelding", 124, "")]
    v = valg(i_blyant(), i_soppel())
    rader = [
        [v, "23.11.2026", "04.12.2026", "Syk", "", "23.11.2026", "Sykemeldt i to uker", "25.11.2026"],
        [v, "12.10.2026", "12.10.2026", "Sykt barn", "", "12.10.2026", "", ""],
        [v, "17.09.2026", "18.09.2026", "Syk", "", "17.09.2026", "Influensa", ""],
        [v, "28.08.2026", "28.08.2026", "Velferdspermisjon", "", "24.08.2026", "Begravelse", ""],
    ]
    return fanepanel("Fravær", rad + tabell(kol, rader, "liten"))


def fig_fravaer_ny():
    kropp = "".join([
        dato("Fradato", "17.09.2026"), dato("Tildato", "18.09.2026"), velger("Årsak", "Syk"),
        tekstomrade("Merknad", "Influensa", 92), dato("Sykemelding", ""),
    ])
    return dialog("Registrer nytt fravær", kropp, avbryt_lagre(), 400)


def fig_permisjon():
    rad = '<div class="rad">%s</div>' % knapp("Legg til...", i_pluss(), "lg")
    kol = [("Valg", 72, ""), ("Prosent", 70, ""), ("Fradato", 92, ""), ("Tildato", 92, ""), ("Permisjonstype", 162, ""),
           ("Med lønn", 82, ""), ("Tekst", 132, ""), ("Behandlet", 92, ""), ("Behandlet av", 108, ""),
           ("Innvilget", 124, ""), ("Eksport", 70, ""), ("Kommentar", None, "")]
    v = valg(i_blyant(), i_soppel())
    rader = [
        # En ny søknad står med Eksport = Ja til den er behandlet.
        [v, "100%", "02.08.2027", "31.07.2028", "Utdanningspermisjon", "Nei", "Masterstudium", "", "",
         "Ikke behandlet", "Ja", ""],
        [v, "50%", "01.02.2027", "30.06.2027", "Utdanningspermisjon", "Nei", "Videreutdanning", "14.12.2026",
         "Ingrid Berge", "Innvilget u/lønn", "Ja", "Vikar er ordnet"],
        [v, "100%", "05.10.2026", "09.10.2026", "Velferdspermisjon", "Ja", "Flytting", "21.09.2026", "Ingrid Berge",
         "Innvilget u/lønn", "Ja", "Innvilget uten lønn"],
        [v, "100%", "24.08.2026", "28.08.2026", "Annen permisjon", "Nei", "Reise", "17.08.2026", "Ingrid Berge",
         "Avslått", "Nei", "Midt i skolestarten"],
    ]
    return fanepanel("Permisjon", rad + tabell(kol, rader, "liten", ["", "gronn", "gul", "rod"]), 1312)


def fig_permisjon_behandling():
    """Dialogen «Permisjonssøknad» når søknaden behandles: søknaden er låst, og delen Behandling er åpen."""
    def les(etikett, verdi):
        return '<span class="lesefelt"><span class="et">%s</span><span class="v">%s</span></span>' % (etikett, verdi)
    soknad = ('<div class="dundertittel">Søknad</div><div class="flyt">%s%s%s%s</div><div class="flyt">%s%s</div>'
              % (les("Prosent", "50"), les("Fradato (f.o.m.)", "01.02.2027"), les(TEKST_TILDATO, "30.06.2027"),
                 les("Tekst", "Videreutdanning"),
                 '<span class="lesefelt"><span class="et">Med lønn</span><span class="v">%s</span></span>' % boks(False),
                 les("Permisjonskode", "Utdanningspermisjon")))
    valgene = [("Ikke behandlet", False), ("Avslått", False), ("Innvilget m/lønn", False), ("Innvilget u/lønn", True)]
    radioer = "".join('<span class="v">%s%s</span>' % (radio(paa), t) for t, paa in valgene)
    behandling = ('<div class="dundertittel">Behandling</div>'
                  '<div class="radiosett"><div class="et">%s</div><div class="valgene">%s</div></div>'
                  '<div style="font-size:16px;margin-bottom:6px">Eksporter til Feide/LMS</div>'
                  '<div class="avkryss">%s<span>Angir om den ansatte skal eksporteres til ev. Feide og læringsplattform '
                  'i permisjonsperioden.</span></div>%s'
                  % (TEKST_AVGJORELSE, radioer, boks(), tekstomrade("Kommentar", "Vikar er ordnet", 84)))
    kropp = '<div class="dboks">%s</div><div class="dboks">%s</div>' % (soknad, behandling)
    return dialog("Permisjonssøknad", kropp, avbryt_lagre(), 800)


def fig_mappe():
    opp = ('<div class="deltittel">Opplasting</div><div class="slipp" style="margin:14px 0 16px 0">%s<b>Last opp dokument</b>'
           '<span>Velg eller slipp filer her</span></div>' % i_last_opp(20))
    kol = [("Valg", 84, ""), ("Tittel", 190, ""), ("Resymè", None, ""), ("Filnavn", 226, ""), ("Filstørrelse", 100, ""),
           ("Opprettet", 96, ""), ("Saksbehandler", 124, "")]
    v = valg(i_last_ned(), i_soppel())
    rader = [
        [v, "Arbeidsavtale", "Signert avtale, fast stilling", "arbeidsavtale_2018.pdf", "184 kB", "01.08.2018",
         "Ingrid Berge"],
        [v, "Vitnemål", "Lektorutdanning", "vitnemal.pdf", "1,2 MB", "20.06.2018", "Ingrid Berge"],
        [v, "Politiattest", "Fremvist ved tilsetting", "politiattest.pdf", "96 kB", "20.06.2018", "Ingrid Berge"],
        [v, "Medarbeidersamtale 2026", "", "medarbeidersamtale_2026.docx", "42 kB", "12.03.2026", "Eirik Solberg"],
    ]
    dok = ('<div class="panel" style="box-shadow:0 3px 8px rgba(0,0,0,.10)"><div class="deltittel">Dokumenter</div>%s</div>'
           % tabell(kol, rader, "liten"))
    return fanepanel("Mappe", opp + dok)


def fig_budsjettkoder():
    rad = '<div class="rad">%s</div>' % knapp("Legg til...", i_pluss(), "lg")
    kol = [("Valg", 96, ""), ("Prosent", 110, ""), ("Kode", 110, ""), ("Tekst", None, "")]
    v = valg(i_blyant(), i_soppel())
    rader = [[v, "20", "11800", "Bibliotek"], [v, "80", "10100", "Studiespesialisering"]]
    return fanepanel("Budsjettkoder", rad + tabell(kol, rader, "liten"), 900)


# =====================================================================================
# Figurene: filnavn (uten .png) og funksjonen som tegner
# =====================================================================================
FIGURER = [
    ("p_ansatt_liste", fig_liste),                              # ansattlisten med søk
    ("p_ansatt_ny", fig_ny),                                    # dialogen Opprett ny ansatt
    ("p_ansatt_personkort", fig_personkort),                    # personkortet og fanen Ansettelse
    ("p_ansatt_rediger", fig_rediger),                          # personkortet i redigering
    ("p_ansatt_ansettelse_rediger", fig_ansettelse_rediger),    # fanen Ansettelse i redigering
    ("p_ansatt_undervisningsfag", fig_undervisningsfag),        # fanen Undervisningsfag
    ("p_ansatt_fravaer", fig_fravaer),                          # fanen Fravær
    ("p_ansatt_fravaer_ny", fig_fravaer_ny),                    # dialogen Registrer nytt fravær
    ("p_ansatt_permisjon", fig_permisjon),                      # fanen Permisjon
    ("p_ansatt_permisjon_behandling", fig_permisjon_behandling),  # dialogen Permisjonssøknad under behandling
    ("p_ansatt_mappe", fig_mappe),                              # fanen Mappe
    ("p_ansatt_budsjettkoder", fig_budsjettkoder),              # fanen Budsjettkoder
]

if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    utmappe = sys.argv[1]
    os.makedirs(utmappe, exist_ok=True)
    ukjent = [n for n in sys.argv[2:] if n not in dict(FIGURER)]
    if ukjent:
        raise SystemExit("Ukjent figur: %s\nFigurene heter: %s" % (", ".join(ukjent), ", ".join(n for n, _ in FIGURER)))
    arbeid = tempfile.mkdtemp(prefix="lag_figurer_personal_ansatt_")
    try:
        for filnavn, tegn in FIGURER:
            if len(sys.argv) == 2 or filnavn in sys.argv[2:]:
                ta_bilde(tegn(), filnavn, utmappe, arbeid)
    finally:
        if os.environ.get("BEHOLD_HTML"):
            print("HTML-filene ligger i " + arbeid)
        else:
            shutil.rmtree(arbeid, ignore_errors=True)
