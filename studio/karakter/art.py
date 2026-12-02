"""art.py — pustaka karakter & latar motion graphic (vektor SVG, flat illustration).

Karakter: person(cid, **opsi) atau preset PROFESI[nama]. viewBox 0 0 300 720, kaki di y≈700.
Kelas yang bisa dianimasikan: .bob (seluruh badan), .armL / .armR (lengan), .eyes (kedip),
.m-sad / .m-hap (ekspresi sedih / senang), .sweat (keringat), .prop (barang di tangan).
Latar: BG[nama](sx) -> SVG 1080x1920. Lantai di y≈1600.
"""
import random

SKINS = ["#E2AE88", "#D9A07A", "#C98B62", "#D49A72", "#B97C55", "#E8B48F"]


# ======================================================================
# Wajah
# ======================================================================
def face(cx, cy, glasses=False, mustache=False, mood="happy"):
    eyes = (f'<g class="eyes"><ellipse cx="{cx-22}" cy="{cy+2}" rx="7" ry="9" fill="#2B2320"/>'
            f'<ellipse cx="{cx+22}" cy="{cy+2}" rx="7" ry="9" fill="#2B2320"/>'
            f'<circle cx="{cx-20}" cy="{cy-1}" r="2.4" fill="#fff"/><circle cx="{cx+24}" cy="{cy-1}" r="2.4" fill="#fff"/></g>')
    blush = (f'<ellipse cx="{cx-36}" cy="{cy+24}" rx="11" ry="6" fill="#E8836B" opacity=".35"/>'
             f'<ellipse cx="{cx+36}" cy="{cy+24}" rx="11" ry="6" fill="#E8836B" opacity=".35"/>')
    nose = f'<path d="M{cx} {cy+8} q-6 10 2 14" stroke="#9C6646" stroke-width="4" fill="none" stroke-linecap="round" opacity=".6"/>'
    so, ho = ("1", "0") if mood == "sad" else ("0", "1")
    sad = (f'<g class="m-sad" opacity="{so}">{eyes}'
           f'<path d="M{cx-34} {cy-20} L{cx-12} {cy-26}" stroke="#3A2A22" stroke-width="5" stroke-linecap="round"/>'
           f'<path d="M{cx+34} {cy-20} L{cx+12} {cy-26}" stroke="#3A2A22" stroke-width="5" stroke-linecap="round"/>'
           f'<path d="M{cx-14} {cy+36} Q{cx} {cy+26} {cx+14} {cy+36}" stroke="#7A3B2E" stroke-width="5" fill="none" stroke-linecap="round"/>'
           f'<path class="sweat" d="M{cx+56} {cy-26} q8 14 0 20 q-8 -6 0 -20Z" fill="#7CC6E8"/></g>')
    hap = (f'<g class="m-hap" opacity="{ho}">'
           f'<g class="eyes"><path d="M{cx-30} {cy+4} Q{cx-22} {cy-8} {cx-14} {cy+4}" stroke="#2B2320" stroke-width="5" fill="none" stroke-linecap="round"/>'
           f'<path d="M{cx+14} {cy+4} Q{cx+22} {cy-8} {cx+30} {cy+4}" stroke="#2B2320" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
           f'<path d="M{cx-32} {cy-22} Q{cx-22} {cy-30} {cx-12} {cy-24}" stroke="#3A2A22" stroke-width="5" fill="none" stroke-linecap="round"/>'
           f'<path d="M{cx+12} {cy-24} Q{cx+22} {cy-30} {cx+32} {cy-22}" stroke="#3A2A22" stroke-width="5" fill="none" stroke-linecap="round"/>'
           f'<path d="M{cx-20} {cy+26} Q{cx} {cy+48} {cx+20} {cy+26} Z" fill="#7A3B2E"/>'
           f'<path d="M{cx-12} {cy+38} Q{cx} {cy+46} {cx+12} {cy+38}" fill="#E8836B"/></g>')
    gl = ""
    if glasses:
        gl = (f'<g fill="none" stroke="#2B2B2B" stroke-width="4.5"><rect x="{cx-44}" y="{cy-14}" width="38" height="30" rx="10"/>'
              f'<rect x="{cx+6}" y="{cy-14}" width="38" height="30" rx="10"/><path d="M{cx-6} {cy-2} H{cx+6}"/></g>')
    mu = ""
    if mustache:
        mu = f'<path d="M{cx-22} {cy+24} Q{cx} {cy+14} {cx+22} {cy+24} Q{cx} {cy+20} {cx-22} {cy+24}Z" fill="#2B2320"/>'
    return blush + nose + sad + hap + gl + mu


# ======================================================================
# Pakaian
# ======================================================================
TORSO = "M62 300 Q66 238 150 232 Q234 238 238 300 L230 460 Q150 476 70 460 Z"


def _batik_def(pid, base, motif):
    return (f'<defs><pattern id="{pid}" width="44" height="44" patternUnits="userSpaceOnUse">'
            f'<rect width="44" height="44" fill="{base}"/>'
            f'<path d="M22 4 L40 22 L22 40 L4 22Z" fill="none" stroke="{motif}" stroke-width="3"/>'
            f'<circle cx="22" cy="22" r="5" fill="{motif}"/><circle cx="0" cy="0" r="4" fill="{motif}"/>'
            f'<circle cx="44" cy="0" r="4" fill="{motif}"/><circle cx="0" cy="44" r="4" fill="{motif}"/><circle cx="44" cy="44" r="4" fill="{motif}"/>'
            f'</pattern></defs>')


