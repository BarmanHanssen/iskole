#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tegner skjermbildene til Personal > Fravær, Grupper, Brukernavn, Oppslagsdata og Rapporter
(iskole/docs/p_fravaer.md, p_grupper.md, p_brukernavn.md, p_oppslagsdata.md og p_rapporter.md).

Skjermbildene er etterligninger i HTML med oppdiktede data, tatt med hodeløs Chrome i dobbel
oppløsning. Ledetekster, kolonner, farger og oppbygging er hentet fra kildekoden til Personal
(repoet iskole_personal, src/ts/views og src/ts/viewModels), lest 23.12.2026. Skolen er den
oppdiktede Mønsterskolen, og alle navn, numre og adresser er laget for figurene. Fødselsnumrene
har med vilje feil kontrollsiffer. Lønnstabellen er den som gjelder for 2026 (samme tall som i
kompendiet om personalmodulen).

Ledetekstene «Avgjørelse» og «Tildato (t.o.m.)» i dialogen Permisjonssøknad følger appen etter
rettingen 23.12.2026 (før: «Avjørelse» og «Tildato (f.o.m.)»).

Bruk:  python3 figurer/lag_figurer_personal.py iskole/static/img [figurnavn ...]
Krever Google Chrome og filen lag_figurer_ikoner.json ved siden av skriptet
(ikoner fra Font Awesome Free, CC BY 4.0). Sett ARBEID=<mappe> for å beholde HTML-filene og
legge Chrome-profilen i en egen mappe.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
HER = os.path.dirname(os.path.abspath(__file__))
IKONER = json.load(open(os.path.join(HER, "lag_figurer_ikoner.json"), encoding="utf-8"))

# =====================================================================================
# Eksempel (alt er oppdiktet)
# =====================================================================================
SKOLEAR = "2026-27"

# Ledetekster som følger appen ordrett (se toppen av filen)
LEDETEKST_AVGJORELSE = "Avgjørelse"
LEDETEKST_TILDATO_PERMISJON = "Tildato (t.o.m.)"

# (etternavn, fornavn, timeplannavn, brukernavn, født, ansattnr, mobil)
ANSATTE = [
    ("Arnesen", "Sigurd", "SIAR", "sigarn", "02.05.1979", "104118", "12 34 56 11"),
    ("Bergheim", "Astrid", "ASBE", "astber", "23.09.1986", "104176", "12 34 56 12"),
    ("Brekke", "Kjersti", "KJBR", "kjebre", "11.01.1991", "104320", "12 34 56 13"),
    ("Engen", "Liv", "LIVE", "", "30.06.1995", "104512", "12 34 56 14"),
    ("Fjeldstad", "Eirik", "EIFJ", "eirfje", "17.11.1982", "104201", "12 34 56 15"),
    ("Haugland", "Ingeborg", "INHA", "inghau", "08.04.1974", "104057", "12 34 56 16"),
    ("Lien", "Harald", "HALI", "harlie", "26.02.1968", "104012", "12 34 56 17"),
    ("Myhre", "Solveig", "SOMY", "solmyh", "19.08.1989", "104288", "12 34 56 18"),
    ("Nordvik", "Ragnhild", "RANO", "ragnor", "14.03.1984", "104233", "12 34 56 78"),
    ("Sandvik", "Trygve", "TRSA", "", "05.12.1993", "104513", "12 34 56 19"),
    ("Solberg", "Torunn", "TOSO", "torsol", "21.07.1977", "104093", "12 34 56 20"),
    ("Tveit", "Gunnhild", "GUTV", "guntve", "09.10.1971", "104031", "12 34 56 21"),
    ("Vestre", "Håkon", "HAVE", "hakves", "28.01.1988", "104264", "12 34 56 22"),
    ("Ødegård", "Marit", "MAØD", "marode", "13.05.1996", "104514", "12 34 56 23"),
    ("Åsheim", "Jon", "JOÅS", "jonash", "04.09.1990", "104515", "12 34 56 24"),
]
REKTOR = "Gunnhild Tveit"

LONNSTABELL = [
    ("Adjunkt", [(0, 586400), (6, 601800), (8, 622000), (10, 647900), (16, 673200)]),
    ("Adjunkt med tilleggsutdanning", [(0, 624700), (6, 638900), (8, 652300), (10, 686000), (16, 735300)]),
]

# Fargene i Redwood-temaet (oj-redwood-min.css)
GRONN, ROD, ORANSJE, BLA = "#508223", "#d63b25", "#ac630c", "#227e9e"


def ugyldig_personnr(fodt, individ):
    """Fem siffer som sammen med fødselsdatoen IKKE er et gyldig fødselsnummer (feil kontrollsiffer)."""
    d = [int(c) for c in fodt[0:2] + fodt[3:5] + fodt[8:10] + individ]
    k1 = 11 - sum(a * b for a, b in zip(d, [3, 7, 6, 1, 8, 9, 4, 5, 2])) % 11
    k1 = 0 if k1 == 11 else k1
    feil = (k1 + 1) % 10 if k1 != 10 else 0      # alltid ulikt riktig første kontrollsiffer
    return "%s%d%d" % (individ, feil, (feil + 3) % 10)


# =====================================================================================
# Byggeklosser
# =====================================================================================
def ik(navn, h=16, farge="currentColor", stil=""):
    """Font Awesome-ikon som innebygd SVG."""
    vb, d = IKONER[navn]
    b = float(vb.split()[2])
    return ('<svg class="ik" style="height:%gpx;width:%.1fpx;%s" viewBox="%s"><path fill="%s" d="%s"/></svg>'
            % (h, h * b / 512.0, stil, vb, farge, d))


