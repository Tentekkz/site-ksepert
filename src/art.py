"""Векторные иллюстрации сайта: услуги и первый экран."""
from math import cos, sin, pi


def _virus(cx, cy, r, n=8):
    sp = "".join(f"M{cx + r*cos(a):.1f} {cy + r*sin(a):.1f}L{cx + (r+6)*cos(a):.1f} {cy + (r+6)*sin(a):.1f}"
                 for a in (2*pi*i/n for i in range(n)))
    dots = "".join(f'<circle cx="{cx + (r+7.5)*cos(a):.1f}" cy="{cy + (r+7.5)*sin(a):.1f}" r="1.8" fill="currentColor" stroke="none"/>'
                   for a in (2*pi*i/n for i in range(n)))
    return f'<circle class="f2" cx="{cx}" cy="{cy}" r="{r}"/><path d="{sp}"/>{dots}'


def _mist(points):
    return '<g class="mist" fill="currentColor" stroke="none">' + "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" style="animation-delay:{i*0.18:.2f}s"/>' for i, (x, y, r) in enumerate(points)) + "</g>"


ILLU = {
    "dezinfekciya": f"""
<g class="ln">
  <rect class="f" x="24" y="62" width="46" height="58" rx="9"/>
  <rect x="38" y="40" width="18" height="9" rx="3"/>
  <path d="M47 62V49M47 49h18l12 7M77 56h8"/>
  <path d="M36 80h22M36 92h22M36 104h12"/>
</g>
{_mist([(96,52,3.2),(108,44,2.6),(106,62,2.6),(120,54,2.2),(118,36,2),(130,66,2),(134,44,1.8)])}
<g class="ln">{_virus(160, 56, 13)}{_virus(168, 104, 8, 7)}<path class="cross" d="M142 38l36 36"/></g>""",

    "dezinsekciya": f"""
<g class="ln">
  <circle class="f" cx="118" cy="70" r="46"/>
  <circle class="spin" cx="118" cy="70" r="30" stroke-dasharray="5 7"/>
  <path d="M118 16v14M118 110v14M64 70h14M158 70h14"/>
  <ellipse class="f2" cx="118" cy="76" rx="9" ry="12"/><circle cx="118" cy="60" r="5"/>
  <path d="M118 64v24M109 70h-8M109 80h-8M127 70h8M127 80h8M112 87l-5 5M124 87l5 5M115 56l-4-5M121 56l4-5"/>
</g>
{_mist([(28,58,3),(40,50,2.4),(38,70,2.6),(52,62,2.2),(50,42,1.8),(56,80,1.8)])}""",

    "deratizaciya": """
<g class="ln">
  <rect class="f" x="26" y="74" width="94" height="46" rx="9"/>
  <path d="M26 89h94M62 74v-7h22v7"/>
  <ellipse cx="48" cy="105" rx="8" ry="7"/><ellipse cx="98" cy="105" rx="8" ry="7"/>
  <ellipse class="f2" cx="160" cy="106" rx="17" ry="10"/>
  <circle cx="141" cy="101" r="7.5"/><circle cx="143" cy="92" r="4"/>
  <circle cx="138" cy="100" r="1.3" fill="currentColor" stroke="none"/>
  <path d="M177 106c11 0 15 8 7 13"/>
  <circle class="f pulse" cx="150" cy="40" r="15"/><path d="M143 40l5 5 9-10"/>
</g>""",

    "kamernaya-dezinfekciya": """
<g class="ln">
  <rect class="f" x="56" y="30" width="88" height="98" rx="9"/>
  <path d="M56 48h88"/><circle cx="70" cy="39" r="3"/><circle cx="82" cy="39" r="3"/><path d="M116 39h16"/>
  <rect x="68" y="58" width="64" height="58" rx="7"/>
  <rect class="f2" x="76" y="96" width="48" height="11" rx="3"/>
  <rect class="f2" x="80" y="85" width="40" height="11" rx="3"/>
  <rect class="f2" x="78" y="74" width="44" height="11" rx="3"/>
</g>
<g class="ln steam"><path d="M80 22c-5-4 5-8 0-13"/><path d="M100 22c-5-4 5-8 0-13" style="animation-delay:.4s"/><path d="M120 22c-5-4 5-8 0-13" style="animation-delay:.8s"/></g>""",

    "rezervuary-pitevoy-vody": """
<g class="ln">
  <path class="f" d="M62 34v78c0 7 17 12 38 12s38-5 38-12V34"/>
  <ellipse cx="100" cy="34" rx="38" ry="10"/>
  <path class="water" d="M62 74q9.5-6 19 0t19 0t19 0t19 0"/>
  <path d="M72 92h56M72 104h40" opacity=".45"/>
  <path d="M138 98h20a6 6 0 0 1 6 6v12"/><circle cx="164" cy="90" r="5"/>
  <path class="f2 drop" d="M34 36s-9 10-9 16a9 9 0 0 0 18 0c0-6-9-16-9-16z"/>
</g>""",
}


