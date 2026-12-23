#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tegner skjermbildene til Elevadmin-sidene SFO, SDIR, Skyss og Karakterer
(iskole/docs/ea_sfo.md, ea_sdir.md, ea_skyss.md og ea_kar_fam.md).

Skjermbildene er etterligninger i HTML med oppdiktede data, tatt med hodeløs Chrome. Ledetekstene,
kolonnene og knappene er hentet fra Elevadmin-appen (repoet iskole_elevadmin, src/ts/views og
src/ts/viewModels: sfo, sdir, skyss og karakterer). Skolene er de samme oppdiktede som i de andre
figurene: Mønsterskolen (videregående, skoleåret 2027-28) og Bakkehaugen skole (grunnskole). Alle
navn, adresser, telefonnumre og kurskoder er oppdiktet. Fagmerknadene (FAM) er det nasjonale
kodeverket.

Ikonene er Font Awesome 6 Free fra cdnjs. Elevadmin bruker Font Awesome Pro, så noen få ikoner er
byttet med det nærmeste gratisikonet.

Bruk:  python3 lag_figurer_elevadmin.py <utmappe> [figurnavn ...]

Arbeidsmappen (HTML-filene og Chrome-profilen) lages under TMPDIR og slettes etterpå.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FA = '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">'

# =====================================================================================
# Scenario (alt er oppdiktet)
# =====================================================================================
SKOLEAR = "2027-28"

# SFO: klassen 2A på Bakkehaugen skole.
# (elev, prosent, merknad, F1 navn, F1 mobil, F1 e-post, F2 navn, F2 mobil, F2 e-post)
SFO_ELEVER = [
    ("Andersen, Emil", 100, "", "Hanne Andersen", "123 45 601", "hanne@example.com",
     "Geir Andersen", "123 45 602", "geir@example.com"),
    ("Berg, Sofie", 60, "Tre dager i uken", "Mona Berg", "123 45 603", "mona@example.com", "", "", ""),
    ("Dahl, Jonas", 0, "", "Trine Dahl", "123 45 604", "trine@example.com",
     "Morten Dahl", "123 45 605", "morten@example.com"),
    ("Eide, Nora", 100, "Morgenåpning", "Kristin Eide", "123 45 606", "kristin@example.com",
     "Lars Eide", "123 45 607", "lars@example.com"),
    ("Hagen, Oskar", 0, "", "Silje Hagen", "123 45 608", "silje@example.com", "", "", ""),
    ("Lund, Ella", 50, "Bare ettermiddag", "Marit Lund", "123 45 609", "marit@example.com",
     "Øyvind Lund", "123 45 610", "oyvind@example.com"),
    ("Moen, Aksel", 100, "", "Anne Moen", "123 45 611", "anne@example.com",
     "Tor Moen", "123 45 612", "tor@example.com"),
    ("Solheim, Maja", 0, "", "Heidi Solheim", "123 45 613", "heidi@example.com",
     "Stian Solheim", "123 45 614", "stian@example.com"),
]
SFO_VALGT = [2, 4]          # Dahl og Hagen: de to som får plass i dialogen

# Skyss: klassen ST1A på Mønsterskolen.
# (etternavn, fornavn, sone, fradato, tildato, adresse f.1, adresse f.2, elevadresse)
SKYSS_ELEVER = [
    ("Berge", "Ingrid", "Sone 2", "16.08.2027", "16.06.2028", "Granveien 12, 1234 Mønsterby", "", ""),
    ("Fjeld", "Mathias", "", "", "", "Elvebakken 3, 1234 Mønsterby", "Storgata 41, 1236 Nordvik", ""),
    ("Hansen", "Jakob", "Sone 3", "16.08.2027", "16.06.2028", "Åsveien 27, 1236 Nordvik", "", ""),
    ("Lie", "Emma", "Båt", "16.08.2027", "22.12.2027", "Fjordveien 8, 1238 Holmen", "",
     "Hybelveien 2, 1234 Mønsterby"),
    ("Nilsen", "Thea", "", "", "", "Solbakken 5, 1234 Mønsterby", "Solbakken 5, 1234 Mønsterby", ""),
    ("Nordmann", "Ola", "Sone 2", "16.08.2027", "16.06.2028", "Skolegata 7, 1234 Mønsterby", "", ""),
    ("Strand", "Filip", "", "", "", "Lyngveien 14, 1236 Nordvik", "", ""),
    ("Vik", "Selma", "Sone 3", "16.08.2027", "16.06.2028", "Åsveien 31, 1236 Nordvik",
     "Parkveien 2, 1234 Mønsterby", ""),
]
SKYSS_VALGT = [1, 6]        # Fjeld og Strand: de to som får skyss i dialogen

