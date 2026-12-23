#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tegner skjermbildene av Timeplan > Klasser og Timeplan > Grupper til emnesiden
«Timeplanlegging i iSkole» (iskole/docs/timeplanlegging.md), med årstimer-chipene.

Bygger på lag_figurer.py fra kursheftene om timeplanlegging, som må ligge i samme mappe
sammen med lag_figurer_ikoner.json. Skolen er den samme oppdiktede (Mønsterskolen, skoleåret
2027-28, klassene ST1A og ST1B), og byggeklossene er de samme. Nytt her:

  * chipen «timeplanlagt / timer i faget t» på fag- og lærerradene (klokketimer i skoleåret),
    med reglene fra iskole_timeplan src/ts/common/aarstimer.js: grå under målet, lys grønn når
    målet er nådd, lys oransje når det er timeplanlagt mer enn 5 % over
  * to tilstander: starten av arbeidet (uke 33, bare den uken er lagt) og en uke i november
    (uke 45, timeplanen er kopiert ut skoleåret)
  * naturfag i ST1A har to lærere, så figurene viser at lærerne måles mot sin del av fagets timer

Tallene for hele skoleåret regnes ut fra skoleruten i lag_figurer.py. Hvilke ukedager som er
skoledager i de korte ukene, står i DELUKER (utledet av helligdagene, ikke lest fra skolen).

