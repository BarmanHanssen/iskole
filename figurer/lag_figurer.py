#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tegner skjermbildene til heftene og presentasjonen om timeplanlegging.

Figurene er etterligninger av skjermbildene i iSkole, tegnet i HTML og tatt med hodeløs Chrome.
De viser øvingsskolen (Mønsterskolen, skoleåret 2027-28) slik den ser ut når oppgavene i heftet
er løst: fagene og lærerfordelingen fra heftet, lærerne og rommene som ligger på skolen, og
tidskjemaet «Standard timeoppsett». Rom og plassering av timene er ett mulig svar.

Kilder: skjermbildene i dokumentasjonen (utseende og ledetekster), kildekoden til appene
(farger og tekstformat) og Mønsterskolen i prod, lest 04.12.2026 (rom, skolerute, fagkoder,
tidskjema). Endres noe av dette, rettes tallene under «Scenario».

Bruk:  python3 lag_figurer.py <utmappe> [figurnavn ...]
Krever Google Chrome og filen lag_figurer_ikoner.json ved siden av skriptet
(ikoner fra Font Awesome Free 6.5.1, CC BY 4.0).
"""
import datetime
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
# Scenario
# =====================================================================================
SKOLEAR = "2027-28"
SKJEMANAVN = "Standard timeoppsett"
# Tidskjemaet «Standard timeoppsett», mandag–fredag: 1.–7. time (fra, til)
TIMER = [("0815", "0900"), ("0910", "0955"), ("1005", "1050"), ("1120", "1205"),
         ("1215", "1300"), ("1310", "1355"), ("1405", "1450")]
DAGER = ["Mandag", "Tirsdag", "Onsdag", "Torsdag", "Fredag"]
DAGKORT = ["Ma", "Ti", "On", "To", "Fr"]
MND = ["Jan", "Feb", "Mar", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Des"]

# Lærerne i øvingsskolen: kortnavn -> (fornavn, etternavn)
LAERERE = {
    "ASBE": ("Astrid", "Bergheim"), "BJDA": ("Bjørn", "Dalen"), "EIFJ": ("Eirik", "Fjeldstad"),
    "GUHA": ("Gudrun", "Haugland"), "HALI": ("Harald", "Lien"), "INMO": ("Ingrid", "Moen"),
    "RANO": ("Ragnhild", "Nordvik"), "SIRA": ("Sigurd", "Ravndal"), "TOSO": ("Torunn", "Solberg"),
    "VETV": ("Vegard", "Tveit"),
}
# Fagene fra oppgave 2: kortnavn, navn, uketimer, fagkode, fagnavn i registeret, omfang (= årstimer), årsramme (60 min)
KLASSEFAG = [
    ("ENG", "Engelsk", 5, "ENG1007", "Engelsk", 140, 525),
    ("GEO", "Geografi", 2, "GEO1003", "Geografi", 56, 554),
    ("KRØ", "Kroppsøving", 2, "KRO1017", "Kroppsøving vg1", 56, 635),
    ("NAT", "Naturfag", 5, "NAT1007", "Naturfag SF", 140, 554),
    ("NOR", "Norsk", 4, "NOR1260", "Norsk, skriftlig", 113, 496),
    ("SAK", "Samfunnskunnskap", 3, "SAK1001", "Samfunnskunnskap", 84, 554),
]
# ... og gruppefagene, med blokkid til slutt
GRUPPEFAG = [
    ("M1P", "Matematikk 1P", 5, "MAT1019", "Matematikk 1P", 140, 525, 1),
    ("M1T", "Matematikk 1T", 5, "MAT1021", "Matematikk 1T", 140, 525, 1),
    ("SP1", "Spansk I", 4, "FSP6218", "Spansk I, 1. år", 113, 554, 2),
    ("TY1", "Tysk I", 4, "FSP6238", "Tysk I, 1. år", 113, 554, 2),
]
UKETIMER = {f[0]: f[2] for f in KLASSEFAG + GRUPPEFAG}
FAGNAVN = {f[0]: f[1] for f in KLASSEFAG + GRUPPEFAG}
# Lærerfordelingen fra heftet
KLASSELAERER = {
    "ST1A": {"NOR": "ASBE", "ENG": "BJDA", "NAT": "EIFJ", "SAK": "HALI", "GEO": "HALI", "KRØ": "INMO"},
    "ST1B": {"NOR": "ASBE", "ENG": "BJDA", "NAT": "GUHA", "SAK": "HALI", "GEO": "HALI", "KRØ": "INMO"},
}
GRUPPELAERER = {"M1P": "RANO", "M1T": "SIRA", "SP1": "TOSO", "TY1": "VETV"}
# Rom (finnes på Mønsterskolen): klassene har hvert sitt, kroppsøving går i gymsalen
KLASSEROM = {"ST1A": "101", "ST1B": "208"}
GRUPPEROM = {"M1P": "103", "M1T": "208", "SP1": "103", "TY1": "208"}
FAGROM = {"KRØ": "GYM"}
# Blokkenes tider fra oppgave 6: (dag 0–4, time 1–7)
BLOKKTID = {1: [(0, 1), (0, 2), (2, 1), (2, 2), (4, 1)], 2: [(1, 1), (1, 2), (3, 1), (3, 2)]}
BLOKKFAG = {1: ["M1P", "M1T"], 2: ["SP1", "TY1"]}
# Ukens timeplan for klassefagene (oppgave 8), ett mulig svar: (dag, time) -> fag
PLAN = {
    "ST1A": {(0, 3): "NOR", (0, 4): "NOR", (0, 5): "ENG", (0, 6): "ENG",
             (1, 3): "NAT", (1, 4): "NAT", (1, 5): "SAK", (1, 6): "SAK",
             (2, 3): "ENG", (2, 4): "ENG", (2, 5): "GEO", (2, 6): "GEO",
             (3, 3): "NOR", (3, 4): "NOR", (3, 5): "NAT", (3, 6): "NAT",
             (4, 2): "NAT", (4, 3): "ENG", (4, 4): "SAK", (4, 6): "KRØ", (4, 7): "KRØ"},
    "ST1B": {(0, 3): "ENG", (0, 4): "ENG", (0, 5): "NOR", (0, 6): "NOR",
             (1, 3): "SAK", (1, 4): "SAK", (1, 5): "NAT", (1, 6): "NAT",
             (2, 3): "GEO", (2, 4): "GEO", (2, 5): "ENG", (2, 6): "ENG",
             (3, 3): "NAT", (3, 4): "NAT", (3, 5): "NOR", (3, 6): "NOR",
             (4, 2): "ENG", (4, 3): "NAT", (4, 4): "KRØ", (4, 5): "KRØ", (4, 6): "SAK"},
}
# Skoleruten 2027-28: skoledager per uke (uker uten skoledager er utelatt)
SKOLEDAGER = {
    "2027-33": 5, "2027-34": 5, "2027-35": 5, "2027-36": 5, "2027-37": 5, "2027-38": 5, "2027-39": 5,
    "2027-41": 5, "2027-42": 5, "2027-43": 5, "2027-44": 5, "2027-45": 5, "2027-46": 5, "2027-47": 5,
    "2027-48": 5, "2027-49": 5, "2027-50": 5, "2027-51": 1, "2028-01": 4, "2028-02": 5, "2028-03": 5,
    "2028-04": 5, "2028-05": 5, "2028-06": 5, "2028-07": 5, "2028-09": 5, "2028-10": 5, "2028-11": 5,
    "2028-12": 5, "2028-13": 5, "2028-14": 5, "2028-15": 1, "2028-16": 2, "2028-17": 5, "2028-18": 4,
    "2028-19": 5, "2028-20": 4, "2028-21": 4, "2028-22": 5, "2028-23": 4, "2028-24": 5, "2028-25": 2,
}
UKER = sorted(SKOLEDAGER)
FORSTE_SKOLEDAG, SISTE_SKOLEDAG = "16.08.2027", "20.06.2028"
UKE1, UKE2 = "2027-33", "2027-34"            # skoleårets første og andre uke
BYTTEUKER = ["2027-35", "2027-36", "2027-37"]   # oppgave 13: tre uker på rad


def kontroller_scenario():
    """Stopper hvis scenarioet ikke henger sammen (uketimer, blokker, lærer- og romkollisjoner)."""
    blokk = {t for tider in BLOKKTID.values() for t in tider}
    opptatt = {}
    for klasse, plan in PLAN.items():
        for fag, _, timer, *_ in KLASSEFAG:
            n = sum(1 for f in plan.values() if f == fag)
            assert n == timer, (klasse, fag, n, timer)
        assert not (set(plan) & blokk), (klasse, "klassefag i blokktid")
        assert len(plan) == 21
        for tid_, fag in plan.items():
            for hva in (KLASSELAERER[klasse][fag], "rom " + FAGROM.get(fag, KLASSEROM[klasse])):
                assert (hva, tid_) not in opptatt, (hva, tid_, klasse, opptatt[(hva, tid_)])
                opptatt[(hva, tid_)] = klasse
    for bid, fagene in BLOKKFAG.items():
        for fag in fagene:
            assert UKETIMER[fag] == len(BLOKKTID[bid]), fag
        assert len({GRUPPEROM[f] for f in fagene}) == len(fagene)


def navn(kort):
    return "%s %s" % LAERERE[kort]


def etternavn_forst(kort):
    return "%s, %s" % (LAERERE[kort][1], LAERERE[kort][0])


def mandag(aruke):
    aar, uke = aruke.split("-")
    return datetime.date.fromisocalendar(int(aar), int(uke), 1)


def ukedatoer(aruke):
    m = mandag(aruke)
    return [m + datetime.timedelta(days=i) for i in range(5)]


def ukelabel(aruke):
    """2027-33 (16.08 - 20.08): mandag til fredag."""
    d = ukedatoer(aruke)
    return "%s (%s - %s)" % (aruke, d[0].strftime("%d.%m"), d[4].strftime("%d.%m"))


def minutter(kl):
    return int(kl[:2]) * 60 + int(kl[2:])


def pen(kl):
    return kl[:2] + ":" + kl[2:]


def tid(time, strek=" – "):
    """Teksten for 1.–7. time, f.eks. 10:05 – 10:50."""
    fra, til = TIMER[time - 1]
    return pen(fra) + strek + pen(til)


def laerertimer(kort):
    """Alle timene en lærer har i uken: [(dag, time, tekst som 'ST1A NOR', rom, er_gruppefag)]."""
    ut = []
    for klasse, plan in PLAN.items():
        for (dag, time), fag in plan.items():
            if KLASSELAERER[klasse][fag] == kort:
                ut.append((dag, time, "%s %s" % (klasse, fag), FAGROM.get(fag, KLASSEROM[klasse]), False))
    for bid, fagene in BLOKKFAG.items():
        for fag in fagene:
            if GRUPPELAERER[fag] == kort:
                for dag, time in BLOKKTID[bid]:
                    ut.append((dag, time, "ST1: %s 1" % fag, GRUPPEROM[fag], True))
    return sorted(ut)


# =====================================================================================
# Felles byggeklosser
# =====================================================================================
def ik(navn_, h=16, farge="currentColor", stil=""):
    """Font Awesome-ikon som innebygd SVG."""
    vb, d = IKONER[navn_]
    b = float(vb.split()[2])
    return ('<svg class="ik" style="height:%gpx;width:%.1fpx;%s" viewBox="%s"><path fill="%s" d="%s"/></svg>'
            % (h, h * b / 512.0, stil, vb, farge, d))


def strek_ikon(innhold, b=22, h=22, farge="#161513", tykk=2.0, vb="0 0 24 24"):
    return ('<svg class="ik" style="width:%gpx;height:%gpx" viewBox="%s" fill="none" stroke="%s" stroke-width="%g" '
            'stroke-linecap="round" stroke-linejoin="round">%s</svg>' % (b, h, vb, farge, tykk, innhold))


def i_pluss(s=20):
    return strek_ikon('<path d="M12 3.5v17M3.5 12h17"/>', s, s, "#3b7d27", 2.6)


def i_blyant(s=20, farge="#ac630c"):
    return strek_ikon('<path d="M3 21l1.2-5.2L16.6 3.4a2 2 0 0 1 2.8 0l1.2 1.2a2 2 0 0 1 0 2.8L8.2 19.8 3 21z"/>'
                      '<path d="M14.5 5.5l4 4"/>', s, s, farge, 2)


def i_soppel(s=20, farge="#b3261e"):
    return strek_ikon('<path d="M3 6h18"/><path d="M9 6V3.2h6V6"/><path d="M5 6l1 15h12l1-15"/>'
                      '<path d="M9.7 10v7M12 10v7M14.3 10v7"/>', s, s, farge, 2)


def i_kryss(s=18, farge="#b3261e"):
    return strek_ikon('<path d="M5 5l14 14M19 5L5 19"/>', s, s, farge, 2.4)


def i_lagre(s=20):
    return strek_ikon('<path d="M4 4h12.5L20 7.5V20H4z"/><path d="M7.5 4v5h8V4"/><rect x="8" y="13" width="8" height="5"/>',
                      s, s, "#3b7d27", 2.2)


def i_pil(retning, s=20):
    if retning == "h":
        return strek_ikon('<path d="M4 12h15M13 6l6 6-6 6"/>', s, s, "#3b7d27", 2.2)
    return strek_ikon('<path d="M20 12H5M11 6l-6 6 6 6"/>', s, s, "#b3261e", 2.2)


def i_sorter():
    return ('<svg class="ik sort" viewBox="0 0 12 18" style="width:11px;height:17px" fill="none" stroke="#161513" '
            'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M2 7l4-4 4 4M2 11l4 4 4-4"/></svg>')


def velger(tekst, bredde, etikett=None, hoyde=44, klasse=""):
    """Nedtrekksliste. Med etikett står ledeteksten lite over verdien, som i JET."""
    if etikett:
        inn = '<span class="vl-inn"><span class="vl-et">%s</span><span class="vl-v">%s</span></span>' % (etikett, tekst)
    else:
        inn = '<span class="vl-v">%s</span>' % tekst
    return ('<span class="velger %s" style="width:%gpx;height:%gpx">%s<span class="pil"></span></span>'
            % (klasse, bredde, hoyde, inn))


def tekstfelt(etikett, verdi, bredde=None, hoyde=52):
    stil = "height:%gpx;" % hoyde + ("width:%gpx;" % bredde if bredde else "")
    return ('<span class="felt" style="%s"><span class="vl-inn"><span class="vl-et">%s</span>'
            '<span class="vl-v">%s</span></span></span>' % (stil, etikett, verdi or "&nbsp;"))


def lesefelt(etikett, verdi):
    return '<span class="lesefelt"><span class="vl-et">%s</span><span class="vl-v">%s</span></span>' % (etikett, verdi)


def cb(paa=False, delvis=False):
    if paa:
        return ('<span class="cb paa"><svg viewBox="0 0 16 16"><path d="M3.5 8.4l3 3 6-6.6" fill="none" stroke="#fff" '
                'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>')
    if delvis:
        return '<span class="cb"><svg viewBox="0 0 16 16"><path d="M4 8h8" stroke="#161513" stroke-width="2"/></svg></span>'
    return '<span class="cb"></span>'


def knapp(tekst, ikon="", klasse="", stil=""):
    return '<span class="knapp %s" style="%s">%s<b>%s</b></span>' % (klasse, stil, ikon, tekst)


def teller(lagt, av):
    """Telleren i Grupper og Klasser: grønne streker og «4 av 5»."""
    segs = "".join('<i class="seg%s"></i>' % (" full" if i < lagt else "") for i in range(av))
    mangler = " mangler" if lagt < av else ""
    return ('<span class="teller"><span class="segs">%s</span><span class="tt%s">%d av %d</span></span>'
            % (segs, mangler, lagt, av))


FELLES_CSS = """
* { box-sizing: border-box; }
html, body { margin: 0; background: #fff; }
body { font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif; color: #161513; font-size: 16px; }
#ramme { position: relative; background: #fff; overflow: hidden; }
svg { display: block; }
svg.ik { display: inline-block; vertical-align: middle; flex: 0 0 auto; }
b { font-weight: 600; }
.velger { display: inline-flex; align-items: center; justify-content: space-between; border: 1px solid #8b8d8f;
  border-radius: 4px; background: #fff; padding: 0 16px 0 14px; font-size: 16px; white-space: nowrap; vertical-align: middle; }
.velger .pil { width: 0; height: 0; border-left: 5px solid transparent; border-right: 5px solid transparent;
  border-top: 6px solid #161513; margin-left: 14px; flex: 0 0 auto; }
.vl-inn { display: flex; flex-direction: column; justify-content: center; line-height: 1.2; min-width: 0; }
.vl-et { font-size: 12px; font-weight: 600; color: #5c5a57; }
.vl-v { overflow: hidden; text-overflow: ellipsis; }
.felt { display: inline-flex; align-items: center; border: 1px solid #8b8d8f; border-radius: 4px; background: #fff;
  padding: 0 14px; font-size: 16px; vertical-align: middle; }
.lesefelt { display: inline-flex; flex-direction: column; line-height: 1.25; font-size: 16px; }
.cb { display: inline-block; width: 17px; height: 17px; border: 1.6px solid #161513; border-radius: 3px; background: #fff;
  vertical-align: middle; flex: 0 0 auto; }
.cb.paa { background: #161513; }
.cb svg { width: 100%; height: 100%; }
.knapp { display: inline-flex; align-items: center; gap: 10px; height: 44px; padding: 0 16px; border: 1px solid #8b8d8f;
  border-radius: 4px; background: #fff; font-size: 14px; white-space: nowrap; vertical-align: middle; }
.knapp b { font-weight: 700; }
.knapp.uten { border-color: transparent; background: transparent; padding: 0 10px; }
.knapp.svak { color: #8a8885; border-color: #dcdad7; background: #f1efed; }
.tsk-etikett { color: #6b7280; font-size: 13.5px; }
.teller { display: inline-flex; align-items: center; gap: 6px; margin-left: auto; flex: 0 0 auto; }
.segs { display: inline-flex; gap: 2px; align-items: center; }
.seg { display: inline-block; width: 4px; height: 12px; border-radius: 1.5px; background: #e5e7eb; }
.seg.full { background: #10b981; }
.tt { font-size: 12px; color: #6b7280; white-space: nowrap; }
.tt.mangler { color: #9a3412; font-weight: 600; }
/* Tabeller (oj-table) */
table.ojt { border-collapse: collapse; table-layout: fixed; width: 100%; font-size: 16px; }
table.ojt th { text-align: left; font-weight: 600; padding: 6px 8px; height: 54px; vertical-align: middle; line-height: 1.2;
  border-top: 1px solid #d9d9d6; border-bottom: 1px solid #d9d9d6; border-right: 1px solid #ececea; }
table.ojt th .hd { display: flex; align-items: center; justify-content: flex-start; gap: 12px; }
table.ojt th.h .hd { justify-content: flex-end; text-align: right; }
table.ojt td { padding: 0 8px; height: 36px; border-bottom: 1px solid #e4e4e2; border-right: 1px solid #ececea;
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
table.ojt td.h { text-align: right; }
table.ojt th:last-child, table.ojt td:last-child { border-right: none; }
table.ojt tr.valgt td { background: #e3f0f6; border-bottom-color: #8fbfd6; border-top: 1px solid #8fbfd6; }
/* Faner */
.faner { display: flex; height: 52px; border-bottom: 1px solid #dedcd9; padding: 0 4px; }
.fane { flex: 1 1 auto; display: flex; align-items: center; justify-content: center; font-size: 16px; font-weight: 600;
  color: #6f6d6a; padding: 0 18px; white-space: nowrap; }
.fane.valgt { color: #161513; box-shadow: inset 0 -3px 0 #161513; }
/* Dialoger */
.dlg { background: #faf9f8; padding: 26px 30px 26px 30px; position: relative; }
.dlg h2 { font-size: 20px; font-weight: 700; margin: 0 0 14px 0; }
.dlg .lukk { position: absolute; right: 24px; top: 22px; }
.kort { background: #fff; border: 1px solid #e3e1de; border-radius: 6px; padding: 12px 10px; margin-bottom: 10px; }
.kort h3 { font-size: 16px; font-weight: 700; margin: 0 0 2px 0; }
.kort p { margin: 0 0 12px 0; line-height: 1.35; }
.dlg .fot { display: flex; justify-content: flex-end; gap: 6px; margin-top: 22px; }
/* Ukekalender (Mobiscroll) */
.kal { position: relative; }
.kal .khode { display: flex; border-bottom: 1px solid #cfcfcf; }
.kal .khode .kd { display: flex; align-items: center; justify-content: center; gap: 10px; font-size: 18px;
  border-left: 1px solid #cfcfcf; }
.kal .kkropp { position: relative; overflow: hidden; }
.kal .skille { position: absolute; top: 0; bottom: 0; width: 1px; background: #cfcfcf; }
.kal .linje { position: absolute; right: 0; height: 1px; background: #d6d6d6; }
.kal .kl { position: absolute; left: 0; text-align: right; font-size: 12px; color: #6b6b6b; }
.kal .ev { position: absolute; border-radius: 3px; overflow: hidden; padding: 2px 3px 0 9px; line-height: 1.2; color: #000;
  background: color-mix(in srgb, var(--f) 32%, white); }
.kal .ev::before { content: ""; position: absolute; left: 1px; top: 1px; bottom: 1px; width: 3px; border-radius: 2px; background: var(--f); }
.kal .ev .t1 { font-weight: 600; font-size: 14px; white-space: nowrap; overflow: hidden; }
.kal .ev .t2 { font-size: 12px; white-space: nowrap; overflow: hidden; }
"""


def ukekalender(aruke, bredde, start, slutt, pph, hendelser, tidkol=60, hode_h=56, topp=10, hoyde=None):
    """Ukekalender mandag–fredag. hendelser: [(dag, fra, til, farge, linje1, linje2, ekstra klasse)]."""
    dagb = (bredde - tidkol) / 5.0
    if hoyde is None:
        hoyde = topp + (slutt - start) / 60.0 * pph + 2
    d = ['<div class="kal" style="width:%gpx">' % bredde,
         '<div class="khode" style="height:%gpx"><div style="width:%gpx"></div>' % (hode_h, tidkol)]
    for i, dato in enumerate(ukedatoer(aruke)):
        d.append('<div class="kd" style="width:%.2fpx"><span>%s</span><span>%d</span></div>' % (dagb, DAGKORT[i], dato.day))
    d.append('</div><div class="kkropp" style="height:%.1fpx">' % hoyde)
    for i in range(0, 5):
        d.append('<div class="skille" style="left:%.2fpx"></div>' % (tidkol + i * dagb))
    for t in range(start, slutt + 1, 60):
        y = topp + (t - start) / 60.0 * pph
        d.append('<div class="linje" style="top:%.1fpx;left:%gpx"></div>' % (y, tidkol))
        d.append('<div class="kl" style="top:%.1fpx;width:%gpx">%02d:00</div>' % (y - 8, tidkol - 8, t // 60))
    for dag, fra, til, farge, l1, l2, kl in hendelser:
        y = topp + (minutter(fra) - start) / 60.0 * pph
        h = (minutter(til) - minutter(fra)) / 60.0 * pph
        d.append('<div class="ev %s" style="--f:%s;left:%.2fpx;top:%.1fpx;width:%.2fpx;height:%.1fpx">'
                 '<div class="t1">%s</div>%s</div>'
                 % (kl, farge, tidkol + dag * dagb + 3, y, dagb - 12, h - 1, l1,
                    ('<div class="t2">%s</div>' % l2) if l2 else ""))
    d.append('</div></div>')
    return "".join(d)


def side(tittel, css, innhold, bredde, hoyde=None):
    stil = "width:%gpx;" % bredde + ("height:%gpx;" % hoyde if hoyde else "")
    return ('<!DOCTYPE html><html lang="nb"><head><meta charset="utf-8"><title>%s</title><style>%s%s</style></head>'
            '<body><div id="ramme" style="%s">%s</div><script>var r=document.getElementById("ramme").getBoundingClientRect();'
            'document.title=Math.ceil(r.width)+"x"+Math.ceil(r.height);</script></body></html>'
            % (tittel, FELLES_CSS, css, stil, innhold))


def ta_bilde(html, filnavn, ut, arbeid):
    """Skriver HTML-en til arbeidsmappen, måler rammen og tar bildet i dobbel oppløsning."""
    ut = os.path.abspath(ut)
    kilde = os.path.join(os.path.abspath(arbeid), filnavn + ".html")
    with open(kilde, "w", encoding="utf-8") as f:
        f.write(html)
    felles = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars"]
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
# Grunnlagsdata
# =====================================================================================
GD_CSS = """
.apphode { position: relative; display: flex; align-items: center; justify-content: space-between; height: 60px;
  padding: 0 34px 0 30px; border-bottom: 4px solid #d5dde0; }
.apphode .tittel { position: absolute; left: 0; right: 0; text-align: center; font-size: 26px; font-weight: 700; }
.apphode .hoyre { display: flex; align-items: center; gap: 22px; }
.flate { padding: 0 10px 14px 10px; }
.verktoy { display: flex; align-items: center; gap: 34px; height: 56px; padding-left: 12px; font-size: 14px; }
.verktoy span { display: inline-flex; align-items: center; gap: 12px; }
.filter { display: flex; align-items: center; height: 52px; border: 1px solid #8b8d8f; border-radius: 4px 4px 0 0;
  padding: 0 16px; font-size: 14px; font-weight: 600; color: #4a4946; }
.valg { display: inline-flex; align-items: center; gap: 20px; padding-left: 12px; }
"""
FAGFANER = ["Klassefag", "Gruppefag", "Fag med flere komponenter", "999999-fag, ikke komponent", "Oversikt", "Utgåtte fagkoder"]


def apphode(tittel):
    hjelp = ('<svg class="ik" style="width:26px;height:26px" viewBox="0 0 26 26"><circle cx="13" cy="13" r="12" fill="#0572ce"/>'
             '<text x="13" y="19" text-anchor="middle" font-size="17" font-weight="700" fill="#fff" '
             'font-family="Helvetica, Arial, sans-serif">?</text></svg>')
    return ('<div class="apphode">%s<span class="tittel">%s</span><span class="hoyre">%s%s</span></div>'
            % (ik("bars", 21), tittel, velger(SKOLEAR, 240, hoyde=44), hjelp))


def faner(navnene, valgt):
    return '<div class="faner">%s</div>' % "".join(
        '<div class="fane%s">%s</div>' % (" valgt" if n == valgt else "", n) for n in navnene)


def tabell(kolonner, rader, valgt=None, radhoyde=None):
    """kolonner: [(overskrift, bredde, justering, sorterbar)], rader: lister med celletekst.
    Justering: 'v' venstre, 'h' høyre, 'vh' overskrift til venstre og tall til høyre."""
    d = ['<table class="ojt"><colgroup>%s</colgroup><tr>' % "".join('<col style="width:%gpx">' % k[1] for k in kolonner)]
    for k in kolonner:
        d.append('<th class="%s"><div class="hd"><span>%s</span>%s</div></th>'
                 % ("h" if k[2] == "h" else "", k[0], i_sorter() if k[3] else ""))
    d.append('</tr>')
    hstil = ' style="height:%gpx"' % radhoyde if radhoyde else ""
    valgte = set() if valgt is None else ({valgt} if isinstance(valgt, int) else set(valgt))
    for i, rad in enumerate(rader):
        d.append('<tr class="%s">' % ("valgt" if i in valgte else ""))
        for k, celle in zip(kolonner, rad):
            d.append('<td class="%s"%s>%s</td>' % ("h" if k[2] in ("h", "vh") else "", hstil, celle))
        d.append('</tr>')
    d.append('</table>')
    return "".join(d)


def prosent(arstimer, ramme):
    """Slik appen viser stillingsprosenten: to desimaler, uten etterfølgende nuller."""
    return ("%.2f" % (arstimer * 100.0 / ramme)).rstrip("0").rstrip(".")


# Fagene som vises i faglisten. Bare norsk, det første faget i oppgave 2: listen står i del 1,
# foran oppgaven, og skal ikke gi bort tallene deltageren selv skal finne. None viser alle seks.
FAGLISTE_VISER = ["NOR"]


def fig_gd_fag_klassefag():
    kol = [("Utd.<br>prog.", 84, "v", 1), ("Trinn", 82, "v", 1), ("Navn<br>(kort)", 90, "v", 1), ("Navn", 184, "v", 1),
           ("Uke<br>timer", 82, "h", 1), ("Romnr", 92, "v", 1), ("Fagkode", 110, "v", 1), ("Gyldig<br>f.o.m.", 110, "v", 1),
           ("Gyldig<br>t.o.m.", 98, "v", 1), ("Komponent<br>av", 124, "v", 1), ("Omfang", 98, "h", 1),
           ("Års<br>timer", 82, "h", 1), ("Års<br>ramme", 88, "h", 1), ("Tilsvarer<br>stillingsprosent", 156, "h", 1)]
    rader = []
    vises = [f for f in KLASSEFAG if FAGLISTE_VISER is None or f[0] in FAGLISTE_VISER]
    for kort, navn_, timer, kode, _, omfang, ramme in vises:
        rader.append(["ST", "1", kort, navn_, timer, FAGROM.get(kort, ""), kode, "01.08.2020", "", "", omfang, omfang,
                      ramme, prosent(omfang, ramme)])
    valgt = [f[0] for f in vises].index("NOR")
    d = [apphode("Fag"), '<div class="flate">', faner(FAGFANER, "Klassefag"),
         '<div class="verktoy"><span>%s<b>Legg til...</b></span><span>%s<b>Endre...</b></span><span>%s<b>Slett...</b></span></div>'
         % (i_pluss(22), i_blyant(22), i_soppel(22)),
         '<div class="filter">Filtrer på utdanningsprogram, trinn, navn (kort), navn, romnr, fagkode, komponent av</div>',
         tabell(kol, rader, valgt), '</div>']
    return side("Fag", GD_CSS, "".join(d), 1500)


def fig_gd_grupper_oversikt():
    kol = [("Valg", 150, "v", 1), ("Trinn", 100, "v", 1), ("Fag", 90, "v", 1), ("#", 76, "v", 1), ("Fagnavn", 300, "v", 1),
           ("Uketimer", 124, "h", 1), ("Elever", 104, "h", 1), ("Fagkode", 124, "v", 1), ("Omfang", 112, "h", 1),
           ("Prosent", 112, "h", 1), ("Gruppenr:Blokkid", 188, "v", 1)]
    ikoner = '<span class="valg">%s%s%s</span>' % (i_pluss(20), i_blyant(20), i_soppel(20))
    rader = [[ikoner, "ST1", kort, "1", navn_, timer, 4, kode, omfang, prosent(omfang, ramme), "1:%d" % blokk]
             for kort, navn_, timer, kode, _, omfang, ramme, blokk in GRUPPEFAG]
    d = [apphode("Grupper"), '<div class="flate" style="padding-top:16px">',
         '<div class="filter">Filtrer på trinn, fag, fagnavn eller fagkode</div>', tabell(kol, rader, None, 52), '</div>']
    return side("Grupper", GD_CSS, "".join(d), 1500)


def fig_gd_fag_komponenter():
    """Eksempelet i del 3: SPD er en komponent av gruppefaget SP1, og de har to uketimer hver."""
    sp1 = [f for f in GRUPPEFAG if f[0] == "SP1"][0]
    kol = [("Type fag", 150, "v", 1), ("Trinn", 116, "v", 1), ("Fag", 104, "v", 1), ("Timer", 122, "h", 1),
           ("Fagkode", 150, "v", 1), ("Fagnavn", 280, "v", 1), ("Komponent", 178, "v", 1), ("Timer", 122, "h", 1),
           ("Navn komponent", 258, "v", 1)]
    rader = [["Gr.fag", "ST1", "SP1", 2, sp1[3], sp1[4], "SPD", 2, "Spansk I, delt gruppe"]]
    d = ['<div class="flate" style="padding-top:4px">', faner(FAGFANER, "Fag med flere komponenter"),
         '<div class="filter" style="margin-top:8px">Filtrer på type fag, trinn, fag, fagkode, fagnavn, komponent, navn komponent</div>',
         tabell(kol, rader), '</div>']
    return side("Komponenter", GD_CSS, "".join(d), 1500)


DLG_CSS = """
#ramme { background: #faf9f8; }
.rad { display: flex; gap: 2px; margin-top: 2px; }
.rad.les { margin: 10px 0 8px 0; }
.rad.les > div { flex: 1; }
.felt, .velger { border-color: #8b8d8f; }
.fagkode { display: flex; align-items: center; margin: 22px 8px 0 8px; }
.fagkode > div { flex: 1; }
.avkr { display: flex; align-items: center; gap: 8px; margin-top: 10px; font-size: 16px; }
.fagliste h3 { font-size: 19px; font-weight: 700; margin: 0 0 6px 0; }
.velgalle { display: flex; align-items: center; gap: 10px; padding-left: 10px; height: 30px; }
.fagrad { display: flex; align-items: center; gap: 16px; height: 44px; padding-left: 32px; border-bottom: 1px solid #dddbd8;
  font-size: 14px; }
.pilknapp { display: flex; align-items: center; justify-content: center; width: 36px; height: 36px; border: 1px solid #8b8d8f;
  border-radius: 4px; background: #fff; margin-bottom: 8px; }
"""


def dlg_fot(*knapper):
    return '<div class="fot">%s</div>' % "".join(knapper)


def fig_gd_fag_dialog():
    kort, navn_, timer, kode, kodenavn, omfang, ramme = [f for f in KLASSEFAG if f[0] == "NOR"][0]
    d = ['<div class="dlg"><span class="lukk">%s</span><h2>Endre klassefag</h2>' % i_kryss(17, "#161513")]
    d.append('<div class="kort"><h3>Timeplandata</h3><p>Data som vedrører timeplanlegging av faget, dvs. navn på timeplanen, '
             'antall undervisningenheter (timer) i løpet av uken.</p>')
    d.append('<div class="rad les"><div>%s</div><div>%s</div></div>' % (lesefelt("Trinn", "ST 1"), lesefelt("Navn (kort)", kort)))
    d.append('<div class="rad">%s</div>' % tekstfelt("Navn", navn_, 614))
    d.append('<div class="rad">%s%s</div></div>'
             % (tekstfelt("Uketimer", timer, 204), velger(FAGROM.get(kort, "&nbsp;"), 408, "Rom", 52)))
    d.append('<div class="kort"><h3>Karakterdokumentasjon</h3><p>Data som knytter undervisningsfaget til karakterdokumentasjon</p>')
    d.append('<div class="fagkode"><div>%s</div><div>%s</div></div>'
             % (lesefelt("Fagkode", "%s %s" % (kode, kodenavn)), knapp("Endre fagkode")))
    d.append('<div class="fagkode" style="margin-bottom:14px"><div>%s</div><div>%s</div></div></div>'
             % (lesefelt("Omfang", omfang), lesefelt("Omfang vitnemål", omfang)))
    d.append('<div class="kort"><h3>Ressurs til faglærer</h3><p>Data som gir grunnlag for ressursberegning til læreren. '
             'Stillingsprosenten er årstimer dividert på årsramme multiplisert med 100. Timelengden opplyser om årstimene og '
             'årsrammen er oppgitt i 45-minutters timer eller klokketimer. Ved å fylle inn denne kan iSkole beregne ressursen '
             'for vikartimene i faget.<br>Det er viktig at årstimer og årsramme er oppgitt i samme timelengde!</p>')
    d.append('<div class="rad" style="margin-top:18px">%s%s</div>'
             % (tekstfelt("Årstimer", omfang, 306), tekstfelt("Årsramme", ramme, 306)))
    d.append('<div class="rad">%s</div></div>' % velger("60 minutter", 306, "Timelengde årstimer og årsramme", 52))
    d.append('<div class="kort"><h3>Elever</h3><div class="avkr" style="margin-bottom:8px">%s Kan føre tilstedeværelse</div></div>' % cb())
    d.append(dlg_fot(knapp("Avbryt", i_kryss(20)), knapp("Lagre", i_lagre(22))))
    d.append('</div>')
    return side("Endre klassefag", DLG_CSS, "".join(d), 700)


def fig_gd_klasse_dialog():
    klasse = "ST1A"
    d = ['<div class="dlg"><span class="lukk">%s</span><h2>Endre klasse</h2>' % i_kryss(17, "#161513")]
    d.append('<div class="kort"><h3>Klasse</h3><div style="margin:12px 0 10px 0">%s</div>' % lesefelt("Klasse", klasse))
    d.append('<div style="display:flex;align-items:flex-end;gap:12px;margin-bottom:22px">%s%s</div>'
             % (lesefelt("Program", "STUSP1---- Studiespesialisering"), i_blyant(24, "#0a6e8a")))
    d.append('<div class="rad">%s</div>' % velger("Kompetansebevis", 380, "Dokumentasjonstype", 52))
    d.append('<div class="rad">%s%s</div>' % (velger(KLASSEROM.get(klasse) or "&nbsp;", 380, "Rom", 52),
                                             tekstfelt("Maksimalt elevantall", 30, 380)))
    d.append('<div class="avkr">%s Klassen inngår i eksport til læringsplattform</div>' % cb(True))
    d.append('<div class="avkr" style="margin:16px 0 8px 0">%s Fagskoleklasse</div>' % cb())
    d.append('<div class="rad">%s</div></div>' % velger("&nbsp;", 762, "Kostnadssted", 52))
    sum_timer = sum(f[2] for f in KLASSEFAG)
    valgte = "".join('<div class="fagrad">%s<span>%d %s %s (%s)</span></div>' % (cb(), f[2], f[0], f[1], f[3]) for f in KLASSEFAG)
    d.append('<div class="kort fagliste" style="display:flex;padding:20px 8px 26px 8px">')
    d.append('<div style="width:306px"><h3>Tilgjengelige fag (Uketimer: 0)</h3><div class="velgalle">%s Velg alle</div></div>' % cb())
    d.append('<div style="width:60px;padding:92px 0 0 10px"><div class="pilknapp">%s</div><div class="pilknapp">%s</div></div>'
             % (i_pil("h"), i_pil("v")))
    d.append('<div style="width:310px"><h3>Valgte fag (Uketimer: %d)</h3><div class="velgalle">%s Velg alle</div>'
             '<div style="margin-top:22px">%s</div></div>' % (sum_timer, cb(), valgte))
    d.append('</div>')
    d.append(dlg_fot(knapp("Avbryt", i_kryss(20)), knapp("Lagre", i_lagre(22))))
    d.append('</div>')
    return side("Endre klasse", DLG_CSS, "".join(d), 1000)


# =====================================================================================
# Time- og fagfordeling: vinduet «Endre uketimer for ...» (oppgave 13)
# =====================================================================================
TF_CSS = DLG_CSS + """
.dlg { padding-bottom: 30px; }
.uketab { background: #fff; border: 1px solid #e3e1de; }
.uketab table.ojt th { height: 52px; border-top: none; }
.uketab table.ojt td { height: 53px; }
.uketab table.ojt td b { font-size: 14px; font-weight: 700; display: inline-flex; align-items: center; gap: 12px; }
.uketab tr.valgt td { background: #e3f0f6; border-top: none; border-bottom-color: #cfe0e8; }
.koll td { background: #ffe9e6; }
.nederst { display: flex; align-items: center; gap: 2px; margin-top: 24px; }
"""


def fig_tf_klassefag_uketimer():
    """Vinduet etter at tre uker er krysset av, før «Bytt lærer for valgte uker»."""
    kol = [(cb(delvis=True), 38, "v", 0), ("Uke", 130, "v", 0), ("Uketimer fag", 151, "h", 0), ("Timeplanlagt fag", 151, "h", 0),
           ("Uketimer lærer", 151, "h", 0), ("Timeplanlagt<br>lærer", 151, "h", 0)]
    alle = ["2027-30", "2027-31", "2027-32"] + UKER      # skoleruten har også ukene før skolestart
    rader, valgte = [], []
    for i, uke in enumerate(alle[:11]):
        t = UKETIMER["ENG"] if SKOLEDAGER.get(uke) else 0
        merket = uke in BYTTEUKER
        if merket:
            valgte.append(i)
        rader.append([cb(merket), "<b>%s%s</b>" % (i_blyant(15, "#161513"), uke), t, t, t, t])
    t = tabell(kol, rader, valgte)
    tittel = "Endre uketimer for ST1A ENG %s" % navn(KLASSELAERER["ST1A"]["ENG"])
    d = ['<div class="dlg"><span class="lukk">%s</span><h2>%s</h2>' % (i_kryss(17, "#161513"), tittel),
         '<div class="uketab" style="height:610px;overflow:hidden"><div style="width:772px">%s</div></div>' % t,
         '<div class="nederst">%s%s%s%s</div>' % (
             knapp("Slett timeplanen for de valgte ukene", i_soppel(22), stil="height:52px"),
             velger(etternavn_forst("TOSO"), 258, "Lærer", 52),
             knapp("Bytt lærer for valgte uker", ik("people-arrows", 20, "#0a6e8a"), stil="height:52px"),
             knapp("Lukk", i_kryss(20), stil="height:52px")),
         '<div style="display:flex;gap:70px;margin:22px 0 0 320px;width:300px;line-height:1.3;text-align:right">'
         '<span>%s</span><span>Vis kun lærere som har fagkoden - hvis ingen er knyttet til faget vises alle.</span></div>' % cb(),
         '</div>']
    return side("Endre uketimer", TF_CSS, "".join(d), 1000)


def fig_tf_klassefag_bytte_kollisjon():
    """Gudrun Haugland har ST1B NAT fredag 3. time, samtidig med ST1A ENG. Da stopper byttet."""
    kol = [("Uke", 130, "v", 0), ("Kollisjon", 150, "v", 0), ("Dato", 152, "v", 0), ("Tid", 150, "v", 0)]
    dag, time = 4, 3
    assert PLAN["ST1A"][(dag, time)] == "ENG" and PLAN["ST1B"][(dag, time)] == "NAT" and KLASSELAERER["ST1B"]["NAT"] == "GUHA"
    rader = []
    for uke in BYTTEUKER:
        dato = ukedatoer(uke)[dag]
        rader.append([uke, "ST1B NAT", dato.strftime("%Y-%m-%dT00") + "...", "%s-%s" % TIMER[time - 1]])
    t = tabell(kol, rader).replace('<tr class="">', '<tr class="koll">')
    tittel = "Endre uketimer for ST1A ENG %s" % navn(KLASSELAERER["ST1A"]["ENG"])
    d = ['<div class="dlg"><span class="lukk">%s</span><h2 style="margin-bottom:30px">%s</h2>' % (i_kryss(17, "#161513"), tittel),
         '<h3 style="font-size:20px;margin:0 0 2px 0">Kollisjoner for valgte uker - kan ikke bytte lærer.</h3>',
         '<div class="uketab" style="background:#faf9f8"><div style="width:582px;background:#fff">%s</div></div>' % t,
         '<div class="nederst" style="justify-content:space-between;margin-top:34px">%s%s</div>'
         % (knapp("Tilbake til tabellen", i_pil("v"), stil="height:52px;gap:18px"),
            knapp("Lukk vinduet", i_kryss(20), stil="height:52px;gap:18px")),
         '</div>']
    return side("Kollisjoner", TF_CSS, "".join(d), 1000)


# =====================================================================================
# Timeplan > Klasser: «Kopier ... timeplan til andre uker» (oppgave 10)
# =====================================================================================
def fig_timeplanlegging_klasser_kopier():
    til = [u for u in UKER if u > UKE1]
    merket = til[1:3]                                     # den tredje og fjerde uken i skoleåret
    rader = "".join('<div class="urad">%s<span>%s</span></div>' % (cb(u in merket), ukelabel(u)) for u in til[:6])
    d = ['<div class="kopi">',
         '<div class="l1">Kopier ST1A timeplan til andre uker</div>',
         '<div class="l1">Fra uke %s</div>' % ukelabel(UKE1),
         '<div class="l2">Dager som kopieres</div>',
         '<div class="l3">Alle dager valgt = hele uken. Fjern dager for å kopiere enkeltdager.</div>',
         '<div class="dager">%s</div>' % "".join('<span>%s %s</span>' % (cb(True), dg) for dg in DAGER),
         '<div class="l2">Uker det kopieres til</div>',
         '<div class="uker"><div class="urad hode">%s<span>Uke</span></div>%s</div>' % (cb(delvis=True), rader),
         '<div class="fot">%s%s</div>' % (knapp("Avbryt", i_kryss(22, "#161513"), stil="height:52px;font-size:15px"),
                                         knapp("Kopier til %d uker" % len(merket), ik("copy", 22, "#0a6e8a"),
                                               stil="height:52px;font-size:15px")),
         '</div>']
    css = """
.kopi { padding: 28px 36px 28px 36px; }
.l1 { font-size: 17px; margin-bottom: 18px; }
.l2 { font-size: 15px; font-weight: 700; margin-bottom: 10px; }
.l3 { font-size: 13px; color: #6b7280; margin-bottom: 16px; }
.dager { display: flex; gap: 20px; font-size: 18px; margin-bottom: 22px; }
.dager span { display: inline-flex; align-items: center; gap: 10px; }
.uker { height: 322px; overflow: hidden; background: #fff; }
.urad { display: flex; align-items: center; gap: 34px; height: 46px; padding-left: 12px; font-size: 17px;
  border-bottom: 1px solid #e4e4e2; }
.urad.hode { height: 64px; background: #faf9f8; font-weight: 600; font-size: 18px; }
.fot { display: flex; justify-content: flex-end; gap: 10px; margin-top: 28px; padding-right: 24px; }
.cb { width: 19px; height: 19px; }
"""
    return side("Kopier klasse", css, "".join(d), 720)


# =====================================================================================
# Timeplan > Rapporter: Matrise gruppefag (oppgave 14)
# =====================================================================================
def fig_timeplanlegging_matrise():
    """Fire elever i hver gruppe; to og to har samme par av matematikk og fremmedspråk (oppgave 4)."""
    grupper = ["ST1: %s 1" % f[0] for f in GRUPPEFAG]
    felles = {}
    for i, a in enumerate(GRUPPEFAG):
        for j, b in enumerate(GRUPPEFAG):
            if i == j:
                felles[(i, j)] = 4
            elif a[7] != b[7]:                             # ulike blokker: to elever har begge
                felles[(i, j)] = 2
    cb_ = 44
    d = ['<div class="mx">',
         '<div class="rad">%s</div>' % velger("ST1", 576, "Velg klassetrinn", 56),
         '<div class="rad">%s%s</div>' % (knapp("Velg alle", i_pluss(24), stil="height:52px;font-size:15px"),
                                         knapp("Fjern alle", i_kryss(22), stil="height:52px;font-size:15px")),
         '<div class="rad">%s%s</div>' % (knapp("Forhåndsvisning", ik("r-eye", 24, "#0a6e8a"), stil="height:52px;font-size:15px"),
                                         knapp("Vis rapport", ik("r-file-pdf", 26, "#c0281c"), stil="height:52px;font-size:15px")),
         '<div class="tab"><div class="hoder">']
    for i, g in enumerate(grupper):
        d.append('<span style="left:%dpx">%s</span>' % (128 + i * cb_ + 12, g))
    d.append('</div>')
    for i, g in enumerate(grupper):
        celler = "".join('<i>%s</i>' % (("<u>%d</u>" % felles[(i, j)]) if (i, j) in felles else "") for j in range(len(grupper)))
        d.append('<div class="mrad"><b>%s</b>%s</div>' % (g, celler))
    d.append('</div></div>')
    css = """
.mx { padding: 4px 12px 14px 12px; }
.rad { display: flex; gap: 6px; margin-bottom: 4px; }
.tab { border-top: 1px solid #e0dfdc; margin-top: 2px; }
.hoder { position: relative; height: 120px; }
.hoder span { position: absolute; bottom: 10px; transform-origin: left bottom; transform: rotate(-60deg); white-space: nowrap;
  font-size: 15px; }
.mrad { display: flex; height: %dpx; }
.mrad b { width: 128px; font-weight: 400; font-size: 16px; display: flex; align-items: center; padding-left: 2px;
  border-top: 1px dotted #c9c9c6; }
.mrad i { width: %dpx; font-style: normal; font-size: 16px; display: flex; align-items: center; justify-content: center;
  border-top: 1px dotted #c9c9c6; border-left: 1px dotted #c9c9c6; }
.mrad i:last-child { border-right: 1px dotted #c9c9c6; }
.mrad:last-child b, .mrad:last-child i { border-bottom: 1px dotted #c9c9c6; }
""" % (cb_, cb_)
    return side("Matrise gruppefag", css, "".join(d), 600)


# =====================================================================================
# Timeplan: felles
# =====================================================================================
TP_CSS = """
.tlinje { display: flex; align-items: center; gap: 14px; height: 66px; padding: 0 12px; background: #faf9f8; }
.tknapp { display: inline-flex; align-items: center; gap: 12px; height: 52px; padding: 0 18px; border: 1px solid #6aa5c4;
  border-radius: 4px; background: #d7e8f1; font-size: 16px; font-weight: 600; white-space: nowrap; }
.sok { display: inline-flex; align-items: center; height: 52px; width: 200px; padding: 0 18px; border: 1px solid #8b8d8f;
  border-radius: 4px; background: #fff; font-size: 17px; color: #5c5a57; }
.ikkeferdig { display: inline-flex; align-items: center; gap: 9px; height: 28px; padding: 0 6px 0 14px; border-radius: 14px;
  border: 1px solid #f5c26b; background: #fff8e1; color: #b45309; font-size: 14.5px; white-space: nowrap; }
.ikkeferdig i { font-style: normal; font-weight: 700; font-size: 12.5px; color: #fff; background: #d97706; border-radius: 9px;
  padding: 1px 11px; }
.tikon { display: inline-flex; padding: 0 9px; }
.status { color: #6b7280; font-size: 15.5px; white-space: nowrap; }
.uvelg { margin-left: auto; display: flex; align-items: center; gap: 16px; }
.uvelg .velger { font-size: 18px; }
.legende { display: flex; gap: 13px; flex-wrap: wrap; font-size: 13px; color: #4b5563; padding: 2px 12px 6px 12px;
  background: #faf9f8; border-bottom: 1px solid #e3e3e1; }
.legende span { display: inline-flex; align-items: center; white-space: nowrap; }
.chip { display: inline-block; width: 10px; height: 10px; border-radius: 3px; margin-right: 6px; }
.hint { display: flex; align-items: center; gap: 12px; height: 62px; padding: 0 20px; background: #f8fafc; color: #64748b;
  font-size: 15.5px; border-bottom: 1px solid #e5e7eb; }
.valgtrad { display: flex; align-items: center; gap: 12px; height: 68px; padding: 0 16px; background: #eff6ff;
  border-top: 1px solid #dbe7f6; border-bottom: 1px solid #dbe7f6; }
.valgtchip { display: inline-flex; flex-direction: column; justify-content: center; min-height: 36px; padding: 5px 17px;
  border-radius: 18px; background: #dbeafe; color: #1e40af; font-weight: 600; font-size: 16.5px; line-height: 1.15; white-space: nowrap; }
.valgtchip small { font-size: 12.5px; font-weight: 500; }
.handl { display: inline-flex; align-items: center; gap: 2px; background: #f8fafc; border-radius: 8px; padding: 0 4px; }
.handl span { display: inline-flex; align-items: center; gap: 9px; height: 36px; padding: 0 12px; font-size: 14.5px;
  color: #374151; white-space: nowrap; }
.handl span.farlig { color: #b91c1c; }
.valgtrad .lukk { margin-left: auto; padding-right: 8px; }
"""


def ukevelger(aruke, bredde=292, etikett=None):
    return ('<span class="uvelg">%s%s%s</span>'
            % (ik("chevron-left", 22), velger(ukelabel(aruke), bredde, etikett, 52 if not etikett else 62), ik("chevron-right", 22)))


def legende(*par):
    return '<div class="legende">%s</div>' % "".join(
        '<span><i class="chip" style="%s"></i>%s</span>' % (stil, tekst) for stil, tekst in par)


def handlinger(*h):
    """h: (ikon, tekst) eller (ikon, tekst, True) for rød handling."""
    return '<span class="handl">%s</span>' % "".join(
        '<span class="%s">%s%s</span>' % ("farlig" if len(x) > 2 else "", ik(x[0], 14, "#b91c1c" if len(x) > 2 else "#374151"), x[1])
        for x in h)


I_UNDER = ('<svg class="ik" style="width:16px;height:14px" viewBox="0 0 16 14" fill="none" stroke="#9ca3af" stroke-width="1.5" '
           'stroke-linecap="round" stroke-linejoin="round"><path d="M2 1v7h11M10 5l3 3-3 3"/></svg>')

# =====================================================================================
# Timeplan > Grupper (oppgave 7)
# =====================================================================================
GR_CSS = TP_CSS + """
.mx { position: relative; }
.mx .hd1 { position: absolute; top: 0; height: 32px; display: flex; align-items: center; padding-left: 6px; font-size: 16px;
  border-left: 1px solid #b9b9b9; border-top: 1px solid #d4d4d4; white-space: nowrap; }
.mx .hd2 { position: absolute; top: 32px; height: 32px; display: flex; align-items: center; padding-left: 4px; font-size: 10px;
  color: #6b7280; border-left: 1px solid #dcdcdc; border-top: 1px solid #dcdcdc; border-bottom: 1px solid #c8c8c8; }
.mx .hd2.dag { border-left-color: #b9b9b9; }
.mx .rad { position: absolute; left: 0; right: 0; border-bottom: 1px solid #d6d6d6; }
.mx .rad.fag { background: #f6f6f6; }
.mx .lbl { position: absolute; left: 0; top: 0; bottom: 0; display: flex; align-items: flex-start; gap: 9px; padding: 15px 8px 0 9px;
  background: #fff; border-right: 1px solid #c8c8c8; font-size: 16px; white-space: nowrap; }
.mx .rad.fag .lbl b { font-weight: 700; }
.mx .rad.laerer .lbl { padding-left: 20px; }
.mx .lbl .navn { overflow: hidden; text-overflow: ellipsis; }
.mx .lbl.valgt { background: #dbeafe; border-radius: 6px; flex-direction: column; gap: 5px; padding-top: 8px; }
.mx .lbl.valgt .l1 { display: flex; width: 100%; align-items: center; }
.mx .lbl.valgt .l2 { display: flex; gap: 12px; padding-left: 8px; }
.mx .vl { position: absolute; top: 64px; bottom: 0; width: 1px; background: #e4e4e4; }
.mx .vl.dag { background: #b9b9b9; top: 0; }
.mx .e { position: absolute; border-radius: 3px; }
.mx .e::before { content: ""; position: absolute; left: 1px; top: 2px; bottom: 2px; width: 3px; border-radius: 2px; background: var(--f); }
.mx .e.laerer { --f: #2563eb; background: #bcd2f9; }
.mx .e.uten { --f: #f59e0b; background: #fbd9a5; }
.mx .e.klassefag { --f: #cfc4fb; background: #ece7fd; }
.mx .e.gruppe { --f: #d1d5db; background: #eeeff2; }
.mx .e.ledig { --f: #10b981; background: #b4d5c8; outline: 1.5px dashed #10b981; outline-offset: 1px; color: #0f9d6e;
  font-size: 13px; font-weight: 700; display: flex; align-items: center; justify-content: center; padding-left: 4px; }
"""
GR_LEGENDE = [("background:#3b82f6", "Time med lærer"), ("background:#f59e0b", "Time uten lærer"),
              ("background:#a78bfa;opacity:.45", "Elevenes klassefag"), ("background:#94a3b8;opacity:.45", "Elevenes andre gruppefag"),
              ("background:#fbbf24", "Vikartime"), ("background:#a16207;opacity:.6", "Reservasjon"),
              ("background:#ecfdf5;border:1.5px dashed #10b981", "Ledig (velg en linje)"),
              ("background:#fff7ed;border:1.5px dashed #f59e0b", "Legg til (lærer)")]
GR_START, GR_SLUTT = 8 * 60, 15 * 60      # timeskalaen: 08:00 til 15:00


def gr2_matrise(aruke, rader, venstre=262, dagb=247.6, radh=62):
    """rader: (type 'fag'|'laerer', navn, lagt, av, [(dag, time, slag)], valgt)."""
    bredde = venstre + 5 * dagb
    timeb = dagb * 60.0 / (GR_SLUTT - GR_START)
    d = ['<div class="mx" style="width:%gpx;height:%gpx">' % (bredde, 64 + radh * len(rader))]
    for i, dato in enumerate(ukedatoer(aruke)):
        x = venstre + i * dagb
        d.append('<div class="hd1" style="left:%gpx;width:%gpx">%s. %d. %s. %d</div>'
                 % (x, dagb, DAGKORT[i], dato.day, MND[dato.month - 1], dato.year))
        for t in range(GR_START, GR_SLUTT, 60):
            xt = x + (t - GR_START) / 60.0 * timeb
            d.append('<div class="hd2%s" style="left:%.2fpx;width:%.2fpx">%02d:00</div>'
                     % (" dag" if t == GR_START else "", xt, timeb, t // 60))
    for n, (slag, navn_, lagt, av, hendelser, valgt) in enumerate(rader):
        d.append('<div class="rad %s" style="top:%gpx;height:%gpx">' % (slag, 64 + n * radh, radh))
        for dag, time, hva in hendelser:
            fra, til = TIMER[time - 1]
            x = venstre + dag * dagb + (minutter(fra) - GR_START) / 60.0 * timeb
            b = (minutter(til) - minutter(fra)) / 60.0 * timeb
            d.append('<div class="e %s" style="left:%.2fpx;top:%gpx;width:%.2fpx;height:%gpx">%s</div>'
                     % (hva, x, 11, b - 2, radh - 24, "+" if hva == "ledig" else ""))
        tl = teller(lagt, av)
        if valgt:
            ikoner = "".join(ik(i, 12, "#b91c1c" if i == "trash-can" else "#1f2937")
                             for i in ("table-cells", "copy", "sliders", "door-open", "table-columns", "trash-can"))
            d.append('<div class="lbl valgt" style="width:%gpx"><div class="l1"><b>%s</b>%s</div><div class="l2">%s</div></div>'
                     % (venstre, navn_, tl, ikoner))
        elif slag == "fag":
            d.append('<div class="lbl" style="width:%gpx">%s<b class="navn">%s</b>%s</div>'
                     % (venstre, ik("chevron-down", 14, "#161513", "margin-top:3px"), navn_, tl))
        else:
            d.append('<div class="lbl" style="width:%gpx">%s<span class="navn">%s</span>%s</div>' % (venstre, I_UNDER, navn_, tl))
        d.append('</div>')
    for i in range(5):
        x = venstre + i * dagb
        d.append('<div class="vl dag" style="left:%gpx"></div>' % x)
        for t in range(GR_START + 60, GR_SLUTT, 60):
            d.append('<div class="vl" style="left:%.2fpx"></div>' % (x + (t - GR_START) / 60.0 * timeb))
    d.append('</div>')
    return "".join(d)


def gr2_rader(lagt, valgt=None, ledig=None):
    """lagt: {fag: [(dag, time)]} – timene som er timeplanlagt. De andre gruppefagene til elevene vises dempet."""
    rader = []
    for kort, _, timer, _, _, _, _, blokk in GRUPPEFAG:
        egne = [(d, t, "laerer") for d, t in lagt.get(kort, [])]
        andre = [(d, t, "gruppe") for f in GRUPPEFAG if f[7] != blokk for d, t in lagt.get(f[0], [])]
        hendelser = sorted(set(andre)) + egne
        if kort == valgt and ledig:
            opptatt = {(d, t) for d, t, _ in hendelser}
            hendelser += [(d, t, "ledig") for d in range(5) for t in range(1, 8) if (d, t) not in opptatt]
        rader.append(("fag", "ST1: %s 1" % kort, len(egne), timer, hendelser, kort == valgt))
        rader.append(("laerer", navn(GRUPPELAERER[kort]), len(egne), timer, egne, False))
    return rader


def fig_timeplanlegging_grupper():
    """Midt i oppgave 7: blokk 1 er planlagt, og SP1 har fått to av fire timer."""
    lagt = {"M1P": BLOKKTID[1], "M1T": BLOKKTID[1], "SP1": BLOKKTID[2][:2]}
    rader = gr2_rader(lagt)
    antall = sum(len(v) for v in lagt.values())
    uferdig = sum(1 for r in rader if r[0] == "fag" and r[2] < r[3])
    d = ['<div class="tlinje">',
         '<span class="tknapp">%sAnnen undervisning</span>' % ik("eye", 21, "#161513"),
         '<span class="sok">Søk fag/lærer …</span>',
         '<span class="ikkeferdig">Kun ikke ferdig <i>%d</i></span>' % uferdig,
         '<span class="tikon">%s</span><span class="tikon">%s</span><span class="tikon">%s</span><span class="tikon">%s</span>'
         '<span class="tikon">%s</span>' % (ik("rotate", 24), ik("copy", 24), ik("magnifying-glass-minus", 24, "#a8a8a8"),
                                            ik("magnifying-glass-plus", 24), ik("calendar-day", 24)),
         '<span class="status">%d fag · %d planlagte timer</span>' % (len(GRUPPEFAG), antall),
         ukevelger(UKE1), '</div>',
         legende(*GR_LEGENDE),
         '<div class="hint">%sVelg et fag eller en lærer i listen for å planlegge</div>' % ik("hand-pointer", 15, "#94a3b8"),
         gr2_matrise(UKE1, rader)]
    return side("Grupper", GR_CSS, "".join(d), 1500)


def fig_timeplanlegging_grupper_valgt():
    """Starten på oppgave 7: M1P er valgt, og ingenting er timeplanlagt ennå."""
    rader = gr2_rader({}, valgt="M1P", ledig=True)[:5]
    d = ['<div class="valgtrad">',
         '<span class="valgtchip">ST1: M1P 1<small>%s</small></span>' % FAGNAVN["M1P"],
         velger(GRUPPEROM["M1P"], 200, hoyde=46),
         handlinger(("table-cells", "Blokk"), ("copy", "Kopier uke"), ("sliders", "Juster timetall"), ("door-open", "Bytt rom"),
                    ("table-columns", "Kalender"), ("trash-can", "Tøm uke", True)),
         '<span class="lukk">%s</span></div>' % i_kryss(18, "#1d4ed8"),
         '<div style="height:278px;overflow:hidden">%s</div>' % gr2_matrise(UKE1, rader)]
    return side("Grupper, valgt fag", GR_CSS, "".join(d), 1500)


# =====================================================================================
# Timeplan > Klasser (oppgave 8)
# =====================================================================================
KL_CSS = TP_CSS + """
.kl2 { display: flex; align-items: flex-start; }
.liste { flex: 0 0 auto; border-right: 1px solid #d9d9d6; overflow: hidden; }
.lrad { display: flex; align-items: center; gap: 8px; height: 47px; padding: 0 12px; border-bottom: 1px solid #e2e2e0; font-size: 18px;
  white-space: nowrap; }
.lrad.fag { background: #f6f6f5; font-weight: 700; font-size: 17.5px; }
.lrad.laerer { padding-left: 12px; }
.lrad.valgt { background: #dbeafe; }
.lrad .tt { font-size: 13px; font-weight: 700; color: #161513; }
.lrad .tt.mangler { color: #9a3412; }
.lrad .rik { display: inline-flex; gap: 4px; margin-left: 6px; }
.lrad .rik i { display: inline-flex; align-items: center; justify-content: center; width: 26px; height: 26px; border-radius: 5px;
  background: rgba(0,0,0,.07); }
.kal .ev.opptatt { background: #f0f0f0; }
.kal .ev.valgtl::before { background: rgb(255,0,0); }
.lkal { border-top: 4px solid #d9d9d6; }
.lkalrad { display: flex; align-items: center; gap: 12px; height: 64px; padding: 0 14px; font-size: 16px; font-weight: 600; }
.lkalrad .velger { font-weight: 400; color: #4a4946; font-size: 18px; }
.lkalrad small { font-size: 14px; font-weight: 400; color: #4b5563; display: inline-flex; align-items: center; margin-left: 8px; }
"""
KL_LEGENDE = [("background:#A9C555", "Ledig"), ("background:#FFC0CB", "Valgt fag"), ("background:#ADE1F6", "Klassefag"),
              ("background:#C1FFC6", "Gruppefag"), ("background:#b290d1", "Gjesteklasse"), ("background:#e8e8e8", "Opptatt"),
              ("background:#FFC0CB;border-left:4px solid #E78B00", "Uten lærer")]


def klasse_hendelser(klasse, planlagt, valgt_fag=None, laerer=None):
    """Klassens uke: planlagte fag, gruppenes timer, og resten som ledig eller «Lærer opptatt» for valgt lærer."""
    blokk = {t for tider in BLOKKTID.values() for t in tider}
    opptatt = {(d, t) for d, t, tekst, _, _ in laerertimer(laerer) if not tekst.startswith(klasse)} if laerer else set()
    ut = []
    for dag in range(5):
        for time in range(1, 8):
            fra, til = TIMER[time - 1]
            fag = PLAN[klasse].get((dag, time))
            if (dag, time) in blokk:
                ut.append((dag, fra, til, "#C1FFC6", "*Gruppe*", tid(time), ""))
            elif fag in planlagt:
                rom = FAGROM.get(fag, KLASSEROM.get(klasse, ""))
                ut.append((dag, fra, til, "#FFC0CB" if fag == valgt_fag else "#ADE1F6", fag + (" @ " + rom if rom else ""),
                           "%s %s" % (tid(time), KLASSELAERER[klasse][fag]), ""))
            elif (dag, time) in opptatt:
                ut.append((dag, fra, til, "#d9d9d9", "Lærer opptatt", tid(time), "opptatt"))
            else:
                ut.append((dag, fra, til, "#A9C555", "Ledig", tid(time), ""))
    return ut


def kl2_liste(klasse, planlagt, bredde, valgt=None):
    """Fagene i klassen med lærerne under. valgt: ('fag', kortnavn) eller ('laerer', kortnavn på faget)."""
    d = ['<div class="liste" style="width:%gpx">' % bredde]
    for kort, _, timer, *_ in KLASSEFAG:
        lagt = timer if kort in planlagt else 0
        er_valgt = valgt == ("fag", kort)
        ikoner = ""
        if er_valgt:
            ikoner = '<span class="rik">%s</span>' % "".join('<i>%s</i>' % ik(i, 13, "#374151")
                                                           for i in ("sliders", "door-open", "users", "copy"))
        d.append('<div class="lrad fag%s"><span>%s</span>%s%s</div>' % (" valgt" if er_valgt else "", kort, teller(lagt, timer), ikoner))
        d.append('<div class="lrad laerer%s">%s<span>%s</span>%s</div>'
                 % (" valgt" if valgt == ("laerer", kort) else "", I_UNDER, navn(KLASSELAERER[klasse][kort]), teller(lagt, timer)))
    d.append('</div>')
    return "".join(d)


def kl2_topp(klasse, planlagt):
    antall = sum(UKETIMER[f] for f in planlagt)
    return "".join([
        '<div class="tlinje">',
        velger(klasse, 158, hoyde=52, klasse="stor"), velger(KLASSEROM.get(klasse) or "&nbsp;", 192, hoyde=52, klasse="stor"),
        '<span class="tikon">%s</span><span class="tikon">%s</span><span class="tikon">%s</span>'
        % (ik("rotate", 25), ik("copy", 25), ik("trash-can", 25)),
        '<span class="tknapp">%sViser lærere uten timer</span>' % ik("eye", 21, "#161513"),
        '<span class="status">%d fag · %d planlagte timer</span>' % (len(KLASSEFAG), antall),
        ukevelger(UKE1), '</div>', legende(*KL_LEGENDE)])


def fig_timeplanlegging_klasser():
    """Midt i oppgave 8: NOR, ENG og NAT er lagt i ST1A, og NOR er valgt."""
    klasse, planlagt = "ST1A", ["NOR", "ENG", "NAT"]
    liste_b, pph = 372, 84
    d = [kl2_topp(klasse, planlagt),
         '<div class="valgtrad"><span class="valgtchip">Valgt: NOR</span>%s<span class="lukk">%s</span></div>'
         % (handlinger(("sliders", "Juster timetall"), ("door-open", "Bytt rom"), ("users", "Legg til lærer"), ("copy", "Kopier"),
                       ("trash-can", "Tøm uke", True)), i_kryss(18, "#1d4ed8")),
         '<div class="kl2">', kl2_liste(klasse, planlagt, liste_b, ("fag", "NOR")),
         ukekalender(UKE1, 1500 - liste_b, 8 * 60, 15 * 60, pph, klasse_hendelser(klasse, planlagt, "NOR"), tidkol=84),
         '</div>']
    return side("Klasser", KL_CSS + ".velger.stor { font-size: 18px; }", "".join(d), 1500)


def fig_timeplanlegging_klasser_laerer():
    """Steg 5 i oppgave 8: ST1A er ferdig, ST1B er tom, og norsklæreren er valgt."""
    klasse, laerer = "ST1B", KLASSELAERER["ST1B"]["NOR"]
    liste_b, pph = 372, 64
    ovre = 56 + 10 + 7 * pph + 2
    egne = []
    for dag, time, tekst, rom, _ in laerertimer(laerer):
        if tekst.startswith("ST1A"):
            fra, til = TIMER[time - 1]
            egne.append((dag, fra, til, "#FFC0CB", "%s @ %s" % (tekst, rom), tid(time, " - "), ""))
    d = [kl2_topp(klasse, []),
         '<div class="valgtrad"><span class="valgtchip">Valgt: %s</span>%s<span class="lukk">%s</span></div>'
         % (navn(laerer), handlinger(("user-plus", "Legg på fagets timer"), ("sliders", "Juster timetall"),
                                     ("user-minus", "Fjern", True)), i_kryss(18, "#1d4ed8")),
         '<div class="kl2" style="height:%gpx;overflow:hidden">' % ovre, kl2_liste(klasse, [], liste_b, ("laerer", "NOR")),
         ukekalender(UKE1, 1500 - liste_b, 8 * 60, 15 * 60, pph, klasse_hendelser(klasse, [], laerer=laerer), tidkol=84),
         '</div>',
         '<div class="lkal"><div class="lkalrad">%sVis timeplanen for disse ansatte%s<small><i class="chip" '
         'style="background:#FFC0CB"></i>%s</small></div>'
         % (ik("chevron-down", 13), velger("Velg ansatte …", 508, hoyde=52), navn(laerer)),
         ukekalender(UKE1, 1500, 8 * 60, 13 * 60, 60, egne, tidkol=84, hoyde=10 + 4.35 * 60),
         '</div>']
    return side("Klasser, valgt lærer", KL_CSS + ".velger.stor { font-size: 18px; }", "".join(d), 1500)


# =====================================================================================
# Timeplan > Kopiering (oppgave 11)
# =====================================================================================
def fig_timeplanlegging_kopiering():
    """Før oppgave 11: uke 1 er ferdig, norsk i ST1A er kopiert til uke 2, og ST1A til uke 3 og 4."""
    i_dag = datetime.date(2026, 12, 4).isocalendar()        # heftet ble laget i uke 2026-49
    alle_klassefag = sum(len(p) for p in PLAN.values())
    alle_gruppefag = sum(UKETIMER[f[0]] for f in GRUPPEFAG)
    planlagt = {UKER[0]: alle_klassefag + alle_gruppefag, UKER[1]: UKETIMER["NOR"],
                UKER[2]: len(PLAN["ST1A"]), UKER[3]: len(PLAN["ST1A"])}

    def rad(uke, med_kryss):
        m = mandag(uke)
        r = [uke, m.strftime("%d.%m.%Y"), (m + datetime.timedelta(days=6)).strftime("%d.%m.%Y"), SKOLEDAGER[uke], planlagt.get(uke, 0)]
        return ([cb(True)] if med_kryss else []) + r

    kol = [("Uke", 122, "v", 1), ("Mandag", 122, "v", 0), ("Søndag", 122, "v", 0), ("Skoledager", 122, "vh", 0)]
    venstre = tabell(kol + [("Timeplanlagt", 244, "vh", 0)], [rad(u, False) for u in UKER[:14]], 0)
    hoyre = tabell([(cb(True), 46, "v", 0)] + kol + [("Timeplanlagt", 164, "vh", 0)], [rad(u, True) for u in UKER[1:14]])
    d = ['<div class="info">Timeplanen kan kopieres fra en uke til en eller flere andre uker. Man kan bare kopiere til en uke bakover '
         'i tid, hvis det ikke er timeplanlagt noe. I dag gjelder uke <b>%d-%02d</b><br>Skoleåret er definert i skoleruten fra %s til %s</div>'
         % (i_dag[0], i_dag[1], FORSTE_SKOLEDAG, SISTE_SKOLEDAG),
         '<div class="kop"><div class="v">%s<div class="tab">%s</div></div>'
         % (knapp("Slett timeplan...", i_soppel(22), stil="height:52px;margin-left:4px"), venstre),
         '<div class="h"><div class="hrad"><span class="kr">%s<span>Kopier<br>reserveringer</span></span>%s%s</div>'
         '<div class="tab">%s</div></div></div>'
         % (cb(), knapp("Kopiér uke %s" % UKE1, ik("copy", 21, "#0a6e8a"), stil="height:52px"),
            knapp("Velg dag som skal kopieres", ik("copy", 21, "#161513"), stil="height:52px")
            .replace("</b></span>", "</b>%s</span>" % ik("chevron-down", 13, "#161513", "margin-left:8px")), hoyre)]
    css = """
.info { margin: 4px 10px 0 10px; padding: 10px 12px; background: #e3eff6; border: 1px solid #c9dce7; border-radius: 6px;
  font-size: 17px; line-height: 1.35; }
.info b { font-weight: 800; }
.kop { display: flex; justify-content: space-between; padding: 6px 12px 0 10px; height: 742px; overflow: hidden; }
.kop .v { width: 734px; } .kop .h { width: 700px; }
.kop .tab { border: 1px solid #e4e4e2; border-top: none; margin-top: 6px; }
.kop table.ojt { font-size: 17.5px; }
.kop table.ojt th { height: 64px; font-size: 17.5px; }
.kop table.ojt td { height: 43px; }
.hrad { display: flex; align-items: flex-start; justify-content: flex-end; gap: 30px; height: 58px; }
.hrad .kr { display: inline-flex; gap: 10px; font-size: 16.5px; line-height: 1.3; padding-top: 16px; margin-right: 6px; }
.hrad .kr .cb { margin-top: 2px; }
.kop .h .tab { margin-top: 16px; }
"""
    return side("Kopiering", css, "".join(d), 1500)


# =====================================================================================
# Timeplan > Vikarer (oppgave 12) og Timeplan > Reserver
# =====================================================================================
VR_CSS = TP_CSS + """
.topp { display: flex; align-items: flex-start; gap: 0; padding: 10px 12px 0 12px; }
.topp .uvelg { margin-left: 0; }
.topp .velger .vl-v { font-size: 18px; }
.avkr { display: flex; align-items: flex-start; gap: 12px; font-size: 18px; line-height: 1.35; }
.avkr .cb { margin-top: 4px; }
.kal .ev .t1, .kal .ev .t2 { font-weight: 700; }
.kal .ev .t2 { font-size: 12px; }
.bunnleg { display: flex; align-items: center; gap: 6px; height: 46px; margin: 0 8px; padding: 0 10px; font-size: 18.5px;
  border: 1px solid #e0e0de; border-radius: 6px; }
.bunnleg i { display: inline-block; width: 9px; height: 22px; margin-right: 5px; }
.bunnleg span { display: inline-flex; align-items: center; }
.hjelp { margin: 4px 8px 8px 8px; padding: 10px 12px; background: #e3eff6; border: 1px solid #c9dce7; border-radius: 6px;
  font-size: 17px; line-height: 1.4; }
"""


def bunnlegende(*par):
    return '<div class="bunnleg">%s</div>' % "".join('<span><i style="background:%s"></i>%s</span>' % p for p in par)


def fig_timeplanlegging_vikarer():
    """Etter oppgave 12: norsklæreren har én vikartime som utbetales (gul), og én som ikke utbetales (rød)."""
    laerer = KLASSELAERER["ST1A"]["NOR"]
    vikar = {(0, 3): ("TOSO", "#FFBC40"), (3, 3): ("VETV", "#F6938A")}     # mandag og torsdag 3. time, ST1A NOR
    hendelser = []
    for dag, time, tekst, rom, gruppe in laerertimer(laerer):
        fra, til = TIMER[time - 1]
        farge, tittel = ("#C1FFC6" if gruppe else "#ADE1F6"), "%s %s" % (tekst, rom)
        if (dag, time) in vikar:
            assert tekst == "ST1A NOR" and all((d, t) != (dag, time) for d, t, *_ in laerertimer(vikar[(dag, time)][0]))
            farge, tittel = vikar[(dag, time)][1], "%s (%s)" % (tittel, navn(vikar[(dag, time)][0]))
        hendelser.append((dag, fra, til, farge, tittel, tid(time, " - "), "vik" if (dag, time) in vikar else ""))
    tannhjul = ik("gears", 30, "#2a7f9e")
    d = ['<div class="topp">', ukevelger(UKE2, 330, "Uke"),
         '<div style="margin-left:24px">%s<div class="avkr" style="margin:24px 0 0 10px;width:360px">%s<span>Vis bare ansatte med '
         'vikarbehov for valgt uke</span></div></div>' % (velger(etternavn_forst(laerer), 378, "Alle ansatte", 62), cb()),
         '<div class="avkr" style="margin:20px 0 0 70px">%s<span>Send varsel til vikar ved endringer</span></div>' % cb(True),
         '</div><div style="padding:6px 0 10px 18px">%s</div>' % tannhjul,
         '<div style="padding:0 10px">%s</div>' % ukekalender(UKE2, 1480, 7 * 60, 16 * 60, 60, hendelser, tidkol=82, hode_h=58),
         bunnlegende(("#ADE1F6", "Klassefag"), ("#C1FFC6", "Gruppefag"), ("#FFBC40", "Utbetales"), ("#F6938A", "Utbetales ikke")),
         '<div style="height:8px"></div>']
    css = VR_CSS + ".kal .ev.vik { background: color-mix(in srgb, var(--f) 75%, white); }"
    return side("Vikarer", css, "".join(d), 1500)


def fig_timeplanlegging_reserver():
    """Norsklærerens uke når timeplanen er ferdig. Timene uten undervisning er ledige."""
    laerer = KLASSELAERER["ST1A"]["NOR"]
    egne = {(d, t): (tekst, gruppe) for d, t, tekst, _, gruppe in laerertimer(laerer)}
    hendelser = []
    for dag in range(5):
        for time in range(1, 8):
            fra, til = TIMER[time - 1]
            if (dag, time) in egne:
                tekst, gruppe = egne[(dag, time)]
                hendelser.append((dag, fra, til, "#C1FFC6" if gruppe else "#ADE1F6", tekst, tid(time, " - "), ""))
            else:
                hendelser.append((dag, fra, til, "#A9C555", tid(time, " - "), "", "ledig"))
    d = [faner(["Lærer", "Rom", "Oversikt"], "Lærer"),
         '<div class="topp" style="padding-top:2px">', ukevelger(UKE1, 316, "Uke"),
         '<div style="margin-left:14px">%s</div>' % velger(etternavn_forst(laerer), 480, "Lærer", 62),
         '<div class="hjelp" style="flex:1;margin:0 0 0 2px;height:62px">Klikk på en time for å legge til eller endre en reservasjon.</div>',
         '</div>',
         ukekalender(UKE1, 1500, 6 * 60, 15 * 60, 58, hendelser, tidkol=82, hode_h=56, hoyde=10 + 9.25 * 58),
         bunnlegende(("#A9C555", "Ledig"), ("#FFA500", "Reservasjon"), ("#b3b3b3", "Reservasjon lærer og rom"),
                     ("#ADE1F6", "Klassefag"), ("#C1FFC6", "Gruppefag")),
         '<div class="hjelp">- Klikk eller dra i en tom flate for å reservere tidsrommet. Dra en reservasjon for å flytte den, eller '
         'dra i kanten for å endre lengden.<br>- Hold <b>Skift</b> og klikk for å markere flere timer, og trykk «Reserver N timer…» '
         '(eller dobbeltklikk med Skift på den siste). «Tøm» fjerner markeringen.<br>- Hold <b>Delete</b> eller <b>S</b> og klikk på '
         'en reservasjon for å slette den direkte.</div>']
    css = VR_CSS + """
.faner { background: #faf9f8; }
.fane { flex: 1 1 0; }
.kal .ev.ledig { background: color-mix(in srgb, var(--f) 30%, white); }
.kal .ev.ledig .t1 { font-size: 13.5px; }
"""
    return side("Reserver", css, "".join(d), 1500)


# =====================================================================================
# Timeplan > Timer og Timeplan > Blokk (oppgave 5 og 6)
# =====================================================================================
# Blokkid per (dag, timeindeks fra 0), og fargene iSkole gir blokkid 0-10
BLOKK = {(dag, time - 1): bid for bid, tider in BLOKKTID.items() for dag, time in tider}
FARGE = {0: "#89bbab", 1: "#FAEBD7", 2: "#00FFFF", 3: "#b290d1", 4: "#7FFFD4", 5: "#da7272",
         6: "#f0a3c6", 7: "#BDB76B", 8: "#9c7088", 9: "#1E90FF", 10: "#FFE066"}

FELLES_V1 = """
* { box-sizing: border-box; }
html, body { margin: 0; background: #fff; }
body { font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif; color: #161513; }
#ramme { position: relative; background: #fff; overflow: hidden; }
svg { display: block; }
.velger { display: inline-flex; align-items: center; justify-content: space-between; height: 42px;
  border: 1px solid #8b8d8f; border-radius: 4px; background: #fff; padding: 0 22px 0 16px; font-size: 16px; }
.velger .pil { width: 0; height: 0; border-left: 5px solid transparent; border-right: 5px solid transparent;
  border-top: 6px solid #161513; margin-left: 24px; }
.tsk-etikett { color: #6b7280; font-size: 13.5px; }
"""

IKON_PLUSS = ('<svg width="22" height="22" viewBox="0 0 22 22"><path d="M11 3v16M3 11h16" stroke="#3b7d27" '
              'stroke-width="2.6" stroke-linecap="round" fill="none"/></svg>')
IKON_OPPDATER = ('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#161513" stroke-width="2.6" '
                 'stroke-linecap="round" stroke-linejoin="round"><path d="M20 11a8 8 0 0 0-14.3-4.3"/>'
                 '<path d="M5 3v4.2h4.2"/><path d="M4 13a8 8 0 0 0 14.3 4.3"/><path d="M19 21v-4.2h-4.2"/></svg>')
IKON_BLYANT_FYLT = ('<svg width="24" height="24" viewBox="0 0 24 24"><path d="M3 21l1.2-5.2L16.6 3.4a2 2 0 0 1 2.8 0l1.2 1.2a2 '
                    '2 0 0 1 0 2.8L8.2 19.8 3 21z" fill="#161513"/></svg>')
IKON_BLYANT = ('<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#ac630c" stroke-width="2" '
               'stroke-linecap="round" stroke-linejoin="round"><path d="M3 21l1.2-5.2L16.6 3.4a2 2 0 0 1 2.8 0l1.2 1.2a2 2 0 0 1 '
               '0 2.8L8.2 19.8 3 21z"/><path d="M14.5 5.5l4 4"/></svg>')
IKON_SOPPEL = ('<svg width="22" height="24" viewBox="0 0 22 24" fill="none" stroke="#a3a3a3" stroke-width="2" '
               'stroke-linecap="round" stroke-linejoin="round"><path d="M2 6h18"/><path d="M8 6V3h6v3"/>'
               '<path d="M4 6l1 15h12l1-15"/><path d="M8.5 10v7M11 10v7M13.5 10v7"/></svg>')


def fig_timer():
    bredde = 1280
    tidkol = 66
    dagb = (bredde - tidkol) / 7.0
    time_h = 66          # piksler per klokketime
    start = 7 * 60       # kalenderen vises fra 07:00
    slutt = 15 * 60
    topp = 10
    hoyde = topp + (slutt - start) / 60.0 * time_h + 4
    d = []
    d.append('<div class="tm-toolbar">')
    d.append('<span class="knapp">%s<b>Legg til time...</b></span>' % IKON_PLUSS)
    d.append('<span class="ikon">%s</span>' % IKON_OPPDATER)
    d.append('<span class="status">%s · 35 timer · mandag–fredag</span>' % SKJEMANAVN)
    d.append('<span class="tsk-felt"><span class="tsk-etikett">Tidskjema</span>'
             '<span class="velger" style="width:256px">%s<span class="pil"></span></span></span>' % SKJEMANAVN)
    d.append('<span class="ikon">%s</span><span class="ikon">%s</span>' % (IKON_BLYANT_FYLT, IKON_SOPPEL))
    d.append('<span class="knapp">%s<b>Legg til tidskjema...</b></span>' % IKON_PLUSS)
    d.append('</div>')
    d.append('<div class="tm-hjelp">Endrer man en time her vil det ikke påvirke start- og sluttid for allerede '
             'timeplanlagte timer. Dra i en tom flate for å legge til en time, klikk en time for å endre den, '
             'dra den for å flytte. Endringene gjelder det valgte tidskjemaet.</div>')
    d.append('<div class="kal">')
    d.append('<div class="hode"><div style="width:%dpx"></div>' % tidkol)
    for i, navn in enumerate(DAGER + ["Lørdag", "Søndag"]):
        d.append('<div class="dag%s" style="width:%.2fpx">%s</div>' % (" sondag" if i == 6 else "", dagb, navn))
    d.append('</div>')
    d.append('<div class="kropp" style="height:%.1fpx">' % hoyde)
    for i in range(1, 8):
        d.append('<div class="skille" style="left:%.2fpx"></div>' % (tidkol + i * dagb))
    for t in range(start, slutt + 1, 60):
        y = topp + (t - start) / 60.0 * time_h
        d.append('<div class="linje" style="top:%.1fpx;left:%dpx"></div>' % (y, tidkol))
        d.append('<div class="kl" style="top:%.1fpx;width:%dpx">%02d:00</div>' % (y - 8, tidkol - 8, t // 60))
    for di in range(5):
        for fra, til in TIMER:
            y = topp + (minutter(fra) - start) / 60.0 * time_h
            h = (minutter(til) - minutter(fra)) / 60.0 * time_h
            d.append('<div class="ev" style="left:%.2fpx;top:%.1fpx;width:%.2fpx;height:%.1fpx">%s – %s</div>'
                     % (tidkol + di * dagb + 3, y, dagb - 13, h - 1, pen(fra), pen(til)))
    d.append('</div></div>')
    css = FELLES_V1 + """
#ramme { width: %dpx; }
.tm-toolbar { display: flex; align-items: center; height: 62px; padding: 0 18px 0 22px; background: #faf9f8; gap: 14px; }
.tm-toolbar .knapp { display: inline-flex; align-items: center; gap: 12px; font-size: 14px; }
.tm-toolbar .knapp b { font-weight: 700; }
.tm-toolbar .ikon { display: inline-flex; padding: 0 6px; }
.tm-toolbar .status { color: #6b7280; font-size: 14px; }
.tm-toolbar .tsk-felt { margin-left: auto; display: inline-flex; align-items: center; gap: 5px; }
.tm-hjelp { background: #faf9f8; font-size: 13px; padding: 3px 12px 8px 12px; line-height: 1.35; }
.kal { border-top: 1px solid #dcdcdc; }
.hode { display: flex; height: 48px; border-bottom: 1px solid #cfcfcf; }
.hode .dag { display: flex; align-items: center; justify-content: center; font-size: 15px; font-weight: 600;
  border-left: 1px solid #cfcfcf; }
.hode .sondag { color: #dc2626; }
.kropp { position: relative; }
.skille { position: absolute; top: 0; bottom: 0; width: 1px; background: #cfcfcf; }
.linje { position: absolute; right: 0; height: 1px; background: #cfcfcf; }
.kl { position: absolute; left: 0; text-align: right; font-size: 12px; color: #6b6b6b; }
.ev { position: absolute; background: #f2f6fd; border-left: 2px solid #4f8ff0; border-radius: 2px;
  font-size: 13px; font-weight: 600; color: #1f2933; padding: 3px 0 0 4px; letter-spacing: 0.1px; }
""" % bredde
    return side_v1("Timer", css, "".join(d))


def fig_blokk():
    bredde = 1000
    tabell_b = 250
    tidkol = 60
    kal_b = bredde - tabell_b - 6
    dagb = (kal_b - tidkol) / 5.0
    time_h = 50
    start = 6 * 60
    slutt = 16 * 60
    topp = 10
    hoyde = topp + (slutt - start) / 60.0 * time_h + 4
    valgt = 2            # sist valgte blokkid i tabellen
    d = []
    d.append('<div class="faner"><div class="fane valgt">Blokk</div><div class="fane">Blokkfag</div>'
             '<div class="fane">Blokktider klasse</div></div>')
    d.append('<div class="info">For å timeplanlegge: Velg en blokkid i tabellen til venstre og klikk så på et '
             'tidspunkt i timeplanen.<br>For å slette: Klikk på en timeplanlagt blokkid i timeplanen.</div>')
    d.append('<div class="rediger">%s<b>Rediger trinn for blokkid</b></div>' % IKON_BLYANT)
    d.append('<div class="rad">')
    # Blokkid-tabellen
    d.append('<div class="tabell" style="width:%dpx"><div class="thode"><div class="c1">Blokkid</div>'
             '<div class="c2">Trinn</div></div>' % tabell_b)
    for b in range(1, 11):
        kl = "trad valgt" if b == valgt else "trad"
        d.append('<div class="%s"><div class="c1" style="background:%s">%d</div><div class="c2"%s></div></div>'
                 % (kl, FARGE[b], b, (' style="background:%s"' % FARGE[b]) if b == valgt else ""))
    d.append('</div>')
    # Kalenderen
    d.append('<div class="hoyre" style="width:%dpx">' % kal_b)
    d.append('<div class="tsk-felt"><span class="tsk-etikett">Tidskjema</span>'
             '<span class="velger" style="width:240px">%s<span class="pil"></span></span></div>' % SKJEMANAVN)
    d.append('<div class="hode"><div style="width:%dpx"></div>' % tidkol)
    for navn in DAGER:
        d.append('<div class="dag" style="width:%.2fpx">%s</div>' % (dagb, navn))
    d.append('</div>')
    d.append('<div class="kropp" style="height:%.1fpx">' % hoyde)
    for i in range(0, 6):
        d.append('<div class="skille" style="left:%.2fpx"></div>' % (tidkol + i * dagb))
    for t in range(start, slutt + 1, 60):
        y = topp + (t - start) / 60.0 * time_h
        d.append('<div class="linje" style="top:%.1fpx;left:%dpx"></div>' % (y, tidkol))
        d.append('<div class="kl" style="top:%.1fpx;width:%dpx">%02d:00</div>' % (y - 8, tidkol - 8, t // 60))
    for di in range(5):
        for ti, (fra, til) in enumerate(TIMER):
            bid = BLOKK.get((di, ti), 0)
            y = topp + (minutter(fra) - start) / 60.0 * time_h
            h = (minutter(til) - minutter(fra)) / 60.0 * time_h
            r, g, bl = (int(FARGE[bid][i:i + 2], 16) for i in (1, 3, 5))
            d.append('<div class="ev" style="left:%.2fpx;top:%.1fpx;width:%.2fpx;height:%.1fpx;'
                     'background:rgba(%d,%d,%d,0.3)"><span class="stolpe" style="background:%s"></span>'
                     '<span class="tid">%s - %s</span><span class="nr">%s</span></div>'
                     % (tidkol + di * dagb + 2, y, dagb - 10, h - 1, r, g, bl, FARGE[bid],
                        pen(fra), pen(til), bid if bid else "Tildel"))
    d.append('</div></div></div>')
    css = FELLES_V1 + """
#ramme { width: %dpx; padding-bottom: 2px; }
.faner { display: flex; height: 48px; background: #f9f8f6; border-bottom: 1px solid #d6d6d3; }
.fane { flex: 1; display: flex; align-items: center; justify-content: center; font-size: 16px; font-weight: 600;
  color: #70706c; }
.fane.valgt { color: #161513; box-shadow: inset 0 -3px 0 #161513; }
.info { margin: 3px 2px 0 2px; padding: 9px 10px; background: #e3eff6; border: 1px solid #c9dce7; border-radius: 6px;
  font-size: 15px; line-height: 1.3; }
.rediger { display: flex; align-items: center; gap: 9px; height: 38px; padding-left: 10px; font-size: 14px; }
.rediger b { font-weight: 700; }
.rad { display: flex; align-items: flex-start; padding-left: 2px; }
.tabell { border: 1px solid #e2e2e0; border-left: none; }
.thode, .trad { display: flex; }
.thode { height: 52px; align-items: center; font-size: 17px; font-weight: 600; border-bottom: 1px solid #e2e2e0; }
.thode .c1 { width: 100px; text-align: center; padding-left: 16px; }
.thode .c2 { padding-left: 10px; border-left: 1px solid #e2e2e0; height: 100%%; display: flex; align-items: center; flex: 1; }
.trad { height: 35px; border-bottom: 1px solid #e2e2e0; }
.trad .c1 { width: 100px; display: flex; align-items: center; justify-content: center; font-size: 16px; }
.trad .c2 { flex: 1; border-left: 1px solid #e2e2e0; }
.trad.valgt { height: 66px; outline: 2px dashed #000; outline-offset: -2px; position: relative; z-index: 2; }
.trad.valgt .c1 { font-size: 42px; }
.trad.valgt .c2 { border-left: none; }
.hoyre { margin-left: 4px; }
.tsk-felt { display: flex; align-items: center; gap: 5px; height: 44px; }
.hode { display: flex; height: 46px; margin-top: 8px; border-bottom: 1px solid #cfcfcf; }
.hode .dag { display: flex; align-items: center; justify-content: center; font-size: 15px; font-weight: 600;
  border-left: 1px solid #cfcfcf; }
.kropp { position: relative; }
.skille { position: absolute; top: 0; bottom: 0; width: 1px; background: #cfcfcf; }
.linje { position: absolute; right: 0; height: 1px; background: #cfcfcf; }
.kl { position: absolute; left: 0; text-align: right; font-size: 12px; color: #6b6b6b; }
.ev { position: absolute; border-radius: 5px; color: #000; display: flex; flex-direction: column; align-items: center;
  justify-content: center; text-align: center; line-height: 1.15; }
.ev .stolpe { position: absolute; left: 4px; top: 3px; bottom: 3px; width: 3px; border-radius: 2px; }
.ev .tid { font-size: 11px; font-weight: 600; white-space: nowrap; }
.ev .nr { font-size: 15px; font-weight: 600; }
""" % bredde
    return side_v1("Blokk", css, "".join(d))


def side_v1(tittel, css, innhold):
    return ('<!DOCTYPE html><html lang="nb"><head><meta charset="utf-8"><title>%s</title><style>%s</style></head>'
            '<body><div id="ramme">%s</div><script>var r=document.getElementById("ramme").getBoundingClientRect();'
            'document.title=Math.ceil(r.width)+"x"+Math.ceil(r.height);</script></body></html>' % (tittel, css, innhold))


# =====================================================================================
# Figurene: filnavn (uten .png) og funksjonen som tegner
# =====================================================================================
FIGURER = [
    ("ovingsskolen_fag_klassefag", fig_gd_fag_klassefag),                 # Grunnlagsdata > Fag
    ("ovingsskolen_fag_dialog", fig_gd_fag_dialog),                       # oppgave 2
    ("ovingsskolen_klasse_dialog", fig_gd_klasse_dialog),                 # oppgave 3
    ("ovingsskolen_grupper_oversikt", fig_gd_grupper_oversikt),           # oppgave 4
    ("ovingsskolen_timer", fig_timer),                                    # oppgave 5
    ("ovingsskolen_blokk", fig_blokk),                                    # oppgave 6
    ("ovingsskolen_grupper", fig_timeplanlegging_grupper),                # oppgave 7
    ("ovingsskolen_grupper_valgt", fig_timeplanlegging_grupper_valgt),
    ("ovingsskolen_klasser", fig_timeplanlegging_klasser),                # oppgave 8
    ("ovingsskolen_klasser_laerer", fig_timeplanlegging_klasser_laerer),
    ("ovingsskolen_klasser_kopier", fig_timeplanlegging_klasser_kopier),  # oppgave 10
    ("ovingsskolen_kopiering", fig_timeplanlegging_kopiering),            # oppgave 11
    ("ovingsskolen_fag_komponenter", fig_gd_fag_komponenter),             # del 3
    ("ovingsskolen_bytte_kollisjon", fig_tf_klassefag_bytte_kollisjon),
    ("ovingsskolen_reserver", fig_timeplanlegging_reserver),
    ("ovingsskolen_vikarer", fig_timeplanlegging_vikarer),                # oppgave 12
    ("ovingsskolen_uketimer", fig_tf_klassefag_uketimer),                 # oppgave 13
    ("ovingsskolen_matrise", fig_timeplanlegging_matrise),                # oppgave 14
]

if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    kontroller_scenario()
    utmappe = sys.argv[1]
    os.makedirs(utmappe, exist_ok=True)
    ukjent = [n for n in sys.argv[2:] if n not in dict(FIGURER)]
    if ukjent:
        raise SystemExit("Ukjent figur: %s\nFigurene heter: %s" % (", ".join(ukjent), ", ".join(n for n, _ in FIGURER)))
    arbeid = tempfile.mkdtemp(prefix="lag_figurer_")
    try:
        for filnavn, tegn in FIGURER:
            if len(sys.argv) == 2 or filnavn in sys.argv[2:]:
                ta_bilde(tegn(), filnavn, utmappe, arbeid)
    finally:
        if os.environ.get("BEHOLD_HTML"):
            print("HTML-filene ligger i " + arbeid)
        else:
            shutil.rmtree(arbeid, ignore_errors=True)