def outfit_top(cid, kind, color, accent):
    """Mengembalikan (defs, fill_torso, detail_svg, warna_lengan)."""
    if kind == "khaki":       # seragam PNS cokelat khaki
        det = ('<path d="M150 250 V462" stroke="#9E8350" stroke-width="3"/>'
               + "".join(f'<circle cx="150" cy="{y}" r="5" fill="#7E6436"/>' for y in (300, 350, 400))
               + '<rect x="176" y="300" width="44" height="40" rx="5" fill="none" stroke="#A88850" stroke-width="3"/>'
               '<rect x="84" y="306" width="48" height="12" rx="3" fill="#1F2F4F"/>'
               '<rect x="180" y="282" width="34" height="10" rx="3" fill="#E0B23A"/>'
               '<path d="M70 262 L112 250 M230 262 L188 250" stroke="#8C7444" stroke-width="10" stroke-linecap="round"/>')
        return "", "#C9AE76", det, "#C9AE76"
    if kind == "putih":       # kemeja putih
        det = ('<path d="M124 240 L150 284 L176 240" fill="#fff" stroke="#D8DEE4" stroke-width="4"/>'
               '<path d="M150 284 V462" stroke="#D8DEE4" stroke-width="3"/>'
               + "".join(f'<circle cx="150" cy="{y}" r="4" fill="#C6CDD4"/>' for y in (320, 370, 420))
               + '<rect x="176" y="300" width="40" height="36" rx="4" fill="none" stroke="#D8DEE4" stroke-width="3"/>'
               '<rect x="88" y="306" width="44" height="11" rx="3" fill="#1F2F4F"/>')
        return "", "#F7F9FB", det, "#F7F9FB"
    if kind == "batik":
        pid = f"bt_{cid}"
        det = (f'<path d="M124 240 L150 280 L176 240" fill="none" stroke="{accent}" stroke-width="6"/>'
               f'<path d="M150 280 V462" stroke="{accent}" stroke-width="3" opacity=".6"/>')
        return _batik_def(pid, color, accent), f"url(#{pid})", det, f"url(#{pid})"
    if kind == "scrub":       # baju jaga nakes
        det = (f'<path d="M118 244 L150 300 L182 244" fill="none" stroke="{accent}" stroke-width="7"/>'
               f'<rect x="164" y="330" width="44" height="40" rx="6" fill="{accent}"/>'
               '<rect x="172" y="322" width="5" height="22" fill="#3D6FB6"/><rect x="184" y="322" width="5" height="20" fill="#E0533D"/>'
               '<rect x="92" y="318" width="46" height="12" rx="3" fill="#fff"/>')
        return "", color, det, color
    if kind == "jas":         # jas putih (dokter/apoteker) di atas baju warna
        det = (f'<path d="M126 240 L150 290 L174 240" fill="{color}"/>'
               '<path d="M58 300 Q62 240 128 236 L150 300 L128 560 L64 556 Z" fill="#FFFFFF"/>'
               '<path d="M242 300 Q238 240 172 236 L150 300 L172 560 L236 556 Z" fill="#FFFFFF"/>'
               '<path d="M150 300 L128 560 M150 300 L172 560" stroke="#DCE3E8" stroke-width="4"/>'
               '<rect x="186" y="330" width="40" height="44" rx="5" fill="none" stroke="#DCE3E8" stroke-width="3"/>'
               '<rect x="194" y="322" width="5" height="22" fill="#3D6FB6"/>'
               '<rect x="80" y="320" width="44" height="12" rx="3" fill="#2E9C8A"/>')
        return "", color, det, "#FFFFFF"
    if kind == "blazer":
        det = (f'<path d="M126 240 L150 300 L174 240" fill="#fff"/>'
               f'<path d="M58 300 Q62 240 128 236 L150 310 L136 462 L68 460 Z" fill="{color}"/>'
               f'<path d="M242 300 Q238 240 172 236 L150 310 L164 462 L232 460 Z" fill="{color}"/>'
               f'<circle cx="150" cy="380" r="6" fill="{accent}"/>')
        return "", "#FFFFFF", det, color
    raise ValueError(kind)


