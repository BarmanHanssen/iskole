#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tegner skjermbildene til brukerveiledningen for foreldre (iskole/docs/forelder.mdx).

Skjermbildene er etterligninger i HTML med oppdiktede data, tatt med hodeløs Chrome. Ledetekstene,
fargene og oppbyggingen er hentet fra foreldreappen (repoet skole_forelder, src/js/views og
src/css/app.css). Skolen er den samme oppdiktede som i de andre figurene (Mønsterskolen, skoleåret
2027-28, klassen ST1A, se lag_figurer.py). Forelderen er Kari Nordmann, og barna er Ola (ST1A på
Mønsterskolen) og Ingrid (6B på Bakkehaugen skole).

Unntaket er innloggingssiden: den har ingen persondata, så den tas direkte fra iskole.net/forelder
og beskjæres til kortet.

Ikonene er Font Awesome 6 Free fra cdnjs. Foreldreappen bruker Font Awesome Pro, så noen få
ikoner er byttet med det nærmeste gratisikonet.

Bruk:  python3 lag_figurer_forelder.py <utmappe> [figurnavn ...]
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FA = '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">'
FORELDER_REPO = os.path.expanduser("~/JET/skole_forelder")
INNLOGGING_URL = "https://iskole.net/forelder/"

# =====================================================================================
# Scenario (alt er oppdiktet)
# =====================================================================================
FORELDER = "Kari Nordmann"
SKOLE = "Mønsterskolen"
BARN = [("Ola Nordmann", "ST1A", SKOLE, "#2e7d6b"), ("Ingrid Nordmann", "6B", "Bakkehaugen skole", "#8a5a9e")]
KONTAKTLAERER = "Astrid Bergheim"
# Tirsdag 9. november 2027 for ST1A (lag_figurer.py: blokk 2, NAT og SAK). Ola tar spansk.
DAG = "Tirsdag 9. november"
TIMER = [("08:15", "09:00", "Spansk I", "FSP6218", "103", "Torunn Solberg", "#c2410c"),
         ("09:10", "09:55", "Spansk I", "FSP6218", "103", "Torunn Solberg", "#c2410c"),
         ("10:05", "10:50", "Naturfag", "NAT1007", "101", "Eirik Fjeldstad", "#15803d"),
         ("11:20", "12:05", "Naturfag", "NAT1007", "101", "Eirik Fjeldstad", "#15803d"),
         ("12:15", "13:00", "Samfunnskunnskap", "SAK1001", "101", "Harald Lien", "#1d4ed8"),
         ("13:10", "13:55", "Samfunnskunnskap", "SAK1001", "101", "Harald Lien", "#1d4ed8")]