def strek_ikon(innhold, s=16, farge="#161513", tykk=2.0):
    return ('<svg class="ik" style="width:%gpx;height:%gpx" viewBox="0 0 24 24" fill="none" stroke="%s" stroke-width="%g" '
            'stroke-linecap="round" stroke-linejoin="round">%s</svg>' % (s, s, farge, tykk, innhold))


def i_blyant(s=16):
    return strek_ikon('<path d="M3 21l1.2-5.2L16.6 3.4a2 2 0 0 1 2.8 0l1.2 1.2a2 2 0 0 1 0 2.8L8.2 19.8 3 21z"/>'
                      '<path d="M14.5 5.5l4 4"/>', s, ORANSJE)


def i_soppel(s=16):
    return strek_ikon('<path d="M3 6h18"/><path d="M9 6V3.2h6V6"/><path d="M5 6l1 15h12l1-15"/>'
                      '<path d="M9.7 10v7M12 10v7M14.3 10v7"/>', s, ROD)


def i_kryss(s=16, farge=ROD):
    return strek_ikon('<path d="M5 5l14 14M19 5L5 19"/>', s, farge, 2.4)


def i_hake(s=16, farge=GRONN):
    return strek_ikon('<path d="M4.5 12.5l5 5 10-11"/>', s, farge, 2.6)


def i_lagre(s=16):
    return strek_ikon('<path d="M4 4h12.5L20 7.5V20H4z"/><path d="M7.5 4v5h8V4"/><rect x="8" y="13" width="8" height="5"/>',
                      s, GRONN, 2.0)


def i_kalender(s=18):
    return strek_ikon('<rect x="3.5" y="5" width="17" height="15.5" rx="1.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
                      s, "#161513", 1.8)


def i_pdf(s=15):
    return ik("r-file-pdf", s, "rgb(201,0,12)")


def i_excel(s=16):
    return strek_ikon('<path d="M6 2.5h8l4.5 4.5V21.5H6z"/><path d="M14 2.5V7h4.5"/><path d="M9.5 11.5l5 6M14.5 11.5l-5 6"/>',
                      s, "rgb(31,102,57)", 1.8)


def i_sorter():
    return ('<svg class="ik" viewBox="0 0 12 18" style="width:11px;height:17px" fill="none" stroke="#161513" '
            'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M2 7l4-4 4 4M2 11l4 4 4-4"/></svg>')


def kn(tekst, ikon="", str_="md", klasse=""):
    """Knapp med ramme (chroming outlined), størrelse sm, md eller lg."""
    return '<span class="kn %s %s">%s<b>%s</b></span>' % (str_, klasse, ikon, tekst)


def cb(tilstand=False):
    """Avkrysningsboks: False, True eller 'delvis'."""
    if tilstand == "delvis":
        return '<span class="cb paa">%s</span>' % strek_ikon('<path d="M6 12h12"/>', 14, "#fff", 3)
    if tilstand:
        return '<span class="cb paa">%s</span>' % strek_ikon('<path d="M5 12.5l4.5 4.5 9.5-10"/>', 14, "#fff", 3)
    return '<span class="cb"></span>'


def rb(paa=False):
    return '<span class="rb%s"></span>' % (" paa" if paa else "")


def felt(etikett, verdi="", klasse="", ekstra="", stil=""):
    """Tekstfelt med ledeteksten inni. Uten verdi står ledeteksten som i et tomt felt."""
    if verdi:
        inn = '<span class="et">%s</span><span class="v">%s</span>' % (etikett, verdi)
    else:
        inn = '<span class="tom">%s</span>' % etikett
    return '<div class="felt %s" style="%s"><span class="inn">%s</span>%s</div>' % (klasse, stil, inn, ekstra)


def velger(etikett, verdi="", klasse="", stil=""):
    return felt(etikett, verdi, klasse, '<span class="pil"></span>', stil)


def dato(etikett, verdi="", klasse="", stil=""):
    return felt(etikett, verdi, klasse, '<span class="kal">%s</span>' % i_kalender(), stil)


def tallfelt(etikett, verdi, klasse="", stil=""):
    piler = ('<span class="steg">%s</span>'
             % strek_ikon('<path d="M7 10l5-5 5 5M7 14l5 5 5-5"/>', 16, "#161513", 1.8))
    return felt(etikett, verdi, klasse, piler, stil)


def les(etikett, verdi):
    """Felt i lesemodus: ledetekst over verdien, uten ramme."""
    return '<div class="les"><span class="et">%s</span><span class="v">%s</span></div>' % (etikett, verdi or "&nbsp;")


def tabell(kol, rader, klasse="", velg=None):
    """kol: (overskrift, bredde eller None, 'h' for høyrestilt, sorterbar). rader: (celler, radklasse).
    velg: None = ingen avkrysningskolonne, ellers mengden av radnumre som er krysset av."""
    d = ['<table class="ojt %s"><colgroup>' % klasse]
    if velg is not None:
        d.append('<col style="width:44px">')
    d.append("".join('<col style="width:%gpx">' % k[1] if k[1] else "<col>" for k in kol))
    d.append("</colgroup><tr>")
    if velg is not None:
        alle = True if rader and len(velg) == len(rader) else ("delvis" if velg else False)
        d.append('<th class="vg">%s</th>' % cb(alle))
    for k in kol:
        sorter = i_sorter() if (len(k) < 4 or k[3]) else ""
        d.append('<th class="%s"><div class="hd"><span>%s</span>%s</div></th>' % (k[2], k[0], sorter))
    d.append("</tr>")
    for i, (celler, radklasse) in enumerate(rader):
        valgt = velg is not None and i in velg
        d.append('<tr class="%s%s">' % (radklasse, " valgt" if valgt else ""))
        if velg is not None:
            d.append('<td class="vg">%s</td>' % cb(valgt))
        for k, c in zip(kol, celler):
            d.append('<td class="%s">%s</td>' % (k[2], c))
        d.append("</tr>")
    d.append("</table>")
    return "".join(d)