# SDIR: sikkerhetskurs på Mønsterskolen, klassen MA2A.
# (fag, fagnavn, elever, bestått, eksportert, kurskode, kurs slutt)
SDIR_KURS = [
    ("MA2: GSK 1", "Grunnleggende sikkerhetskurs", 8, 6, 4, "K-101", "12.11.2027"),
    ("MA2: MFH 1", "Medisinsk førstehjelp", 8, 8, 8, "K-204", "21.01.2028"),
    ("MA2: BRV 1", "Videregående brannvern", 7, 5, 0, "K-310", "10.03.2028"),
    ("MA2: PAS 1", "Passasjer- og krisehåndtering", 5, 0, 0, "", ""),
]
# Deltagerne i MA2: GSK 1 (fornavn, etternavn, karakter, dato bestått, endret, endret av, eksportert)
SDIR_DELTAGERE = [
    ("Amalie", "Berg", "B", "12.11.2027", "15.11.2027", "Harald Lien", True),
    ("Henrik", "Dahl", "B", "12.11.2027", "15.11.2027", "Harald Lien", True),
    ("Ida", "Eriksen", "B", "12.11.2027", "15.11.2027", "Harald Lien", True),
    ("Jonas", "Haugland", "B", "12.11.2027", "15.11.2027", "Harald Lien", True),
    ("Marte", "Lie", "B", "12.11.2027", "08.03.2028", "Astrid Bergheim", False),
    ("Sander", "Nygård", "B", "12.11.2027", "08.03.2028", "Astrid Bergheim", False),
    ("Tiril", "Strand", "", "", "", "", False),
    ("Vetle", "Vik", "", "", "", "", False),
]
SDIR_DELTAGERE_VALGT = [6, 7]
# Klare for eksport når GSK og BRV er valgt (fag, navn, kurskode, dato bestått)
SDIR_KANDIDATER = [
    ("MA2: GSK 1", "Marte Lie", "K-101", "12.11.2027"),
    ("MA2: GSK 1", "Sander Nygård", "K-101", "12.11.2027"),
    ("MA2: BRV 1", "Amalie Berg", "K-310", "10.03.2028"),
    ("MA2: BRV 1", "Henrik Dahl", "K-310", "10.03.2028"),
    ("MA2: BRV 1", "Ida Eriksen", "K-310", "10.03.2028"),
    ("MA2: BRV 1", "Marte Lie", "K-310", "10.03.2028"),
    ("MA2: BRV 1", "Tiril Strand", "K-310", "10.03.2028"),
]

# Karakterer, fanen «Karakter for fagkode»: elever som mangler karakter i KRO1017.
# (klasse, navn, status, 1. halvår, 2. halvår, stp, merknad, merknad-parameter)
KAR_MANGLER = [
    ("ST1A", "Fjeld, Mathias", "E", "", "", "", "", ""),
    ("ST1A", "Lie, Emma", "E", "4", "", "", "", ""),
    ("ST1B", "Holm, Julie", "E", "", "", "", "", ""),
    ("ST1B", "Moe, Adrian", "E", "5", "", "", "", ""),
    ("ST1B", "Sunde, Marius", "E", "", "", "", "FAM01", ""),
]
KAR_MANGLER_VALGT = [0, 2]
# Fanen «Fagmerknad for IV/D/GK/F/IM»
# (klasse, navn, fagkode, status, 1. halvår, 2. halvår, stp, eksamen, merknad, merknad-parameter)
KAR_IV = [
    ("ST1A", "Berge, Ingrid", "FSP6218", "E", "3", "-", "IV", "-", "", ""),
    ("ST1B", "Holm, Julie", "MAT1019", "E", "IV", "-", "-", "-", "", ""),
    ("ST2A", "Bakke, Tobias", "KRO1018", "E", "D", "-", "D", "-", "", ""),
    ("ST2A", "Rud, Hedda", "GEO1003", "E", "GK", "-", "GK", "-", "", ""),
    ("ST3A", "Aune, Martin", "NOR1268", "E", "-", "-", "F", "-", "", ""),
    ("ST3A", "Myhre, Linnea", "HIS1010", "E", "3", "-", "3", "IM", "", ""),
]
KAR_IV_VALGT = [4]
# Fanen «Orden og oppførsel», klassen ST1A i innføringsperioden for 1. halvår.
# (elev, orden høst, oppførsel høst, sent høst, anm. orden høst, anm. oppførsel høst)
ORDEN = [
    ("Berge, Ingrid", "G", "G", 0, 0, 0),
    ("Fjeld, Mathias", "G", "G", 2, 1, 0),
    ("Hansen, Jakob", "N", "G", 6, 9, 0),
    ("Lie, Emma", "G", "G", 0, 0, 0),
    ("Nilsen, Thea", "G", "G", 1, 0, 0),
    ("Nordmann, Ola", "G", "N", 3, 2, 7),
    ("Strand, Filip", "", "", 0, 3, 0),
    ("Vik, Selma", "", "", 1, 0, 0),
]