# =====================================================================================
# Felles
# =====================================================================================
CSS = """
* { box-sizing: border-box; }
html, body { margin: 0; }
body { font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif; color: #161513;
  font-size: 16px; background: #fff; }
#ramme { position: relative; overflow: hidden; background: #f6f4f1; }
.monster { position: relative; }
.monster:before { content: ""; position: absolute; inset: 0; background: #fbf9f8 url("spragler.webp") repeat;
  background-size: 500px 500px; opacity: .07; z-index: 0; }
.monster > * { position: relative; z-index: 1; }
/* Toppen av appen */
.hode { position: relative; display: flex; align-items: center; height: 58px; padding: 0 22px 0 18px; background: #fff;
  border-bottom: 1px solid #e4e1dc; z-index: 2; }
.hode .burger { font-size: 21px; width: 40px; }
.hode .logo { display: inline-flex; align-items: center; gap: 8px; color: #2e5498; font-family: Georgia, serif;
  font-style: italic; font-size: 25px; }
.hode .logo i { font-size: 26px; font-style: normal; }
.hode .tittel { position: absolute; left: 0; right: 0; text-align: center; font-size: 24px; font-weight: 700;
  pointer-events: none; }
.hode .bruker { margin-left: auto; display: inline-flex; align-items: center; gap: 10px; font-size: 15px;
  font-weight: 600; }
.hode .bruker .fa-circle-user { font-size: 24px; }
.hode .bruker .fa-chevron-down { font-size: 13px; margin-left: 8px; }
/* Knapper og felt (Redwood) */
.kn { display: inline-flex; align-items: center; gap: 8px; height: 40px; padding: 0 16px; border-radius: 6px;
  border: 1px solid #8b8d8f; background: #fff; font-size: 14px; font-weight: 600; white-space: nowrap; }
.kn.cta { background: #312d2a; border-color: #312d2a; color: #fff; }
.kn.uten { border-color: transparent; background: transparent; }
.felt { display: flex; flex-direction: column; justify-content: center; min-height: 52px; padding: 4px 14px;
  border: 1px solid #8b8d8f; border-radius: 6px; background: #fff; }
.felt .et { font-size: 12px; font-weight: 600; color: #5c5a57; }
.felt .v { font-size: 16px; display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
.felt.velg { position: relative; padding-right: 40px; }
.felt.velg:after { content: ""; position: absolute; right: 16px; top: 50%; margin-top: -3px; border-left: 5px solid transparent;
  border-right: 5px solid transparent; border-top: 6px solid #161513; }
.chip { display: inline-flex; align-items: center; gap: 8px; padding: 3px 10px; border-radius: 999px; background: #e9e6e2;
  font-size: 14px; }
.chip .x { color: #6f6d6a; }
.panel { background: #fff; border-radius: 6px; box-shadow: 0 2px 8px rgba(0,0,0,.12); padding: 10px 12px; }
"""


def hode(tittel):
    return ('<div class="hode"><span class="burger"><i class="fa-solid fa-bars"></i></span>'
            '<span class="logo"><i class="fa-solid fa-school"></i>%s</span><span class="tittel">%s</span>'
            '<span class="bruker"><i class="fa-solid fa-circle-user"></i>%s<i class="fa-solid fa-chevron-down"></i></span>'
            '</div>' % (SKOLE, tittel, FORELDER))


def side(tittel, css, innhold, bredde, hoyde=None):
    stil = "width:%gpx;" % bredde + ("height:%gpx;" % hoyde if hoyde else "")
    return ('<!DOCTYPE html><html lang="nb"><head><meta charset="utf-8"><title>%s</title>%s<style>%s%s</style></head>'
            '<body><div id="ramme" style="%s">%s</div><script>document.fonts.ready.then(function(){'
            'var r=document.getElementById("ramme").getBoundingClientRect();'
            'document.title=Math.ceil(r.width)+"x"+Math.ceil(r.height);});</script></body></html>'
            % (tittel, FA, CSS, css, stil, innhold))


def ta_bilde(html, filnavn, ut, arbeid):
    """Skriver HTML-en, måler rammen og tar bildet i dobbel oppløsning."""
    kilde = os.path.join(arbeid, filnavn + ".html")
    with open(kilde, "w", encoding="utf-8") as f:
        f.write(html)
    felles = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=6000"]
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
# Figurene
# =====================================================================================
def innlogging(ut, arbeid):
    """Innloggingssiden fra iskole.net, beskåret til kortet (ingen persondata på siden)."""
    hel = os.path.join(arbeid, "innlogging_hel.png")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=8000",
                    "--force-device-scale-factor=2", "--window-size=520,760", "--screenshot=" + hel, INNLOGGING_URL],
                   capture_output=True)
    png = os.path.join(ut, "iskole_forelder_innlogging.png")
    # Kortet står på x 162–878 og y 262–1178 i bildet (dobbel oppløsning); 20 px marg rundt
    subprocess.run(["sips", "-c", "956", "756", "--cropOffset", "242", "142", hel, "--out", png], capture_output=True)
    print("%-38s (fra %s)" % ("iskole_forelder_innlogging.png", INNLOGGING_URL))


