#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tegner skjermbildene til Elevadmin > VIGO (iskole/docs/ea_vigo.md).

Skjermbildene er etterligninger i HTML med oppdiktede data, tatt med hodeløs Chrome. Ledetekstene,
kolonnene og oppbyggingen er hentet fra Elevadmin (repoet iskole_elevadmin, src/ts/views/vigo*.html,
src/ts/viewModels/vigo*.ts og src/css/app.css). Skolen er den samme oppdiktede som i de andre
figurene (Mønsterskolen med klassene ST1A og ST1B, se lag_figurer.py), her i skoleåret 2026-27.
Skolenumrene 99999 og 99998 finnes ikke, og elevene og brukeren er oppdiktet.

Ikonene er Font Awesome 6 Free fra cdnjs. Elevadmin bruker Font Awesome Pro, så noen få ikoner
er byttet med det nærmeste gratisikonet.

Bruk:  python3 lag_figurer_vigo.py <utmappe> [figurnavn ...]
       FIGUR_ARBEID=<mappe> styrer arbeidsmappen (HTML-kildene og Chrome-profilen); uten den
       brukes en midlertidig mappe som slettes etterpå.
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
SKOLE = "Mønsterskolen"
SKOLEAR = "2026-27"
BRUKER = "Peder Aas"
SKOLENR = "99999"                    # skolens eget skolenummer
SKOLENR_2 = "99998"                  # underlagt skole (Grunnlagsdata > Skole > Skoler underlagt)
SKOLE_2 = "Mønsterskolen Fjordvik"
START = "17.08.2026"                 # første skoledag
PROGRAM = "STUSP1----"
PROGRAM_2 = "HSHSF1----"