# =====================================================================================
# Felles
# =====================================================================================
CSS = """
* { box-sizing: border-box; }
html, body { margin: 0; background: #fff; }
body { font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif; color: #161513;
  font-size: 16px; }
#ramme { position: relative; overflow: hidden; background: #fff; }
b { font-weight: 600; }
/* Toppen av appen */
.apphode { position: relative; display: flex; align-items: center; justify-content: space-between; height: 60px;
  padding: 0 26px 0 24px; border-bottom: 4px solid #d5dde0; }
.apphode .burger { font-size: 21px; }
.apphode .tittel { position: absolute; left: 0; right: 0; text-align: center; font-size: 24px; font-weight: 700; }
.apphode .hoyre { display: flex; align-items: center; gap: 20px; position: relative; }
/* Faner */
.faner { display: flex; height: 52px; background: #f5f4f2; border-bottom: 1px solid #dedcd9; }
.fane { flex: 1 1 0; display: flex; align-items: center; justify-content: center; font-size: 16px; font-weight: 600;
  color: #6f6d6a; white-space: nowrap; }
.fane.valgt { color: #161513; box-shadow: inset 0 -3px 0 #161513; }
.ark { padding: 18px 24px 26px; }
.rad { display: flex; align-items: center; gap: 16px; flex-wrap: wrap; margin-bottom: 14px; }
.rad.tett { gap: 8px; flex-wrap: nowrap; }
.luft { flex: 1 1 auto; }
.liten { font-size: 14px; color: #5c5a57; line-height: 1.45; }
.liten.avsnitt { margin-bottom: 12px; }
/* Knapper og felt (Redwood) */
.kn { display: inline-flex; align-items: center; gap: 10px; height: 44px; padding: 0 16px; border: 1px solid #8b8d8f;
  border-radius: 4px; background: #fff; font-size: 14px; font-weight: 700; white-space: nowrap; flex: 0 0 auto; }
.kn.lg { height: 52px; }
.kn i { font-size: 17px; }
.kn.cta { background: #312d2a; border-color: #312d2a; color: #fff; }
.kn.av { color: #a3a19e; border-color: #dcdad7; background: #f5f4f2; }
.kn.av i { color: #bcbab7 !important; }
.felt { position: relative; display: inline-flex; flex-direction: column; justify-content: center; height: 52px;
  padding: 0 14px; border: 1px solid #8b8d8f; border-radius: 4px; background: #fff; flex: 0 0 auto; }
.felt .et { font-size: 12px; font-weight: 600; color: #5c5a57; line-height: 1.25; }
.felt .v { font-size: 16px; line-height: 1.25; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.felt .v.ph { color: #6f6d6a; }
.felt.velg { padding-right: 40px; }
.felt.velg:after { content: ""; position: absolute; right: 16px; top: 50%; margin-top: -3px;
  border-left: 5px solid transparent; border-right: 5px solid transparent; border-top: 6px solid #161513; }
.felt .steg { position: absolute; right: 12px; top: 50%; transform: translateY(-50%); display: flex; gap: 16px;
  font-size: 15px; color: #3d3a37; }
.radio { display: inline-flex; flex-direction: column; gap: 6px; }
.radio .et { font-size: 12px; font-weight: 600; color: #5c5a57; }
.radio .valg { display: flex; gap: 24px; }
.radio.kol .valg { flex-direction: column; gap: 12px; }
.rb { display: inline-flex; align-items: center; gap: 9px; font-size: 16px; white-space: nowrap; }
.rb:before { content: ""; box-sizing: border-box; width: 18px; height: 18px; border-radius: 50%;
  border: 1.6px solid #161513; background: #fff; flex: 0 0 auto; }
.rb.paa:before { border: 6px solid #161513; }
.cb { display: inline-block; width: 17px; height: 17px; border: 1.6px solid #161513; border-radius: 3px; background: #fff;
  vertical-align: middle; }
.cb.paa { background: #161513; }
.cb svg { display: block; width: 100%; height: 100%; }
.badge { display: inline-flex; align-items: center; height: 22px; padding: 0 8px; border-radius: 4px; font-size: 12px;
  font-weight: 700; white-space: nowrap; }
.badge.success { background: #4a7a3a; color: #fff; }
.badge.info { background: #1f7a99; color: #fff; }
.badge.warning { background: #ac630c; color: #fff; }
.badge.successSubtle { background: #e0efdc; color: #2b5e1c; }
.badge.dangerSubtle { background: #fbe4e1; color: #a02a1e; }
.badge.warningSubtle { background: #fcefd3; color: #7a4d05; }
/* Tabeller (oj-table) */
table.ojt { border-collapse: collapse; table-layout: fixed; width: 100%; font-size: 16px; }
table.ojt th { text-align: left; font-weight: 600; padding: 6px 10px; height: 50px; vertical-align: middle;
  line-height: 1.2; border-top: 1px solid #d9d9d6; border-bottom: 1px solid #d9d9d6; }
table.ojt th .hd { display: flex; align-items: center; gap: 12px; }
table.ojt th.h .hd { justify-content: flex-end; text-align: right; }
table.ojt th.m, table.ojt td.m { text-align: center; }
table.ojt td { padding: 0 10px; height: 40px; border-bottom: 1px solid #e4e4e2; white-space: nowrap; overflow: hidden;
  text-overflow: ellipsis; }
table.ojt td.h { text-align: right; }
table.ojt tr.valgt td { background: #e3f0f6; border-bottom-color: #8fbfd6; border-top: 1px solid #8fbfd6; }
svg.sort { width: 11px; height: 17px; flex: 0 0 auto; }
/* Dialoger */
.bak { display: flex; justify-content: center; padding: 34px 40px 38px; background: #7d7a76; }
.dlg { background: #fff; border-radius: 8px; box-shadow: 0 10px 30px rgba(0,0,0,.4); }
.dlg .dh { display: flex; align-items: center; justify-content: space-between; padding: 22px 24px 14px;
  font-size: 20px; font-weight: 700; }
.dlg .dh i { font-size: 18px; color: #3d3a37; }
.dlg .db { display: flex; flex-direction: column; gap: 12px; padding: 2px 24px 8px; }
.dlg .db .felt { display: flex; }
.dlg .df { display: flex; justify-content: flex-end; gap: 8px; padding: 18px 24px 22px; }
"""