# ======================================================================
# Karakter
# ======================================================================
def person(cid, gender="f", top="khaki", top_color="#C9AE76", top_accent="#8C6D3A",
           bottom="#5E4A2E", skirt=True, hijab="#1F3A6B", hair="#1E1A18", hair_style=1,
           skin="#D9A07A", glasses=False, mustache=False, steth=False, cap=False,
           prop=None, prop_color="#E0533D", shoes="#2B2320", mood="happy", lanyard=None):
    """Satu karakter SVG. prop: None|map|clipboard|tablet|kalkulator|kotak_obat|dokumen."""
    cx, cy = 150, 141
    P = []
    defs, tfill, tdet, sleeve = outfit_top(cid, top, top_color, top_accent)
    P.append('<ellipse cx="150" cy="702" rx="110" ry="16" fill="#000" opacity=".12"/>')
    # --- kaki / rok ---
    if gender == "f" and skirt:
        P.append(f'<path d="M80 430 L220 430 L242 690 L58 690 Z" fill="{bottom}"/>'
                 f'<path d="M150 440 V688" stroke="#000" stroke-opacity=".12" stroke-width="3"/>')
        P.append(f'<ellipse cx="108" cy="694" rx="34" ry="12" fill="{shoes}"/><ellipse cx="192" cy="694" rx="34" ry="12" fill="{shoes}"/>')
    else:
        P.append(f'<rect x="86" y="430" width="60" height="252" rx="16" fill="{bottom}"/>'
                 f'<rect x="154" y="430" width="60" height="252" rx="16" fill="{bottom}"/>')
        P.append(f'<ellipse cx="114" cy="692" rx="38" ry="13" fill="{shoes}"/><ellipse cx="186" cy="692" rx="38" ry="13" fill="{shoes}"/>')
    # --- leher (pria / tanpa hijab) ---
    if gender == "m" or not hijab:
        P.append(f'<rect x="128" y="190" width="44" height="60" fill="{skin}"/>')
    # --- badan ---
    P.append(f'<path d="{TORSO}" fill="{tfill}"/>')
    P.append(tdet)
    if lanyard:
        P.append(f'<path d="M118 246 L150 330 L182 246" fill="none" stroke="{lanyard}" stroke-width="6"/>'
                 f'<rect x="132" y="326" width="36" height="48" rx="5" fill="#fff" stroke="{lanyard}" stroke-width="3"/>'
                 f'<rect x="139" y="334" width="22" height="14" rx="2" fill="{lanyard}" opacity=".6"/>')
    if steth:
        P.append('<path d="M112 262 C96 330 110 380 140 390 C170 380 186 330 170 262" stroke="#3C4A55" stroke-width="6" fill="none"/>'
                 '<circle cx="140" cy="396" r="12" fill="#9AA6AF" stroke="#3C4A55" stroke-width="4"/>')
    # --- kepala ---
    if gender == "f" and hijab:
        dark = _shade(hijab, -0.18)
        P.append(f'<path d="M150 46 C82 46 70 116 74 176 C70 226 86 268 150 296 C214 268 230 226 226 176 C230 116 218 46 150 46 Z" fill="{hijab}"/>'
                 f'<path d="M150 296 C110 284 90 256 84 228 C110 256 190 256 216 228 C210 256 190 284 150 296Z" fill="{dark}"/>')
        P.append(f'<ellipse cx="{cx}" cy="{cy+6}" rx="58" ry="66" fill="{skin}"/>')
        P.append(f'<path d="M92 106 C100 66 200 66 208 106 C190 90 110 90 92 106 Z" fill="{dark}"/>')
    else:
        P.append(f'<ellipse cx="{cx-58}" cy="{cy+10}" rx="12" ry="18" fill="{skin}"/><ellipse cx="{cx+58}" cy="{cy+10}" rx="12" ry="18" fill="{skin}"/>')
        P.append(f'<ellipse cx="{cx}" cy="{cy+6}" rx="58" ry="68" fill="{skin}"/>')
        if gender == "f":   # rambut dicepol
            P.append(f'<circle cx="150" cy="62" r="34" fill="{hair}"/>'
                     f'<path d="M90 130 C80 70 120 52 150 54 C186 52 222 72 210 130 C200 100 180 92 150 94 C120 94 100 104 90 130Z" fill="{hair}"/>')
        elif hair_style == 1:
            P.append(f'<path d="M90 120 C84 60 120 50 150 52 C190 50 220 70 212 122 C206 96 190 86 160 90 C130 94 110 86 90 120Z" fill="{hair}"/>')
        elif hair_style == 2:
            P.append(f'<path d="M92 118 C86 70 116 48 152 50 C196 52 216 78 208 118 C200 98 196 92 186 86 C160 100 120 96 104 88 C98 96 94 104 92 118Z" fill="{hair}"/>')
        else:  # rambut tipis/beruban (senior)
            P.append(f'<path d="M92 124 C88 84 110 62 150 60 C190 62 212 84 208 124 C200 104 196 96 186 92 C176 80 124 80 114 92 C104 96 100 104 92 124Z" fill="{hair}"/>')
    if cap:   # topi perawat
        P.append('<path d="M112 70 L188 70 L178 46 L122 46 Z" fill="#fff" stroke="#D8DEE4" stroke-width="3"/>'
                 '<path d="M144 52 h12 v6 h6 v8 h-6 v6 h-12 v-6 h-6 v-8 h6z" fill="#E0533D"/>')
    # --- lengan ---
    P.append(f'<g class="armL"><path d="M66 290 Q40 360 48 440" stroke="{sleeve}" stroke-width="44" stroke-linecap="round" fill="none"/>'
             f'<circle cx="50" cy="452" r="22" fill="{skin}"/></g>')
    P.append(f'<g class="armR"><path d="M234 290 Q260 360 252 440" stroke="{sleeve}" stroke-width="44" stroke-linecap="round" fill="none"/>'
             f'<circle cx="250" cy="452" r="22" fill="{skin}"/>{_prop(prop, prop_color)}</g>')
    P.append(face(cx, cy + 6, glasses, mustache, mood))
    return (f'<svg id="{cid}" class="chr" viewBox="0 0 300 720" width="300" height="720" overflow="visible">{defs}'
            f'<g class="bob">{"".join(P)}</g></svg>')


def _prop(kind, c):
    if not kind:
        return ""
    if kind == "map":
        return (f'<g class="prop"><rect x="214" y="372" width="74" height="96" rx="6" fill="{c}" transform="rotate(-8 250 420)"/>'
                f'<rect x="222" y="382" width="58" height="76" rx="4" fill="#fff" opacity=".85" transform="rotate(-8 250 420)"/>'
                f'<path d="M232 400 h36 M232 414 h30 M232 428 h34" stroke="#9AA6AF" stroke-width="4" transform="rotate(-8 250 420)"/></g>')
    if kind == "clipboard":
        return ('<g class="prop"><rect x="212" y="370" width="78" height="100" rx="8" fill="#9C6F45" transform="rotate(-6 250 420)"/>'
                '<rect x="220" y="384" width="62" height="78" rx="3" fill="#fff" transform="rotate(-6 250 420)"/>'
                '<rect x="236" y="362" width="30" height="16" rx="4" fill="#5D6B73" transform="rotate(-6 250 420)"/>'
                '<path d="M228 404 l6 6 l10 -12 M228 428 l6 6 l10 -12" stroke="#2E8B57" stroke-width="4" fill="none" transform="rotate(-6 250 420)"/></g>')
    if kind == "tablet":
        return ('<g class="prop"><rect x="208" y="378" width="86" height="116" rx="10" fill="#26313A" transform="rotate(-8 250 430)"/>'
                '<rect x="216" y="388" width="70" height="96" rx="4" fill="#8FD0DF" transform="rotate(-8 250 430)"/></g>')
    if kind == "kalkulator":
        keys = "".join(f'<rect x="{224+(i%3)*18}" y="{404+(i//3)*16}" width="12" height="10" rx="2" fill="#fff"/>' for i in range(9))
        return (f'<g class="prop" transform="rotate(-8 250 430)"><rect x="214" y="376" width="70" height="96" rx="8" fill="#33414A"/>'
                f'<rect x="222" y="384" width="54" height="14" rx="2" fill="#B9E3C6"/>{keys}</g>')
    if kind == "kotak_obat":
        return ('<g class="prop"><rect x="208" y="392" width="84" height="64" rx="8" fill="#fff" stroke="#2E9C8A" stroke-width="4" transform="rotate(-6 250 424)"/>'
                '<path d="M244 408 h12 v10 h10 v12 h-10 v10 h-12 v-10 h-10 v-12 h10z" fill="#E0533D" transform="rotate(-6 250 424)"/></g>')
    if kind == "dokumen":
        return ('<g class="prop"><rect x="214" y="370" width="70" height="92" rx="4" fill="#fff" stroke="#C9D2DA" stroke-width="3" transform="rotate(-10 250 416)"/>'
                '<path d="M226 390 h44 M226 404 h38 M226 418 h44 M226 432 h30" stroke="#9AA6AF" stroke-width="4" transform="rotate(-10 250 416)"/></g>')
    return ""