# =====================================================================================
# Felles
# =====================================================================================
CSS = """
* { box-sizing: border-box; }
html, body { margin: 0; }
body { font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif; color: #161513;
  font-size: 16px; background: #fff; }
#ramme { position: relative; overflow: hidden; background: #f6f4f2; }
/* Toppen av appen */
.hode { position: relative; display: flex; align-items: center; height: 58px; padding: 0 20px 0 8px; background: #fff; }
.hode .burger { font-size: 20px; width: 48px; text-align: center; }
.hode .logo { display: inline-flex; align-items: center; gap: 8px; color: #2e5498; font-family: Georgia, serif;
  font-style: italic; font-size: 24px; white-space: nowrap; }
.hode .logo i { font-size: 24px; font-style: normal; }
.hode .tittel { flex: 1 1 auto; text-align: center; font-size: 20px; font-weight: 600; }
.hode .hoyre { display: inline-flex; align-items: center; gap: 16px; font-size: 15px; }
.hode .aar { display: inline-flex; align-items: center; justify-content: space-between; width: 136px; height: 44px;
  padding: 0 12px 0 14px; border: 1px solid #8b8d8f; border-radius: 4px; font-size: 16px; }
.hode .aar i { font-size: 11px; }
.hode .bryter { display: inline-flex; align-items: center; gap: 6px; color: #0572ce; }
.hode .bryter b { display: inline-block; width: 36px; height: 20px; border: 2px solid #5f5d5a; border-radius: 6px;
  position: relative; }
.hode .bryter b:after { content: ""; position: absolute; left: 2px; top: 2px; width: 12px; height: 12px;
  border-radius: 3px; background: #5f5d5a; }
.hode .bla-ikon { color: #0572ce; font-size: 22px; }
.hode .bruker { font-weight: 600; display: inline-flex; align-items: center; gap: 10px; }
.hode .bruker i { font-size: 12px; }
/* Elevkonteksten: eleven du arbeider med */
.elev { display: inline-flex; align-items: center; gap: 8px; margin-left: 24px; }
.elev .chip { display: inline-flex; align-items: stretch; height: 36px; border: 1px solid #0572ce; border-radius: 8px;
  background: #e6f0fa; overflow: hidden; }
.elev .chip .navn { display: inline-flex; align-items: center; gap: 8px; width: 250px; padding: 0 10px 0 12px;
  font-weight: 600; font-size: 15px; }
.elev .chip .navn span { flex: 1 1 auto; }
.elev .chip .navn small { font-size: 12px; font-weight: 600; color: #5f5d5a; }
.elev .chip .navn i { font-size: 11px; color: #5f5d5a; }
.elev .chip .lukk { display: inline-flex; align-items: center; padding: 0 10px; border-left: 1px solid rgba(5,114,206,.35);
  color: #5f5d5a; }
.elev .bla { display: inline-flex; align-items: center; gap: 8px; height: 36px; padding: 0 10px; border: 1px solid #d6d6d6;
  border-radius: 8px; background: #fff; font-size: 13px; color: #5f5d5a; }
.elev .bla i { font-size: 12px; color: #161513; }
.stripe { height: 8px; background: linear-gradient(90deg, #2f6b4f 0%, #6aa57a 9%, #2f6b4f 17%, #e3c567 24%, #3f7f5d 31%,
  #2f6b4f 44%, #79b089 52%, #2f6b4f 61%, #e3c567 70%, #3f7f5d 78%, #2f6b4f 100%); }
/* Den grå linjen med tilbakepil og faner, og det hvite arket under */
.topplinje { display: flex; align-items: stretch; height: 48px; background: #f1efed; border-bottom: 1px solid #d9d6d2; }
.topplinje .tilbake { display: flex; align-items: center; justify-content: center; width: 52px; font-size: 17px; }
.faner { display: flex; flex: 1 1 auto; }
.faner.under { height: 48px; border-bottom: 1px solid #d9d6d2; margin-bottom: 12px; }
.fane { flex: 1 1 auto; display: flex; align-items: center; justify-content: center; gap: 8px; padding: 0 14px;
  font-size: 15px; font-weight: 600; color: #5f5d5a; white-space: nowrap; }
.fane.valgt { color: #161513; box-shadow: inset 0 -3px 0 #161513; }
.fane .merke { display: inline-flex; align-items: center; justify-content: center; min-width: 22px; height: 22px;
  padding: 0 6px; border-radius: 11px; background: #312d2a; color: #fff; font-size: 12px; }
.ark { background: #fff; padding: 20px 24px; box-shadow: inset 0 8px 7px -8px rgba(0,0,0,.13), 0 1px 3px rgba(0,0,0,.06); }
.ark h2 { font-size: 20px; font-weight: 700; margin: 0 0 16px 0; }
.ark h3 { font-size: 17px; font-weight: 700; margin: 0 0 8px 0; }
.ark p.liten { font-size: 14px; color: #5f5d5a; margin: 0 0 16px 0; }
.bunn { height: 26px; }
/* Knapper og felt (Redwood) */
.rad { display: flex; align-items: center; gap: 8px; margin-bottom: 16px; }
.kn { display: inline-flex; align-items: center; gap: 8px; height: 40px; padding: 0 16px; border-radius: 4px;
  border: 1px solid #8b8d8f; background: #fff; font-size: 14px; font-weight: 600; white-space: nowrap; }
.kn.svak { color: #9b9895; border-color: #dcdad7; }
.kn.svak i { opacity: .45; }
.kn.cta { background: #312d2a; border-color: #312d2a; color: #fff; }
.kn .pil { font-size: 11px; margin-left: 4px; }
.oransje { color: #ac630c; }
.rod { color: #b3261e; }
.gronn { color: #3b7d27; }
.felt { display: flex; flex-direction: column; justify-content: center; height: 48px; padding: 2px 14px;
  border: 1px solid #8b8d8f; border-radius: 4px; background: #fff; }
.felt .et { font-size: 12px; font-weight: 600; color: #5f5d5a; }
.felt .v { font-size: 16px; }
.felt.tom .et { font-size: 15px; font-weight: 400; }
.meny { position: absolute; background: #fff; border-radius: 6px; box-shadow: 0 4px 14px rgba(0,0,0,.22); padding: 6px 0;
  z-index: 5; }
.meny div { height: 44px; display: flex; align-items: center; padding: 0 18px; font-size: 16px; white-space: nowrap; }
.meny div.pekt { background: #edeae6; }
/* Tabeller (oj-table) */
table.t { border-collapse: collapse; table-layout: fixed; width: 100%; }
table.t th { text-align: left; font-weight: 600; height: 46px; padding: 0 10px; white-space: nowrap; overflow: hidden;
  border-top: 1px solid #d9d6d2; border-bottom: 1px solid #d9d6d2; }
table.t th svg { display: inline-block; vertical-align: -3px; margin-left: 8px; }
table.t td { height: 42px; padding: 0 10px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  border-bottom: 1px solid #e6e3df; }
table.t .h { text-align: right; }
table.t tr.valgt td { background: #e4f0f7; border-bottom-color: #9cc4d9; }
table.t tr.under td:first-child { padding-left: 44px; }
table.t td .vis { display: inline-block; width: 24px; font-size: 12px; color: #5f5d5a; }
table.t.tett th, table.t.tett td { font-size: 14px; padding: 0 8px; }
.cb { display: inline-block; width: 17px; height: 17px; border: 1.6px solid #161513; border-radius: 3px; vertical-align: -3px; }
.cb.paa { background: #161513; position: relative; }
.cb.paa:after { content: ""; position: absolute; left: 4px; top: 0; width: 5px; height: 10px; border: solid #fff;
  border-width: 0 2px 2px 0; transform: rotate(45deg); }
"""