def fa(navn, stil="solid", farge=None, storrelse=None):
    css = ("color:%s;" % farge if farge else "") + ("font-size:%gpx;" % storrelse if storrelse else "")
    return '<i class="fa-%s fa-%s"%s></i>' % (stil, navn, ' style="%s"' % css if css else "")


def velger(etikett, verdi, bredde=None, hoyde=52, plassholder=None):
    stil = "height:%gpx;" % hoyde + ("width:%gpx;" % bredde if bredde else "")
    et = '<span class="et">%s</span>' % etikett if etikett else ""
    v = '<span class="v ph">%s</span>' % plassholder if plassholder else '<span class="v">%s</span>' % verdi
    return '<span class="felt velg" style="%s">%s%s</span>' % (stil, et, v)


def felt(etikett, verdi, bredde=None, steg=False):
    stil = "width:%gpx;" % bredde if bredde else ""
    ekstra = '<span class="steg">%s%s</span>' % (fa("minus"), fa("plus")) if steg else ""
    return ('<span class="felt" style="%s"><span class="et">%s</span><span class="v">%s</span>%s</span>'
            % (stil, etikett, verdi or "&nbsp;", ekstra))


def knapp(tekst, ikon="", klasse=""):
    return '<span class="kn %s">%s%s</span>' % (klasse, ikon, tekst)


def radio(etikett, valg, valgt, kolonne=False):
    return ('<span class="radio%s"><span class="et">%s</span><span class="valg">%s</span></span>'
            % (" kol" if kolonne else "", etikett,
               "".join('<span class="rb%s">%s</span>' % (" paa" if v == valgt else "", v) for v in valg)))


def cb(paa=False, delvis=False):
    if paa:
        return ('<span class="cb paa"><svg viewBox="0 0 16 16"><path d="M3.5 8.4l3 3 6-6.6" fill="none" stroke="#fff" '
                'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>')
    if delvis:
        return '<span class="cb"><svg viewBox="0 0 16 16"><path d="M4 8h8" stroke="#161513" stroke-width="2"/></svg></span>'
    return '<span class="cb"></span>'


SORTER = ('<svg class="sort" viewBox="0 0 12 18" fill="none" stroke="#161513" stroke-width="1.6" stroke-linecap="round" '
          'stroke-linejoin="round"><path d="M2 7l4-4 4 4M2 11l4 4 4-4"/></svg>')


def tabell(kolonner, rader, valgte=(), kryss=False):
    """kolonner: [(overskrift, bredde eller None, justering, sorterbar)], rader: lister med celletekst.
    Justering: 'v' venstre, 'h' høyre, 'm' midtstilt. kryss gir avkrysningskolonnen for flervalg."""
    valgte = set(valgte)
    d = ['<table class="ojt"><colgroup>']
    if kryss:
        d.append('<col style="width:44px">')
    d.extend('<col style="width:%gpx">' % k[1] if k[1] else '<col>' for k in kolonner)
    d.append('</colgroup><tr>')
    if kryss:
        d.append('<th class="m">%s</th>' % cb(len(valgte) == len(rader), bool(valgte)))
    for k in kolonner:
        d.append('<th class="%s"><div class="hd"><span>%s</span>%s</div></th>' % (k[2], k[0], SORTER if k[3] else ""))
    d.append('</tr>')
    for i, rad in enumerate(rader):
        d.append('<tr class="%s">' % ("valgt" if i in valgte else ""))
        if kryss:
            d.append('<td class="m">%s</td>' % cb(i in valgte))
        for k, celle in zip(kolonner, rad):
            d.append('<td class="%s">%s</td>' % (k[2], celle))
        d.append('</tr>')
    d.append('</table>')
    return "".join(d)


def apphode(tittel):
    return ('<div class="apphode"><span class="burger">%s</span><span class="tittel">%s</span>'
            '<span class="hoyre">%s%s</span></div>'
            % (fa("bars"), tittel, velger(None, SKOLEAR, 190, 44), fa("circle-question", farge="#0572ce", storrelse=26)))


def faner(navnene, valgt):
    return '<div class="faner">%s</div>' % "".join(
        '<div class="fane%s">%s</div>' % (" valgt" if n == valgt else "", n) for n in navnene)


def dialog(tittel, kropp, fot, bredde, lukk=True):
    return ('<div class="bak"><div class="dlg" style="width:%gpx"><div class="dh"><span>%s</span>%s</div>'
            '<div class="db">%s</div><div class="df">%s</div></div></div>'
            % (bredde, tittel, fa("xmark") if lukk else "", kropp, fot))


def side(tittel, css, innhold, bredde):
    return ('<!DOCTYPE html><html lang="nb"><head><meta charset="utf-8"><title>%s</title>%s<style>%s%s</style></head>'
            '<body><div id="ramme" style="width:%gpx">%s</div><script>document.fonts.ready.then(function(){'
            'var r=document.getElementById("ramme").getBoundingClientRect();'
            'document.title=Math.ceil(r.width)+"x"+Math.ceil(r.height);});</script></body></html>'
            % (tittel, FA, CSS, css, bredde, innhold))