def _shade(hexc, f):
    h = hexc.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    k = (lambda v: max(0, min(255, int(v * (1 + f)))))
    return f"#{k(r):02X}{k(g):02X}{k(b):02X}"


# ----------------------------------------------------------------------
# Preset profesi. Kunci = nama yang dipakai di spec ("char": "bendahara").
# Variasi baju per hari kerja ASN: khaki / putih / batik.
# ----------------------------------------------------------------------
PROFESI = {
    # ---------- Pemda: keuangan & pengadaan ----------
    "bendahara":      dict(gender="f", top="khaki", hijab="#6B3A2E", bottom="#5E4A2E", skin="#D9A07A", prop="kalkulator"),
    "bendahara_batik": dict(gender="f", top="batik", top_color="#7A2E2E", top_accent="#E3B341", hijab="#E3B341", bottom="#2B2320", skin="#D9A07A", prop="map", prop_color="#3D6FB6"),
    "pptk":           dict(gender="f", top="putih", hijab="#14915A", bottom="#1F2A33", skin="#E2AE88", prop="map", prop_color="#E3B341"),
    "ppk":            dict(gender="m", top="khaki", bottom="#5E4A2E", skin="#C98B62", hair_style=1, glasses=True, prop="dokumen"),
    "pejabat_pengadaan": dict(gender="m", top="batik", top_color="#0E4E6E", top_accent="#9CC3FF", bottom="#1F2A33", skin="#D49A72", hair_style=2, prop="tablet"),
    "verifikator":    dict(gender="f", top="putih", hijab="#3D2B6B", bottom="#1F2A33", skin="#C98B62", glasses=True, prop="clipboard"),
    "kepala_dinas":   dict(gender="m", top="khaki", bottom="#5E4A2E", skin="#D9A07A", hair="#8C8C8C", hair_style=3, glasses=True, mustache=True),
    "pengurus_barang": dict(gender="m", top="putih", bottom="#3B4A57", skin="#B97C55", hair_style=2, prop="clipboard"),
    "auditor":        dict(gender="m", top="blazer", top_color="#26324A", top_accent="#E3B341", bottom="#26324A", skin="#E2AE88", hair_style=1, glasses=True, prop="map", prop_color="#26324A", lanyard="#E3B341"),
    "staf_perencanaan": dict(gender="f", top="batik", top_color="#0F5C4A", top_accent="#F2E3B8", hijab="#F2E3B8", bottom="#2B2320", skin="#E2AE88", prop="tablet"),
    "asn_pria":       dict(gender="m", top="putih", bottom="#1F2A33", skin="#C98B62", hair_style=2),
    # ---------- Nakes: RS & Puskesmas ----------
    "perawat":        dict(gender="f", top="scrub", top_color="#2E9C8A", top_accent="#25867A", hijab="#25867A", skirt=False, bottom="#2E9C8A", shoes="#fff", skin="#D49A72", prop="clipboard"),
    "perawat_pria":   dict(gender="m", top="scrub", top_color="#3D6FB6", top_accent="#2F5C8E", bottom="#3D6FB6", shoes="#fff", skin="#C98B62", hair_style=2),
    "kepala_ruangan": dict(gender="f", top="putih", hijab="#FFFFFF", bottom="#F7F9FB", skirt=True, shoes="#fff", skin="#E2AE88", cap=True, prop="clipboard", lanyard="#2E9C8A"),
    "bidan":          dict(gender="f", top="scrub", top_color="#F4A7C3", top_accent="#E992B2", hijab="#E77FA6", skirt=False, bottom="#F4A7C3", shoes="#fff", skin="#D9A07A"),
    "dokter":         dict(gender="m", top="jas", top_color="#BFD8F2", bottom="#4A5560", skin="#C98B62", glasses=True, steth=True),
    "dokter_wanita":  dict(gender="f", top="jas", top_color="#E8D9F2", hijab="#8E6BBF", bottom="#4A5560", skin="#E2AE88", steth=True, prop="tablet"),
    "apoteker":       dict(gender="f", top="jas", top_color="#CDEBE3", hijab="#2E9C8A", bottom="#2B3A44", skin="#D9A07A", prop="kotak_obat"),
    "kapus":          dict(gender="f", top="khaki", hijab="#1F3A6B", bottom="#5E4A2E", skin="#E2AE88", prop="map"),
    "perekam_medis":  dict(gender="m", top="batik", top_color="#5B3A8E", top_accent="#F2B544", bottom="#1F2A33", skin="#D49A72", hair_style=1, glasses=True, prop="tablet"),
    "petugas_ppi":    dict(gender="f", top="scrub", top_color="#8E6BBF", top_accent="#704FA0", hijab="#704FA0", skirt=False, bottom="#8E6BBF", shoes="#fff", skin="#C98B62", prop="clipboard"),
    "direktur_rs":    dict(gender="m", top="blazer", top_color="#1F3A6B", top_accent="#F2B544", bottom="#1F3A6B", skin="#D9A07A", hair="#8C8C8C", hair_style=3, glasses=True, mustache=True),
    "pasien":         dict(gender="m", top="putih", bottom="#7A8A99", skin="#B97C55", hair_style=2),
}


def char(cid, nama, mood="happy", **override):
    o = dict(PROFESI[nama]); o.update(override)
    return person(cid, mood=mood, **o)


# ======================================================================
# Elemen latar
# ======================================================================
def cloud(id_, x, y, s=1.0, o=1):
    return (f'<g id="{id_}" transform="translate({x},{y}) scale({s})" opacity="{o}">'
            '<ellipse cx="0" cy="20" rx="110" ry="34" fill="#fff"/>'
            '<circle cx="-40" cy="5" r="42" fill="#fff"/><circle cx="20" cy="-12" r="56" fill="#fff"/>'
            '<circle cx="70" cy="10" r="36" fill="#fff"/></g>')