SORTER = ('<svg viewBox="0 0 12 18" width="10" height="15" fill="none" stroke="#161513" stroke-width="1.6" '
          'stroke-linecap="round" stroke-linejoin="round"><path d="M2 7l4-4 4 4M2 11l4 4 4-4"/></svg>')


def i(navn, klasse=""):
    return '<i class="fa-solid fa-%s %s"></i>' % (navn, klasse)


def hode(elev=None):
    """Toppen av appen. elev = (navn, klasse, «5 av 28») viser eleven du arbeider med."""
    chip = ""
    if elev:
        chip = ('<span class="elev"><span class="chip"><span class="navn"><span>%s</span><small>%s</small>%s</span>'
                '<span class="lukk">%s</span></span><span class="bla">%s%s%s</span></span>'
                % (elev[0], elev[1], i("chevron-down"), i("xmark"), i("chevron-left"), elev[2], i("chevron-right")))
    return ('<div class="hode"><span class="burger">%s</span><span class="logo">%s%s</span>%s'
            '<span class="tittel">VIGO</span><span class="hoyre"><span class="aar">%s%s</span>'
            '<span class="bryter"><b></b>%s</span><span class="bla-ikon">%s</span><span class="bla-ikon">%s</span>'
            '<span class="bruker">%s%s</span></span></div><div class="stripe"></div>'
            % (i("bars"), i("school"), SKOLE, chip, SKOLEAR, i("caret-down"), i("moon"), i("comments"),
               i("circle-question"), BRUKER, i("chevron-down")))


def faner(navn, valgt, klasse="", merker=None):
    merker = merker or {}
    return '<div class="faner %s">%s</div>' % (klasse, "".join(
        '<div class="fane%s">%s%s</div>' % (" valgt" if n == valgt else "", n,
                                             '<span class="merke">%s</span>' % merker[n] if n in merker else "")
        for n in navn))


def topplinje(navn=None, valgt=None, merker=None):
    return '<div class="topplinje"><span class="tilbake">%s</span>%s</div>' % (
        i("arrow-left"), faner(navn, valgt, merker=merker) if navn else "")


def knapp(tekst, ikon="", klasse=""):
    return '<span class="kn %s">%s%s</span>' % (klasse, ikon, tekst)