def ta_bilde(html, filnavn, ut, arbeid):
    """Skriver HTML-en, måler rammen og tar bildet i dobbel oppløsning. Chrome får sin egen profilmappe i
    arbeidsmappen, så flere figurskript kan tegne samtidig."""
    kilde = os.path.join(arbeid, filnavn + ".html")
    with open(kilde, "w", encoding="utf-8") as f:
        f.write(html)
    felles = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=6000",
              "--user-data-dir=" + os.path.join(arbeid, "chrome-profil")]
    dom = subprocess.run(felles + ["--dump-dom", "file://" + kilde], capture_output=True, text=True).stdout
    m = re.search(r"<title>(\d+)x(\d+)</title>", dom)
    if not m:
        raise SystemExit("fant ikke størrelsen for " + filnavn)
    b, h = int(m.group(1)), int(m.group(2))
    png = os.path.join(ut, filnavn + ".png")
    subprocess.run(felles + ["--force-device-scale-factor=2", "--window-size=%d,%d" % (b, h),
                             "--screenshot=" + png, "file://" + kilde], capture_output=True)
    print("%-34s %4d x %4d" % (filnavn + ".png", b, h))


# =====================================================================================
# SFO
# =====================================================================================
def sfo(ut, arbeid):
    kol = [("Elev", 164, "v", 1), ("Prosent", 100, "v", 1), ("Merknad", None, "v", 0), ("F1 navn", 150, "v", 1),
           ("F1 mobil", 108, "v", 0), ("F1 e-post", 190, "v", 0), ("F2 navn", 150, "v", 1), ("F2 mobil", 108, "v", 0),
           ("F2 e-post", 190, "v", 0)]
    inn = (apphode("SFO") + '<div class="ark"><div class="rad tett">'
           + velger("Klasse", "2A", 140)
           + knapp("Endre...", fa("pen", farge="#ac630c"), "lg")
           + '<span class="luft"></span>'
           + knapp("Vis rapport", fa("file-pdf"), "lg") + knapp("Eksporter", fa("file-excel"), "lg")
           + '</div>' + tabell(kol, [list(r) for r in SFO_ELEVER], SFO_VALGT, kryss=True)
           + '<div class="liten" style="margin-top:16px">Kolonnen for prosent viser hvor stor plass eleven har i SFO. '
             'Elever som ikke har plass i SFO står med 0 som prosentverdi.</div></div>')
    ta_bilde(side("SFO", "", inn, 1440), "ea_sfo", ut, arbeid)


def sfo_endre(ut, arbeid):
    kropp = ('<div class="liten">Gjelder %d valgt(e) elev(er). 0 %% og tom merknad fjerner SFO-registreringen.</div>'
             % len(SFO_VALGT)
             + felt("Prosent", "60", steg=True) + felt("Merknad", "Tre dager i uken"))
    fot = knapp("OK", klasse="cta") + knapp("Avbryt")
    ta_bilde(side("Endre SFO", "", dialog("Endre SFO", kropp, fot, 440, lukk=False), 520), "ea_sfo_endre", ut, arbeid)


# =====================================================================================
# Skyss
# =====================================================================================
def skyss_elever(ut, arbeid):
    kol = [("Etternavn", 122, "v", 1), ("Fornavn", 108, "v", 1), ("Sone", 92, "v", 1), ("Fradato", 118, "v", 1),
           ("Tildato", 118, "v", 1), ("Adresse f.1", None, "v", 1), ("Adresse f.2", 252, "v", 1),
           ("Elevadresse", 252, "v", 1)]
    inn = (apphode("Skyss") + faner(["Elever", "Rapporter"], "Elever") + '<div class="ark"><div class="rad tett">'
           + velger("Klasse", "ST1A (%d)" % len(SKYSS_ELEVER), 140)
           + knapp("Endre...", fa("pen", farge="#ac630c"), "lg")
           + knapp("Slett", fa("trash-can", "regular", "#b3261e"), "lg")
           + '</div>' + tabell(kol, [list(r) for r in SKYSS_ELEVER], SKYSS_VALGT, kryss=True) + '</div>')
    ta_bilde(side("Skyss", "", inn, 1400), "ea_skyss_elever", ut, arbeid)


def skyss_endre(ut, arbeid):
    kropp = felt("Skyss/sone", "Sone 3") + felt("Fra dato", "16.08.2027") + felt("Til dato", "16.06.2028")
    fot = knapp("OK", klasse="cta") + knapp("Avbryt")
    ta_bilde(side("Endre skyss", "", dialog("Endre skyss", kropp, fot, 440, lukk=False), 520),
             "ea_skyss_endre", ut, arbeid)


def skyss_rapporter(ut, arbeid):
    css = """
.rapporter { display: flex; gap: 48px; padding: 6px 0 14px; }
.rapporter h3 { margin: 0 0 12px; font-size: 17px; font-weight: 600; }
"""
    inn = (apphode("Skyss") + faner(["Elever", "Rapporter"], "Rapporter") + '<div class="ark"><div class="rapporter">'
           '<div><h3>Elever med skyss sortert etter skysskode</h3>%s</div>'
           '<div><h3>Skoleskyss gruppert på skysskode</h3>%s</div></div></div>'
           % (knapp("Vis rapport", fa("file-excel")), knapp("Vis rapport", fa("file-pdf"))))
    ta_bilde(side("Skyss", css, inn, 900), "ea_skyss_rapporter", ut, arbeid)