def tree(x, y, s=1.0, c1="#4FA574", c2="#3B8F60"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<path d="M-14 0 L-10 -150 Q0 -170 10 -150 L14 0 Z" fill="#8A5A3B"/>'
            f'<circle cx="0" cy="-230" r="95" fill="{c2}"/><circle cx="-70" cy="-180" r="70" fill="{c2}"/>'
            f'<circle cx="70" cy="-185" r="72" fill="{c2}"/><circle cx="-30" cy="-250" r="70" fill="{c1}"/>'
            f'<circle cx="45" cy="-245" r="62" fill="{c1}"/></g>')


def plant(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<path d="M-38 0 L38 0 L30 70 L-30 70 Z" fill="#C8643B"/><rect x="-42" y="-6" width="84" height="14" rx="6" fill="#B4532E"/>'
            '<path d="M0 0 C-10 -60 -60 -80 -70 -120 C-30 -110 -5 -70 0 -20 Z" fill="#3F9B66"/>'
            '<path d="M0 0 C10 -70 50 -90 66 -130 C30 -120 8 -80 0 -20 Z" fill="#53B07A"/>'
            '<path d="M0 0 C-4 -70 0 -120 6 -160 C20 -110 12 -60 0 0 Z" fill="#2F8556"/></g>')


def clock(x, y):
    return (f'<circle cx="{x}" cy="{y}" r="50" fill="#fff" stroke="#5D6B73" stroke-width="8"/>'
            f'<path class="hand" d="M{x} {y} V{y-32} M{x} {y} L{x+22} {y+12}" stroke="#33414A" stroke-width="7" stroke-linecap="round"/>')


def window(x, y, w=330, h=420):
    blinds = "".join(f'<path d="M{x+16} {yy} H{x+w-16}" stroke="#D7E6EC" stroke-width="5"/>' for yy in range(y + 30, y + h - 40, 34))
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#FFFFFF"/>'
            f'<rect x="{x+16}" y="{y+16}" width="{w-32}" height="{h-32}" fill="#BFE6F0"/>'
            f'<circle cx="{x+w-90}" cy="{y+110}" r="44" fill="#FFE8A8"/>'
            f'<path d="M{x+16} {y+h-90} Q{x+120} {y+h-150} {x+200} {y+h-100} T{x+w-16} {y+h-120} V{y+h-16} H{x+16}Z" fill="#9ED3B4"/>{blinds}'
            f'<rect x="{x-10}" y="{y+h-6}" width="{w+20}" height="20" rx="6" fill="#F3EEE4"/>')


def shelf_binders(x, y, w=260, h=420, colors=None):
    colors = colors or ["#3D6FB6", "#E0533D", "#F2B544", "#2E9C8A", "#8E6BBF", "#E3B341", "#14915A"]
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#B98A5E"/>']
    rows = 3
    rh = (h - 24) / rows
    for r in range(rows):
        yy = y + 12 + r * rh
        out.append(f'<rect x="{x+12}" y="{yy}" width="{w-24}" height="{rh-12}" fill="#9C6F45"/>')
        n = int((w - 40) / 32)
        for i in range(n):
            c = colors[(i + r * 2) % len(colors)]
            hh = rh - 30 - (i % 3) * 8
            out.append(f'<rect x="{x+20+i*32}" y="{yy+rh-12-hh}" width="26" height="{hh}" rx="3" fill="{c}"/>'
                       f'<rect x="{x+25+i*32}" y="{yy+rh-12-hh+14}" width="16" height="6" rx="2" fill="#fff" opacity=".8"/>')
    return "".join(out)


def desk(x, y, w=520, with_pc=True, papers=True):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="6" fill="#A8774B"/>'
           f'<rect x="{x+20}" y="{y+26}" width="22" height="200" fill="#8A5E38"/><rect x="{x+w-42}" y="{y+26}" width="22" height="200" fill="#8A5E38"/>'
           f'<rect x="{x+w-200}" y="{y+26}" width="170" height="150" rx="6" fill="#96673F"/>'
           f'<rect x="{x+w-186}" y="{y+50}" width="142" height="8" rx="4" fill="#7A5230"/><rect x="{x+w-186}" y="{y+104}" width="142" height="8" rx="4" fill="#7A5230"/>']
    if with_pc:
        out.append(f'<rect x="{x+w-260}" y="{y-190}" width="200" height="140" rx="10" fill="#26313A"/>'
                   f'<rect x="{x+w-250}" y="{y-180}" width="180" height="114" rx="4" fill="#8FD0DF"/>'
                   f'<path d="M{x+w-236} {y-150} h80 M{x+w-236} {y-130} h120 M{x+w-236} {y-110} h96" stroke="#fff" stroke-width="7" opacity=".8"/>'
                   f'<rect x="{x+w-174}" y="{y-50}" width="28" height="40" fill="#5D6B73"/><rect x="{x+w-210}" y="{y-12}" width="100" height="12" rx="4" fill="#5D6B73"/>')
    if papers:
        for i in range(5):
            out.append(f'<rect x="{x+40+i*3}" y="{y-14-i*12}" width="150" height="14" rx="2" fill="{["#fff","#F4EFE3","#fff","#FDF6E3","#fff"][i]}" stroke="#D9D3C4" stroke-width="2"/>')
        out.append(f'<rect x="{x+220}" y="{y-60}" width="70" height="60" rx="4" fill="#3D6FB6"/><rect x="{x+226}" y="{y-54}" width="58" height="12" rx="2" fill="#fff" opacity=".7"/>')
    return "".join(out)


def bed(x, y):
    return (f'<rect x="{x}" y="{y}" width="420" height="40" rx="10" fill="#9AA6AF"/>'
            f'<rect x="{x+10}" y="{y-60}" width="400" height="70" rx="16" fill="#fff" stroke="#DCE3E8" stroke-width="4"/>'
            f'<rect x="{x+20}" y="{y-90}" width="120" height="50" rx="20" fill="#E8F1F7"/>'
            f'<rect x="{x+150}" y="{y-70}" width="250" height="56" rx="14" fill="#8FC9E8"/>'
            f'<rect x="{x}" y="{y-150}" width="16" height="230" rx="6" fill="#7D8A93"/><rect x="{x+404}" y="{y-110}" width="16" height="190" rx="6" fill="#7D8A93"/>'
            f'<circle cx="{x+30}" cy="{y+90}" r="16" fill="#33414A"/><circle cx="{x+390}" cy="{y+90}" r="16" fill="#33414A"/>'
            f'<rect x="{x+10}" y="{y+40}" width="400" height="12" fill="#7D8A93"/>')