CSS = """
* { box-sizing: border-box; }
html, body { margin: 0; background: #fff; }
body { font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif; color: #161513; font-size: 16px; }
#ramme { position: relative; background: #f5f4f2; overflow: hidden; }
svg { display: block; }
svg.ik { display: inline-block; vertical-align: middle; flex: 0 0 auto; }
b { font-weight: 700; }
/* Toppen av appen */
.apphode { position: relative; display: flex; align-items: center; justify-content: space-between; height: 60px;
  padding: 0 34px 0 30px; border-bottom: 4px solid #d5dde0; background: #fff; }
.apphode .tittel { position: absolute; left: 0; right: 0; text-align: center; font-size: 26px; font-weight: 700; }
.apphode .hoyre { display: flex; align-items: center; gap: 22px; }
.arvelger { display: inline-flex; align-items: center; justify-content: space-between; width: 136px; height: 44px;
  border: 1px solid #8b8d8f; border-radius: 4px; background: #fff; padding: 0 14px; font-size: 16px; }
.pil { width: 0; height: 0; border-left: 5px solid transparent; border-right: 5px solid transparent;
  border-top: 6px solid #161513; flex: 0 0 auto; }
/* Grå fanelinje og hvitt ark */
.toppfaner { display: flex; background: #f1efed; border-bottom: 1px solid #dedcd9; padding: 0 8px; }
.fane { display: flex; align-items: center; height: 52px; padding: 0 18px; font-size: 16px; font-weight: 600; color: #6f6d6a;
  white-space: nowrap; }
.fane.valgt { color: #161513; box-shadow: inset 0 -3px 0 #161513; }
.toppfaner.tett .fane { padding: 0 11px; font-size: 15px; }
.ark { background: #fff; padding: 20px 24px 22px 24px; box-shadow: inset 0 8px 7px -8px rgba(0,0,0,.13); }
.verktoy { display: flex; align-items: center; gap: 12px; margin-bottom: 12px; }
.ut { font-size: 20px; font-weight: 700; margin-bottom: 10px; }
.sek { color: #5c5a57; }
.liten { font-size: 13.75px; }
/* Knapper */
.kn { display: inline-flex; align-items: center; gap: 8px; border: 1px solid #8b8d8f; border-radius: 4px; background: #fff;
  white-space: nowrap; flex: 0 0 auto; }
.kn b { font-weight: 600; }
.kn.sm { height: 28px; padding: 0 10px; font-size: 12.5px; gap: 6px; }
.kn.md { height: 36px; padding: 0 14px; font-size: 13.75px; }
.kn.lg { height: 44px; padding: 0 16px; font-size: 16px; }
.kn.uten { border-color: transparent; background: transparent; }
.kn.av { border-color: #d1cecb; color: #a4a2a0; }
.kn.av svg { opacity: .35; }
.ikn { display: inline-flex; align-items: center; justify-content: center; width: 30px; height: 28px; }
/* Felt */
.felt { position: relative; display: flex; align-items: center; justify-content: space-between; height: 52px;
  border: 1px solid #8b8d8f; border-radius: 4px; background: #fff; padding: 0 12px; }
.felt .inn { display: flex; flex-direction: column; justify-content: center; line-height: 1.25; min-width: 0; flex: 1 1 auto; }
.felt .et, .les .et { font-size: 12px; font-weight: 600; color: #5c5a57; white-space: nowrap; }
.felt .v { font-size: 16px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.felt .tom { font-size: 16px; color: #5c5a57; white-space: nowrap; }
.felt .kal, .felt .steg { margin-left: 10px; flex: 0 0 auto; }
.felt .pil { margin-left: 10px; }
.felt.laast { background: #eceae7; border-color: #d1cecb; }
.felt.laast .et, .felt.laast .v { color: #8d8b88; }
.felt.omrade { height: 92px; align-items: flex-start; padding-top: 8px; }
.felt.omrade .inn { justify-content: flex-start; }
.felt.omrade .v { white-space: normal; }
.felt.lav { height: 44px; }
.les { display: flex; flex-direction: column; line-height: 1.3; }
.les .v { font-size: 16px; }
.cb { display: inline-flex; align-items: center; justify-content: center; width: 18px; height: 18px; border-radius: 3px;
  border: 1.5px solid #5c5a57; background: #fff; flex: 0 0 auto; vertical-align: middle; }
.cb.paa { background: #161513; border-color: #161513; }
.rb { display: inline-block; width: 18px; height: 18px; border-radius: 9px; border: 1.5px solid #5c5a57; background: #fff;
  flex: 0 0 auto; vertical-align: middle; }
.rb.paa { border: 6px solid #161513; }
.kryssrad { display: flex; align-items: center; gap: 10px; font-size: 16px; }
/* Tabeller */
table.ojt { border-collapse: collapse; table-layout: fixed; width: 100%; font-size: 16px; background: #fff; }
table.ojt th { text-align: left; font-weight: 600; padding: 6px 12px; height: 46px; vertical-align: middle;
  border-top: 1px solid #d9d9d6; border-bottom: 1px solid #d9d9d6; border-right: 1px solid #ececea; white-space: nowrap; }
table.ojt th .hd { display: flex; align-items: center; gap: 10px; }
table.ojt th.h .hd { justify-content: flex-end; }
table.ojt td { padding: 0 12px; height: 38px; border-bottom: 1px solid #e4e4e2; border-right: 1px solid #ececea;
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
table.ojt td.h { text-align: right; }
table.ojt th:last-child, table.ojt td:last-child { border-right: none; }
table.ojt th.vg, table.ojt td.vg { padding: 0; text-align: center; }
table.ojt.tett td.valg { padding: 0 4px; text-overflow: clip; text-align: center; }
table.ojt tr.valgt td { background: rgba(34,126,158,.25); }
table.ojt tr.merket td { background: #fdf3d7; }
table.ojt tr.rod td { background: rgb(255,241,239); }
table.ojt tr.gronn td { background: rgb(228,245,211); }
table.ojt tr.gul td { background: rgb(253,242,229); }
table.ojt.tett { font-size: 15px; }
table.ojt.tett th, table.ojt.tett td { padding-left: 10px; padding-right: 10px; }
table.ojt.fri { width: auto; }
.klipp { overflow: hidden; }
/* Paneler (oj-panel) */
.panel { background: #fff; border: 1px solid #dedcd9; border-radius: 6px; padding: 16px; }
.panel.skygge { box-shadow: 0 4px 10px rgba(0,0,0,.12); }
.panel + .panel { margin-top: 16px; }
.infoboks { background: rgb(228,241,247); border: 1px solid #cfe0e8; border-radius: 6px; padding: 10px 12px; font-size: 16px; }
.knapperad { display: flex; gap: 8px; margin-top: 12px; }
/* Dialoger */
.slor { position: absolute; left: 0; top: 0; right: 0; bottom: 0; background: rgba(22,21,19,.42); }
.dialog { position: absolute; left: 50%; transform: translateX(-50%); top: 20px; background: #fff; border-radius: 8px;
  box-shadow: 0 10px 28px rgba(0,0,0,.35); }
.dhode { display: flex; align-items: center; justify-content: space-between; padding: 20px 24px 10px 24px; font-size: 20px;
  font-weight: 700; }
.dkropp { padding: 6px 24px 14px 24px; }
.dkropp .felt { margin-bottom: 12px; }
.dfot { display: flex; align-items: center; justify-content: flex-end; gap: 8px; padding: 6px 24px 20px 24px; }
.chip { display: inline-flex; align-items: center; gap: 6px; background: rgb(244,252,235); border-radius: 999px;
  padding: 3px 8px 3px 12px; font-size: 14.4px; line-height: 1.6; white-space: nowrap; }
"""