# =====================================================================================
# SDIR
# =====================================================================================
SDIR_FANER = ["Kurs", "Bestått", "Eksport"]
SDIR_KOL = [("Fag", 130, "v", 1), ("Fagnavn", 350, "v", 1), ("Elever", 120, "v", 1), ("Bestått", 120, "v", 1),
            ("Kurskode", 150, "v", 1), ("Kurs slutt", None, "v", 1)]


def sdir_kursrader(bare_med_kode=False):
    return [[k[0], k[1], k[2], k[3], k[5], k[6]] for k in SDIR_KURS if k[5] or not bare_med_kode]


def sdir_kurs(ut, arbeid):
    inn = (apphode("SDIR") + faner(SDIR_FANER, "Kurs") + '<div class="ark"><div class="rad">'
           + knapp("Kurskode…", fa("pen")) + knapp("Fjern kurskode", fa("xmark"), "av")
           + knapp("Importer kurskoder fra SDIR", fa("cloud-arrow-down"))
           + '<span class="liten">Katalog: 86 kurskoder fra Sjøfartsdirektoratet</span></div>'
           '<div class="liten avsnitt">Velg et kurs og knytt det til en SDIR-kurskode. Kurskoden kan bare fjernes så lenge '
           'ingen deltagere har bestått.</div>'
           + tabell(SDIR_KOL, sdir_kursrader(), [3]) + '</div>')
    ta_bilde(side("SDIR", "", inn, 1200), "ea_sdir_kurs", ut, arbeid)


def sdir_kurskode(ut, arbeid):
    kropp = (velger("Kurskode", "K-415 — Passasjer- og krisehåndtering") + felt("Kurs slutt", "19.05.2028"))
    fot = knapp("Avbryt") + knapp("Lagre", klasse="cta")
    ta_bilde(side("Kurskode", "", dialog("Kurskode for MA2: PAS 1", kropp, fot, 520), 600),
             "ea_sdir_kurskode", ut, arbeid)


def sdir_bestatt(ut, arbeid):
    kol = [("Klasse", 110, "v", 1), ("Fornavn", 190, "v", 1), ("Etternavn", None, "v", 1), ("Karakter", 110, "v", 1),
           ("Dato bestått", 140, "v", 1), ("Endret", 130, "v", 1), ("Endret av", 180, "v", 1), ("Eksportert", 130, "v", 1)]
    rader = [["MA2A", fn, en, kar, dato, endret, av,
              '<span style="color:#3b7d27">✓ Eksportert</span>' if eksp else ""]
             for fn, en, kar, dato, endret, av, eksp in SDIR_DELTAGERE]
    inn = (apphode("SDIR") + faner(SDIR_FANER, "Bestått") + '<div class="ark">'
           + tabell(SDIR_KOL, sdir_kursrader(True), [0])
           + '<div class="rad" style="margin-top:22px">' + knapp("Sett karakter…", fa("pen"))
           + knapp("Endre dato bestått…", fa("pen", farge="#ac630c"), "av")
           + '<span class="liten">Dato bestått settes av lagringen — juster den her ved behov.</span></div>'
           + tabell(kol, rader, SDIR_DELTAGERE_VALGT, kryss=True) + '</div>')
    ta_bilde(side("SDIR", "", inn, 1200), "ea_sdir_bestatt", ut, arbeid)


def sdir_karakter(ut, arbeid):
    kropp = ('<div class="liten" style="color:#161513">Gjelder <b>%d</b> valgt(e) deltager(e).</div>'
             % len(SDIR_DELTAGERE_VALGT)
             + radio("Karakter", ["Bestått (B)", "Ikke bestått (IB)", "Fjern karakter"], "Bestått (B)", kolonne=True))
    fot = knapp("Avbryt") + knapp("Lagre", klasse="cta")
    ta_bilde(side("Sett kurskarakter", "", dialog("Sett kurskarakter", kropp, fot, 460), 540),
             "ea_sdir_karakter", ut, arbeid)