def tabell(kolonner, rader, valgt=None, klasse="", radklasser=None):
    """kolonner: (tittel, bredde eller None, sorterbar, høyrestilt). rader: lister med celletekst."""
    radklasser = radklasser or {}
    col = "".join('<col style="width:%s">' % ("%dpx" % k[1] if k[1] else "auto") for k in kolonner)
    th = "".join('<th class="%s">%s%s</th>' % ("h" if k[3] else "", k[0], SORTER if k[2] else "") for k in kolonner)
    tr = ""
    for n, rad in enumerate(rader):
        kl = " ".join(x for x in ["valgt" if n == valgt else "", radklasser.get(n, "")] if x)
        tr += '<tr class="%s">%s</tr>' % (kl, "".join(
            '<td class="%s">%s</td>' % ("h" if kolonner[c][3] else "", v) for c, v in enumerate(rad)))
    return '<table class="t %s"><colgroup>%s</colgroup><tr>%s</tr>%s</table>' % (klasse, col, th, tr)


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
# Figurene
# =====================================================================================
KORT = [("download", "Import", "Importer av elevdata fra VIGO eller egne regneark."),
        ("clock", "Avvikende årstimetall for programmer", "Justéring av årstimetall for programmer."),
        ("graduation-cap", "Fullførtkoder og rettstyper", "Redigering av fullførtkoder og rettstyper for elevene."),
        ("users", "Elever", "Redigering av avgiverskole, skoletilhørighet, elever på særskilt grunnlag, §12 eller omvalg."),
        ("chart-bar", "Oversikt", "Oversiktsrapporter."),
        ("clipboard-check", "Kontroll", "Kontrollrapporter."),
        ("book-open", "Program- og faglogg", "Redigering av logg for endringer i elevers program og fag."),
        ("upload", "Eksport", "Eksport av data på VIGO-formatet.")]


def startside(ut, arbeid):
    """VIGO-siden: de åtte kortene i rekkefølgen fra vigo.html."""
    css = """
    .kortflate { display: flex; flex-wrap: wrap; padding: 12px 12px 22px 12px; }
    .kort { width: 320px; height: 192px; margin: 8px; background: #f4f8fc; border: 1px solid #e3e1dd; border-radius: 6px;
      overflow: hidden; box-shadow: 0 1px 3px rgba(0,0,0,.08); }
    .kort .topp { height: 120px; background: #f1faec; display: flex; flex-direction: column; align-items: center; }
    .kort .topp i { font-size: 60px; margin-top: 12px; color: #23211f; }
    .kort .topp b { font-size: 18px; font-weight: 600; margin-top: 8px; white-space: nowrap; }
    .kort p { margin: 4px 8px 0 8px; line-height: 1.3; }
    """
    kort = "".join('<div class="kort"><div class="topp">%s<b>%s</b></div><p>%s</p></div>' % (i(k[0]), k[1], k[2])
                   for k in KORT)
    ta_bilde(side("VIGO", css, hode() + '<div class="kortflate">%s</div>' % kort, 1392), "ea_vigo_startside", ut, arbeid)


def eksport(ut, arbeid):
    """Eksport > Elever klare til eksport, med menyen «Generer eksport» åpen (ett valg per skolenummer)."""
    kol = [("Klasse", 78, True, False), ("Navn", None, True, False), ("Program", 112, True, False),
           ("Start", 92, True, False), ("Slutt", 92, True, False), ("Fullført", 96, True, False),
           ("Ant. prog.", 84, False, False), ("Ant. fag", 72, False, False), ("Ant. kar.", 76, False, False),
           ("Ant. 2.h.å. kar.", 122, False, False), ("Ant. stptk. kar.", 118, False, False),
           ("Ant. avsl. fag", 108, False, False), ("Skolenr", 94, True, False)]
    st = [PROGRAM, "20260817", "20270731", ""]
    hs = [PROGRAM_2, "20260817", "20270731", ""]
    rader = [["HS1A", "Dahl, Emilie"] + hs + ["1", "9", "8", "0", "0", "0", SKOLENR_2],
             ["HS1A", "Myhre, Tobias"] + hs + ["1", "9", "8", "0", "0", "0", SKOLENR_2],
             ["ST1A", "Bakke, Jonas"] + st + ["1", "8", "8", "0", "0", "0", SKOLENR],
             ["ST1A", "Eriksen, Thea"] + st + ["1", "8", "8", "0", "0", "0", SKOLENR],
             ["ST1A", "Fjeld, Amund", PROGRAM, "20260817", "20261113", "S", "1", "8", "0", "0", "0", "0", SKOLENR],
             ["ST1A", "Haugen, Selma"] + st + ["1", "8", "8", "0", "0", "0", SKOLENR],
             ["ST1A", "Nordmann, Ola"] + st + ["1", "9", "8", "0", "0", "0", SKOLENR],
             ["ST1A", "Solheim, Ingrid"] + st + ["2", "8", "8", "0", "0", "0", SKOLENR],
             ["ST1B", "Brekke, Sander"] + st + ["1", "8", "8", "0", "0", "0", SKOLENR],
             ["ST1B", "Lunde, Aurora"] + st + ["1", "8", "7", "0", "0", "0", SKOLENR]]
    css = ".knapprad { position: relative; margin-bottom: 14px; height: 40px; } .meny { left: 0; top: 44px; }"
    meny = '<div class="meny"><div class="pekt">Skolenr %s</div><div>Skolenr %s</div></div>' % (SKOLENR_2, SKOLENR)
    inn = (hode() + topplinje() + '<div class="ark"><h2>Eksport</h2>'
           + faner(["Elever klare til eksport", "Elever som ikke kan eller ikke skal overføres"],
                   "Elever klare til eksport", "under")
           + '<div class="knapprad">%s%s</div>' % (knapp('Generer eksport' + i("caret-down", "pil")), meny)
           + tabell(kol, rader, klasse="tett") + '</div><div class="bunn"></div>')
    ta_bilde(side("Eksport", css, inn, 1392), "ea_vigo_eksport", ut, arbeid)