def iv_pole(x, y):
    return (f'<rect x="{x}" y="{y}" width="10" height="520" fill="#9AA6AF"/><path d="M{x-40} {y} H{x+50}" stroke="#9AA6AF" stroke-width="8"/>'
            f'<rect x="{x-46}" y="{y+6}" width="40" height="70" rx="10" fill="#E8F6FB" stroke="#9AA6AF" stroke-width="3"/>'
            f'<path d="M{x-26} {y+76} Q{x-30} {y+200} {x+60} {y+300}" stroke="#B9D7E3" stroke-width="4" fill="none"/>'
            f'<path d="M{x-40} {y+520} H{x+50}" stroke="#7D8A93" stroke-width="10" stroke-linecap="round"/>')


def med_shelf(x, y, w=900, h=560):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#E9EEF1"/>']
    cols = ["#E0533D", "#3D6FB6", "#2E9C8A", "#F2B544", "#8E6BBF", "#fff"]
    for r in range(4):
        yy = y + 20 + r * (h - 40) / 4
        out.append(f'<rect x="{x+10}" y="{yy+(h-40)/4-14}" width="{w-20}" height="12" fill="#C2CCD2"/>')
        for i in range(int((w - 40) / 64)):
            c = cols[(i + r) % len(cols)]
            hh = 60 + ((i * 7 + r * 3) % 4) * 12
            out.append(f'<rect x="{x+24+i*64}" y="{yy+(h-40)/4-14-hh}" width="52" height="{hh}" rx="4" fill="{c}" stroke="#C2CCD2" stroke-width="2"/>'
                       f'<rect x="{x+30+i*64}" y="{yy+(h-40)/4-hh}" width="40" height="10" rx="2" fill="#fff" opacity=".8"/>')
    return "".join(out)


def sign(x, y, text, w=None, bg="#157A6E", fg="#fff", size=34):
    w = w or (len(text) * size * 0.66 + 60)
    return (f'<rect x="{x - w/2}" y="{y}" width="{w}" height="{size*1.8}" rx="10" fill="{bg}"/>'
            f'<text x="{x}" y="{y + size*1.25}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="{size}" fill="{fg}" letter-spacing="3">{text}</text>')


# ======================================================================
# Latar lengkap (1080x1920). Lantai mulai y=1500.
# ======================================================================
FLOOR_Y = 1500


def _room(wall, floor, inner, plank="#C7B08C", sx=""):
    planks = "".join(f'<path d="M0 {y} H1080" stroke="{plank}" stroke-width="3"/>' for y in (1580, 1680, 1800))
    return (f'<svg class="bgsvg" viewBox="0 0 1080 1920" width="1080" height="1920">'
            f'<rect width="1080" height="{FLOOR_Y}" fill="{wall}"/>'
            f'<rect y="{FLOOR_Y-90}" width="1080" height="90" fill="#000" opacity=".045"/>'
            f'<rect y="{FLOOR_Y}" width="1080" height="{1920-FLOOR_Y}" fill="{floor}"/>{planks}'
            f'<rect y="{FLOOR_Y}" width="1080" height="16" fill="#000" opacity=".12"/>{inner}</svg>')


def bg_kantor_keuangan(sx=""):
    inner = (window(660, 720, 340, 400) + shelf_binders(70, 900, 300, 560)
             + sign(540, 620, "BIDANG KEUANGAN", bg="#1F3A6B", size=30)
             + clock(540, 820)
             + f'<rect x="420" y="900" width="200" height="250" rx="6" fill="#fff" stroke="#C9D2DA" stroke-width="4"/>'
             + '<rect x="420" y="900" width="200" height="50" rx="6" fill="#E0533D"/><text x="520" y="936" text-anchor="middle" font-family="Inter" font-weight="800" font-size="26" fill="#fff">DESEMBER</text>'
             + "".join(f'<rect x="{436+(i%5)*36}" y="{966+(i//5)*36}" width="26" height="26" rx="4" fill="{"#E0533D" if i==17 else "#E9EEF1"}"/>' for i in range(25))
             + plant(980, 1430, 1.0))
    return _room("#E9EEF4", "#CDBB9C", inner, sx=sx)


def bg_ruang_rapat(sx=""):
    chairs = "".join(f'<rect x="{x}" y="1250" width="90" height="120" rx="14" fill="#33414A"/>' for x in (160, 330, 660, 830))
    inner = ('<rect x="160" y="620" width="760" height="440" rx="14" fill="#33414A"/><rect x="176" y="636" width="728" height="408" rx="8" fill="#FDFEFE"/>'
             '<path d="M230 990 V720 M230 990 H860" stroke="#B9C4CA" stroke-width="5"/>'
             + "".join(f'<rect x="{280+i*130}" y="{990-hh}" width="70" height="{hh}" fill="{c}" opacity=".85"/>' for i, (hh, c) in enumerate([(120, "#F4A261"), (200, "#2E9C8A"), (90, "#E0533D"), (240, "#2E9C8A"), (180, "#3D6FB6")]))
             + sign(540, 520, "RUANG RAPAT", bg="#33414A", size=30)
             + chairs + '<rect x="100" y="1330" width="880" height="40" rx="12" fill="#8A5E38"/><rect x="140" y="1370" width="30" height="130" fill="#6E4A2C"/><rect x="910" y="1370" width="30" height="130" fill="#6E4A2C"/>'
             + plant(70, 1430, 1.0) + plant(1010, 1430, 0.9))
    return _room("#EEF0E6", "#D2BE9D", inner, sx=sx)