Bruk:  python3 lag_figurer_dokumentasjon.py <utmappe> [figurnavn ...]
"""
import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lag_figurer as B  # noqa: E402

# =====================================================================================
# Scenario i tillegg til kursheftenes
# =====================================================================================
UKE_START = B.UKE1          # 2027-33: skoleårets første uke, timeplanen legges
UKE_HOST = "2027-45"        # 08.11–12.11: timeplanen er kopiert ut skoleåret
# Skoledagene i ukene som ikke har fem (0 = mandag): jul, nyttår, påske, 1. og 17. mai,
# Kristi himmelfartsdag, 2. pinsedag og skoleslutt tirsdag 20.06.2028
DELUKER = {"2027-51": [0], "2028-01": [1, 2, 3, 4], "2028-15": [0], "2028-16": [3, 4], "2028-18": [1, 2, 3, 4],
           "2028-20": [0, 1, 3, 4], "2028-21": [0, 1, 2, 4], "2028-23": [1, 2, 3, 4], "2028-25": [0, 1]}
# Naturfag i ST1A: Eirik Fjeldstad har fire av de fem uketimene, Gudrun Haugland fredagstimen
NAT_FREDAG = (4, 2)
DELT_FAG = {("ST1A", "NAT"): [("EIFJ", 4), ("GUHA", 1)]}
# Avvik fra «uken kopiert til alle uker», i enkelttimer: kroppsøving i ST1A har fått to ekstra timer
# (en aktivitetsdag), og tysk har mistet fire timer, to av dem i uke 45
EKSTRA_KLASSEFAG = {("ST1A", "KRØ"): 2}
EKSTRA_GRUPPEFAG = {"TY1": -4}
TY1_UKE_HOST = B.BLOKKTID[2][:2]     # torsdagstimene mangler i uke 45
OMFANG = {f[0]: f[5] for f in B.KLASSEFAG + B.GRUPPEFAG}
OVER_PROSENT = 5


def skoledager_per_ukedag():
    antall = [0] * 5
    for uke, dager in B.SKOLEDAGER.items():
        ukedager = range(5) if dager == 5 else DELUKER[uke]
        assert len(ukedager) == dager, uke
        for d in ukedager:
            antall[d] += 1
    return antall


UKEDAGER = skoledager_per_ukedag()


def timelengde(time):
    fra, til = B.TIMER[time - 1]
    return B.minutter(til) - B.minutter(fra)


def klokketimer(tider, hele_aaret, ekstra=0):
    """Klokketimer for timene (dag, time): bare denne uken, eller kopiert til alle skoleårets uker."""
    if hele_aaret:
        minutt = sum(UKEDAGER[d] * timelengde(t) for d, t in tider) + ekstra * timelengde(1)
    else:
        minutt = sum(timelengde(t) for _, t in tider)
    return round(minutt / 60.0, 2)


def fagtider(klasse, fag):
    return sorted(t for t, f in B.PLAN[klasse].items() if f == fag)


def laerere(klasse, fag):
    """Lærerne i klassefaget: [(kortnavn, timene i uken, del av fagets timer)]."""
    tider = fagtider(klasse, fag)
    delt = DELT_FAG.get((klasse, fag))
    if not delt:
        return [(B.KLASSELAERER[klasse][fag], tider, 1.0)]
    (hoved, n1), (annen, n2) = delt
    return [(hoved, [t for t in tider if t != NAT_FREDAG], n1 / float(n1 + n2)),
            (annen, [NAT_FREDAG], n2 / float(n1 + n2))]


def kontroller():
    B.kontroller_scenario()
    assert sum(UKEDAGER) == sum(B.SKOLEDAGER.values())
    for (klasse, fag), delt in DELT_FAG.items():
        assert NAT_FREDAG in fagtider(klasse, fag)
        annen = delt[1][0]
        assert all((d, t) != NAT_FREDAG for d, t, *_ in B.laerertimer(annen)), "læreren er opptatt"


# =====================================================================================
# Chipen (common/aarstimer.js)
# =====================================================================================
def tall(v):
    """Hele tall uten desimaler (140), ellers to desimaler (117,50)."""
    h = int(round(v * 100))
    return "%d" % (h // 100) if h % 100 == 0 else ("%.2f" % (h / 100.0)).replace(".", ",")


def status(lagt, maal):
    l, m = int(round(lagt * 100)), int(round(maal * 100))
    if m <= 0:
        return ""
    if l * 100 > m * (100 + OVER_PROSENT):
        return "over"
    return "ok" if l >= m else ""


def chip(lagt, maal):
    st = status(lagt, maal)
    return ('<span class="aarchip%s">%s / %s t</span>'
            % (" " + st if st else "", tall(lagt), tall(maal) if maal > 0 else "–"))


CHIP_CSS = """
.aarchip { font-size: 13px; font-weight: 400; line-height: 1.35; background: rgba(0,0,0,.05); border: 1px solid #d9d9d6;
  color: #6b7280; border-radius: 9px; padding: 1px 8px; white-space: nowrap; flex: 0 0 auto; font-variant-numeric: tabular-nums; }
.aarchip.ok { background: #f1f8f3; border-color: #c9e5d1; color: #4a7c59; }
.aarchip.over { background: #fcf5ed; border-color: #efd6bb; color: #a3622f; }
.lrad > span:first-of-type { overflow: hidden; text-overflow: ellipsis; }
.lrad .rik i.farlig { background: rgba(185,28,28,.08); }
.mx .aarchip { font-size: 11.5px; padding: 0 6px; margin-top: 2px; }
.mx .lbl.valgt .l1 { gap: 9px; }
.mx .lbl.valgt .aarchip { margin-top: 0; }
.mx .hd2 { font-size: 9.5px; padding-left: 3px; }
"""

# =====================================================================================
# Timeplan > Klasser
# =====================================================================================
LISTE_B = 428      # faglisten er 380 px i appen; figurene har 12,5 % større skrift


def kl_liste(klasse, planlagt, valgt=None, hele_aaret=False):
    """Faglisten med chip og teller. valgt: ('fag', kortnavn) eller ('laerer', fagets kortnavn, lærerens kortnavn)."""
    d = ['<div class="liste" style="width:%gpx">' % LISTE_B]
    for kort, _, timer, *_ in B.KLASSEFAG:
        er_lagt = kort in planlagt
        ekstra = EKSTRA_KLASSEFAG.get((klasse, kort), 0) if hele_aaret else 0
        aar = klokketimer(fagtider(klasse, kort) if er_lagt else [], hele_aaret, ekstra)
        er_valgt = valgt == ("fag", kort)
        ikoner = ""
        if er_valgt:
            ikoner = '<span class="rik">%s</span>' % "".join('<i>%s</i>' % B.ik(i, 13, "#374151")
                                                           for i in ("sliders", "door-open", "users", "copy"))
        d.append('<div class="lrad fag%s"><span>%s</span>%s%s%s</div>'
                 % (" valgt" if er_valgt else "", kort, chip(aar, OMFANG[kort]), B.teller(timer if er_lagt else 0, timer), ikoner))
        for lkort, ltider, andel in laerere(klasse, kort):
            laar = klokketimer(ltider if er_lagt else [], hele_aaret, ekstra if andel == 1 else 0)
            l_valgt = valgt == ("laerer", kort, lkort)
            ikoner = ""
            if l_valgt:
                ikoner = ('<span class="rik"><i>%s</i><i>%s</i><i class="farlig">%s</i></span>'
                          % (B.ik("sliders", 13, "#374151"), B.ik("user-plus", 13, "#374151"), B.ik("user-minus", 13, "#b91c1c")))
            d.append('<div class="lrad laerer%s">%s<span>%s</span>%s%s%s</div>'
                     % (" valgt" if l_valgt else "", B.I_UNDER, B.navn(lkort), chip(laar, OMFANG[kort] * andel),
                        B.teller(len(ltider) if er_lagt else 0, len(ltider)), ikoner))
    d.append('</div>')
    return "".join(d)


def kl_hendelser(klasse, planlagt, valgt_fag=None, laerer=None):
    """Som i kursheftene, men med riktig lærer på timen i fag med to lærere."""
    ut = []
    for dag, fra, til, farge, l1, l2, kl in B.klasse_hendelser(klasse, planlagt, valgt_fag, laerer):
        fag = l1.split(" ")[0]
        for lkort, ltider, _ in laerere(klasse, fag) if fag in planlagt else []:
            if any(d == dag and B.TIMER[t - 1][0] == fra for d, t in ltider):
                l2 = "%s %s" % (l2.rsplit(" ", 1)[0], lkort)
        ut.append((dag, fra, til, farge, l1, l2, kl))
    return ut


def kl_topp(klasse, planlagt, aruke):
    antall = sum(B.UKETIMER[f] for f in planlagt)
    return "".join([
        '<div class="tlinje">',
        B.velger(klasse, 158, hoyde=52, klasse="stor"), B.velger(B.KLASSEROM.get(klasse) or "&nbsp;", 192, hoyde=52, klasse="stor"),
        '<span class="tikon">%s</span><span class="tikon">%s</span><span class="tikon">%s</span>'
        % (B.ik("rotate", 25), B.ik("copy", 25), B.ik("trash-can", 25)),
        '<span class="tknapp">%sViser lærere uten timer</span>' % B.ik("eye", 21, "#161513"),
        '<span class="status">%d fag · %d planlagte timer</span>' % (len(B.KLASSEFAG), antall),
        B.ukevelger(aruke), '</div>', B.legende(*B.KL_LEGENDE)])


KL_CSS = B.KL_CSS + CHIP_CSS + ".velger.stor { font-size: 18px; }"


def fig_klasser():
    """Starten av arbeidet: NOR, ENG og NAT er lagt i ST1A i uke 33, og NOR er valgt. Chipene viser bare denne uken."""
    klasse, planlagt, pph = "ST1A", ["NOR", "ENG", "NAT"], 84
    d = [kl_topp(klasse, planlagt, UKE_START),
         '<div class="valgtrad"><span class="valgtchip">Valgt: NOR</span>%s<span class="lukk">%s</span></div>'
         % (B.handlinger(("sliders", "Juster timetall"), ("door-open", "Bytt rom"), ("users", "Legg til lærer"), ("copy", "Kopier"),
                         ("trash-can", "Tøm uke", True)), B.i_kryss(18, "#1d4ed8")),
         '<div class="kl2">', kl_liste(klasse, planlagt, ("fag", "NOR")),
         B.ukekalender(UKE_START, 1500 - LISTE_B, 8 * 60, 15 * 60, pph, kl_hendelser(klasse, planlagt, "NOR"), tidkol=84),
         '</div>']
    return B.side("Klasser", KL_CSS, "".join(d), 1500)


def fig_klasser_laerer():
    """ST1A er ferdig, ST1B er tom, og engelsklæreren er valgt: timene læreren har i ST1A, er sperret."""
    klasse, fag = "ST1B", "ENG"
    laerer, pph = B.KLASSELAERER[klasse][fag], 64
    ovre = 56 + 10 + 7 * pph + 2
    egne = []
    for dag, time, tekst, rom, _ in B.laerertimer(laerer):
        if tekst.startswith("ST1A"):
            fra, til = B.TIMER[time - 1]
            egne.append((dag, fra, til, "#FFC0CB", "%s @ %s" % (tekst, rom), B.tid(time, " - "), ""))
    d = [kl_topp(klasse, [], UKE_START),
         '<div class="valgtrad"><span class="valgtchip">Valgt: %s</span>%s<span class="lukk">%s</span></div>'
         % (B.navn(laerer), B.handlinger(("user-plus", "Legg på fagets timer"), ("sliders", "Juster timetall"),
                                         ("user-minus", "Fjern", True)), B.i_kryss(18, "#1d4ed8")),
         '<div class="kl2" style="height:%gpx;overflow:hidden">' % ovre, kl_liste(klasse, [], ("laerer", fag, laerer)),
         B.ukekalender(UKE_START, 1500 - LISTE_B, 8 * 60, 15 * 60, pph, kl_hendelser(klasse, [], laerer=laerer), tidkol=84),
         '</div>',
         '<div class="lkal"><div class="lkalrad">%sVis timeplanen for disse ansatte%s<small><i class="chip" '
         'style="background:#FFC0CB"></i>%s</small></div>'
         % (B.ik("chevron-down", 13), B.velger("Velg ansatte …", 508, hoyde=52), B.navn(laerer)),
         B.ukekalender(UKE_START, 1500, 10 * 60, 14 * 60, 60, egne, tidkol=84, hoyde=10 + 4 * 60 + 2),
         '</div>']
    return B.side("Klasser, valgt lærer", KL_CSS, "".join(d), 1500)


# =====================================================================================
# Faglisten med forklaring (årstimer-chipene)
# =====================================================================================
AAR_CSS = KL_CSS + """
.aar { position: relative; }
.aar .liste { border: 1px solid #d9d9d6; border-bottom: none; }
.aar .merk { position: absolute; font-size: 16px; line-height: 1.3; color: #374151; display: flex; align-items: center; }
.aar .merk b.ok { color: #4a7c59; } .aar .merk b.over { color: #a3622f; } .aar .merk b.graa { color: #6b7280; }
.aar .strek { position: absolute; height: 1px; background: #9ca3af; }
.aar .strek::before { content: ""; position: absolute; left: -3px; top: -3px; width: 7px; height: 7px; border-radius: 50%; background: #9ca3af; }
.aar .klamme { position: absolute; width: 9px; border: 1px solid #9ca3af; border-left: none; border-radius: 0 4px 4px 0; }
"""


def fig_aarstimer():
    """Faglisten for ST1A i november, når timeplanen er kopiert ut skoleåret, med forklaring til chipene."""
    klasse, radh, kant = "ST1A", 47, 1
    alle = [f[0] for f in B.KLASSEFAG]
    rad = {}            # ('fag', kortnavn) / ('laerer', kortnavn, nr) -> radnummer
    n = 0
    for kort in alle:
        rad[("fag", kort)] = n
        n += 1
        for i, _ in enumerate(laerere(klasse, kort)):
            rad[("laerer", kort, i)] = n
            n += 1
    x0, tekst_x, tekst_b = LISTE_B + 2 * kant, LISTE_B + 52, 420

    def midt(nokkel):
        return kant + rad[nokkel] * radh + radh / 2.0

    def merknad(nokkel, html, til=None):
        """Forklaring til en rad, eller til radene nokkel–til med klamme."""
        if til is None:
            y = midt(nokkel)
            return ('<div class="strek" style="left:%gpx;top:%gpx;width:%gpx"></div>'
                    '<div class="merk" style="left:%gpx;top:%gpx;width:%gpx;height:%gpx">%s</div>'
                    % (x0 + 6, y, 34, tekst_x, y - radh / 2.0, tekst_b, radh, "<span>%s</span>" % html))
        y1, y2 = midt(nokkel), midt(til)
        return ('<div class="klamme" style="left:%gpx;top:%gpx;height:%gpx"></div>'
                '<div class="strek" style="left:%gpx;top:%gpx;width:%gpx"></div>'
                '<div class="merk" style="left:%gpx;top:%gpx;width:%gpx;height:%gpx">%s</div>'
                % (x0 + 6, y1 - 9, y2 - y1 + 18, x0 + 19, (y1 + y2) / 2.0, 21, tekst_x, (y1 + y2) / 2.0 - radh / 2.0,
                   tekst_b, radh, "<span>%s</span>" % html))

    def lagt(kort):
        return tall(klokketimer(fagtider(klasse, kort), True, EKSTRA_KLASSEFAG.get((klasse, kort), 0)))

    nat = laerere(klasse, "NAT")
    d = ['<div class="aar" style="width:%gpx">' % (tekst_x + tekst_b + 14),
         kl_liste(klasse, alle, hele_aaret=True),
         merknad(("fag", "ENG"), '<b class="ok">Grønn:</b> faget har fått timene sine. %s klokketimer er timeplanlagt '
                                 'i skoleåret, og faget skal ha %d.' % (lagt("ENG"), OMFANG["ENG"])),
         merknad(("fag", "GEO"), '<b class="graa">Grå:</b> ennå under. %s av %d klokketimer er timeplanlagt.'
                                 % (lagt("GEO"), OMFANG["GEO"])),
         merknad(("fag", "KRØ"), '<b class="over">Oransje:</b> mer enn 5 %% over. %s klokketimer er timeplanlagt, '
                                 'og faget skal ha %d.' % (lagt("KRØ"), OMFANG["KRØ"])),
         merknad(("laerer", "NAT", 0), 'Lærerne måles mot sin del av fagets %d timer: %s har %s, og %s har %s.'
                 % (OMFANG["NAT"], B.LAERERE[nat[0][0]][0], tall(OMFANG["NAT"] * nat[0][2]),
                    B.LAERERE[nat[1][0]][0], tall(OMFANG["NAT"] * nat[1][2])), til=("laerer", "NAT", 1)),
         merknad(("fag", "SAK"), 'Telleren til høyre gjelder den valgte uken: %d av %d uketimer er lagt.'
                                 % (B.UKETIMER["SAK"], B.UKETIMER["SAK"])),
         '</div>']
    return B.side("Årstimer", AAR_CSS, "".join(d), tekst_x + tekst_b + 14)


# =====================================================================================
# Timeplan > Grupper
# =====================================================================================
GR_CSS = B.GR_CSS + CHIP_CSS
GR_VENSTRE = 384    # ressurskolonnen er 19em (ca. 337 px) i appen


def gr_matrise(aruke, rader, venstre=GR_VENSTRE, radh=62):
    """Ukematrisen. rader: (type 'fag'|'laerer', navn, chip, lagt, av, [(dag, time, slag)], valgt)."""
    dagb = (1500 - venstre) / 5.0
    timeb = dagb * 60.0 / (B.GR_SLUTT - B.GR_START)
    d = ['<div class="mx" style="width:1500px;height:%gpx">' % (64 + radh * len(rader))]
    for i, dato in enumerate(B.ukedatoer(aruke)):
        x = venstre + i * dagb
        d.append('<div class="hd1" style="left:%gpx;width:%gpx">%s. %d. %s. %d</div>'
                 % (x, dagb, B.DAGKORT[i], dato.day, B.MND[dato.month - 1], dato.year))
        for t in range(B.GR_START, B.GR_SLUTT, 60):
            d.append('<div class="hd2%s" style="left:%.2fpx;width:%.2fpx">%02d:00</div>'
                     % (" dag" if t == B.GR_START else "", x + (t - B.GR_START) / 60.0 * timeb, timeb, t // 60))
    for n, (slag, navn_, chip_, lagt, av, hendelser, valgt) in enumerate(rader):
        d.append('<div class="rad %s" style="top:%gpx;height:%gpx">' % (slag, 64 + n * radh, radh))
        for dag, time, hva in hendelser:
            fra, til = B.TIMER[time - 1]
            x = venstre + dag * dagb + (B.minutter(fra) - B.GR_START) / 60.0 * timeb
            b = (B.minutter(til) - B.minutter(fra)) / 60.0 * timeb
            d.append('<div class="e %s" style="left:%.2fpx;top:%gpx;width:%.2fpx;height:%gpx">%s</div>'
                     % (hva, x, 11, b - 2, radh - 24, "+" if hva == "ledig" else ""))
        tl = B.teller(lagt, av)
        if valgt:
            ikoner = "".join(B.ik(i, 12, "#b91c1c" if i == "trash-can" else "#1f2937")
                             for i in ("table-cells", "copy", "sliders", "door-open", "table-columns", "trash-can"))
            d.append('<div class="lbl valgt" style="width:%gpx"><div class="l1"><b>%s</b>%s%s</div><div class="l2">%s</div></div>'
                     % (venstre, navn_, chip_, tl, ikoner))
        elif slag == "fag":
            d.append('<div class="lbl" style="width:%gpx">%s<b class="navn">%s</b>%s%s</div>'
                     % (venstre, B.ik("chevron-down", 14, "#161513", "margin-top:3px"), navn_, chip_, tl))
        else:
            d.append('<div class="lbl" style="width:%gpx">%s<span class="navn">%s</span>%s%s</div>'
                     % (venstre, B.I_UNDER, navn_, chip_, tl))
        d.append('</div>')
    for i in range(5):
        x = venstre + i * dagb
        d.append('<div class="vl dag" style="left:%gpx"></div>' % x)
        for t in range(B.GR_START + 60, B.GR_SLUTT, 60):
            d.append('<div class="vl" style="left:%.2fpx"></div>' % (x + (t - B.GR_START) / 60.0 * timeb))
    d.append('</div>')
    return "".join(d)


def gr_rader(lagt, valgt=None, ledig=None, hele_aaret=False, klassefag=False):
    """lagt: {fag: [(dag, time)]} for uken. hele_aaret: chipene viser blokkens tider kopiert ut skoleåret.
    klassefag: elevenes klassefag vises dempet på faglinjene (klassenes timeplan er lagt)."""
    klassetimer = sorted({t for plan in B.PLAN.values() for t in plan}) if klassefag else []
    rader = []
    for kort, _, timer, _, _, _, _, blokk in B.GRUPPEFAG:
        egne = [(d, t, "laerer") for d, t in lagt.get(kort, [])]
        andre = [(d, t, "gruppe") for f in B.GRUPPEFAG if f[7] != blokk for d, t in lagt.get(f[0], [])]
        hendelser = [(d, t, "klassefag") for d, t in klassetimer] + sorted(set(andre)) + egne
        if kort == valgt and ledig:
            opptatt = {(d, t) for d, t, _ in hendelser}
            hendelser += [(d, t, "ledig") for d in range(5) for t in range(1, 8) if (d, t) not in opptatt]
        if hele_aaret:
            aar = klokketimer(B.BLOKKTID[blokk], True, EKSTRA_GRUPPEFAG.get(kort, 0))
        else:
            aar = klokketimer(lagt.get(kort, []), False)
        c = chip(aar, OMFANG[kort])
        rader.append(("fag", "ST1: %s 1" % kort, c, len(egne), timer, hendelser, kort == valgt))
        rader.append(("laerer", B.navn(B.GRUPPELAERER[kort]), c, len(egne), timer, egne, False))
    return rader


def fig_grupper():
    """En uke i november: timeplanen er kopiert ut skoleåret, og tysk mangler to timer denne uken."""
    lagt = {"M1P": B.BLOKKTID[1], "M1T": B.BLOKKTID[1], "SP1": B.BLOKKTID[2], "TY1": TY1_UKE_HOST}
    rader = gr_rader(lagt, hele_aaret=True, klassefag=True)
    antall = sum(len(v) for v in lagt.values())
    uferdig = sum(1 for r in rader if r[0] == "fag" and r[3] < r[4])
    d = ['<div class="tlinje">',
         '<span class="tknapp">%sAnnen undervisning</span>' % B.ik("eye", 21, "#161513"),
         '<span class="sok">Søk fag/lærer …</span>',
         '<span class="ikkeferdig">Kun ikke ferdig <i>%d</i></span>' % uferdig,
         '<span class="tikon">%s</span><span class="tikon">%s</span><span class="tikon">%s</span><span class="tikon">%s</span>'
         '<span class="tikon">%s</span>' % (B.ik("rotate", 24), B.ik("copy", 24), B.ik("magnifying-glass-minus", 24, "#a8a8a8"),
                                            B.ik("magnifying-glass-plus", 24), B.ik("calendar-day", 24)),
         '<span class="status">%d fag · %d planlagte timer</span>' % (len(B.GRUPPEFAG), antall),
         B.ukevelger(UKE_HOST), '</div>',
         B.legende(*B.GR_LEGENDE),
         '<div class="hint">%sVelg et fag eller en lærer i listen for å planlegge</div>' % B.ik("hand-pointer", 15, "#94a3b8"),
         gr_matrise(UKE_HOST, rader)]
    return B.side("Grupper", GR_CSS, "".join(d), 1500)


def fig_grupper_valgt():
    """Starten av arbeidet: M1P er valgt i uke 33, og ingenting er timeplanlagt ennå."""
    rader = gr_rader({}, valgt="M1P", ledig=True)[:5]
    d = ['<div class="valgtrad">',
         '<span class="valgtchip">ST1: M1P 1<small>%s</small></span>' % B.FAGNAVN["M1P"],
         B.velger(B.GRUPPEROM["M1P"], 200, hoyde=46),
         B.handlinger(("table-cells", "Blokk"), ("copy", "Kopier uke"), ("sliders", "Juster timetall"), ("door-open", "Bytt rom"),
                      ("table-columns", "Kalender"), ("trash-can", "Tøm uke", True)),
         '<span class="lukk">%s</span></div>' % B.i_kryss(18, "#1d4ed8"),
         '<div style="height:278px;overflow:hidden">%s</div>' % gr_matrise(UKE_START, rader)]
    return B.side("Grupper, valgt fag", GR_CSS, "".join(d), 1500)


# =====================================================================================
# Figurene: filnavn (uten .png) i iskole/static/img og funksjonen som tegner
# =====================================================================================
FIGURER = [
    ("timeplanlegging_aarstimer", fig_aarstimer),
    ("timeplanlegging_grupper", fig_grupper),
    ("timeplanlegging_grupper_valgt", fig_grupper_valgt),
    ("timeplanlegging_klasser", fig_klasser),
    ("timeplanlegging_klasser_laerer", fig_klasser_laerer),
]

if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    kontroller()
    utmappe = sys.argv[1]
    os.makedirs(utmappe, exist_ok=True)
    ukjent = [n for n in sys.argv[2:] if n not in dict(FIGURER)]
    if ukjent:
        raise SystemExit("Ukjent figur: %s\nFigurene heter: %s" % (", ".join(ukjent), ", ".join(n for n, _ in FIGURER)))
    arbeid = tempfile.mkdtemp(prefix="lag_figurer_dok_")
    try:
        for filnavn, tegn in FIGURER:
            if len(sys.argv) == 2 or filnavn in sys.argv[2:]:
                B.ta_bilde(tegn(), filnavn, utmappe, arbeid)
    finally:
        if os.environ.get("BEHOLD_HTML"):
            print("HTML-filene ligger i " + arbeid)
        else:
            shutil.rmtree(arbeid, ignore_errors=True)
