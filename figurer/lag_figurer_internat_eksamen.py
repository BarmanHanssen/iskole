#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tegner figurene til Internat (iskole/docs/in_*.md), Eksamen > Prøver og Eksamenssted
(eks_prover.md, eks_eksamenssted.md) og rapportsidene i Time- og fagfordeling og Timeplan
(tf_rapporter.md, timeplan_rapporter.md).

Figurene er HTML-etterligninger av skjermbildene og rapportene, tegnet ut fra kildekoden i
iskole_internat, iskole_eksamen, iskole_time_fagfordeling, iskole_timeplan og rapportmalene
i iskole_reports. Alle data er oppdiktet (Mønsterskolen). Byggeklossene hentes fra
lag_figurer.py, som må ligge i samme mappe sammen med lag_figurer_ikoner.json.

Bildene tas med hodeløs Chrome i dobbel oppløsning. Chrome får sin egen profilmappe i
arbeidsmappen, så flere tegneskript kan kjøre samtidig.

Bruk:  python3 figurer/lag_figurer_internat_eksamen.py iskole/static/img [figurnavn ...]
"""
import calendar
import datetime
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lag_figurer as B  # noqa: E402

# =====================================================================================
# Scenario (oppdiktet)
# =====================================================================================
SKOLE = "Mønsterskolen"
SKOLEAR = "2026-27"
INTERNAT = [("Nordfløyen", "Enkeltrom med eget bad"), ("Sørfløyen", "Dobbeltrom, bad på gangen")]
ROM = [("101", "Enkeltrom"), ("102", "Enkeltrom"), ("103", "Enkeltrom, tilpasset rullestol"), ("104", "Enkeltrom")]
# Utleien på Nordfløyen: rom -> [(navn, inn, ut)]
UTLEIE = {
    "101": [("Emil Aasen", "01.08.2026", "30.07.2027")],
    "102": [("Ingrid Bakke", "17.08.2026", "30.07.2027")],
    "103": [("Jonas Dahl", "01.08.2026", "18.12.2026"), ("Mari Eide", "19.12.2026", "30.07.2027")],
    "104": [],
}
KLIKKDATO = "10.02.2027"            # dobbeltklikket i tidslinjen til rom 103
UTEN_ROM = [("ST1B", "Foss", "Sander"), ("ST2A", "Eide", "Mari"), ("ST2B", "Gran", "Thea"), ("ST3A", "Hagen", "Oskar")]
IDAG = "23.12.2026"

# =====================================================================================
# Felles byggeklosser
# =====================================================================================
CSS = B.GD_CSS + """
#ramme { background: #f3f2f0; }
.apphode { background: #fff; }
.flate { padding: 10px 12px 14px 12px; }
.panel { background: #fff; border: 1px solid #e3e1de; border-radius: 6px; box-shadow: 0 1px 4px rgba(0,0,0,.10);
  padding: 12px 14px; }
.panel + .panel { margin-top: 10px; }
.panel h3 { font-size: 20px; font-weight: 700; margin: 0 0 4px 0; }
.panel h3 i { font-weight: 700; }
.panel p { margin: 0 0 8px 0; line-height: 1.35; }
.linje { display: flex; align-items: center; gap: 6px; margin-bottom: 8px; }
.filterfelt { flex: 1 1 auto; display: flex; align-items: center; height: 48px; border: 1px solid #8b8d8f; border-radius: 4px;
  padding: 0 16px; color: #5c5a57; font-size: 14px; font-weight: 600; background: #fff; }
.knapp.liten { height: 36px; padding: 0 12px 0 8px; gap: 8px; }
.knapp.fare { background: #b3261e; border-color: #b3261e; color: #fff; }
.knapper { display: flex; gap: 6px; flex-wrap: wrap; align-items: center; }
.tabramme { border: 1px solid #e3e1de; border-top: none; background: #fff; }
.undertekst { font-size: 16px; margin: 0 0 4px 0; }
.datofelt { display: inline-flex; align-items: center; justify-content: space-between; border: 1px solid #8b8d8f;
  border-radius: 4px; background: #fff; padding: 0 12px 0 14px; height: 52px; }
.dlg { box-shadow: none; }
.dlg p { margin: 0 0 12px 0; line-height: 1.4; }
.dlgfot { display: flex; align-items: center; justify-content: space-between; margin-top: 18px; gap: 12px; }
.dlgfot .knapper { margin-left: auto; }
/* Rapportark (PDF) */
.arkbak { background: #dfddda; padding: 16px 18px; }
.ark { background: #fff; box-shadow: 0 1px 6px rgba(0,0,0,.28); padding: 30px 34px 26px 34px; font-family: Helvetica, Arial, sans-serif;
  font-size: 14px; color: #000; position: relative; }
.ark h1 { font-size: 20px; font-weight: 700; margin: 0; }
.ark .dato { position: absolute; right: 34px; top: 34px; font-size: 13px; }
.ark .under { font-size: 14px; margin: 6px 0 0 0; }
.ark .ingress { font-size: 13px; margin: 10px 0 0 0; line-height: 1.35; }
.ark table { border-collapse: collapse; width: 100%; margin-top: 16px; table-layout: fixed; }
.ark th { text-align: left; font-weight: 700; padding: 5px 6px; border-bottom: 1.5px solid #000; vertical-align: bottom; }
.ark td { padding: 5px 6px; border-bottom: 1px solid #d0d0d0; vertical-align: top; line-height: 1.3; }
.ark th.h, .ark td.h { text-align: right; }
.ark tr.fag td { font-weight: 700; background: #f1f1f1; }
.ark tr.komp td { background: #e3f4dc; }
.ark th.gul, .ark td.gul, .ark tr.komp td.gul { background: #ffffcc; }
.ark tr.sum td { font-weight: 700; border-top: 1.5px solid #000; border-bottom: none; }
.ark tr.gruppe td { font-weight: 700; font-size: 15px; padding-top: 14px; border-bottom: 1.5px solid #000; }
.ark .bunn { display: flex; justify-content: space-between; font-size: 12px; margin-top: 22px; color: #333; }
.ark .kutt { height: 26px; margin: 0 -34px -26px -34px; background: linear-gradient(#fff, #efeeec); }
"""


def apphode(tittel):
    hjelp = ('<svg class="ik" style="width:26px;height:26px" viewBox="0 0 26 26"><circle cx="13" cy="13" r="12" fill="#0572ce"/>'
             '<text x="13" y="19" text-anchor="middle" font-size="17" font-weight="700" fill="#fff" '
             'font-family="Helvetica, Arial, sans-serif">?</text></svg>')
    return ('<div class="apphode">%s<span class="tittel">%s</span><span class="hoyre">%s%s</span></div>'
            % (B.ik("bars", 21), tittel, B.velger(SKOLEAR, 200, hoyde=44), hjelp))


def fil_ikon(slag, s=22):
    """Rapportknappenes ikoner: rød PDF-fil og grønt regneark."""
    if slag == "pdf":
        return ('<svg class="ik" style="width:%gpx;height:%gpx" viewBox="0 0 24 24" fill="none" stroke="#c9000c" stroke-width="1.8" '
                'stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5V2.8h9l5 5v4.7"/><path d="M14 2.8v5h5"/>'
                '<text x="12" y="21.6" text-anchor="middle" font-size="8.4" font-weight="800" fill="#c9000c" stroke="none" '
                'font-family="Helvetica, Arial, sans-serif">PDF</text></svg>' % (s, s))
    return ('<svg class="ik" style="width:%gpx;height:%gpx" viewBox="0 0 24 24" fill="none" stroke="#1f6639" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round"><path d="M5 21.2V2.8h9l5 5v13.4z"/><path d="M14 2.8v5h5"/>'
            '<rect x="8" y="11.3" width="8" height="7" rx="1"/><path d="M10.2 13l3.6 3.6M13.8 13l-3.6 3.6"/></svg>' % (s, s))


def rapportknapp(slag, tekst="Vis rapport"):
    return B.knapp(tekst, fil_ikon(slag), "liten")


def i_kalender(s=20):
    return B.strek_ikon('<rect x="3.5" y="5" width="17" height="15.5" rx="1.5"/><path d="M3.5 9.5h17M8 3v4M16 3v4"/>'
                        '<path d="M7.5 13h1M11.5 13h1M15.5 13h1M7.5 16.5h1M11.5 16.5h1M15.5 16.5h1"/>', s, s, "#161513", 1.6)


def datofelt(etikett, verdi, bredde=200):
    return ('<span class="datofelt" style="width:%gpx"><span class="vl-inn"><span class="vl-et">%s</span>'
            '<span class="vl-v">%s</span></span>%s</span>' % (bredde, etikett, verdi, i_kalender()))


def verktoy(*deler):
    return '<div class="linje">%s</div>' % "".join(deler)


def filterfelt(tekst="Filtrer..."):
    return '<span class="filterfelt">%s</span>' % tekst


def tabell(kolonner, rader, valgt=None, radhoyde=None):
    return '<div class="tabramme">%s</div>' % B.tabell(kolonner, rader, valgt, radhoyde)


def dialog(tittel, innhold, fot):
    return ('<div class="dlg"><span class="lukk">%s</span><h2>%s</h2>%s<div class="dlgfot">%s</div></div>'
            % (B.i_kryss(17, "#161513"), tittel, innhold, fot))


def ark(tittel, dato, innhold, under=None, ingress=None, bunn=None, kutt=False):
    """Et rapportark slik PDF-en ser ut. kutt: arket fortsetter nedenfor utsnittet."""
    d = ['<div class="arkbak"><div class="ark"><h1>%s</h1><span class="dato">%s</span>' % (tittel, dato)]
    if under:
        d.append('<p class="under">%s</p>' % under)
    if ingress:
        d.append('<p class="ingress">%s</p>' % ingress)
    d.append(innhold)
    if bunn:
        d.append('<div class="bunn">%s</div>' % "".join('<span>%s</span>' % b for b in bunn))
    if kutt:
        d.append('<div class="kutt"></div>')
    d.append('</div></div>')
    return "".join(d)


def kolklasse(k):
    merke = k[2] if len(k) > 2 else ""
    return " ".join(n for m, n in (("h", "h"), ("g", "gul")) if m in merke)


def arktabell(kolonner, rader):
    """kolonner: [(overskrift, bredde i px eller None, 'h' = høyrestilt, 'g' = gul kolonne)]. rader: (klasse, [celler])."""
    d = ['<table><colgroup>%s</colgroup><tr>'
         % "".join('<col style="width:%s">' % ("%gpx" % k[1] if k[1] else "auto") for k in kolonner)]
    for k in kolonner:
        d.append('<th class="%s">%s</th>' % (kolklasse(k), k[0]))
    d.append('</tr>')
    for klasse, celler in rader:
        d.append('<tr class="%s">' % klasse)
        n = 0
        for celle in celler:
            spenn = 1
            if isinstance(celle, tuple):
                celle, spenn = celle
            k = kolonner[n]
            d.append('<td class="%s"%s>%s</td>' % (kolklasse(k),
                                                 ' colspan="%d"' % spenn if spenn > 1 else "", celle))
            n += spenn
        d.append('</tr>')
    d.append('</table>')
    return "".join(d)


def tall(v):
    """Tall slik rapportene skriver dem: uten unødige desimaler, med punktum."""
    s = ("%.2f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


# =====================================================================================
# Internat > Internat
# =====================================================================================
def fig_in_internat():
    """Internatene øverst (Nordfløyen valgt) og rommene på det valgte internatet nederst (rom 103 valgt)."""
    knapper = (B.knapp("Legg til...", B.i_pluss(), "uten"), B.knapp("Endre...", B.i_blyant(), "uten"),
               B.knapp("Slett...", B.i_soppel(), "uten"))
    romknapper = (B.knapp("Legg til rom...", B.i_pluss(), "uten"),) + knapper[1:]
    d = [apphode("Internat"), '<div class="flate">',
         '<div class="panel">', verktoy(*knapper, filterfelt()),
         tabell([("Navn", 300, "v", 1), ("Merknad", 760, "v", 1)], [list(i) for i in INTERNAT], valgt=0),
         '<div style="height:26px"></div></div>',
         '<div class="panel"><h3>Rom på <i>%s</i></h3>' % INTERNAT[0][0], verktoy(*romknapper, filterfelt()),
         tabell([("Romnr", 160, "v", 1), ("Merknad", 900, "v", 1)], [list(r) for r in ROM], valgt=2),
         '</div></div>']
    return B.side("Internat", CSS, "".join(d), 1100)


# =====================================================================================
# Internat > Utleie
# =====================================================================================
UT_CSS = CSS + """
.ovre { margin-bottom: 10px; }
.info { background: #e4f1f7; border: 1px solid #cfdfe4; border-radius: 6px; padding: 9px 12px; font-size: 12.5px;
  line-height: 1.4; margin-top: 10px; }
.tl { background: #fff; position: relative; }
.tl .topp { display: flex; align-items: center; height: 58px; padding: 0 16px; background: #f7f7f7; }
.tl .topp .periode { font-size: 24px; color: #007aff; }
.tl .topp .hoyre { margin-left: auto; display: flex; align-items: center; gap: 14px; color: #007aff; font-size: 17px; }
.tl .topp .glid { width: 130px; height: 6px; border-radius: 3px; background: #dedede; position: relative; }
.tl .topp .glid i { position: absolute; left: 0; top: -9px; width: 24px; height: 24px; border-radius: 50%; background: #fff;
  box-shadow: 0 1px 4px rgba(0,0,0,.35); }
.tl .topp b { font-size: 30px; font-weight: 700; line-height: 1; }
.tl .mnd { display: flex; height: 30px; border-bottom: 1px solid #cfcfcf; }
.tl .mnd span { flex: 0 0 auto; padding: 5px 0 0 5px; font-size: 15px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  border-left: 1px solid #cfcfcf; }
.tl .mnd span.idag b { display: inline-block; background: #007aff; color: #fff; border-radius: 11px; padding: 1px 8px; font-weight: 600;
  max-width: 100%; box-sizing: border-box; overflow: hidden; text-overflow: ellipsis; vertical-align: top; }
.tl .rad { position: relative; height: 62px; border-bottom: 1px solid #cfcfcf; }
.tl .rad .rom { position: absolute; left: 8px; top: 8px; font-weight: 700; font-size: 15px; }
.tl .rad .skille { position: absolute; top: 0; bottom: 0; width: 1px; background: #cfcfcf; }
.tl .rad .ev { position: absolute; top: 6px; height: 40px; border-radius: 4px; background: #cdeeff; padding: 4px 6px; overflow: hidden;
  white-space: nowrap; }
.tl .rad .ev b { display: block; font-size: 13px; font-weight: 700; line-height: 1.25; overflow: hidden; text-overflow: ellipsis; }
.tl .rad .ev small { display: block; font-size: 10.5px; line-height: 1.3; }
"""
MAANEDER = ["Januar", "Februar", "Mars", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Desember"]


def dato(tekst):
    d, m, a = tekst.split(".")
    return datetime.date(int(a), int(m), int(d))


def kort_dato(tekst):
    return tekst[:6] + tekst[8:]


def tidslinje(bredde, romkol=190):
    """Mobiscroll-tidslinjen for skoleåret: en kolonne per måned, en rad per rom."""
    start = datetime.date(int(SKOLEAR[:4]), 8, 1)
    kolb = (bredde - romkol) / 12.0
    mnd = [(start.year + (start.month - 1 + i) // 12, (start.month - 1 + i) % 12 + 1) for i in range(12)]

    def x(d, slutt=False):
        i = mnd.index((d.year, d.month))
        dager = calendar.monthrange(d.year, d.month)[1]
        return romkol + (i + (d.day - (0 if slutt else 1)) / float(dager)) * kolb

    idag = dato(IDAG)
    ut = ['<div class="tl" style="width:%gpx">' % bredde,
          '<div class="topp"><span class="periode">August %s - Juli %s</span><span class="hoyre"><b>&minus;</b>'
          '<span class="glid"><i></i></span><b>+</b><span style="width:10px"></span>%s<span>I dag</span>%s</span></div>'
          % (start.year, start.year + 1, B.ik("chevron-left", 16, "#007aff"), B.ik("chevron-right", 16, "#007aff")),
          '<div class="mnd"><span style="width:%gpx;border-left:none"></span>' % romkol]
    for aar, m in mnd:
        tekst = "%s %d" % (MAANEDER[m - 1], aar)
        if (aar, m) == (idag.year, idag.month):
            ut.append('<span class="idag" style="width:%.2fpx;padding-top:3px"><b>%s</b></span>' % (kolb, tekst))
        else:
            ut.append('<span style="width:%.2fpx">%s</span>' % (kolb, tekst))
    ut.append('</div>')
    for romnr, _ in ROM:
        ut.append('<div class="rad"><span class="rom">%s</span>' % romnr)
        for i in range(12):
            ut.append('<i class="skille" style="left:%.2fpx"></i>' % (romkol + i * kolb))
        for navn_, inn, utd in UTLEIE[romnr]:
            x1, x2 = x(dato(inn)), x(dato(utd), True)
            ut.append('<div class="ev" style="left:%.2fpx;width:%.2fpx"><b>%s</b><small>%s - %s</small></div>'
                      % (x1 + 1, x2 - x1 - 3, navn_, kort_dato(inn), kort_dato(utd)))
        ut.append('</div>')
    ut.append('</div>')
    return "".join(ut)


def fig_in_utleie():
    """Tidslinjen for Nordfløyen. Rom 103 har hatt to beboere etter hverandre, rom 104 er ledig hele skoleåret."""
    bredde = 1200
    d = [apphode("Utleie"), '<div class="flate"><div class="panel"><div class="ovre">', B.velger(INTERNAT[0][0], 300, "Internat", 52),
         '<div class="info">For å legge inn en elev, dobbeltklikk i tidslinjen til rommet. iSkole vil da vise alle elever uten rom '
         'for den datoen du klikker på. Eleven blir planlagt på rommet iht. sin start- og sluttdato eller i perioden rommet er '
         'ledig. Dobbeltklikk for å redigere perioden, eller dra i spakene.</div></div>',
         tidslinje(bredde - 24 - 30), '</div></div>']
    return B.side("Utleie", UT_CSS, "".join(d), bredde)


def fig_in_utleie_registrer():
    """Vinduet «Registrer utleie» etter dobbeltklikk i tidslinjen til rom 103: elevene uten rom den datoen."""
    kol = [("Klasse", 170, "v", 1), ("Etternavn", 200, "v", 1), ("Fornavn", 210, "v", 1)]
    valgt = [i for i, e in enumerate(UTEN_ROM) if "%s %s" % (e[2], e[1]) == UTLEIE["103"][1][0]][0]
    innhold = ('<div class="filterfelt" style="height:52px;margin-bottom:0">Filtrer på etternavn, fornavn, klasse...</div>'
               + tabell(kol, [list(e) for e in UTEN_ROM], valgt=valgt))
    fot = ('<span>Tabellen viser elever uten rom %s</span><span class="knapper">%s%s</span>'
           % (KLIKKDATO, B.knapp("Avbryt", B.i_kryss(), "uten liten"), B.knapp("Lagre", B.i_lagre(), "liten")))
    return B.side("Registrer utleie", CSS, dialog("Registrer utleie", innhold, fot), 640)


def fig_in_utleie_endre():
    """Vinduet «Endre utleie» etter dobbeltklikk på en beboer i tidslinjen."""
    _, inn, ut = UTLEIE["103"][1]
    innhold = '<div style="display:flex;gap:8px">%s%s</div>' % (datofelt("Fra", inn, 226), datofelt("Til", ut, 226))
    fot = ('%s<span class="knapper">%s%s</span>'
           % (B.knapp("Slett beboer", B.i_soppel(18, "#fff"), "liten fare"), B.knapp("Avbryt", B.i_kryss(), "uten liten"),
              B.knapp("Lagre", B.i_lagre(), "liten")))
    return B.side("Endre utleie", CSS, dialog("Endre utleie", innhold, fot), 520)


# =====================================================================================
# Internat > Rapporter
# =====================================================================================
RAP_CSS = CSS + """
.rutenett { display: grid; grid-template-columns: 1fr 1fr; gap: 12px 16px; }
.rutenett .panel { margin: 0; }
.avkr { display: flex; align-items: center; gap: 12px; margin: 6px 0 10px 0; }
"""


def fig_in_rapporter():
    """Rapportene i Internat > Rapporter."""
    begge = '<div class="knapper">%s%s</div>' % (rapportknapp("pdf"), rapportknapp("xlsx"))
    bare_pdf = '<div class="knapper">%s</div>' % rapportknapp("pdf")
    d = [apphode("Rapporter"), '<div class="flate"><div class="rutenett">',
         '<div class="panel"><h3>Internat</h3><p>Rapporten lister ut alle internatbygninger med rom</p>%s</div>' % begge,
         '<div class="panel"><h3>Fravær første undervisningstime</h3><p>Elever med fravær i første undervisningstime</p>%s</div>'
         % bare_pdf,
         '<div class="panel"><h3>Romoversikt/utleie</h3><div class="avkr">%s<span>Inkluder bilde i rapporten</span></div>'
         '<div style="margin-bottom:12px">%s</div><p class="undertekst">Elever med internatplass</p>%s'
         '<p class="undertekst" style="margin-top:14px">Elever uten internatplass</p>%s</div>'
         % (B.cb(), datofelt("Dato", IDAG), begge, begge),
         '<div class="panel"><h3>Navnelister</h3><p>Rapporten lister ut alle elevene på internatene i dag</p>%s</div>' % begge,
         '<div class="panel"><h3>Egendefinert m/søk</h3><p>Rapporten lister ut alle elevene på internatene gjennom hele året</p>'
         '<div class="knapper">%s</div></div>' % B.knapp("Vis tabell", B.ik("table-cells", 18), "liten", "padding-left:12px"),
         '<div class="panel"><h3>Kvitteringsliste</h3><p>&nbsp;</p>%s</div>' % bare_pdf,
         '</div></div>']
    return B.side("Rapporter", RAP_CSS, "".join(d), 1100)


def fig_in_rapporter_navneliste():
    """Vinduet «Navneliste» (Egendefinert m/søk): én rad per internatopphold i skoleåret. Kolonnene fortsetter til høyre."""
    kol = [("Klasse", 92, "v", 1), ("Fornavn", 110, "v", 1), ("Etternavn", 118, "v", 1), ("Født", 112, "v", 1), ("Alder", 78, "v", 1),
           ("Internat", 128, "v", 1), ("Rom", 76, "v", 1), ("Periode", 206, "v", 1), ("Merknad rom", 236, "v", 1), ("Elevnr", 110, "v", 1)]
    rader = [
        ("ST1A", "Emil", "Aasen", "14.03.2010", "16", "Nordfløyen", "101", "01.08.2026-30.07.2027", "Enkeltrom", "20104411"),
        ("ST1B", "Ingrid", "Bakke", "02.11.2010", "16", "Nordfløyen", "102", "17.08.2026-30.07.2027", "Enkeltrom", "20104427"),
        ("ST2A", "Jonas", "Dahl", "27.06.2009", "17", "Nordfløyen", "103", "01.08.2026-18.12.2026", "Enkeltrom, tilpasset rullestol", "20103302"),
        ("ST2A", "Mari", "Eide", "19.01.2009", "17", "Nordfløyen", "103", "19.12.2026-30.07.2027", "Enkeltrom, tilpasset rullestol", "20103318"),
        ("ST2B", "Nora", "Lien", "08.09.2009", "17", "Sørfløyen", "201", "01.08.2026-30.07.2027", "Dobbeltrom", "20103344"),
        ("ST3A", "Henrik", "Moe", "30.04.2008", "18", "Sørfløyen", "201", "01.08.2026-30.07.2027", "Dobbeltrom", "20102205"),
    ]
    innhold = ('<div style="display:flex;align-items:center;gap:12px;margin-bottom:8px">'
               '<div class="filterfelt" style="flex:0 0 50%%;height:52px">Filtrer...</div>'
               '<span style="margin-left:auto">%s</span></div>%s'
               % (B.knapp("Last ned", fil_ikon("xlsx"), "liten"), tabell(kol, [list(r) for r in rader])))
    fot = '<span class="knapper">%s</span>' % B.knapp("Lukk", "", "liten", "padding-left:12px")
    return B.side("Navneliste", CSS, dialog("Navneliste", innhold, fot), 1326)


# =====================================================================================
# Eksamen > Prøver
# =====================================================================================
PROVEPLAN = [
    # kode, type, ferdighet, gjennomføring start, stopp, trinn fra, til, påmelding start, stopp, pilot, beskrivelse
    ("NPENG08", "NP", "ENG", "07.09.2026", "25.09.2026", 8, 8, "17.08.2026", "04.09.2026", "Nei", "Nasjonal prøve i engelsk 8. trinn"),
    ("NPLES08", "NP", "LES", "07.09.2026", "25.09.2026", 8, 8, "17.08.2026", "04.09.2026", "Nei", "Nasjonal prøve i lesing 8. trinn"),
    ("NPLES09", "NP", "LES", "07.09.2026", "25.09.2026", 9, 9, "17.08.2026", "04.09.2026", "Nei", "Nasjonal prøve i lesing 9. trinn"),
    ("NPREG08", "NP", "REG", "07.09.2026", "25.09.2026", 8, 8, "17.08.2026", "04.09.2026", "Nei", "Nasjonal prøve i regning 8. trinn"),
    ("NPREG09", "NP", "REG", "07.09.2026", "25.09.2026", 9, 9, "17.08.2026", "04.09.2026", "Nei", "Nasjonal prøve i regning 9. trinn"),
]
# kode, parti, antall, dato, navn
PROVEPARTIER = [("NPENG08", 1, 11, "15.09.2026", "Parti 1"), ("NPLES08", 1, 5, "09.09.2026", "Lesing 8A"),
                ("NPLES08", 2, 6, "10.09.2026", "Lesing 8B"), ("NPREG08", 1, 0, "-", "Parti 1")]
DELTAGERE = [("GS8A", "Berg", "Amalie"), ("GS8A", "Dahl", "Filip"), ("GS8A", "Engen", "Hedda"), ("GS8A", "Fjeld", "Isak"),
             ("GS8A", "Holm", "Jenny")]
POTENSIELLE = [("GS8A", "Berg", "Amalie"), ("GS8A", "Dahl", "Filip"), ("GS8A", "Engen", "Hedda"), ("GS8A", "Fjeld", "Isak"),
               ("GS8A", "Holm", "Jenny"), ("GS8B", "Lund", "Kasper"), ("GS8B", "Moe", "Linnea"), ("GS8B", "Ness", "Mathias")]
PAS_BRUKER = "Kari Holm"
PARTIKOL = [("Kode", 150, "v", 1), ("Type", 100, "v", 1), ("Ferdighet", 130, "v", 1), ("Trinn", 100, "v", 1), ("Parti", 100, "v", 1),
            ("Antall oppmeldte", 150, "v", 1), ("Dato", 140, "v", 1), ("Navn", 206, "v", 1)]


def partirader():
    plan = {p[0]: p for p in PROVEPLAN}
    return [[k, plan[k][1], plan[k][2], plan[k][5], nr, antall, dato_, navn_] for k, nr, antall, dato_, navn_ in PROVEPARTIER]


def i_sky(s=22):
    return B.strek_ikon('<path d="M20.5 11.5a8.5 8.5 0 0 0-15-4.5M3.5 12.5a8.5 8.5 0 0 0 15 4.5"/><path d="M5.2 3v4.2h4.2M18.8 21v-4.2h-4.2"/>',
                        s, s, "#161513", 2)


def fig_eks_prover_partier():
    """Prøvepartiene øverst (NPLES08 parti 1 valgt) og deltagerne i det valgte partiet nederst."""
    pas = ('<span class="knapp" style="gap:12px">%s<b>PAS</b><span style="width:0;height:0;border-left:5px solid transparent;'
           'border-right:5px solid transparent;border-top:6px solid #161513;margin-left:6px"></span></span>' % i_sky())
    d = [apphode("Prøver"), '<div class="flate">',
         '<div class="panel">', verktoy(B.knapp("Legg til...", B.i_pluss()), B.knapp("Endre...", B.i_blyant()),
                                         B.knapp("Slett", B.i_soppel()), filterfelt(), pas),
         tabell(PARTIKOL, partirader(), valgt=1), '</div>',
         '<div class="panel"><p style="font-weight:700;margin-bottom:8px">Prøvedeltagere i %s #%d</p>' % PROVEPARTIER[1][:2],
         verktoy(B.knapp("Legg til deltagere...", B.i_pluss()), B.knapp("Slett", B.i_soppel(20, "#b9b7b4"), "svak")),
         tabell([("Klasse", 390, "v", 1), ("Etternavn", 390, "v", 1), ("Fornavn", 396, "v", 1)], [list(e) for e in DELTAGERE]),
         '</div></div>']
    return B.side("Prøver", CSS, "".join(d), 1232)


def fig_eks_prover_legg_til():
    """Vinduet «Legg til prøveparti»: prøveplanen fra PAS, med NPLES08 valgt, dato og navn fylt ut."""
    kol = [("Kode", 112, "v", 0), ("Type", 62, "v", 0), ("Ferdighet", 98, "v", 0), ("Gjennomføring start", 122, "v", 0),
           ("Gjennomføring stopp", 122, "v", 0), ("Fra trinn", 62, "v", 0), ("Til trinn", 62, "v", 0), ("Påmelding start", 112, "v", 0),
           ("Påmelding stopp", 112, "v", 0), ("Pilot", 62, "v", 0), ("Beskrivelse", 272, "v", 0)]
    innhold = ('<div class="filterfelt" style="height:52px;width:420px;flex:none;margin-bottom:8px">Filtrer...</div>'
               + tabell(kol, [list(p) for p in PROVEPLAN], valgt=1)
               + '<div style="margin-top:12px">%s</div><div style="margin-top:8px">%s</div>'
               % (datofelt("Dato for gjennomføring av prøven", "09.09.2026", 420),
                  B.tekstfelt("Valgfritt navn på prøven", "Lesing 8A", 420)))
    fot = '<span class="knapper">%s%s</span>' % (B.knapp("Avbryt", B.i_kryss()), B.knapp("OK", B.i_lagre()))
    return B.side("Legg til prøveparti", CSS, dialog("Legg til prøveparti", innhold, fot), 1260)


def fig_eks_prover_deltagere():
    """Vinduet «Legg til prøvedeltagere»: elevene på prøvens trinn som ikke alt er med i et parti for prøven. Fem er markert."""
    kol = [("Klasse", 200, "v", 1), ("Etternavn", 240, "v", 1), ("Fornavn", 238, "v", 1)]
    innhold = ('<div class="filterfelt" style="height:52px;margin-bottom:8px">Filtrer...</div>'
               + tabell(kol, [list(e) for e in POTENSIELLE], valgt=range(5)))
    fot = '<span class="knapper">%s%s</span>' % (B.knapp("Avbryt", B.i_kryss()), B.knapp("OK", B.i_lagre()))
    return B.side("Legg til prøvedeltagere", CSS, dialog("Legg til prøvedeltagere", innhold, fot), 740)


def fig_eks_prover_innsendinger():
    """Vinduet «Innsendinger til PAS»: én rad per eksport, med status og antall påmeldte."""
    kol = [("Sendt", 150, "v", 0), ("Status", 140, "v", 0), ("Elever", 74, "v", 0), ("Påmeldt", 84, "v", 0), ("Avvik", 70, "v", 0),
           ("Melding", 374, "v", 0), ("Sist sjekket", 150, "v", 0), ("Sendt av", 118, "v", 0)]
    rader = [["02.09.2026 08:41", "Venter på PAS", "11", "", "", "PAS behandler påmeldingen", "02.09.2026 08:43", PAS_BRUKER],
             ["01.09.2026 10:14", "Ferdig", "11", "10", "1", "Behandlet av PAS. 10 påmeldt uten avgiverskole (kan etter…",
              "01.09.2026 10:19", PAS_BRUKER]]
    innhold = ('<p>Prøvepåmeldinger sendt til PAS for skoleåret. PAS behandler dem i bakgrunnen; iSkole sjekker status jevnlig og '
               'viser hvor mange elever som ble påmeldt. Velg en rad for å sjekke status med en gang eller se avvik.</p>'
               + tabell(kol, rader, valgt=1))
    fot = ('<span class="knapper">%s%s%s%s</span>'
           % (B.knapp("Oppdater", B.ik("rotate", 17)), B.knapp("Hent status nå", B.ik("rotate", 17)),
              B.knapp("Vis avvik", B.ik("eye", 17)), B.knapp("Lukk", B.i_kryss(18, "#161513"))))
    return B.side("Innsendinger til PAS", CSS, dialog("Innsendinger til PAS", innhold, fot), 1224)


# =====================================================================================
# Eksamen > Eksamenssted
# =====================================================================================
STEDER = [(3, "Idrettshallen"), (1, "Kulturhuset, store sal"), (2, "Rådhuset, møterom 2")]
STED_CSS = CSS + """
.valgkol { display: inline-flex; gap: 18px; padding-left: 6px; }
.innrad td { background: #f4faef; }
.innfelt { display: flex; align-items: center; height: 36px; border: 1px solid #8b8d8f; border-radius: 4px; background: #fff;
  padding: 0 12px; margin: 5px 0; }
.innfelt.aktiv { border: 2px solid #0572ce; }
.innfelt i { display: inline-block; width: 1px; height: 20px; background: #161513; margin-left: 1px; }
"""


def fig_eks_eksamenssted_liste():
    """Eksamensstedene, med en ny rad øverst etter klikk på «Legg til»."""
    blyant, soppel = B.i_blyant(20, "#161513"), B.i_soppel(20)
    angre = B.strek_ikon('<path d="M4 9h10a5 5 0 0 1 0 10H8"/><path d="M8 5L4 9l4 4"/>', 20, 20, "#161513", 2)
    rader = [['<span class="valgkol">%s%s</span>' % (angre, B.i_lagre()), "",
              '<span class="innfelt aktiv">Samfunnshuset<i></i></span>']]
    rader += [['<span class="valgkol">%s%s</span>' % (blyant, soppel), str(i), s] for i, s in STEDER]
    tab = B.tabell([("Valg", 110, "v", 0), ("Id", 80, "v", 0), ("Sted", 882, "v", 0)], rader, radhoyde=46)
    tab = tab.replace('<tr class="">', '<tr class="innrad">', 1)
    d = [apphode("Eksamenssted"), '<div class="flate"><div class="panel">', verktoy(B.knapp("Legg til", B.i_pluss())),
         '<div class="tabramme">%s</div>' % tab, '</div></div>']
    return B.side("Eksamenssted", STED_CSS, "".join(d), 1126)


def fig_eks_eksamenssted_parti():
    """Utsnitt av vinduet «Endre eksamensparti»: feltene for dato, klokkeslett, rom og sted."""
    innhold = ('<div style="display:flex;gap:8px;margin-bottom:8px">%s%s%s</div><div style="margin-bottom:8px">%s</div><div>%s</div>'
               % (datofelt("Eksamensdato", "02.06.2027", 300), B.tekstfelt("Start klokken", "09:00", 300),
                  B.tekstfelt("Slutt klokken", "14:00", 300),
                  B.velger("&nbsp;", 916, "Rom for eksamen", 52), B.velger(STEDER[1][1], 916, "Sted for eksamen", 52)))
    return B.side("Endre eksamensparti", CSS + ".dlg { padding-top: 18px; padding-bottom: 22px; }",
                  '<div class="dlg">%s</div>' % innhold, 976)


# =====================================================================================
# Time- og fagfordeling > Rapporter (rapportark)
# =====================================================================================
def fig_tf_rapporter_kontaktlaerer():
    """Rapporten «Kontaktlærer»: én linje per kontaktlærer, med klasse(r), antall elever og beregnet ressurs."""
    konstant, per_elev = 1.5, 0.15       # Grunnlagsdata > Kontaktlærer: konstantledd og tillegg per elev (prosent)
    data = [("ST1A", 15, "ASBE"), ("ST1A", 13, "BJDA"), ("ST1B", 27, "EIFJ"), ("ST2A,ST2B", 12, "HALI")]
    rader = [("", [kl, str(n), tall(konstant + n * per_elev), B.etternavn_forst(l)]) for kl, n, l in data]
    tab = arktabell([("Klasse", 150), ("Ant. elever", 110), ("Ressurs", 100), ("Kontaktlærer", None)], rader)
    ingress = ("Rapporten lister alle klasser som har elever hvor minst en elev i klassen har fått tildelt en kontaktlærer. "
               "Ressursen beregnes utfra konstantledd og tillegg pr elev gitt i Grunnlagsdata &gt; Kontaktlærer. "
               "Kontaktlærerressurs gitt som annen ressurs er ikke med i denne rapporten.")
    return B.side("Kontaktlærer", CSS, ark("Klassers kontaktlærere med kontaktlærerressurs", "12.10.2026", tab,
                                           under="Skoleåret " + SKOLEAR, ingress=ingress, bunn=(SKOLE,)), 860)


def klassefag_rader():
    """Fagene i ST1A med lærere: (fag, kode, navn, omfang, årsramme, elever, [(lærer, planlagt, timeplanlagt)])."""
    lagt = {"ENG": [("BJDA", 140, 138.75)], "GEO": [("HALI", 56, 57)], "KRØ": [("INMO", 56, 57.75)],
            "NAT": [("EIFJ", 112, 111.75), ("GUHA", 28, 27.75)], "NOR": [("ASBE", 113, 114)]}
    ut = []
    for kort, navn_, _, kode, _, omfang, ramme in B.KLASSEFAG:
        if kort in lagt:
            ut.append(("ST1A " + kort, kode, navn_, omfang, ramme, 28, lagt[kort]))
    return ut


def fig_tf_rapporter_klassefag():
    """Rapporten «Klassefag»: en linje per fag og en linje per lærer i faget, med timetall og ressurs."""
    rader = []
    for fag, kode, navn_, omfang, ramme, elever, laerere in klassefag_rader():
        gitt = sum(l[2] for l in laerere)
        rader.append(("fag", ["%s - %s %s" % (fag, kode, navn_), tall(omfang), tall(gitt), tall(gitt - omfang),
                              tall(omfang * 100.0 / ramme), tall(gitt * 100.0 / ramme), str(elever)]))
        for kort, planlagt, timeplanlagt in laerere:
            rader.append(("", [B.navn(kort), tall(planlagt), tall(timeplanlagt), tall(timeplanlagt - planlagt),
                               tall(planlagt * 100.0 / ramme), tall(timeplanlagt * 100.0 / ramme), ""]))
    hode = ('<table style="margin-top:18px"><colgroup><col style="width:auto"><col style="width:80px"><col style="width:70px">'
            '<col style="width:70px"><col style="width:70px"><col style="width:90px"><col style="width:66px"></colgroup>'
            '<tr><th style="border-bottom:none">Fag</th><th colspan="3" style="text-align:center;border-bottom:1px solid #000">Timetall</th>'
            '<th colspan="2" style="text-align:center;border-bottom:1px solid #000">Ressurs</th><th class="h" style="border-bottom:none">Elever</th></tr>'
            '<tr><th>Lærer</th><th class="h">Planlagt</th><th class="h">Gitt</th><th class="h">Avvik</th><th class="h">Gitt</th>'
            '<th class="h">Undervist</th><th></th></tr>')
    kropp = []
    for klasse, celler in rader:
        kropp.append('<tr class="%s"><td>%s</td>%s</tr>' % (klasse, celler[0], "".join('<td class="h">%s</td>' % c for c in celler[1:])))
    tab = hode + "".join(kropp) + '</table>'
    return B.side("Klassefag", CSS, ark("TIME- OG FAGFORDELING FOR KLASSEFAG", "12.10.2026", tab, under="Skoleåret " + SKOLEAR,
                                        kutt=True), 900)


# =====================================================================================
# Timeplan > Rapporter
# =====================================================================================
TP_FANER = ["Blokktimer klasse", "Matrise gruppefag", "Sum undervisning", "Timer uten rom", "Timer uten lærer", "Prøver",
            "Elevkollisjoner"]
TP_UKE = "2026-42"                    # 12.10–16.10.2026
TP_DATO = "12.10.2026"
# Blokkene: (dag, [timer]) -> antall elever fra ST1A og ST1B i gruppefagene som går da
BLOKKTIMER = {"ST1A": [(0, [(1, 27), (2, 27)]), (1, [(1, 25), (2, 25)]), (2, [(1, 27), (2, 27)]), (3, [(1, 25), (2, 25)]),
                       (4, [(1, 27)])],
              "ST1B": [(0, [(1, 26), (2, 26)]), (1, [(1, 26), (2, 26)]), (2, [(1, 26), (2, 26)]), (3, [(1, 26), (2, 26)]),
                       (4, [(1, 26)])]}


def fig_tp_rapporter_blokktimer():
    """Fanen «Blokktimer klasse»: velg uke og klikk Vis rapport."""
    d = [apphode("Rapporter"), B.faner(TP_FANER, TP_FANER[0]), '<div class="flate" style="padding-top:8px"><div class="panel">',
         '<p>Rapporten viser dager og timer hvor klassene er delt i grupper. Tallet i parentes viser hvor mange elever som er '
         'involvert de forskjellige tidene.</p>',
         '<div style="margin-bottom:8px">%s</div>' % B.velger(B.ukelabel(TP_UKE), 300, "Uke", 52),
         '<div class="knapper">%s</div>' % rapportknapp("pdf"), '</div></div>']
    return B.side("Blokktimer klasse", CSS + ".faner { background: #fff; }", "".join(d), 1200)


def fig_tp_rapporter_blokktimer_rapport():
    """Rapporten «Blokktimer for klasser»: en linje per dag, med klokkeslett og antall elever i parentes."""
    rader = []
    for klasse in sorted(BLOKKTIMER):
        rader.append(("gruppe", [(klasse, 2)]))
        for dag, timer in BLOKKTIMER[klasse]:
            tekst = ", ".join("%s (%d)" % (B.tid(t, "-"), n) for t, n in timer)
            rader.append(("", [B.DAGER[dag], tekst]))
    tab = arktabell([("", 110), ("", None)], rader).replace('<tr><th class=""></th><th class=""></th></tr>', "")
    ingress = ("Listen viser dager og timer hvor klassene er delt i grupper. Tallet i parentes viser hvor mange elever som er "
               "involvert de forskjellige tidene.")
    return B.side("Blokktimer for klasser", CSS, ark("Blokktimer for klasser uke " + TP_UKE, TP_DATO, tab, under=SKOLE,
                                                     ingress=ingress), 860)


SUM_KOL = [("Gruppe", 104), ("Elever", 62, "h"), ("Fagkode", 84), ("Fagnavn", None), ("Omfang", 70, "hg"), ("Timeplan", 76, "h"),
           ("Avlyst", 62, "h"), ("Fradrag", 68, "h"), ("Sum", 70, "hg"), ("Avvik", 64, "h")]
# gruppe, elever, fagkode, fagnavn, omfang, timeplanlagt, avlyst, fradrag, komponent
SUM_FAG = [
    ("ST1: M1P 1", 24, "MAT1019", "Matematikk 1P", 140, 138.75, 1.5, 0, False),
    ("ST1: M1T 1", 29, "MAT1021", "Matematikk 1T", 140, 138.75, 0, 0.75, False),
    ("ST1: SP1 1", 31, "FSP6218", "Spansk I", 113, 55.5, 0, 0, False),
    ("ST1: SPA 1", 16, "999999", "Spansk I, gruppe A", 0, 55.5, 0, 0, True),
    ("ST1: SPB 1", 15, "999999", "Spansk I, gruppe B", 0, 55.5, 0.75, 0, True),
    ("ST1: TY1 1", 22, "FSP6238", "Tysk I", 113, 111, 3, 0, False),
    ("ST1: TY1 2", 0, "FSP6238", "Tysk I", 113, 111, 0, 0, False),
    ("ST1A ENG", 28, "ENG1007", "Engelsk", 140, 138.75, 0, 0, False),
    ("ST1A GEO", 28, "GEO1003", "Geografi", 56, 57, 0, 0, False),
    ("ST1A KRØ", 28, "KRO1017", "Kroppsøving", 56, 57.75, 0, 1.5, False),
    ("ST1A NAT", 28, "NAT1007", "Naturfag", 140, 139.5, 0, 0, False),
    ("ST1A NOR", 28, "NOR1260", "Norsk", 113, 114, 0, 0, False),
]
KOMPONENTER = [("ST1: SP1 1", "ST1: SPA 1, ST1: SPB 1")]


def sumrad(r):
    gruppe, elever, kode, navn_, omfang, lagt, avlyst, fradrag, komp = r
    summen = lagt - avlyst - fradrag
    return ("komp" if komp else "", [gruppe, str(elever), kode, navn_, tall(omfang), tall(lagt), tall(avlyst), tall(fradrag),
                                    tall(summen), tall(summen - omfang)])


def fig_tp_rapporter_sum_fag():
    """Rapporten for fag i «Sum undervisning». Gruppen ST1: TY1 2 er timeplanlagt, men har ingen elever."""
    rader = [sumrad(r) for r in SUM_FAG]
    ingress = ("Rapporten viser timer til undervisning i følge lærerplanene, og hvor mange timer som er timeplanlagt. Alle timer "
               "er oppgitt i klokketimer.<br>Komponentfag vises med lysegrønn bakgrunn")
    return B.side("Sum undervisning", CSS, ark("Timeplanlagt undervisning skoleåret %s i perioden 01.08.2026 - 31.07.2027" % SKOLEAR,
                                               TP_DATO, arktabell(SUM_KOL, rader), under=SKOLE, ingress=ingress, kutt=True), 1080)


def fig_tp_rapporter_sum_komponenter():
    """Slutten av rapporten for fag: totalsummene og oversikten «Fag med komponenter»."""
    # Summene tar med alle linjene i rapporten og skrives som hele tall (mønster ###0, avrundet til nærmeste partall ved ,5).
    s = [sum(r[i] for r in SUM_FAG) for i in (4, 5, 6, 7)]
    summen = s[1] - s[2] - s[3]
    hele = lambda v: "%d" % round(v)
    rader = [sumrad(r) for r in SUM_FAG[-3:]]
    rader.append(("sum", [("Totalsummer fag med gyldig fagkode", 4), hele(s[0]), hele(s[1]), hele(s[2]), hele(s[3]), hele(summen),
                          hele(summen - s[0])]))
    tab = arktabell(SUM_KOL, rader).replace('<table>', '<table style="margin-top:0">')
    tab = re.sub(r"<tr><th.*?</tr>", "", tab, count=1, flags=re.S)
    komp = ('<p style="font-weight:700;font-size:15px;margin:26px 0 0 0">Fag med komponenter</p>'
            + arktabell([("Eier", 104), ("Komponenter", None)], [("", list(k)) for k in KOMPONENTER]).replace(
                '<table>', '<table style="margin-top:8px">'))
    innhold = ('<div class="arkbak"><div class="ark" style="padding-top:0"><div class="kutt" style="margin:0 -34px 6px -34px;'
               'background:linear-gradient(#efeeec,#fff)"></div>%s%s<div class="bunn"><span>%s</span>'
               '<span>Timeplan &gt; Rapporter &gt; Sum undervisning</span></div></div></div>' % (tab, komp, SKOLE))
    return B.side("Fag med komponenter", CSS, innhold, 1080)


def ukeliste(uker):
    return ", ".join(uker)


UKER_HOST = ["2026-42", "2026-43", "2026-44", "2026-45", "2026-46", "2026-47", "2026-48", "2026-49", "2026-50", "2026-51"]


def fig_tp_rapporter_uten_rom():
    """Rapporten «Timeplanlagte timer uten rom»: fagene og ukene der minst én time mangler rom."""
    rader = [("", ["ST1: SP1 1", ukeliste(UKER_HOST[3:5])]), ("", ["ST1A KRØ", ukeliste(UKER_HOST)]),
             ("", ["ST1B GEO", ukeliste(UKER_HOST[:1])])]
    tab = arktabell([("Fag", 130), ("Uke", None)], rader)
    return B.side("Timer uten rom", CSS, ark("Timeplanlagte timer uten rom (%s)" % SKOLEAR, TP_DATO, tab, under=SKOLE,
                                             ingress="Rapporten viser kun data fra og med denne uken.", bunn=(SKOLE,)), 980)


def fig_tp_rapporter_uten_laerer():
    """Rapporten «Timeplanlagte timer uten lærer»: fagene og ukene der minst én time mangler lærer."""
    rader = [("", ["ST1: TY1 2", ukeliste(UKER_HOST)]), ("", ["ST1B NAT", ukeliste(UKER_HOST[1:4])])]
    tab = arktabell([("Fag", 130), ("Uke", None)], rader)
    return B.side("Timer uten lærer", CSS, ark("Timeplanlagte timer uten lærer (%s)" % SKOLEAR, TP_DATO, tab, under=SKOLE,
                                               ingress="Rapporten viser kun data fra og med denne uken.", bunn=(SKOLE,)), 980)


# =====================================================================================
# Figurene: filnavn (uten .png) i iskole/static/img og funksjonen som tegner
# =====================================================================================
FIGURER = [
    ("in_internat", fig_in_internat),
    ("in_utleie", fig_in_utleie),
    ("in_utleie_registrer", fig_in_utleie_registrer),
    ("in_utleie_endre", fig_in_utleie_endre),
    ("in_rapporter", fig_in_rapporter),
    ("in_rapporter_navneliste", fig_in_rapporter_navneliste),
    ("eks_prover_partier", fig_eks_prover_partier),
    ("eks_prover_legg_til", fig_eks_prover_legg_til),
    ("eks_prover_deltagere", fig_eks_prover_deltagere),
    ("eks_prover_innsendinger", fig_eks_prover_innsendinger),
    ("eks_eksamenssted_liste", fig_eks_eksamenssted_liste),
    ("eks_eksamenssted_parti", fig_eks_eksamenssted_parti),
    ("tf_rapporter_kontaktlaerer", fig_tf_rapporter_kontaktlaerer),
    ("tf_rapporter_klassefag", fig_tf_rapporter_klassefag),
    ("tp_rapporter_blokktimer", fig_tp_rapporter_blokktimer),
    ("tp_rapporter_blokktimer_rapport", fig_tp_rapporter_blokktimer_rapport),
    ("tp_rapporter_sum_fag", fig_tp_rapporter_sum_fag),
    ("tp_rapporter_sum_komponenter", fig_tp_rapporter_sum_komponenter),
    ("tp_rapporter_uten_rom", fig_tp_rapporter_uten_rom),
    ("tp_rapporter_uten_laerer", fig_tp_rapporter_uten_laerer),
]


def kontroller():
    """Scenarioet må henge sammen: figurene og teksten i dokumentasjonen bygger på de samme tallene."""
    for rom, leier in UTLEIE.items():
        assert rom in dict(ROM), rom
        for (_, _, ut1), (_, inn2, _) in zip(leier, leier[1:]):
            assert dato(inn2) == dato(ut1) + datetime.timedelta(days=1), "neste leie starter dagen etter utflytting"
    forrige, ny = UTLEIE["103"]
    assert dato(ny[1]) <= dato(KLIKKDATO) <= dato(ny[2])
    assert any("%s %s" % (f, e) == ny[0] for _, e, f in UTEN_ROM)
    for kode, nr, antall, _, _ in PROVEPARTIER:
        assert kode in [p[0] for p in PROVEPLAN], kode
    assert PROVEPARTIER[1][2] == len(DELTAGERE)
    for gruppe, elever, kode, _, omfang, _, _, _, komp in SUM_FAG:
        assert (kode == "999999") == komp and (not komp or omfang == 0), gruppe
    for eier, komp in KOMPONENTER:
        assert eier in [r[0] for r in SUM_FAG] and all(k in [r[0] for r in SUM_FAG] for k in komp.split(", "))


def ta_bilde(html, filnavn, ut, arbeid):
    """Skriver HTML-en til arbeidsmappen, måler rammen og tar bildet i dobbel oppløsning."""
    ut = os.path.abspath(ut)
    kilde = os.path.join(os.path.abspath(arbeid), filnavn + ".html")
    with open(kilde, "w", encoding="utf-8") as f:
        f.write(html)
    felles = [B.CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
              "--user-data-dir=" + os.path.join(os.path.abspath(arbeid), "chrome-profil")]
    dom = subprocess.run(felles + ["--dump-dom", "file://" + kilde], capture_output=True, text=True).stdout
    m = re.search(r"<title>(\d+)x(\d+)</title>", dom)
    if not m:
        raise SystemExit("fant ikke størrelsen for " + filnavn)
    b, h = int(m.group(1)), int(m.group(2))
    png = os.path.join(ut, filnavn + ".png")
    subprocess.run(felles + ["--force-device-scale-factor=2", "--window-size=%d,%d" % (b, h),
                             "--screenshot=" + png, "file://" + kilde], capture_output=True)
    print("%-38s %4d x %4d" % (filnavn + ".png", b, h))


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    kontroller()
    utmappe = sys.argv[1]
    os.makedirs(utmappe, exist_ok=True)
    ukjent = [n for n in sys.argv[2:] if n not in dict(FIGURER)]
    if ukjent:
        raise SystemExit("Ukjent figur: %s\nFigurene heter: %s" % (", ".join(ukjent), ", ".join(n for n, _ in FIGURER)))
    arbeid = tempfile.mkdtemp(prefix="lag_figurer_ie_")
    try:
        for filnavn, tegn in FIGURER:
            if len(sys.argv) == 2 or filnavn in sys.argv[2:]:
                ta_bilde(tegn(), filnavn, utmappe, arbeid)
    finally:
        if os.environ.get("BEHOLD_HTML"):
            print("HTML-filene ligger i " + arbeid)
        else:
            shutil.rmtree(arbeid, ignore_errors=True)


if __name__ == "__main__":
    main()