def bg_gudang_aset(sx=""):
    boxes = ""
    for r in range(3):
        for i in range(5):
            x, y = 90 + i * 180, 720 + r * 230
            boxes += (f'<rect x="{x}" y="{y}" width="150" height="150" rx="6" fill="{["#C9955E","#B9874F","#D4A46A"][(i+r)%3]}"/>'
                      f'<path d="M{x} {y+40} H{x+150} M{x+75} {y} V{y+40}" stroke="#8A5E38" stroke-width="4"/>'
                      f'<rect x="{x+40}" y="{y+80}" width="70" height="30" rx="4" fill="#fff" opacity=".85"/>'
                      f'<text x="{x+75}" y="{y+102}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="18" fill="#33414A">BMD-{r}{i}</text>')
    racks = "".join(f'<rect x="70" y="{y}" width="940" height="16" fill="#5D6B73"/>' for y in (880, 1110, 1340))
    inner = (sign(540, 560, "GUDANG ASET / BMD", bg="#5D6B73", size=30) + boxes + racks
             + '<rect x="70" y="700" width="16" height="800" fill="#5D6B73"/><rect x="994" y="700" width="16" height="800" fill="#5D6B73"/>')
    return _room("#E4E7EA", "#BFC4C8", inner, plank="#AEB4B9", sx=sx)


def bg_loket_pemda(sx=""):
    inner = (sign(540, 520, "LOKET PELAYANAN", bg="#14915A", size=32)
             + '<rect x="60" y="1050" width="960" height="450" rx="10" fill="#B98A5E"/><rect x="60" y="1050" width="960" height="40" rx="8" fill="#8A5E38"/>'
             + '<rect x="100" y="640" width="880" height="410" rx="10" fill="#DFF0F7" opacity=".7" stroke="#9AA6AF" stroke-width="6"/>'
             + '<path d="M393 640 V1050 M686 640 V1050" stroke="#9AA6AF" stroke-width="6"/>'
             + "".join(f'<circle cx="{x}" cy="980" r="28" fill="#fff" stroke="#14915A" stroke-width="5"/><text x="{x}" y="991" text-anchor="middle" font-family="Inter" font-weight="900" font-size="30" fill="#14915A">{n}</text>' for n, x in ((1, 246), (2, 540), (3, 834)))
             + clock(900, 520))
    return _room("#F1F4EC", "#D6C8AA", inner, sx=sx)


def bg_kantor_dinas_luar(sx=""):
    cols = "".join(f'<rect x="{x}" y="930" width="34" height="440" fill="#fff"/><rect x="{x+26}" y="930" width="8" height="440" fill="#E4DCCB"/>' for x in (230, 420, 626, 816))
    wins = "".join(f'<rect x="{x}" y="{y}" width="110" height="130" rx="6" fill="#A7DCE8" stroke="#2E6F7A" stroke-width="6"/>' for x in (120, 300, 670, 850) for y in (990, 1180))
    return (f'<svg class="bgsvg" viewBox="0 0 1080 1920" width="1080" height="1920">'
            f'<defs><linearGradient id="sky{sx}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9FD9EA"/><stop offset="1" stop-color="#E9F7F1"/></linearGradient></defs>'
            f'<rect width="1080" height="1500" fill="url(#sky{sx})"/><circle cx="880" cy="420" r="80" fill="#FFE29A"/>'
            f'{cloud("cl1"+sx,230,380,1.0)}{cloud("cl2"+sx,760,600,0.7,.9)}'
            f'{tree(60,1450,1.0)}{tree(1030,1450,0.95,"#58AE7C","#3F9364")}'
            '<rect x="90" y="900" width="900" height="560" fill="#F7F1E3"/>'
            '<polygon points="40,910 1040,910 900,760 180,760" fill="#B4432A"/><rect x="40" y="900" width="1000" height="20" fill="#8F3420"/>'
            + wins + cols +
            '<rect x="470" y="1180" width="140" height="280" rx="6" fill="#6E4A2C"/><rect x="480" y="1190" width="58" height="270" fill="#8A5E38"/><rect x="542" y="1190" width="58" height="270" fill="#8A5E38"/>'
            + sign(540, 800, "KANTOR DINAS", bg="#1F3A6B", size=34) +
            '<rect x="380" y="1460" width="320" height="22" fill="#E7E0D3"/>'
            f'<rect y="1500" width="1080" height="420" fill="#DCCFB5"/>'
            + "".join(f'<path d="M0 {y} H1080" stroke="#CDBE9E" stroke-width="3"/>' for y in (1580, 1690, 1820))
            + '<rect x="1000" y="700" width="8" height="760" fill="#9AA6AF"/><rect x="940" y="708" width="60" height="22" fill="#E0322B"/><rect x="940" y="730" width="60" height="22" fill="#fff"/>'
            '</svg>')


def bg_bangsal_rs(sx=""):
    inner = (sign(540, 520, "RUANG RAWAT INAP", bg="#2E9C8A", size=30)
             + window(700, 640, 300, 360)
             + '<path d="M80 600 H640" stroke="#9AA6AF" stroke-width="8"/>'
             + "".join(f'<path d="M{x} 604 Q{x+14} 900 {x} 1300" stroke="#A9D8CF" stroke-width="40" fill="none" opacity=".9"/>' for x in (100, 150, 200))
             + bed(260, 1300) + iv_pole(760, 980)
             + '<rect x="830" y="1180" width="160" height="200" rx="10" fill="#E9EEF1" stroke="#C2CCD2" stroke-width="4"/><rect x="845" y="1200" width="130" height="70" rx="6" fill="#DCE3E8"/>'
             + clock(540, 760) + '<rect x="0" y="1180" width="1080" height="12" fill="#CFE3DC"/>')
    return _room("#E6F2EF", "#D9D2C4", inner, plank="#CBC2B0", sx=sx)


def bg_nurse_station(sx=""):
    inner = (sign(540, 500, "NURSE STATION", bg="#2E9C8A", size=32)
             + '<rect x="90" y="620" width="420" height="300" rx="10" fill="#fff" stroke="#C2CCD2" stroke-width="4"/>'
             + "".join(f'<rect x="{110+(i%4)*100}" y="{640+(i//4)*90}" width="84" height="70" rx="6" fill="{["#FDE2E2","#E2F3EC","#FFF2D6","#E3ECF9"][i%4]}"/>' for i in range(12))
             + window(620, 620, 370, 330)
             + '<rect x="40" y="1130" width="1000" height="370" rx="14" fill="#E9F4F1"/><rect x="40" y="1130" width="1000" height="44" rx="12" fill="#2E9C8A"/>'
             + '<rect x="680" y="1010" width="180" height="120" rx="8" fill="#26313A"/><rect x="690" y="1020" width="160" height="96" rx="4" fill="#8FD0DF"/>'
             + "".join(f'<rect x="{120+i*150}" y="1060" width="110" height="70" rx="6" fill="{c}"/>' for i, c in enumerate(["#3D6FB6", "#E0533D", "#F2B544"]))
             + clock(540, 760))
    return _room("#EAF3F6", "#D3CBBD", inner, sx=sx)