def barn(ut, arbeid):
    css = """
.innhold { padding: 22px 28px 34px; }
.topp { display: flex; align-items: center; justify-content: space-between; margin-bottom: 22px; }
.topp h2 { margin: 0; font-size: 26px; font-weight: 700; }
.kort-rad { display: flex; gap: 18px; }
.bkort { width: 230px; padding: 22px 14px 20px; border: 1px solid #dedbd6; border-radius: 10px; background: #fff;
  display: flex; flex-direction: column; align-items: center; gap: 4px; box-shadow: 0 1px 3px rgba(0,0,0,.08); }
.avatar { width: 96px; height: 96px; border-radius: 50%; display: flex; align-items: center; justify-content: center;
  color: #fff; font-size: 34px; font-weight: 600; margin-bottom: 10px; }
.bkort .n { font-size: 20px; font-weight: 600; }
.bkort .k { font-size: 14px; font-weight: 600; }
.bkort .s { font-size: 15px; }
"""
    kort = "".join(
        '<div class="bkort"><div class="avatar" style="background:%s">%s</div><div class="n">%s</div>'
        '<div class="k">%s</div><div class="s">%s</div></div>'
        % (farge, "".join(d[0] for d in navn.split()), navn, klasse, skole) for navn, klasse, skole, farge in BARN)
    inn = (hode("Barn") + '<div class="innhold"><div class="topp"><h2>Mine barn</h2>'
           '<span class="kn"><i class="fa-solid fa-user-plus"></i>Legg til barn</span></div>'
           '<div class="kort-rad">%s</div></div>' % kort)
    ta_bilde(side("Barn", css, inn, 900), "iskole_forelder_barn", ut, arbeid)


MENY = [("fa-table-cells-large", "Startsiden", None, None), ("fa-child", "Barn", None, None),
        ("fa-calendar-days", "Timeplan", None, "valgt"), ("fa-user-slash", "Fravær", None, None),
        ("fa-gauge-high", "Vurderinger", None, "aapen"),
        ("", "Prøver", None, "under"), ("", "Enkeltvurderinger", None, "under"), ("", "Karakterer", None, "under"),
        ("", "Orden/oppførsel", None, "under"), ("", "Eksamen", None, "under"),
        ("fa-comments", "Meldinger", 2, None), ("fa-envelope-open-text", "Brev", 1, None),
        ("fa-thumbtack", "Oppslagstavle", None, None), ("fa-folder-open", "Elevmappe", None, None),
        ("fa-user", "Personalia", None, None), ("fa-handshake", "Samtykke", 2, None),
        ("fa-calendar-check", "Skolerute", None, None), ("fa-list", "Års-/ukeplan", None, None),
        ("fa-comment-dots", "Elevsamtaler", None, None), ("fa-comment", "Fagsamtaler", None, None),
        ("fa-person-walking-arrow-right", "Permisjon", None, None), ("fa-circle-info", "Info", None, None)]


def meny(ut, arbeid):
    css = """
#ramme { background: #312d2a; color: #fff; }
.mtopp { display: flex; align-items: center; height: 64px; padding: 0 16px; font-size: 20px; font-weight: 700; }
.mtopp .ik { margin-left: auto; display: flex; gap: 22px; font-size: 19px; }
.mp { display: flex; align-items: center; height: 48px; padding: 0 16px; font-size: 16px; font-weight: 600; }
.mp i.ik1 { width: 28px; font-size: 20px; margin-right: 14px; text-align: center; color: #e9e6e2; }
.mp.valgt { box-shadow: inset 3px 0 0 #fff; }
.mp.under { background: #1f1c1a; padding-left: 52px; font-weight: 600; color: #e9e6e2; }
.mp .pil { margin-left: auto; font-size: 14px; }
.mp .tall { margin-left: auto; min-width: 26px; height: 22px; padding: 0 8px; border-radius: 11px; background: #f28b74;
  color: #312d2a; font-size: 13px; font-weight: 700; display: flex; align-items: center; justify-content: center; }
"""
    d = ['<div class="mtopp">Meny<span class="ik"><i class="fa-solid fa-eye-dropper"></i>'
         '<i class="fa-solid fa-lock-open"></i><i class="fa-solid fa-xmark"></i></span></div>']
    for ikon, navn, tall, kl in MENY:
        hoyre = ""
        if tall:
            hoyre = '<span class="tall">%d</span>' % tall
        elif kl == "aapen":
            hoyre = '<i class="fa-solid fa-chevron-up pil"></i>'
        ik_html = '<i class="fa-solid %s ik1"></i>' % ikon if ikon else ""
        d.append('<div class="mp %s">%s%s%s</div>' % (kl or "", ik_html, navn, hoyre))
    ta_bilde(side("Meny", css, "".join(d), 300), "iskole_forelder_meny", ut, arbeid)


