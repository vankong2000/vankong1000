"""Procedural SVG renderer for the layered OXYGEN 2.5D hero puppet.

SVG groups are independently addressable articulation layers. The output is
vector artwork intended for import into a 2.5D compositor/3D scene.
"""
from html import escape
from pathlib import Path
from .rig25d import oxygen_hero_25d_spec, validate_25d_spec


def render_hero_svg(out, spec=None, *, width=1200, height=1200):
    spec = spec or oxygen_hero_25d_spec()
    validate_25d_spec(spec)
    if width < 320 or height < 320:
        raise ValueError("preview dimensions must be at least 320px")
    p = spec["palette"]
    skin, hair = p["skin"], p["hair"]
    hi, cloth, accent, cyan, line = (
        p["hair_highlight"], p["clothes"], p["accent"], p["drawstrings"], p["line"]
    )
    title = escape(spec.get("name", "OXYGEN Hero"))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 1200 1200" role="img" aria-labelledby="title">
<title id="title">{title} — layered 2.5D character</title>
<defs>
 <radialGradient id="bg"><stop stop-color="#087bff"/><stop offset="1" stop-color="#061044"/></radialGradient>
 <radialGradient id="skin" cx="40%" cy="28%" r="78%"><stop stop-color="#ffffff"/><stop offset=".58" stop-color="{skin}"/><stop offset="1" stop-color="{p['skin_shadow']}"/></radialGradient>
 <linearGradient id="hair" x2=".8" y2="1"><stop stop-color="{hi}"/><stop offset=".45" stop-color="{hair}"/><stop offset="1" stop-color="#1428b8"/></linearGradient>
 <linearGradient id="hood" x2="0" y2="1"><stop stop-color="#343044"/><stop offset="1" stop-color="{cloth}"/></linearGradient>
 <linearGradient id="purple" x2="0" y2="1"><stop stop-color="#f05cff"/><stop offset="1" stop-color="{accent}"/></linearGradient>
 <filter id="shadow" x="-30%" y="-30%" width="160%" height="170%"><feGaussianBlur stdDeviation="18"/></filter>
</defs>
<rect width="1200" height="1200" fill="url(#bg)"/>
<ellipse cx="600" cy="1090" rx="340" ry="35" fill="#000" opacity=".35" filter="url(#shadow)"/>
<!-- back_hair -->
<g id="back_hair" stroke="{line}" stroke-width="17" stroke-linejoin="round">
 <path fill="url(#hair)" d="M300 430 Q190 345 230 220 Q300 300 405 270 Q340 135 390 55 Q475 175 560 165 Q560 40 660 15 Q690 130 770 150 Q790 55 900 65 Q860 185 960 220 Q1050 180 1080 270 Q1000 300 1015 400 L920 520 L300 540Z"/>
 <path fill="url(#hair)" d="M300 410 Q210 390 180 300 Q270 335 345 300 Q260 250 285 175 Q370 250 445 235 Q400 335 300 410Z"/>
</g>
<!-- legs and torso -->
<g id="legs" stroke="{line}" stroke-width="18" stroke-linejoin="round">
 <path fill="{cloth}" d="M430 865 Q410 1010 390 1120 L525 1135 L590 900Z"/>
 <path fill="{cloth}" d="M610 895 L670 1130 L815 1120 Q770 1000 760 860Z"/>
 <path fill="#161323" d="M370 1110 Q445 1090 540 1120 L540 1170 L350 1170Z"/>
 <path fill="#161323" d="M665 1120 Q745 1090 835 1110 L855 1170 L680 1170Z"/>
</g>
<g id="torso" stroke="{line}" stroke-width="20" stroke-linejoin="round">
 <path fill="url(#hood)" d="M365 610 Q400 540 505 520 L695 520 Q810 555 850 660 L930 970 Q770 1040 600 1010 Q420 1040 270 960Z"/>
 <path fill="#0b0a16" d="M450 555 Q600 490 750 555 Q820 620 790 700 Q690 640 600 650 Q500 650 410 710 Q380 620 450 555Z"/>
 <path fill="none" stroke="url(#purple)" stroke-width="25" d="M405 620 Q600 525 795 620"/>
 <path fill="none" stroke="{accent}" stroke-width="18" d="M330 725 Q270 820 305 940 M870 720 Q930 820 900 940"/>
 <path fill="none" stroke="{accent}" stroke-width="23" d="M425 925 Q600 1000 775 925"/>
 <path fill="none" stroke="{cyan}" stroke-width="13" stroke-linecap="round" d="M530 650 L520 805 M680 650 L690 805"/>
 <circle cx="520" cy="810" r="16" fill="{cyan}" stroke="{line}" stroke-width="7"/>
 <circle cx="690" cy="810" r="16" fill="{cyan}" stroke="{line}" stroke-width="7"/>