def apphode(tittel):
    hjelp = ('<svg class="ik" style="width:26px;height:26px" viewBox="0 0 26 26"><circle cx="13" cy="13" r="12" fill="#0572ce"/>'
             '<text x="13" y="19" text-anchor="middle" font-size="17" font-weight="700" fill="#fff" '
             'font-family="Helvetica, Arial, sans-serif">?</text></svg>')
    return ('<div class="apphode">%s<span class="tittel">%s</span><span class="hoyre">'
            '<span class="arvelger">%s<span class="pil"></span></span>%s</span></div>'
            % (ik("bars", 21), tittel, SKOLEAR, hjelp))


def toppfaner(faner, valgt, klasse=""):
    return '<div class="toppfaner %s">%s</div>' % (klasse, "".join(
        '<div class="fane%s">%s</div>' % (" valgt" if n == valgt else "", n) for n in faner))


def dialog(tittel, kropp, fot, bredde):
    return ('<div class="slor"></div><div class="dialog" style="width:%gpx"><div class="dhode"><span>%s</span>%s</div>'
            '<div class="dkropp">%s</div><div class="dfot">%s</div></div>'
            % (bredde, tittel, strek_ikon('<path d="M5 5l14 14M19 5L5 19"/>', 16, "#161513", 2), kropp, fot))


def side(tittel, innhold, bredde, overlegg=""):
    """Hele siden. Ligger det en dialog over, strekkes rammen så hele dialogen får plass."""
    return ('<!DOCTYPE html><html lang="nb"><head><meta charset="utf-8"><title>%s</title><style>%s</style></head>'
            '<body><div id="ramme" style="width:%gpx">%s%s</div><script>'
            'var r=document.getElementById("ramme"),d=document.querySelector(".dialog");'
            'if(d){var b=d.offsetTop+d.offsetHeight+28;if(b>r.offsetHeight)r.style.minHeight=b+"px";}'
            'var q=r.getBoundingClientRect();document.title=Math.ceil(q.width)+"x"+Math.ceil(q.height);'
            '</script></body></html>' % (tittel, CSS, bredde, innhold, overlegg))


def ta_bilde(html, filnavn, ut, arbeid):
    """Skriver HTML-en til arbeidsmappen, måler rammen og tar bildet i dobbel oppløsning."""
    kilde = os.path.join(arbeid, filnavn + ".html")
    with open(kilde, "w", encoding="utf-8") as f:
        f.write(html)
    # Egen profilmappe, slik at flere figurskript kan kjøre samtidig uten å låse hverandre
    felles = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
              "--no-default-browser-check", "--user-data-dir=" + os.path.join(arbeid, "chrome-profil")]
    dom = subprocess.run(felles + ["--dump-dom", "file://" + kilde], capture_output=True, text=True).stdout
    m = re.search(r"<title>(\d+)x(\d+)</title>", dom)
    if not m:
        raise SystemExit("fant ikke størrelsen for " + filnavn)
    b, h = int(m.group(1)), int(m.group(2))
    png = os.path.join(ut, filnavn + ".png")
    subprocess.run(felles + ["--force-device-scale-factor=2", "--window-size=%d,%d" % (b, h),
                             "--screenshot=" + png, "file://" + kilde], capture_output=True)
    print("%-38s %4d x %4d" % (filnavn + ".png", b, h))