def startside(ut, arbeid):
    css = """
.innhold { display: flex; gap: 18px; padding: 18px; align-items: flex-start; }
.p1 { width: 500px; } .p2 { width: 470px; }
.ph { display: flex; align-items: center; justify-content: space-between; padding: 4px 2px 10px;
  border-bottom: 1px solid #e4e1dc; font-size: 20px; font-weight: 600; }
.dagtopp { display: flex; align-items: center; justify-content: center; gap: 18px; padding: 12px 0 8px; font-size: 15px;
  font-weight: 600; }
.dagtopp i { color: #6f6d6a; }
.dag { position: relative; height: 448px; margin: 0 4px 6px 0; }
.dag .l { position: absolute; left: 54px; right: 0; height: 1px; background: #e2e0dc; }
.dag .kl { position: absolute; left: 0; width: 46px; text-align: right; font-size: 12px; color: #6b6b6b; }
.dag .ev { position: absolute; left: 60px; right: 6px; border-radius: 4px; padding: 4px 8px 0 12px; line-height: 1.25;
  background: color-mix(in srgb, var(--f) 22%, white); overflow: hidden; }
.dag .ev:before { content: ""; position: absolute; left: 2px; top: 2px; bottom: 2px; width: 4px; border-radius: 2px;
  background: var(--f); }
.dag .ev .t1 { font-size: 14px; font-weight: 600; }
.dag .ev .t2 { font-size: 12px; color: #3d3a37; }
.ov-h { display: flex; align-items: center; justify-content: space-between; padding: 4px 2px 10px; font-size: 22px;
  font-weight: 600; border-bottom: 1px solid #e4e1dc; }
.ov-h i { color: #ac630c; font-size: 17px; }
.kortene { display: flex; flex-wrap: wrap; justify-content: center; gap: 14px; padding: 16px 4px 8px; }
.ak { width: 130px; border: 1px solid #e0ddd8; border-radius: 10px; background: #fff; }
.ak .b { display: flex; flex-direction: column; align-items: center; padding: 14px 10px 10px; min-height: 92px; }
.ak .iw { position: relative; display: inline-block; }
.ak .iw i { font-size: 2.6rem; color: #227e9e; }
.ak .badge { position: absolute; top: -8px; right: -12px; min-width: 24px; height: 24px; line-height: 24px; padding: 0 6px;
  border-radius: 12px; background: #d9534f; color: #fff; font-size: 13px; font-weight: 700; text-align: center;
  box-shadow: 0 1px 3px rgba(0,0,0,.25); }
.ak .lb { margin-top: 6px; font-size: 13.5px; font-weight: 600; }
"""
    start, pph = 8 * 60, 72.0   # fra 08:00, piksler per time

    def y(kl):
        t, m = kl.split(":")
        return 8 + (int(t) * 60 + int(m) - start) / 60.0 * pph

    dag = ['<div class="dag">']
    for t in range(8, 15):
        dag.append('<div class="l" style="top:%.1fpx"></div><div class="kl" style="top:%.1fpx">%02d:00</div>'
                   % (y("%02d:00" % t), y("%02d:00" % t) - 8, t))
    for fra, til, fag, kode, rom, laerer, farge in TIMER:
        dag.append('<div class="ev" style="--f:%s;top:%.1fpx;height:%.1fpx"><div class="t1">%s</div>'
                   '<div class="t2">%s – %s · Rom %s · %s</div></div>'
                   % (farge, y(fra), y(til) - y(fra) - 2, fag, fra, til, rom, laerer))
    dag.append('</div>')
    kort = [("fa-comments", "Meldinger", 2), ("fa-envelope-open-text", "Brev", 1), ("fa-handshake", "Samtykke", 2),
            ("fa-comment-dots", "Elevsamtaler", 0), ("fa-comment", "Fagsamtaler", 0), ("fa-user-slash", "Fravær", None)]
    ak = "".join('<div class="ak"><div class="b"><span class="iw"><i class="fa-solid %s"></i>%s</span>'
                 '<span class="lb">%s</span></div></div>'
                 % (i, ('<span class="badge">%d</span>' % n) if n else "", t) for i, t, n in kort)
    inn = (hode("Startsiden") + '<div class="innhold">'
           '<div class="panel p1"><div class="ph">Timeplan<span class="kn cta">Registrer egenmelding</span></div>'
           '<div class="dagtopp"><i class="fa-solid fa-chevron-left"></i>%s<i class="fa-solid fa-chevron-right"></i></div>'
           '%s</div>'
           '<div class="panel p2"><div class="ov-h">Min oversikt<i class="fa-solid fa-pen"></i></div>'
           '<div class="kortene">%s</div></div></div>' % (DAG, "".join(dag), ak))
    ta_bilde(side("Startsiden", css, inn, 1024), "iskole_forelder_startside", ut, arbeid)