KONTROLLER = [("Elever med fag utenom listen til VIGO", 0),
              ("Elever som har samme program mer enn en gang", 0),
              ("Elever som har flere aktive programmer", 1),
              ("Elever uten programkode", 0),
              ("Elever som har registrert utgåtte programkoder", 0),
              ("Elever som ikke har riktig aktivt program i VIGO-loggen", 0),
              ("Elever som mottar undervisning, men står som avsluttet i VIGO-loggen", 1),
              ("Elever som ikke mottar undervisning, men står i listen av fag i VIGO-loggen", 1),
              ("Elever som mottar undervisning, men mangler faget i VIGO-loggen", 3),
              ("Elever med ugyldig fnr", 0),
              ("Elever med utgåtte fagkoder", 0),
              ("Elever med tidligere vurderinger i fag", 0),
              ("Elever uten fullførtkode i programloggen", 2),
              ("Elever med fullførtkode B, men uten karakter/har strykkarakter", 0),
              ("Elever med fullførtkode I, men uten karakter 1, eller med IV/IM", 0),
              ("Elever med fullførtkode M, men uten IV eller IM", 0),
              ("Elever med fullførtkode S, men uten sluttårsakskode", 0),
              ("Elever uten ordens-/oppførselskarakter", 0),
              ("Avvik i skolenr mellom eleven og programloggen", 0),
              ("Elever med program der startdato er etter sluttdato (eksporteres ikke)", 0)]


def kontroll(ut, arbeid):
    """Kontroll: de tjue kontrollene med antall. Grønn rad = 0, rød rad = avvik med PDF-rapport."""
    css = """
    .liste { max-width: 700px; }
    .liste .r { display: flex; align-items: center; gap: 12px; padding: 10px 12px; border-bottom: 1px solid #dedbd7; }
    .liste .r.hd { border-bottom-width: 2px; font-size: 14px; font-weight: 700; }
    .liste .r span:first-child { flex: 1 1 auto; }
    .liste .r .ant { width: 60px; text-align: right; flex: 0 0 auto; }
    .liste .r .pdf { width: 44px; text-align: center; flex: 0 0 auto; font-size: 18px; color: #0572ce; }
    .liste .ok { background: rgba(59,125,39,.08); }
    .liste .avvik { background: rgba(179,38,30,.10); }
    .liste .avvik .ant { color: #b3261e; font-weight: 700; }
    """
    rader = '<div class="r hd"><span>Kontroll</span><span class="ant">Antall</span><span class="pdf"></span></div>'
    for tekst, antall in KONTROLLER:
        rader += ('<div class="r %s"><span>%s</span><span class="ant">%d</span><span class="pdf">%s</span></div>'
                  % ("avvik" if antall else "ok", tekst, antall, i("file-pdf") if antall else ""))
    inn = topplinje() + '<div class="ark"><div class="liste">%s</div></div>' % rader
    ta_bilde(side("Kontroll", css, inn, 780), "ea_vigo_kontroll", ut, arbeid)