# =====================================================================================
# Personal > Fravær
# =====================================================================================
FRAVAER_BREDDE = 1200
FRAVAER = [  # (fradato, tildato, navn, årsak, registrert, merknad, sykemelding), nyest registrert først
    ("14.12.2026", "18.12.2026", "Solberg, Torunn", "Syk", "14.12.2026", "Sykemeldt ut uken", "14.12.2026"),
    ("10.12.2026", "10.12.2026", "Lien, Harald", "Sykt barn", "10.12.2026", "", ""),
    ("03.12.2026", "04.12.2026", "Nordvik, Ragnhild", "Syk", "03.12.2026", "Meldt på telefon", ""),
    ("27.11.2026", "27.11.2026", "Fjeldstad, Eirik", "Velferdspermisjon", "20.11.2026", "Begravelse", ""),
    ("16.11.2026", "17.11.2026", "Bergheim, Astrid", "Syk", "16.11.2026", "", ""),
    ("02.11.2026", "06.11.2026", "Haugland, Ingeborg", "Annet", "28.10.2026", "Kurs i Oslo", ""),
    ("21.09.2026", "22.09.2026", "Nordvik, Ragnhild", "Sykt barn", "21.09.2026", "", ""),
]


def valgknapper():
    return '<span class="ikn">%s</span><span class="ikn">%s</span>' % (i_blyant(), i_soppel())


def fravaer_side(fane, ark):
    return apphode("Fravær") + toppfaner(["Fravær", "Permisjon"], fane) + '<div class="ark">%s</div>' % ark


def fravaer_ark():
    verktoy = ('<div class="verktoy">%s%s%s</div>'
               % (kn("Legg til", ik("plus", 15, GRONN), "lg"),
                  felt("Filtrer...", "", "lav", "", "width:300px"),
                  velger("F.o.m. skoleåret:", SKOLEAR, "", "width:200px")))
    kol = [("Valg", 80, "valg", False), ("Fradato", 104, ""), ("Tildato", 104, ""), ("Navn", 184, ""), ("Årsak", 152, ""),
           ("Egenmelding", 132, ""), ("Registrert", 116, ""), ("Merknad", None, ""), ("Sykemelding", 132, "")]
    rader = [([valgknapper(), f[0], f[1], f[2], f[3], "", f[4], f[5], f[6]], "") for f in FRAVAER]
    return verktoy + tabell(kol, rader, "tett")


def fig_fravaer():
    return side("Fravær", fravaer_side("Fravær", fravaer_ark()), FRAVAER_BREDDE)


def fig_fravaer_dialog():
    kropp = (velger("Ansatt", "Ragnhild Nordvik") + dato("Fradato", "23.12.2026") + dato("Tildato", "23.12.2026")
             + velger("Årsak", "Syk") + felt("Merknad", "Meldt på telefon", "omrade") + dato("Sykemelding"))
    fot = kn("Avbryt", i_kryss(), "lg") + kn("Lagre", i_lagre(), "lg")
    return side("Registrer nytt fravær", fravaer_side("Fravær", fravaer_ark()), FRAVAER_BREDDE,
                dialog("Registrer nytt fravær", kropp, fot, 400))


PERMISJON_BREDDE = 1240
PERMISJONER = [  # (status, radfarge, fra, til, navn, prosent, type, med lønn, tekst, behandlet, av, eksport, kommentar)
    ("Ikke behandlet", "", "15.02.2027", "19.02.2027", "Jon Åsheim", "100%", "Velferdspermisjon", "Ja", "Flytting", "", "", "", ""),
    ("Ikke behandlet", "", "04.01.2027", "29.01.2027", "Kjersti Brekke", "100%", "Utdanningspermisjon", "Nei",
     "Videreutdanning", "", "", "", ""),
    ("Avslått", "rod", "21.12.2026", "23.12.2026", "Liv Engen", "100%", "Avspasering", "Nei", "Familiebesøk",
     "14.12.2026", REKTOR, "Ja", "Eksamensuke"),
    ("Innvilget u/lønn", "gul", "14.12.2026", "08.01.2027", "Trygve Sandvik", "50%", "Omsorgspermisjon", "Ja",
     "Omsorg for barn", "07.12.2026", REKTOR, "Ja", "Innvilget uten lønn"),
    ("Innvilget m/lønn", "gronn", "01.12.2026", "31.01.2027", "Solveig Myhre", "100%", "Foreldrepermisjon", "Ja",
     "Første del", "12.11.2026", REKTOR, "Nei", ""),
]


def permisjon_ark():
    verktoy = ('<div class="verktoy">%s%s<span class="kryssrad">%s Vis kun aktive og ubehandlede permisjoner</span></div>'
               % (kn("Legg til", ik("plus", 15, GRONN), "lg"), felt("Filtrer...", "", "lav", "", "width:300px"), cb(True)))
    # Skjermbildet har 13 kolonner og må rulles sidelengs. Figuren viser de ti første (til og med Behandlet).
    kol = [("Valg", 78, "valg", False), ("Status", 140, ""), ("Fradato", 98, ""), ("Tildato", 98, ""), ("Navn", 132, ""),
           ("Prosent", 98, ""), ("Permisjonstype", 176, ""), ("Med lønn", 108, ""), ("Tekst", 146, ""),
           ("Behandlet", 118, ""), ("Behandlet av", 160, ""), ("Eksport", 100, ""), ("Kommentar", 200, "")]
    rader = []
    for p in PERMISJONER:
        rader.append(([valgknapper(), "<b>%s</b>" % p[0], p[2], p[3], p[4], p[5], p[6], p[7], p[8], p[9], p[10], p[11],
                       p[12]], p[1]))
    bredde = sum(k[1] for k in kol)
    return verktoy + '<div class="klipp"><div style="width:%gpx">%s</div></div>' % (bredde, tabell(kol, rader, "tett"))