def samtykke(ut, arbeid):
    css = """
.sk-side { max-width: 760px; margin: 0 auto; padding: 16px 16px 24px; color: #182e38; }
.sk-status { display: flex; gap: 12px; align-items: flex-start; padding: 14px 16px; border-radius: 14px;
  margin-bottom: 14px; background: #fdf2d9; color: #7a5200; }
.sk-status i { font-size: 1.4rem; margin-top: 2px; }
.sk-status h2 { margin: 0; font-size: 1.0625rem; font-weight: 700; line-height: 1.3; }
.sk-status p { margin: 4px 0 0; font-size: .875rem; line-height: 1.45; }
.sk-ingress { display: flex; align-items: center; gap: 14px; margin-bottom: 18px; padding: 10px 14px;
  border: 1px solid #dbe6ec; border-radius: 12px; background: #fff; font-weight: 600; }
.sk-gruppe { margin-top: 8px; } .sk-gruppe + .sk-gruppe { margin-top: 24px; }
.sk-gruppe h2 { margin: 0; font-size: 1.125rem; font-weight: 700; }
.hjelp { margin: 4px 0 10px; font-size: .875rem; line-height: 1.45; color: #4d6572; }
.sk-kort { margin-top: 10px; padding: 14px 16px 12px 18px; border: 1px solid #dbe6ec; border-left: 5px solid #e0a526;
  border-radius: 12px; background: #fff; box-shadow: 0 1px 3px rgba(24,46,56,.1); }
.sk-kort.ja { border-left-color: #2e9e75; }
.sk-kort.andre { box-shadow: none; background: #f1f4f6; }
.topp { display: flex; align-items: center; justify-content: space-between; }
.brikke { display: inline-flex; align-items: center; gap: 6px; min-height: 26px; padding: 2px 10px; border-radius: 999px;
  font-size: .8125rem; font-weight: 600; }
.brikke.venter { background: #fdf2d9; color: #7a5200; } .brikke.ja { background: #e0f3ec; color: #17694f; }
.dato { font-size: .8125rem; color: #4d6572; }
.tekst { margin: 10px 0 12px; font-size: 1rem; line-height: 1.45; }
.andre .tekst { margin-bottom: 6px; }
.bs { display: inline-flex; border: 1px solid #8b8d8f; border-radius: 6px; overflow: hidden; }
.bs span { display: inline-flex; align-items: center; gap: 10px; height: 42px; padding: 0 16px; font-size: 14px;
  font-weight: 600; background: #fff; }
.bs span + span { border-left: 1px solid #8b8d8f; }
.bs span.valgt { background: #4a4744; color: #fff; }
.bs i { font-size: 18px; }
.merk { display: inline-flex; align-items: center; gap: 8px; margin-top: 8px; font-size: 14px; font-weight: 600; }
"""

    def kort(status, tekst, dato=None, valgt=None, andre=False, grense=None):
        br = {"venter": ("fa-circle-exclamation", "Ikke svart"), "ja": ("fa-circle-check", "Samtykket")}[status]
        d = ['<div class="sk-kort %s%s"><div class="topp"><span class="brikke %s"><i class="fa-solid %s"></i>%s</span>%s</div>'
             '<p class="tekst">%s</p>' % (status, " andre" if andre else "", status, br[0], br[1],
                                         ('<span class="dato">Svart %s</span>' % dato) if dato else "", tekst)]
        if andre:
            d.append('<p class="hjelp" style="margin:0"><i class="fa-solid fa-user-check"></i> Aldersgrense %d år</p>' % grense)
        else:
            d.append('<div class="bs"><span class="%s"><i class="fa-solid fa-check"></i>Ja, jeg samtykker</span>'
                     '<span><i class="fa-solid fa-xmark"></i>Nei</span></div>' % ("valgt" if valgt else ""))
            if valgt:
                d.append('<div><span class="merk"><i class="fa-solid fa-pen"></i>Legg til merknad</span></div>')
        d.append('</div>')
        return "".join(d)

    inn = (hode("Samtykke") + '<div class="monster"><div class="sk-side">'
           '<div class="sk-status"><i class="fa-solid fa-circle-exclamation"></i><div>'
           '<h2>2 samtykker for Ola venter på svar fra deg</h2>'
           '<p>Du har svart på 1 av 3. Du kan endre svarene når som helst.</p></div></div>'
           '<div class="sk-ingress"><i class="fa-solid fa-chevron-right"></i>Om samtykkene fra skolen</div>'
           '<div class="sk-gruppe"><h2>Du svarer for Ola</h2>'
           '<p class="hjelp">Ola er under aldersgrensen for disse, så det er du som svarer.</p>'
           + kort("ja", "Jeg/vi samtykker til bruk av bilder av eleven i skolens interne kanaler.", "26.08.2027", True)
           + kort("venter", "Jeg/vi samtykker til bruk av bilder av eleven på skolens nettside og i sosiale medier.")
           + kort("venter", "Jeg/vi samtykker til at eleven kan delta på turer med overnatting.")
           + '</div><div class="sk-gruppe"><h2>Ola svarer selv</h2>'
           '<p class="hjelp">Ola har nådd aldersgrensen for disse og bestemmer selv. Her ser du svaret.</p>'
           + kort("ja", "Jeg samtykker til at skolen kan bruke e-postadressen min i læringsplattformen.", "24.08.2027",
                  andre=True, grense=15)
           + '</div></div></div>')
    ta_bilde(side("Samtykke", css, inn, 1100), "iskole_forelder_samtykke", ut, arbeid)