def sdir_eksport(ut, arbeid):
    kol = [("Fag", 130, "v", 1), ("Fagnavn", 330, "v", 1), ("Elever", 110, "v", 1), ("Bestått", 110, "v", 1),
           ("Eksportert", 130, "v", 1), ("Kurskode", 130, "v", 1), ("Status", None, "v", 1)]
    rader = []
    for fag, navn, elever, bestatt, eksportert, kode, _ in SDIR_KURS:
        if not kode:
            continue
        if bestatt and eksportert == bestatt:
            status = '<span class="badge success">Komplett</span>'
        elif eksportert:
            status = '<span class="badge info">Delvis</span>'
        elif bestatt:
            status = '<span class="badge warning">Ikke eksportert</span>'
        else:
            status = ""
        rader.append([fag, navn, elever, bestatt, eksportert, kode, status])
    kand = [("Fag", 130, "v", 1), ("Navn", None, "v", 1), ("Kurskode", 150, "v", 1), ("Dato bestått", 140, "v", 1)]
    inn = (apphode("SDIR") + faner(SDIR_FANER, "Eksport") + '<div class="ark">'
           '<div class="liten avsnitt">Velg ett eller flere kurs som skal eksporteres — kandidatlisten under fylles etter '
           'hvert som kurs velges.</div>'
           + tabell(kol, rader, [0, 2], kryss=True)
           + '<div class="rad" style="margin-top:22px;flex-wrap:nowrap">'
           + knapp("Eksporter valgte kurs til SDIR", fa("cloud-arrow-up"), "cta")
           + knapp("Kontroller status mot SDIR", fa("rotate"))
           + '<span class="liten">%d deltager(e) klare for eksport i valgte kurs (bestått med dato, ikke eksportert '
             'tidligere). Statuskontrollen sender ingenting til SDIR — den henter data og registrerer på iSkole.</span></div>'
           % len(SDIR_KANDIDATER)
           + tabell(kand, [list(k) for k in SDIR_KANDIDATER]) + '</div>')
    ta_bilde(side("SDIR", "", inn, 1200), "ea_sdir_eksport", ut, arbeid)


# =====================================================================================
# Karakterer
# =====================================================================================
KAR_FANER = ["Karakter for fagkode", "Fagmerknad for IV/D/GK/F/IM", "Fagmerknad for fagkode", "Orden og oppførsel"]
ADVARSEL = ('<div class="liten avsnitt">%s Lagringen av FAM vil overskrive eventuell eksisterende FAM — velg '
            '"Kun elever uten FAM" hvis du vil unngå overskriving.</div>' % fa("triangle-exclamation"))


def karakterer_fagkode(ut, arbeid):
    kol = [("Klasse", 110, "v", 1), ("Navn", None, "v", 1), ("Status", 110, "v", 1), ("1. halvår", 120, "v", 1),
           ("2. halvår", 120, "v", 1), ("Stp", 100, "v", 1), ("Merknad", 150, "v", 1), ("Merknad-parameter", 200, "v", 1)]
    inn = (apphode("Karakterer") + faner(KAR_FANER, KAR_FANER[0]) + '<div class="ark"><div class="rad">'
           + velger("Fagkode", "KRO1017", 280) + knapp("Legg til karakter og FAM…", fa("plus"))
           + '</div><div class="liten avsnitt">Allerede innførte karakterer vil ikke overskrives.<br>'
           'Elever med karakter både 1. halvår og 2. halvår/standpunkt ekskluderes fra listen.</div>'
           + tabell(kol, [list(r) for r in KAR_MANGLER], KAR_MANGLER_VALGT, kryss=True) + '</div>')
    ta_bilde(side("Karakterer", "", inn, 1240), "ea_karakterer_fagkode", ut, arbeid)


def karakterer_dialog(ut, arbeid):
    kropp = (radio("Termin", ["1. halvår", "2. halvår / standpunkt"], "2. halvår / standpunkt")
             + velger("Karakter", "F") + velger("Merknad", "[FAM01] Fritatt fra opplæring")
             + velger("Merknad 2", "", plassholder="Velg merknad"))
    fot = knapp("Avbryt") + knapp("Lagre", klasse="cta")
    ta_bilde(side("Legg til karakter og FAM", "", dialog("Legg til karakter og FAM", kropp, fot, 520), 600),
             "ea_karakterer_dialog", ut, arbeid)


def karakterer_fagmerknad(ut, arbeid):
    kol = [("Klasse", 92, "v", 1), ("Navn", None, "v", 1), ("Fagkode", 112, "v", 1), ("Status", 92, "v", 1),
           ("1. halvår", 108, "v", 1), ("2. halvår", 108, "v", 1), ("Stp", 76, "v", 1), ("Eksamen", 108, "v", 1),
           ("Merknad", 108, "v", 1), ("Merknad-<br>parameter", 132, "v", 1)]
    inn = (apphode("Karakterer") + faner(KAR_FANER, KAR_FANER[1]) + '<div class="ark"><div class="rad">'
           + radio("Utvalg", ["Alle elever", "Kun elever uten FAM"], "Kun elever uten FAM")
           + knapp("Merknad…", fa("pen")) + '</div>' + ADVARSEL
           + tabell(kol, [list(r) for r in KAR_IV], KAR_IV_VALGT, kryss=True) + '</div>')
    ta_bilde(side("Karakterer", "", inn, 1240), "ea_karakterer_fagmerknad", ut, arbeid)