def fig_fravaer_permisjon():
    return side("Fravær", fravaer_side("Permisjon", permisjon_ark()), PERMISJON_BREDDE)


def fig_fravaer_permisjon_behandle():
    soknad = ('<div class="panel"><div style="max-width:340px">%s</div><div class="ut" style="margin-top:14px">Søknad</div>'
              '<div style="display:flex;gap:48px;margin-bottom:10px">%s%s%s</div>%s'
              '<div style="display:flex;gap:48px;margin-top:10px">%s%s</div></div>'
              % (felt("Navn", "Kjersti Brekke", "laast"), les("Prosent", "100"), les("Fradato (f.o.m.)", "04.01.2027"),
                 les(LEDETEKST_TILDATO_PERMISJON, "29.01.2027"), les("Tekst", "Videreutdanning"),
                 les("Med lønn", "Nei"), les("Permisjonskode", "Utdanningspermisjon")))
    valg = [("Ikke behandlet", False), ("Avslått", False), ("Innvilget m/lønn", False), ("Innvilget u/lønn", True)]
    radio = "".join('<div class="kryssrad" style="height:34px">%s %s</div>' % (rb(p), t) for t, p in valg)
    behandling = ('<div class="panel"><div class="ut">Behandling</div><div class="les" style="margin-bottom:2px">'
                  '<span class="et">%s</span></div>%s'
                  '<div style="margin:10px 0 4px 0">Eksporter til Feide/LMS</div>'
                  '<div class="kryssrad" style="margin-bottom:14px">%s Den ansatte skal eksporteres til Feide og '
                  'læringsplattform i permisjonsperioden.</div>%s</div>'
                  % (LEDETEKST_AVGJORELSE, radio, cb(True),
                     felt("Kommentar", "Innvilget uten lønn. Vikar er avtalt.", "omrade", "", "margin-bottom:0")))
    fot = kn("Avbryt", i_kryss(), "lg") + kn("Lagre", i_lagre(), "lg")
    return side("Permisjonssøknad", fravaer_side("Permisjon", permisjon_ark()), 1040,
                dialog("Permisjonssøknad", soknad + behandling, fot, 900))


# =====================================================================================
# Personal > Grupper
# =====================================================================================
GRUPPER_BREDDE = 1200
GRUPPER = [  # (leder, kode, navn, e-post), sortert på kode
    ("Lien, Harald", "HMS", "HMS-gruppen", "hms@example.no"),
    ("Tveit, Gunnhild", "LED", "Ledergruppen", "ledelse@example.no"),
    ("Haugland, Ingeborg", "SOS", "Sosialpedagogisk team", "sosped@example.no"),
    ("Bergheim, Astrid", "TILL", "Tillitsvalgte", ""),
    ("Fjeldstad, Eirik", "VG1", "Trinnteam Vg1", "vg1@example.no"),
]
MEDLEMMER = [("Bergheim", "Astrid"), ("Brekke", "Kjersti"), ("Myhre", "Solveig"), ("Ødegård", "Marit")]


def grupper_ark():
    verktoy = ('<div class="verktoy" style="margin-bottom:16px">%s%s</div>'
               % (kn("Legg til", ik("plus", 15, GRONN), "lg"), felt("Filtrer...", "", "lav", "", "width:250px")))
    kol = [("Leder", 165, ""), ("Kode", 76, ""), ("Gruppenavn", 182, ""), ("E-post", None, "")]
    rader = [([g[0], g[1], g[2], g[3]], "valgt" if g[1] == "SOS" else "") for g in GRUPPER]
    venstre = '<div style="flex:0 0 520px">%s</div>' % tabell(kol, rader, "tett")
    skjema = ('<div class="ut" style="margin-bottom:14px">Endre gruppe</div>'
              '<div style="display:flex;gap:12px;margin-bottom:12px">%s%s</div>'
              '<div style="display:flex;gap:12px;margin-bottom:14px">%s%s</div>'
              '<div style="display:flex;gap:8px;margin-bottom:22px">%s%s</div>'
              % (velger("Leder", "Ingeborg Haugland", "", "flex:5"), felt("E-post til gruppen", "sosped@example.no", "", "", "flex:7"),
                 felt("Gruppekode", "SOS", "", "", "flex:5"), felt("Gruppenavn", "Sosialpedagogisk team", "", "", "flex:7"),
                 kn("Lagre", i_lagre(), "lg"), kn("Slett gruppe", i_soppel(), "lg")))
    hode = ('<div style="display:flex;align-items:center;gap:8px;margin-bottom:8px"><div class="ut" style="flex:1;margin:0">'
            'Ansatte i gruppen</div>%s%s</div>'
            % (kn("Fjern 1 ansatt(er)", ik("user-minus", 14, ROD)), kn("Legg til ansatte...", ik("user-plus", 14, GRONN))))
    kol2 = [("Etternavn", None, ""), ("Fornavn", 240, "")]
    rader2 = [([e, f], "") for e, f in MEDLEMMER]
    hoyre = '<div style="flex:1 1 auto;padding-left:24px">%s%s%s</div>' % (skjema, hode, tabell(kol2, rader2, "tett", {1}))
    return verktoy + '<div style="display:flex;align-items:flex-start">%s%s</div>' % (venstre, hoyre)


def fig_grupper():
    return side("Grupper", apphode("Grupper") + '<div class="ark">%s</div>' % grupper_ark(), GRUPPER_BREDDE)