</g>
<!-- rear_arm -->
<g id="rear_arm" fill="url(#hood)" stroke="{line}" stroke-width="25" stroke-linecap="round">
 <path d="M365 670 Q260 690 235 825 Q220 930 330 955" fill="none" stroke-width="115"/>
 <path d="M835 670 Q940 700 965 830 Q975 920 870 955" fill="none" stroke-width="115"/>
</g>
<!-- neck and head -->
<g id="neck"><path d="M525 480 L675 480 L680 585 Q600 630 520 585Z" fill="url(#skin)" stroke="{line}" stroke-width="17"/></g>
<g id="head" stroke="{line}" stroke-width="20">
 <path fill="url(#skin)" d="M330 300 Q340 185 600 180 Q870 185 885 400 L865 540 Q830 675 600 700 Q370 675 335 540Z"/>
 <path fill="none" stroke="#7eeaff" stroke-width="12" opacity=".75" d="M370 430 Q390 255 570 235"/>
</g>
<!-- face -->
<g id="face" stroke="{line}" stroke-linecap="round" stroke-linejoin="round">
 <path d="M405 365 Q485 320 555 365" fill="none" stroke-width="25"/>
 <path d="M650 365 Q735 315 805 350" fill="none" stroke-width="25"/>
 <path fill="#101044" stroke-width="12" d="M410 415 Q485 390 555 420 L550 485 Q485 545 425 490Z"/>
 <path fill="#101044" stroke-width="12" d="M650 420 Q725 385 805 405 L790 490 Q730 545 665 485Z"/>
 <path fill="#176eff" stroke="none" d="M430 465 Q485 510 540 465 Q530 535 480 535 Q440 525 430 465Z"/>
 <path fill="#176eff" stroke="none" d="M670 465 Q730 510 785 455 Q780 530 730 535 Q685 525 670 465Z"/>
 <path d="M500 580 Q600 630 700 575" fill="none" stroke-width="17"/>
</g>
<!-- front_hair -->
<g id="front_hair" fill="url(#hair)" stroke="{line}" stroke-width="18" stroke-linejoin="round">
 <path d="M300 360 Q210 280 245 170 Q300 255 410 225 Q350 110 420 35 Q480 150 580 145 Q610 30 700 20 Q710 140 790 155 Q850 60 925 100 Q880 205 1000 240 Q930 275 875 335 Q840 225 765 255 Q710 170 650 255 Q580 165 500 275 Q410 350 300 360Z"/>
 <path fill="none" stroke="{hi}" stroke-width="17" d="M320 260 Q420 305 520 220 Q590 145 665 215 Q730 110 790 100"/>
 <path fill="none" stroke="{hi}" stroke-width="13" d="M800 250 Q885 190 940 210"/>
</g>
<!-- front_arm and expressive hand -->
<g id="front_arm" stroke="{line}" stroke-width="26" stroke-linecap="round">
 <path d="M390 720 Q330 790 410 880 Q475 925 540 835" fill="none" stroke="url(#hood)" stroke-width="125"/>
 <path d="M760 735 Q850 800 810 900" fill="none" stroke="url(#hood)" stroke-width="120"/>
 <path d="M355 780 Q390 820 435 820" fill="none" stroke="{accent}" stroke-width="20"/>
</g>
<g id="front_hand" fill="url(#skin)" stroke="{line}" stroke-width="15" stroke-linejoin="round">
 <path d="M535 865 Q500 820 505 760 Q510 715 545 730 Q575 745 565 800 L640 730 Q680 700 700 730 Q715 755 680 780 L735 760 Q775 750 785 780 Q795 810 755 825 L720 850 Q760 850 755 880 Q745 910 700 910 L620 950Z"/>
 <path d="M545 875 Q580 900 625 900" fill="none" stroke-width="10"/>
</g>
</svg>'''
    path = Path(out)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(svg, encoding="utf-8")
    return {"ok": True, "format": "svg", "path": str(path),
            "width": width, "height": height, "layers": 8,
            "projection": "2.5d_layered_puppet"}