def karakterer_orden(ut, arbeid):
    css = """
table.ord th { font-size: 14px; white-space: normal; }
table.ord th.host { color: #ac630c; text-align: right; }
table.ord th.vaar { color: #3b7d27; text-align: right; }
table.ord td { height: 46px; }
.inp { display: inline-flex; align-items: center; justify-content: center; width: 54px; height: 34px;
  border: 1px solid #8b8d8f; border-radius: 4px; background: #fff; }
.inp.laast { background: #f1efed; border-color: #dcdad7; }
.infoboks { margin-top: 18px; padding: 8px 12px; border-radius: 6px; border: 1px solid #b9d5e0; background: #eef5f8;
  font-size: 14px; }
.perioder { display: flex; gap: 12px 36px; flex-wrap: wrap; margin-top: 14px; }
.perioder .et { font-size: 12px; color: #5c5a57; margin-bottom: 2px; }
.perioder .v { display: flex; align-items: center; gap: 8px; font-size: 14px; }
"""
    hoder = [("Klasse", 90, ""), ("Elev", None, ""), ("Orden høst", 84, "host"), ("Oppførsel høst", 96, "host"),
             ("Orden vår", 84, "vaar"), ("Oppførsel vår", 96, "vaar"), ("Sent høst", 76, "host"), ("Orden høst", 76, "host"),
             ("Oppførsel høst", 96, "host"), ("Sent vår", 76, "vaar"), ("Orden vår", 76, "vaar"),
             ("Oppførsel vår", 96, "vaar")]
    d = ['<table class="ojt ord"><colgroup>%s</colgroup><tr>'
         % "".join('<col style="width:%gpx">' % b if b else '<col>' for _, b, _ in hoder)]
    d.extend('<th class="%s">%s</th>' % (kl, t) for t, _, kl in hoder)
    d.append('</tr>')
    for i, (elev, o1, a1, sent, anm_o, anm_a) in enumerate(ORDEN):
        ny = i == 6     # Strand: nettopp ført, ikke lagret
        d.append('<tr><td>ST1A</td><td>%s</td>' % elev)
        d.append('<td class="m"><span class="inp">%s</span></td><td class="m"><span class="inp">%s</span></td>'
                 % ("G" if ny else o1, "G" if ny else a1))
        d.append('<td class="m"><span class="inp laast"></span></td><td class="m"><span class="inp laast"></span></td>')
        d.append('<td class="h">%d</td><td class="h">%d</td><td class="h">%d</td>' % (sent, anm_o, anm_a))
        d.append('<td class="h">0</td><td class="h">0</td><td class="h">0</td></tr>')
    d.append('</table>')

    def periode(etikett, verdi, apen):
        return ('<div><div class="et">%s</div><div class="v">%s<span class="badge %s">%s</span></div></div>'
                % (etikett, verdi, "successSubtle" if apen else "dangerSubtle", "Åpen nå" if apen else "Stengt"))

    def synlig(etikett, verdi):
        return '<div><div class="et">%s</div><div class="v">%s</div></div>' % (etikett, verdi)

    inn = (apphode("Karakterer") + faner(KAR_FANER, KAR_FANER[3]) + '<div class="ark"><div class="rad">'
           + velger("Klasse", "ST1A (%d elever)" % len(ORDEN), 280)
           + knapp("Lagre", fa("floppy-disk"), "cta") + knapp("Angre endringer", fa("rotate-left"))
           + '<span class="badge warningSubtle">Ulagrede endringer</span></div>'
           '<div class="liten avsnitt">%s Du kan bruke piltastene for å navigere i mellom inndatafeltene i tabellen. '
           'Orden og oppførsel føres med G, N eller L; et tomt felt fjerner karakteren.</div>' % fa("keyboard", "regular")
           + "".join(d)
           + '<div class="infoboks">iSkole avgjør automatisk om eleven skal ha 2. halvår eller standpunktkarakter.</div>'
           '<div class="perioder">'
           + periode("Kan innføre karakterer 1. halvår", "03.01.2028-14.01.2028", True)
           + periode("Kan innføre karakterer 2. halvår", "29.05.2028-09.06.2028", False)
           + periode("Kan innføre standpunktkarakterer", "29.05.2028-09.06.2028", False)
           + '</div><div class="perioder" style="margin-top:10px">'
           + synlig("1. halvårsvurdering synlig for elevene fra", "17.01.2028")
           + synlig("2. halvårsvurdering synlig for elevene fra", "12.06.2028")
           + synlig("Standpunkt synlig for elevene fra", "12.06.2028")
           + '</div></div>')
    ta_bilde(side("Karakterer", css, inn, 1240), "ea_karakterer_orden", ut, arbeid)


FIGURER = {"ea_sfo": sfo, "ea_sfo_endre": sfo_endre,
           "ea_skyss_elever": skyss_elever, "ea_skyss_endre": skyss_endre, "ea_skyss_rapporter": skyss_rapporter,
           "ea_sdir_kurs": sdir_kurs, "ea_sdir_kurskode": sdir_kurskode, "ea_sdir_bestatt": sdir_bestatt,
           "ea_sdir_karakter": sdir_karakter, "ea_sdir_eksport": sdir_eksport,
           "ea_karakterer_fagkode": karakterer_fagkode, "ea_karakterer_dialog": karakterer_dialog,
           "ea_karakterer_fagmerknad": karakterer_fagmerknad, "ea_karakterer_orden": karakterer_orden}


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    ut = os.path.abspath(sys.argv[1])
    valgte = sys.argv[2:] or list(FIGURER)
    ukjente = [n for n in valgte if n not in FIGURER]
    if ukjente:
        raise SystemExit("ukjent figur: %s\nfigurene er: %s" % (", ".join(ukjente), ", ".join(FIGURER)))
    arbeid = tempfile.mkdtemp(prefix="elevadminfigurer_")
    try:
        for navn in valgte:
            FIGURER[navn](ut, arbeid)
    finally:
        shutil.rmtree(arbeid, ignore_errors=True)


if __name__ == "__main__":
    main()