def fig_grupper_legg_til():
    i_gruppen = set(MEDLEMMER)
    kandidater = [(a[0], a[1]) for a in ANSATTE if (a[0], a[1]) not in i_gruppen][:8]
    totalt = len(ANSATTE) - len(MEDLEMMER)
    valgte = {1, 6}          # ikke lederen: hun hører allerede til gruppen og kan ikke legges til som medlem
    topp = ('<div style="width:250px;margin-bottom:4px">%s</div><div class="liten sek" style="margin-bottom:8px">%d ansatte</div>'
            % (felt("Filtrer...", "", "lav"), totalt))
    kol = [("Etternavn", None, ""), ("Fornavn", 300, "")]
    tab = tabell(kol, [([e, f], "") for e, f in kandidater], "tett", valgte)
    chips = "".join('<span class="chip">%s, %s%s</span>' % (kandidater[i][0], kandidater[i][1], i_kryss(13))
                    for i in sorted(valgte))
    fot = ('<div style="display:flex;flex:1;gap:6px;min-width:0">%s</div>%s%s'
           % (chips, kn("Avbryt", i_kryss()), kn("Legg til %d ansatt(er)" % len(valgte), ik("user-plus", 14, GRONN))))
    return side("Legg til ansatte i gruppen", apphode("Grupper") + '<div class="ark">%s</div>' % grupper_ark(),
                GRUPPER_BREDDE, dialog("Legg til ansatte i gruppen", topp + tab, fot, 800))


# =====================================================================================
# Personal > Brukernavn
# =====================================================================================
BRUKERNAVN_FANER = ["Ansatte uten brukernavn", "Alle ansatte"]
UTEN_BRUKERNAVN = [("Engen", "Liv"), ("Sandvik", "Trygve"), ("Ødegård", "Marit"), ("Åsheim", "Jon")]


def skjemarad(etikett, innhold):
    return ('<div style="display:flex;align-items:center;margin-bottom:12px"><div style="flex:0 0 230px;font-size:14.4px;'
            'color:#5c5a57;font-weight:600">%s</div><div style="flex:1 1 auto">%s</div></div>' % (etikett, innhold))


def fig_brukernavn_uten():
    venstre = ('<div class="panel skygge" style="flex:0 0 500px"><div class="ut" style="margin-bottom:14px">Generering av brukernavn</div>'
               '%s%s%s%s%s<div class="infoboks"><b style="font-size:13.75px">Rekkefølgen av sammensetningen er:</b><br>'
               '<i>prefix+årstall+fornavn+etternavn+fødselsdato</i></div>'
               '<div style="display:flex;justify-content:flex-end;margin-top:14px">%s</div></div>'
               % (skjemarad("Prefix (valgfritt)", felt("", "&nbsp;", "lav")),
                  skjemarad("Årstall (2 siffer)", cb(False)),
                  skjemarad("Antall bokstaver i fornavn", tallfelt("", "3", "lav")),
                  skjemarad("Antall bokstaver i etternavn", tallfelt("", "3", "lav")),
                  skjemarad("Fødselsdato (2 siffer)", cb(False)),
                  kn("Generer brukernavn for valgte ansatte", ik("users", 15, BLA), "md")))
    kol = [("Etternavn", None, ""), ("Fornavn", 200, "")]
    tab = tabell(kol, [([e, f], "") for e, f in UTEN_BRUKERNAVN], "", {2, 3})
    hoyre = ('<div class="panel skygge" style="flex:1 1 auto;margin:0 0 0 20px"><div class="ut">Ansatte uten brukernavn</div>%s</div>'
             % tab)
    ark = '<div class="ark"><div style="display:flex;align-items:flex-start">%s%s</div></div>' % (venstre, hoyre)
    return side("Brukernavn", apphode("Brukernavn") + toppfaner(BRUKERNAVN_FANER, BRUKERNAVN_FANER[0]) + ark, 1080)


def fig_brukernavn_alle():
    kol = [("Timeplannavn", 190, ""), ("Brukernavn", 220, ""), ("Etternavn", 240, ""), ("Fornavn", None, "")]
    rader = [([a[2], a[3], a[0], a[1]], "") for a in ANSATTE]
    ark = '<div class="ark">%s</div>' % tabell(kol, rader)
    return side("Brukernavn", apphode("Brukernavn") + toppfaner(BRUKERNAVN_FANER, BRUKERNAVN_FANER[1]) + ark, 1000)


# =====================================================================================
# Personal > Oppslagsdata
# =====================================================================================
def fig_oppslagsdata_lonnstabell():
    faner = ["Lønnsplan", "Lønnstabell", "Lønnsplannummer", "Tilsettingskoder", "Fagforening"]
    kol = [("Årstall", 130, ""), ("Lønnsansiennitet", 190, "h"), ("Årslønn", 130, "h"), ("Gruppe", None, "")]
    rader = []
    for gruppe, trinn in LONNSTABELL:
        for ans, lonn in trinn:
            rader.append((["2026", str(ans), str(lonn), gruppe], ""))
    ark = '<div class="ark">%s%s</div>' % (felt("Filtrer...", "", "lav", "", "margin-bottom:8px"), tabell(kol, rader))
    return side("Oppslagsdata", apphode("Oppslagsdata") + toppfaner(faner, "Lønnstabell") + ark, 900)


# =====================================================================================
# Personal > Rapporter
# =====================================================================================
RAPPORT_BREDDE = 1200
RAPPORTFANER = ["Navneliste", "Egendefinert", "Personalia", "Stillingsoversikt", "Undervisningsfag", "Sensor",
                "Avdelinger", "Grupper", "Fravær", "Ansattkort", "Økonomi"]


def rapportside(fane, ark):
    return (apphode("Rapporter") + toppfaner(RAPPORTFANER, fane, "tett") + '<div class="ark">%s</div>' % ark)


def vis_rapport(str_="sm", pdf=True, excel=True):
    return ((kn("Vis rapport", i_pdf(13 if str_ == "sm" else 16), str_) if pdf else "")
            + (kn("Vis rapport", i_excel(14 if str_ == "sm" else 17), str_) if excel else ""))