def bg_farmasi(sx=""):
    inner = (sign(540, 470, "INSTALASI FARMASI", bg="#2E9C8A", size=32)
             + med_shelf(90, 580, 900, 600)
             + '<rect x="40" y="1240" width="1000" height="260" rx="14" fill="#fff" stroke="#C2CCD2" stroke-width="4"/>'
             + '<rect x="40" y="1240" width="1000" height="40" rx="12" fill="#2E9C8A"/>'
             + '<rect x="760" y="1150" width="160" height="90" rx="8" fill="#26313A"/><rect x="770" y="1160" width="140" height="70" rx="4" fill="#8FD0DF"/>')
    return _room("#EEF6F4", "#D6D0C4", inner, sx=sx)


def bg_rekam_medis(sx=""):
    inner = (sign(540, 500, "UNIT REKAM MEDIS", bg="#3D6FB6", size=30)
             + shelf_binders(70, 640, 420, 760, ["#3D6FB6", "#5B8FD6", "#2E9C8A", "#F2B544", "#E0533D"])
             + shelf_binders(590, 640, 420, 420, ["#2E9C8A", "#3D6FB6", "#8E6BBF", "#F2B544"])
             + desk(560, 1260, 470, with_pc=True, papers=False))
    return _room("#EAF0F8", "#CFC6B3", inner, sx=sx)


def bg_puskesmas_luar(sx=""):
    win = "".join(f'<rect x="{x}" y="1080" width="110" height="140" rx="6" fill="#A7DCE8" stroke="#2E6F7A" stroke-width="6"/>' for x in (150, 290, 680, 820))
    return (f'<svg class="bgsvg" viewBox="0 0 1080 1920" width="1080" height="1920">'
            f'<defs><linearGradient id="skp{sx}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9FD9EA"/><stop offset="1" stop-color="#E9F7F1"/></linearGradient></defs>'
            f'<rect width="1080" height="1500" fill="url(#skp{sx})"/><circle cx="860" cy="420" r="80" fill="#FFE29A"/>'
            f'{cloud("cl1"+sx,230,400,1.0)}{cloud("cl2"+sx,760,620,0.7,.9)}'
            '<path d="M0 1100 Q180 990 380 1070 T760 1050 T1080 1070 V1500 H0 Z" fill="#B7E0C4"/>'
            f'{tree(70,1460,1.05)}{tree(1015,1455,0.95,"#58AE7C","#3F9364")}'
            '<rect x="120" y="990" width="840" height="470" fill="#FBF7EE"/><rect x="120" y="1370" width="840" height="90" fill="#2E9C8A"/>'
            '<polygon points="80,1002 1000,1002 905,860 175,860" fill="#D9573B"/><rect x="80" y="1000" width="920" height="16" fill="#B8432B"/>'
            + win +
            '<rect x="478" y="1200" width="124" height="260" rx="6" fill="#2E6F7A"/><rect x="486" y="1208" width="52" height="252" fill="#8FD0DF"/><rect x="542" y="1208" width="52" height="252" fill="#8FD0DF"/>'
            + sign(540, 900, "PUSKESMAS", bg="#157A6E", size=34) +
            '<rect y="1500" width="1080" height="420" fill="#DCCFB5"/>'
            + "".join(f'<path d="M0 {y} H1080" stroke="#CDBE9E" stroke-width="3"/>' for y in (1580, 1690, 1820))
            + '</svg>')


def bg_rs_luar(sx=""):
    wins = "".join(f'<rect x="{x}" y="{y}" width="90" height="90" rx="6" fill="#A7DCE8" stroke="#3D6FB6" stroke-width="5"/>' for x in (170, 300, 690, 820) for y in (760, 900, 1040, 1180))
    return (f'<svg class="bgsvg" viewBox="0 0 1080 1920" width="1080" height="1920">'
            f'<defs><linearGradient id="skr{sx}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A8D8F0"/><stop offset="1" stop-color="#EAF6FA"/></linearGradient></defs>'
            f'<rect width="1080" height="1500" fill="url(#skr{sx})"/>{cloud("cl1"+sx,200,380,1.0)}{cloud("cl2"+sx,820,520,0.7,.9)}'
            '<rect x="130" y="620" width="820" height="840" fill="#F7FAFC"/><rect x="430" y="560" width="220" height="900" fill="#E9F0F5"/>'
            + wins +
            '<rect x="490" y="600" width="100" height="100" rx="12" fill="#E0533D"/><path d="M528 618 h24 v22 h22 v24 h-22 v22 h-24 v-22 h-22 v-24 h22z" fill="#fff"/>'
            + sign(540, 1230, "RUMAH SAKIT", bg="#3D6FB6", size=32) +
            '<rect x="460" y="1330" width="160" height="130" fill="#8FD0DF" stroke="#3D6FB6" stroke-width="6"/>'
            f'{tree(60,1460,0.95)}{tree(1020,1460,0.9,"#58AE7C","#3F9364")}'
            '<rect y="1500" width="1080" height="420" fill="#D7DDE1"/>'
            + "".join(f'<path d="M0 {y} H1080" stroke="#C3CACF" stroke-width="3"/>' for y in (1580, 1690, 1820))
            + '</svg>')


BG = {
    # Pemda
    "kantor_keuangan": bg_kantor_keuangan,
    "ruang_rapat": bg_ruang_rapat,
    "gudang_aset": bg_gudang_aset,
    "loket_pemda": bg_loket_pemda,
    "kantor_dinas_luar": bg_kantor_dinas_luar,
    # Nakes
    "bangsal_rs": bg_bangsal_rs,
    "nurse_station": bg_nurse_station,
    "farmasi": bg_farmasi,
    "rekam_medis": bg_rekam_medis,
    "puskesmas_luar": bg_puskesmas_luar,
    "rs_luar": bg_rs_luar,
}