FAGLOGGFANER = ["Program og fag til VIGO", "Avvik", "Fag hvor eleven følger undervisning eller har karakter"]
LOGGKOL = [("Program/fag", 210, False, False), ("Startet", 150, False, False), ("Sluttet", 150, False, False),
           ("Sluttkode", 110, False, False), ("Fullførtkode", 120, False, False), ("Fritekst", None, False, False),
           ("Ekskluder", 100, False, False), ("Skolenr", 160, False, False)]


def faglogg(ut, arbeid):
    """Program- og faglogg for én elev: programmet med fagene under. Eleven har byttet fra matematikk 1T til 1P."""
    def fag(kode, start=START, slutt="", fritekst=""):
        return [kode, start, slutt, "", "", fritekst, "", ""]
    rader = [['<span class="vis">%s</span>%s' % (i("chevron-down"), PROGRAM), START, "", "", "", "", "",
              "%s (skolen)" % SKOLENR],
             fag("ENG1007"), fag("FSP6218"), fag("GEO1003"), fag("KRO1017"),
             fag("MAT1019", "12.10.2026", "", "Byttet fra 1T"), fag("MAT1021", START, "12.10.2026"),
             fag("NAT1007"), fag("NOR1260"), fag("SAK1001")]
    knapper = (knapp("Legg til program...") + knapp("Legg til fag...")
               + knapp("Endre...", i("pen", "oransje")) + knapp("Slett", i("trash", "rod")))
    inn = (hode(("Ola Nordmann", "ST1A", "5 av 28")) + topplinje(FAGLOGGFANER, FAGLOGGFANER[0])
           + '<div class="ark"><div class="rad">%s</div>%s</div><div class="bunn"></div>'
           % (knapper, tabell(LOGGKOL, rader, valgt=0, radklasser={n: "under" for n in range(1, len(rader))})))
    ta_bilde(side("Program- og faglogg", "", inn, 1280), "ea_vigo_faglogg", ut, arbeid)


def faglogg_avvik(ut, arbeid):
    """Program- og faglogg > Avvik: de tre listene med hver sine knapper."""
    css = ".ark h3 { margin-top: 4px; } .ark table.t { margin-bottom: 14px; }"
    t1 = tabell([("Program", 130, True, False), ("Fagkode", 130, True, False), ("Startdato", 140, True, False),
                 ("Sluttdato", 140, True, False), ("Timeplannavn", None, True, False)],
                [[PROGRAM, "FSP6238", START, "21.09.2026", "TY1"]])
    t2 = tabell([("Program", 130, True, False), ("Fagkode", 130, True, False), ("Startdato", 140, True, False),
                 ("Fagnavn", None, True, False)],
                [[PROGRAM, "FSP6218", "21.09.2026", "Spansk I, 1. år"]])
    t3 = tabell([("Program", 130, True, False), ("Fagkode", 130, True, False), ("Fag", 130, True, False),
                 ("Ant. kar.", 110, True, False), ("Startdato", 140, True, False), ("Skolenr program", 160, True, False),
                 ("Skolenr elev", None, True, False)],
                [[PROGRAM, "GEO1003", "GEO", "0", START, SKOLENR, SKOLENR]])
    inn = (hode(("Thea Eriksen", "ST1A", "2 av 28")) + topplinje(FAGLOGGFANER, "Avvik", {"Avvik": 3})
           + '<div class="ark">'
           + '<h3>Mottar undervisning, men står som avsluttet i listen over fag til VIGO</h3>' + t1
           + '<div class="rad">%s%s</div>' % (knapp("Slett sluttdato i programloggen", i("trash", "rod")),
                                              knapp("Slett undervisningsfagene fra eleven", i("trash", "rod")))
           + '<h3>Mottar ikke undervisning, men står som aktiv i listen over fag til VIGO</h3>' + t2
           + '<div class="rad">%s</div>' % knapp("Slett fra programloggen", i("trash", "rod"))
           + '<h3>Mottar undervisning, men står ikke i listen over fag til VIGO</h3>' + t3
           + '<div class="rad" style="margin-bottom:0">%s</div>' % knapp("Legg til fagene i programloggen")
           + '</div><div class="bunn"></div>')
    ta_bilde(side("Avvik", css, inn, 1280), "ea_vigo_faglogg_avvik", ut, arbeid)