def rapportpanel(tittel, innhold=""):
    return ('<div class="panel skygge"><div class="ut">%s</div>%s<div class="knapperad">%s</div></div>'
            % (tittel, innhold, vis_rapport()))


def fig_rapporter_navneliste():
    ark = (rapportpanel("Navneliste", velger("Velg rapportnavn", "Telefon, bnavn, navn og adresse", "", "max-width:600px"))
           + rapportpanel("Jubileum", '<div>Jubileumslisten inneholder ansatte som fyller runde år eller har vært ansatt '
                                      'et rundt antall år.</div>'))
    return side("Rapporter", rapportside("Navneliste", ark), RAPPORT_BREDDE)


def fig_rapporter_egendefinert():
    verktoy = ('<div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:8px">%s%s</div>'
               % (felt("Filtrer...", "", "lav", "", "width:560px"), kn("Eksporter til excel...", i_excel(15), "sm", "uten")))
    # Skjermbildet har 19 kolonner og må rulles sidelengs. Figuren viser de ni første.
    kol = [("Etternavn", 130, ""), ("Fornavn", 120, ""), ("Født", 108, ""), ("Personnr", 104, ""), ("Ansattnr", 104, ""),
           ("Timeplannavn", 150, ""), ("Telefon (p)", 124, ""), ("Telefon (a)", 124, ""), ("E-post", 188, ""),
           ("Brukernavn", 150, ""), ("Adresse", 200, "")]
    rader = []
    for i, a in enumerate(ANSATTE[:9]):
        epost = "%s@example.no" % a[2].lower().replace("ø", "o").replace("å", "a")
        # Ragnhild Nordvik har samme oppdiktede (og ugyldige) nummer som i figurene til Personal > Ansatt
        pnr = "99007" if a[2] == "RANO" else ugyldig_personnr(a[4], "%03d" % (412 + 7 * i))
        rader.append(([a[0], a[1], a[4], pnr, a[5], a[2], a[6], "", epost, a[3], ""], ""))
    bredde = sum(k[1] for k in kol)
    tab = '<div class="klipp"><div style="width:%gpx">%s</div></div>' % (bredde, tabell(kol, rader, "tett"))
    return side("Rapporter", rapportside("Egendefinert", verktoy + tab), RAPPORT_BREDDE)


def fig_rapporter_personalia():
    verktoy = ('<div style="display:flex;align-items:center;gap:8px;margin-bottom:8px">%s%s</div>'
               % (felt("Filtrer...", "", "lav", "", "width:560px"), vis_rapport("lg")))
    kol = [("Etternavn", 300, ""), ("Fornavn", None, "")]
    rader = [([a[0], a[1]], "") for a in ANSATTE[:8]]
    return side("Rapporter", rapportside("Personalia", verktoy + tabell(kol, rader, "", {1, 4})), RAPPORT_BREDDE)


def fig_rapporter_fravaer():
    ark = rapportpanel("Sortert på ansatt og dato") + rapportpanel("Gruppert på måned. Sortert på ansatt og dato.")
    return side("Rapporter", rapportside("Fravær", ark), RAPPORT_BREDDE)


# =====================================================================================
# Figurene: filnavn (uten .png) og funksjonen som tegner
# =====================================================================================
FIGURER = [
    ("p_fravaer", fig_fravaer),                                    # Fravær, arkfanen Fravær
    ("p_fravaer_dialog", fig_fravaer_dialog),                      # dialogen Registrer nytt fravær
    ("p_fravaer_permisjon", fig_fravaer_permisjon),                # Fravær, arkfanen Permisjon
    ("p_fravaer_permisjon_behandle", fig_fravaer_permisjon_behandle),  # behandling av en permisjonssøknad
    ("p_grupper", fig_grupper),                                    # Grupper med valgt gruppe
    ("p_grupper_legg_til", fig_grupper_legg_til),                  # dialogen Legg til ansatte i gruppen
    ("p_brukernavn_uten", fig_brukernavn_uten),                    # Brukernavn, Ansatte uten brukernavn
    ("p_brukernavn_alle", fig_brukernavn_alle),                    # Brukernavn, Alle ansatte
    ("p_oppslagsdata_lonnstabell", fig_oppslagsdata_lonnstabell),  # Oppslagsdata, Lønnstabell
    ("p_rapporter_navneliste", fig_rapporter_navneliste),          # Rapporter, Navneliste og Jubileum
    ("p_rapporter_egendefinert", fig_rapporter_egendefinert),      # Rapporter, Egendefinert
    ("p_rapporter_personalia", fig_rapporter_personalia),          # Rapporter, Personalia (valg av ansatte)
    ("p_rapporter_fravaer", fig_rapporter_fravaer),                # Rapporter, Fravær
]


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    ut = os.path.abspath(sys.argv[1])
    os.makedirs(ut, exist_ok=True)
    ukjent = [n for n in sys.argv[2:] if n not in dict(FIGURER)]
    if ukjent:
        raise SystemExit("Ukjent figur: %s\nFigurene heter: %s" % (", ".join(ukjent), ", ".join(n for n, _ in FIGURER)))
    behold = os.environ.get("ARBEID")
    arbeid = os.path.abspath(behold) if behold else tempfile.mkdtemp(prefix="personalfigurer_")
    os.makedirs(arbeid, exist_ok=True)
    try:
        for filnavn, tegn in FIGURER:
            if len(sys.argv) == 2 or filnavn in sys.argv[2:]:
                ta_bilde(tegn(), filnavn, ut, arbeid)
    finally:
        if not behold:
            shutil.rmtree(arbeid, ignore_errors=True)


if __name__ == "__main__":
    main()