def illu(slug, cls="illu"):
    return f'<svg class="{cls}" viewBox="0 0 200 140" aria-hidden="true" focusable="false">{ILLU[slug]}</svg>'


def hero_art(t, R=""):
    def win(x0, y0, cols, rows, dx, dy, lit):
        out = []
        for j in range(rows):
            for i in range(cols):
                k = j * cols + i
                c = ' class="lit" style="animation-delay:%.1fs"' % (k * 0.37 % 4) if k in lit else ''
                out.append(f'<rect x="{x0+i*dx}" y="{y0+j*dy}" width="20" height="14" rx="2"{c}/>')
        return "".join(out)
    svg = f"""<svg class="hart" viewBox="0 0 520 470" aria-hidden="true" focusable="false">
  <defs>
    <radialGradient id="hglow" cx="50%" cy="55%" r="50%"><stop offset="0" stop-color="#5B45B8" stop-opacity=".45"/><stop offset="1" stop-color="#5B45B8" stop-opacity="0"/></radialGradient>
    <linearGradient id="hscan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3CC6BC" stop-opacity="0"/><stop offset="1" stop-color="#3CC6BC" stop-opacity=".35"/></linearGradient>
    <clipPath id="hclip"><path d="M70 400A190 190 0 0 1 450 400z"/></clipPath>
  </defs>
  <circle cx="260" cy="280" r="230" fill="url(#hglow)"/>
  <path class="dome d1" d="M70 400A190 190 0 0 1 450 400"/>
  <path class="dome d2" d="M115 400A145 145 0 0 1 405 400"/>
  <path d="M30 400h460" stroke="rgba(255,255,255,.18)" stroke-width="1.5"/>
  <g class="bld">
    <rect x="112" y="268" width="82" height="132" rx="3"/>{win(124, 284, 2, 3, 36, 30, {1, 4})}
    <rect x="326" y="236" width="92" height="164" rx="3"/>{win(338, 252, 2, 4, 40, 30, {0, 5, 6})}
    <rect x="192" y="168" width="136" height="232" rx="3"/>{win(206, 186, 3, 5, 40, 30, {2, 4, 9, 13})}
    <rect x="245" y="354" width="30" height="46" rx="2"/>
  </g>
  <g clip-path="url(#hclip)"><g class="scan"><rect x="70" y="-60" width="380" height="60" fill="url(#hscan)"/><rect x="70" y="-2" width="380" height="2" fill="#3CC6BC"/></g></g>
  <g class="shield">
    <circle class="pr" cx="260" cy="104" r="44"/><circle class="pr" cx="260" cy="104" r="44" style="animation-delay:1.4s"/>
    <path d="M260 70l34 14v26c0 24-15 41-34 48-19-7-34-24-34-48V84z" fill="rgba(60,198,188,.16)" stroke="#3CC6BC" stroke-width="2"/>
    <path d="M246 112l10 10 20-22" fill="none" stroke="#3CC6BC" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
</svg>"""
    badges = f"""<div class="hbadge b1"><span class="ok"></span><div><small>{t('Дезинфекция','Дезинфекция')}</small><b>{t('Выполнено','Орындалды')}</b></div></div>
<div class="hbadge b2"><span class="ok"></span><div><small>{t('Акт для СЭС','СЭС актісі')}</small><b>{t('Передан в день работ','Жұмыс күні тапсырылды')}</b></div></div>
<div class="hbadge b3"><span class="ok"></span><div><small>{t('Плановая обработка','Жоспарлы өңдеу')}</small><b>{t('Раз в квартал','Тоқсанына бір рет')}</b></div></div>"""
    fl = lambda n, pr="": f'<img src="{R}img/fluent/{n}.webp" alt="" width="256" height="256" decoding="async"{pr}>'
    comp = (f'<div class="orb o1"></div><div class="orb o2"></div><div class="orb o3"></div>'
            f'<div class="hglow"></div>'
            f'<div class="hshield">{fl("shield", " fetchpriority=\"high\"")}</div>'
            f'<div class="pest p1">{fl("microbe")}</div><div class="pest p2">{fl("cockroach")}</div>'
            f'<div class="pest p3">{fl("rat")}</div><div class="pest p4">{fl("droplet")}</div>')
    return f'<div class="mock hero-art hero-fl" aria-hidden="true">{comp}{badges}</div>'