def skoletilhorighet(ut, arbeid):
    """Elever > Skoletilhørighet, med to elever valgt og dialogen «Rediger skoletilhørighet» åpen."""
    kol = [("", 44, False, False), ("Klasse", 100, True, False), ("Navn", None, True, False),
           ("Program", 140, True, False), ("Startdato", 150, True, False), ("Sluttdato", 150, True, False),
           ("Skolenr", 110, True, False), ("Skolenr VIGO", 150, True, False), ("Skolenr skole", 140, True, False)]

    def rad(valgt, klasse, navn, program, nr, vigo=None, slutt="31.07.2027"):
        return ['<span class="cb%s"></span>' % (" paa" if valgt else ""), klasse, navn, program, START, slutt, nr,
                vigo or nr, SKOLENR]
    rader = [rad(False, "HS1A", "Dahl, Emilie", PROGRAM_2, SKOLENR_2),
             rad(False, "HS1A", "Myhre, Tobias", PROGRAM_2, SKOLENR_2),
             rad(True, "HS1A", "Sandvik, Live", PROGRAM_2, SKOLENR),
             rad(True, "HS1A", "Tangen, Even", PROGRAM_2, SKOLENR),
             rad(False, "ST1A", "Bakke, Jonas", PROGRAM, SKOLENR),
             rad(False, "ST1A", "Eriksen, Thea", PROGRAM, SKOLENR),
             rad(False, "ST1A", "Fjeld, Amund", PROGRAM, SKOLENR, slutt="13.11.2026"),
             rad(False, "ST1A", "Haugen, Selma", PROGRAM, SKOLENR)]
    css = """
    .filter { flex: 1 1 auto; }
    table.t th:first-child, table.t td:first-child { padding: 0 0 0 14px; }
    .slor { position: absolute; inset: 0; background: rgba(22,21,19,.32); }
    .dlg { position: absolute; left: 50%; top: 250px; width: 420px; margin-left: -210px; background: #fff; border-radius: 6px;
      box-shadow: 0 10px 34px rgba(0,0,0,.32); }
    .dlg .dh { display: flex; align-items: center; justify-content: space-between; padding: 20px 24px 10px 24px;
      font-size: 20px; font-weight: 700; }
    .dlg .dh i { font-size: 18px; color: #5f5d5a; }
    .dlg .db { padding: 8px 24px 6px 24px; }
    .dlg .db .felt { position: relative; }
    .dlg .db .felt i { position: absolute; right: 14px; top: 17px; font-size: 12px; }
    .dlg .df { display: flex; justify-content: flex-end; gap: 8px; padding: 16px 24px 20px 24px; }
    """
    dlg = ('<div class="slor"></div><div class="dlg"><div class="dh">Rediger skoletilhørighet%s</div><div class="db">'
           '<div class="felt"><span class="et">Skole</span><span class="v">%s %s</span>%s</div></div>'
           '<div class="df">%s%s</div></div>'
           % (i("xmark"), SKOLENR_2, SKOLE_2, i("caret-down"), knapp("OK", klasse="cta"), knapp("Avbryt")))
    inn = (hode() + topplinje(["Avgiverskole", "Skoletilhørighet", "Elever på særskilt grunnlag, §12 eller omvalg"],
                              "Skoletilhørighet")
           + '<div class="ark"><div class="rad"><div class="felt tom filter"><span class="et">Filtrer (klasse, navn, '
             'program, skolenr)</span></div>%s</div>%s</div><div class="bunn"></div>'
           % (knapp("Rediger...", i("pen", "oransje")), tabell(kol, rader, radklasser={2: "valgt", 3: "valgt"}))
           + dlg)
    ta_bilde(side("Skoletilhørighet", css, inn, 1280), "ea_vigo_skoletilhorighet", ut, arbeid)