def melding_ny(ut, arbeid):
    css = """
.faner { display: flex; height: 52px; border-bottom: 1px solid #dedcd9; background: #fff; padding: 0 12px; }
.fane { display: flex; align-items: center; gap: 8px; padding: 0 22px; font-size: 16px; font-weight: 600; color: #6f6d6a; }
.fane.valgt { color: #161513; box-shadow: inset 0 -3px 0 #161513; }
.fane .t { min-width: 22px; height: 20px; padding: 0 7px; border-radius: 10px; background: #e9e6e2; font-size: 12px;
  display: inline-flex; align-items: center; justify-content: center; }
.skjema { max-width: 820px; margin: 0 auto; padding: 20px 24px 26px; display: flex; flex-direction: column; gap: 12px; }
.lenke { font-size: 14px; font-weight: 600; color: #1b5e7a; }
.etikett { font-size: 13px; color: #5c5a57; margin-bottom: -6px; }
.editor { border: 1px solid #8b8d8f; border-radius: 6px; background: #fff; }
.editor .verktoy { display: flex; gap: 18px; padding: 8px 12px; border-bottom: 1px solid #e4e1dc; color: #3d3a37; font-size: 15px; }
.editor .tekst { padding: 12px 14px; min-height: 150px; line-height: 1.5; font-size: 15px; }
.handl { display: flex; justify-content: flex-end; gap: 8px; margin-top: 4px; }
"""
    tekst = ("Hei!<br><br>Ola skal til tannlegen torsdag 11. november og kommer på skolen etter lunsj. "
             "Jeg sender egenmelding for de to første øktene.<br><br>Hilsen Kari Nordmann")
    inn = (hode("Meldinger") +
           '<div class="faner"><div class="fane"><i class="fa-solid fa-inbox"></i>Innboks</div>'
           '<div class="fane valgt"><i class="fa-solid fa-pen-to-square"></i>Ny melding</div>'
           '<div class="fane"><i class="fa-solid fa-paper-plane"></i>Sendte</div>'
           '<div class="fane"><i class="fa-regular fa-file-lines"></i>Utkast<span class="t">1</span></div></div>'
           '<div class="monster"><div class="skjema">'
           '<div class="felt velg"><span class="et">Gjelder barn</span><span class="v">Ola Nordmann – %s</span></div>'
           '<div class="felt velg"><span class="et">Til (mottakere)</span><span class="v">'
           '<span class="chip">%s (Kontaktlærer)<span class="x">&times;</span></span>'
           '<span class="chip">Eirik Fjeldstad (Faglærer)<span class="x">&times;</span></span></span></div>'
           '<span class="lenke"><i class="fa-solid fa-plus"></i> Legg til skjult mottaker</span>'
           '<div class="felt"><span class="et">Emne</span><span class="v">Tannlege torsdag</span></div>'
           '<div class="etikett">Melding</div>'
           '<div class="editor"><div class="verktoy"><i class="fa-solid fa-bold"></i><i class="fa-solid fa-italic"></i>'
           '<i class="fa-solid fa-underline"></i><i class="fa-solid fa-list-ul"></i><i class="fa-solid fa-list-ol"></i>'
           '<i class="fa-solid fa-link"></i></div><div class="tekst">%s</div></div>'
           '<span class="lenke"><i class="fa-solid fa-paperclip"></i> Legg ved fil</span>'
           '<div class="handl"><span class="kn">Lagre utkast</span><span class="kn uten">Tøm</span>'
           '<span class="kn cta">Send melding</span></div>'
           '</div></div>' % (SKOLE, KONTAKTLAERER, tekst))
    ta_bilde(side("Ny melding", css, inn, 1000), "iskole_forelder_melding_ny", ut, arbeid)


FIGURER = {"iskole_forelder_innlogging": innlogging, "iskole_forelder_barn": barn, "iskole_forelder_meny": meny,
           "iskole_forelder_startside": startside, "iskole_forelder_samtykke": samtykke,
           "iskole_forelder_melding_ny": melding_ny}


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    ut = os.path.abspath(sys.argv[1])
    valgte = sys.argv[2:] or list(FIGURER)
    arbeid = tempfile.mkdtemp(prefix="forelderfigurer_")
    try:
        # Bakgrunnsmønsteret fra foreldreappen (samme bilde som .spragler-pattern i app.css)
        with open(os.path.join(arbeid, "spragler.webp"), "wb") as f:
            f.write(subprocess.run(["git", "-C", FORELDER_REPO, "show", "origin/master:src/css/images/spragler.webp"],
                                   capture_output=True).stdout)
        for navn in valgte:
            FIGURER[navn](ut, arbeid)
    finally:
        shutil.rmtree(arbeid, ignore_errors=True)


if __name__ == "__main__":
    main()