def import_inntaksfil(ut, arbeid):
    """Import > Importer inntaksfil > Inntaksfil: filen er lest inn og klar til import."""
    css = """
    .slipp { border: 1.5px dashed #8b8d8f; border-radius: 6px; height: 104px; display: flex; flex-direction: column;
      align-items: center; justify-content: center; gap: 4px; margin-bottom: 16px; }
    .slipp b { font-weight: 600; }
    .slipp span { font-size: 14px; color: #5f5d5a; }
    .tall { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 16px; }
    .tall span { font-size: 14px; padding: 4px 10px; border-radius: 16px; background: rgba(5,114,206,.12); white-space: nowrap; }
    .fet { font-size: 14px; font-weight: 600; margin: 0 0 8px 0; }
    """
    kol = [("Skolenr", 90, False, False), ("Navn", None, False, False), ("Inntaksliste", 120, False, True),
           ("Venteliste ", 110, False, True), ("Inntatt totalt", 120, False, True), ("Inntatt VIGO", 110, False, True),
           ("Inntatt VIGO venteliste", 190, False, True), ("Oppflyttet", 110, False, True),
           ("Direkte plassert", 140, False, True)]
    inn = (hode() + topplinje(["Importer inntaksfil", "Importer elever fra regneark"], "Importer inntaksfil")
           + '<div class="ark">'
           + faner(["Inntaksfil", "Programliste", "Inntak ordinært", "Inntak venteliste", "Bytt klasse"], "Inntaksfil", "under")
           + '<p class="liten">Inntaksfilen må være på tekstformatet definert av VIGO. Følgende versjoner kan benyttes: '
             '1.4.0.0 og 1.4.1.0.</p>'
           + '<div class="slipp"><b>Dra inntaksfilen hit</b><span>eller klikk for å velge en .txt-fil</span></div>'
           + '<p class="liten">Valgt fil: inntak_%s_2026.txt</p>' % SKOLENR
           + '<p class="fet">Fil lest inn:</p><div class="tall"><span>Søkere ($SO): <b>64</b></span>'
             '<span>Inntak ($IN): <b>56</b></span><span>Venteliste ordinær ($VO): <b>8</b></span></div>'
           + '<div class="rad" style="margin-bottom:22px">%s</div>' % knapp("Importer fra inntaksfil", i("download"))
           + '<p class="fet">Oversikt inntak</p>'
           + tabell(kol, [[SKOLENR, SKOLE, "56", "8", "30", "0", "0", "28", "2"]])
           + '</div><div class="bunn"></div>')
    ta_bilde(side("Import", css, inn, 1280), "ea_vigo_import", ut, arbeid)


FIGURER = [("ea_vigo_startside", startside), ("ea_vigo_eksport", eksport), ("ea_vigo_kontroll", kontroll),
           ("ea_vigo_faglogg", faglogg), ("ea_vigo_faglogg_avvik", faglogg_avvik),
           ("ea_vigo_skoletilhorighet", skoletilhorighet), ("ea_vigo_import", import_inntaksfil)]


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    ut = os.path.abspath(sys.argv[1])
    valgte = sys.argv[2:]
    ukjente = [v for v in valgte if v not in dict(FIGURER)]
    if ukjente:
        raise SystemExit("ukjent figur: %s (finnes: %s)" % (", ".join(ukjente), ", ".join(n for n, _ in FIGURER)))
    os.makedirs(ut, exist_ok=True)
    fast = os.environ.get("FIGUR_ARBEID")
    arbeid = os.path.abspath(fast) if fast else tempfile.mkdtemp(prefix="vigo_figurer_")
    os.makedirs(arbeid, exist_ok=True)
    try:
        for navn, tegn in FIGURER:
            if not valgte or navn in valgte:
                tegn(ut, arbeid)
    finally:
        if not fast:
            shutil.rmtree(arbeid, ignore_errors=True)


if __name__ == "__main__":
    main()
