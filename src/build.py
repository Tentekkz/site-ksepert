"""Собирает сайт KazSan Expert в папку ../site.  Запуск: python build.py"""
import json, os, shutil, html, re
from datetime import date
from art import illu, hero_art
from legal import PRIVACY, UPDATED
from content import SERVICES, SECTORS, OTHER, STATS, CLIENTS, REVIEWS, LICENSE_IMAGE

SITE_URL = "https://kazsanexpert.kz"
DOMAIN = "kazsanexpert.kz"        # файл CNAME для GitHub Pages
# --- Юридические данные оператора (для политики конфиденциальности). Заполните перед запуском.
LEGAL = {"name": "ТОО «KAZSAN EXPERT»", "bin": "251040006527", "address": "", "phone": "+7 777 151 17 77", "email": ""}
PHONE_TEL = "+77771511777"        # для ссылок tel:
WHATSAPP_NUM = "77771511777"      # для ссылок wa.me

# --- Веб-аналитика: впишите номер счётчика Яндекс Метрики (только цифры) и/или ID Google Analytics 4 (G-XXXXXXX)
YANDEX_METRIKA_ID = ""
GA4_ID = ""

DRAFT = False                    # True: пустые блоки доверия видны как заглушки. Перед публикацией -> False
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "docs")   # GitHub Pages публикует папку /docs
SVC = {s["slug"]: s for s in SERVICES}
E = html.escape

SPRITE = """<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="i-shield" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v5c0 5-3 8.5-7 10-4-1.5-7-5-7-10V6z"/><path d="M12 9v6M9 12h6"/></g></symbol>
<symbol id="i-bug" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="14" rx="4" ry="5.5"/><circle cx="12" cy="6.5" r="2"/><path d="M12 9v10.5M8 12H4.5M8 16H4.5M16 12h3.5M16 16h3.5M9.5 19l-2.5 2M14.5 19l2.5 2M10.5 5l-2-2M13.5 5l2-2"/></g></symbol>
<symbol id="i-target" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><circle cx="12" cy="12" r="7.5"/><circle cx="12" cy="12" r="2.5"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/></g></symbol>
<symbol id="i-linen" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3.5" y="14" width="17" height="6" rx="1.2"/><rect x="5" y="9" width="14" height="5" rx="1.2"/><path d="M3.5 17h17M9 6.5c0-1.2 1.2-1.2 1.2-2.5M13.5 6.5c0-1.2 1.2-1.2 1.2-2.5"/></g></symbol>
<symbol id="i-tank" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="5.5" rx="7" ry="2.5"/><path d="M5 5.5v13c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5v-13"/><path d="M12 10.5s-2.2 2.5-2.2 4a2.2 2.2 0 0 0 4.4 0c0-1.5-2.2-4-2.2-4Z"/></g></symbol>
<symbol id="i-doc" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></g></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16 10"/></g></symbol>
<symbol id="i-cal" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/></g></symbol>
<symbol id="i-lock" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="4.5" y="10.5" width="15" height="10" rx="2"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/></g></symbol>
<symbol id="i-sliders" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2"/><circle cx="8" cy="17" r="2"/></g></symbol>
<symbol id="i-flask" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3h6M10 3v6L4.5 18.5A1.7 1.7 0 0 0 6 21h12a1.7 1.7 0 0 0 1.5-2.5L14 9V3"/><path d="M7.5 15h9"/></g></symbol>
<symbol id="i-users" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.5 3.4-5.5 6.5-5.5s5.7 2 6.5 5.5M16 4.8a3.5 3.5 0 0 1 0 6.4M18.5 14.8c1.6.8 2.7 2.6 3 5.2"/></g></symbol>
<symbol id="i-zoom" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5M11 8v6M8 11h6"/></g></symbol>
<symbol id="i-arrow"viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-wa" viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.6-.3z"/></symbol>
</defs></svg>"""


FL_SVC = {"dezinfekciya": "microbe", "dezinsekciya": "cockroach", "deratizaciya": "rat",
          "kamernaya-dezinfekciya": "bed", "rezervuary-pitevoy-vody": "potable_water"}
FL_SEC = {"medicinskie-uchrezhdeniya": "hospital", "gostinicy-i-obshchepit": "hotel", "biznes-centry-i-zhk": "office_building",
          "sklady-i-proizvodstvo": "factory", "shkoly-i-detskie-sady": "school"}


def fl(p, name, alt="", cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{p.R}img/fluent/{name}.webp" alt="{alt}" width="256" height="256" loading="lazy" decoding="async">'


HERO3D = """<script type="importmap">{{"imports":{{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"}}}}</script>
<script type="module" src="{R}hero3d.js"></script>"""


def ic(name): return f'<svg><use href="#{name}"/></svg>'


class Page:
    """Одна страница: путь без языкового префикса, например 'uslugi/x.html'."""
    def __init__(self, l, path):
        self.l, self.path = l, path
        self.full = path if l == "ru" else "kz/" + path
        self.R = "../" * self.full.count("/")          # путь к корню сайта
        self.home = self.R + ("" if l == "ru" else "kz/") + "index.html"
        self.base = self.R + ("" if l == "ru" else "kz/")

    def t(self, ru, kz): return ru if self.l == "ru" else kz

    def url(self, l=None):
        l = l or self.l
        p = self.path if l == "ru" else "kz/" + self.path
        return SITE_URL + "/" + (p[:-10] if p.endswith("index.html") else p)

    def link(self, l):  # относительная ссылка на эту же страницу на другом языке
        return self.R + ("" if l == "ru" else "kz/") + self.path


def analytics_head():
    out = [f'<script>window.KS_AN={{"ym":{int(YANDEX_METRIKA_ID) if YANDEX_METRIKA_ID else 0}}}</script>']
    if YANDEX_METRIKA_ID:
        i = int(YANDEX_METRIKA_ID)
        out.append('<script>(function(m,e,t,r,i,k,a){m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};m[i].l=1*new Date();'
                   'for(var j=0;j<document.scripts.length;j++){if(document.scripts[j].src===r){return;}}'
                   'k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)})'
                   '(window,document,"script","https://mc.yandex.ru/metrika/tag.js","ym");'
                   f'ym({i},"init",{{clickmap:true,trackLinks:true,accurateTrackBounce:true,webvisor:false}});</script>')
    if GA4_ID:
        out.append(f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>'
                   f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA4_ID}');</script>")
    return "".join(out)


def analytics_body():
    if not YANDEX_METRIKA_ID: return ""
    return f'<noscript><div><img src="https://mc.yandex.ru/watch/{int(YANDEX_METRIKA_ID)}" style="position:absolute;left:-9999px" alt=""></div></noscript>'


def font_preload(p):
    files = ["manrope-cyrillic", "manrope-latin"] if p.l == "ru" else ["onest-cyrillic", "onest-cyrillic-ext", "onest-latin"]
    return "\n".join(f'<link rel="preload" href="{p.R}fonts/{f}.woff2" as="font" type="font/woff2" crossorigin>' for f in files)


def head(p, title, desc, jsonld):
    t = p.t
    og = SITE_URL + "/og.png"
    ld = "".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in jsonld)
    return f"""<!doctype html>
<html lang="{t('ru','kk')}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{p.url()}">
<link rel="alternate" hreflang="ru" href="{p.url('ru')}">
<link rel="alternate" hreflang="kk" href="{p.url('kz')}">
<link rel="alternate" hreflang="x-default" href="{p.url('ru')}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="KazSan Expert">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{p.url()}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{t('ru_RU','kk_KZ')}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#08142B">
<link rel="icon" type="image/png" href="{p.R}favicon.png">
<link rel="apple-touch-icon" href="{p.R}apple-touch-icon.png">
{font_preload(p)}
<link rel="stylesheet" href="{p.R}style.css">
{ld}{analytics_head()}
</head>
<body>
{analytics_body()}{SPRITE}"""


def header(p):
    t, h = p.t, p.home
    return f"""<header id="hdr"><div class="progress" aria-hidden="true"></div><div class="wrap">
  <a href="{h}" aria-label="KazSan Expert"><img class="lg lg-light" src="{p.R}logo_white.png" alt="KazSan Expert" width="160" height="30"><img class="lg lg-dark" src="{p.R}logo_black.png" alt="KazSan Expert" width="160" height="30"></a>
  <nav>
    <a href="{h}#services">{t('Услуги','Қызметтер')}</a><a href="{h}#sectors">{t('Для кого','Кімге')}</a><a href="{h}#process">{t('Как работаем','Жұмыс тәртібі')}</a><a href="{h}#docs">{t('Документы','Құжаттар')}</a><a href="{h}#faq">{t('Вопросы','Сұрақтар')}</a>
  </nav>
  <div class="hright">
    <a class="hphone hide-m" href="tel:{PHONE_TEL}">{LEGAL['phone']}</a>
    <div class="lang"><a href="{p.link('ru')}" hreflang="ru" class="{'on' if p.l=='ru' else ''}">RU</a><a href="{p.link('kz')}" hreflang="kk" class="{'on' if p.l=='kz' else ''}">KZ</a></div>
    <a href="{h}#calc" class="btn btn-ghost hide-m">{t('Собрать программу','Бағдарлама құру')}</a>
    <button class="burger" aria-label="{t('Меню','Мәзір')}"><svg width="26" height="26" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></button>
  </div>
</div></header>"""


def footer(p, ks=None):
    t, l = p.t, p.l
    svc = "".join(f'<li><a href="{p.base}uslugi/{s["slug"]}.html">{s["title"][l]}</a></li>' for s in SERVICES)
    sec = "".join(f'<li><a href="{p.base}otrasli/{s["slug"]}.html">{s["title"][l]}</a></li>' for s in SECTORS)
    ksjs = f'<script>window.KS={json.dumps(ks, ensure_ascii=False)}</script>' if ks else ""
    return f"""<footer><div class="wrap">
  <div class="fcols">
    <div><img class="lg" src="{p.R}logo_white.png" alt="KazSan Expert" width="160" height="30"><p>{t('Санитарно-эпидемиологическое обслуживание объектов по годовому договору.','Жылдық шарт бойынша нысандарға санитариялық-эпидемиологиялық қызмет көрсету.')}</p></div>
    <div><p class="fh">{t('Услуги','Қызметтер')}</p><ul>{svc}</ul></div>
    <div><p class="fh">{t('Для кого','Кімге')}</p><ul>{sec}</ul></div>
    <div><p class="fh">{t('Контакты','Байланыс')}</p><ul>
      <li><a class="fphone" href="tel:{PHONE_TEL}">{LEGAL['phone']}</a></li>
      <li><a href="https://wa.me/{WHATSAPP_NUM}" target="_blank" rel="noopener">WhatsApp</a></li>
      <li class="freq">{LEGAL['name']}<br>{t('БИН','БСН')} {LEGAL['bin']}</li>
    </ul></div>
  </div>
  <div class="fbottom"><span>© <span id="yr"></span> {LEGAL['name']}</span><a href="{p.base}privacy.html">{t('Политика конфиденциальности','Құпиялылық саясаты')}</a><span class="lang"><a href="{p.link('ru')}" class="{'on' if l=='ru' else ''}">RU</a><a href="{p.link('kz')}" class="{'on' if l=='kz' else ''}">KZ</a></span></div>
</div></footer>
<div class="mbar" id="mbar"><a href="{p.home}#calc" class="btn btn-accent">{t('Собрать программу','Бағдарлама құру')} {ic('i-arrow')}</a><a class="wa" id="mbarWa" href="#" target="_blank" rel="noopener" aria-label="WhatsApp" hidden>{ic('i-wa')}</a></div>
{ksjs}<script src="{p.R}main.js" defer></script>
</body></html>"""


# ---------- shared blocks ----------
def included(p):
    t = p.t
    items = [(t('Полный комплекс работ','Жұмыстардың толық кешені'), t('Все пять направлений санитарной обработки по одному договору','Санитариялық өңдеудің бес бағыты бір шарт бойынша')),
             (t('Сертифицированные препараты','Сертификатталған препараттар'), t('Только средства, зарегистрированные в РК и одобренные СЭС','Тек ҚР-да тіркелген және СЭС мақұлдаған құралдар')),
             (t('Профессиональное оборудование','Кәсіби жабдық'), t('Современная техника для эффективной и безопасной обработки','Тиімді әрі қауіпсіз өңдеуге арналған заманауи техника')),
             (t('Обработки раз в квартал','Тоқсанына бір рет өңдеу'), t('График согласовывается с режимом работы объекта','Кесте нысанның жұмыс режимімен келісіледі')),
             (t('Гарантия на работы','Жұмыстарға кепілдік'), t('Отвечаем за результат каждой обработки','Әр өңдеудің нәтижесіне жауап береміз')),
             (t('Документы в день работ','Жұмыс күні құжаттар'), t('Акты выполненных работ и полный пакет для СЭС','Орындалған жұмыстар актілері және СЭС үшін толық пакет'))]
    cells = "".join(f'<div><div class="n">0{i+1}</div><b>{a}</b><p>{b}</p></div>' for i, (a, b) in enumerate(items))
    return f"""<section id="included"><div class="wrap">
  <div class="head reveal"><div><div class="kicker">{t('Что входит','Не кіреді')}</div><h2>{t('Всё включено<br><em>в обслуживание</em>','Қызмет көрсетуге<br><em>бәрі кіреді</em>')}</h2></div>
  <p class="lead">{t('Никаких отдельных счетов за документы, выезды и препараты — всё зафиксировано в договоре.','Құжаттар, шығу және препараттар үшін бөлек шоттар жоқ — бәрі шартта бекітілген.')}</p></div>
  <div class="inc reveal">{cells}</div>
</div></section>"""


def process(p):
    t = p.t
    st = [("clipboard", t('Обследование','Тексеру'), t('Специалист выезжает на объект и оценивает площадь, тип помещений и санитарное состояние.','Маман нысанға барып, ауданын, үй-жай түрін және санитариялық жағдайын бағалайды.')),
          ("spiral_calendar", t('Программа','Бағдарлама'), t('Составляем программу под объект: виды работ, препараты, периодичность.','Нысанға арнап бағдарлама құрамыз: жұмыс түрлері, препараттар, кезеңділік.')),
          ("locked", t('Договор на год','Бір жылдық шарт'), t('Фиксируем стоимость и график обработок на весь срок обслуживания.','Бүкіл қызмет көрсету мерзіміне құн мен өңдеу кестесін бекітеміз.')),
          ("shield", t('Обработки','Өңдеу'), t('Работаем в согласованное время, не останавливая работу вашего объекта.','Нысаныңыздың жұмысын тоқтатпай, келісілген уақытта жұмыс істейміз.')),
          ("check_mark_button", t('Документы','Құжаттар'), t('В день обработки передаём акты и документы для СЭС.','Өңдеу күні актілер мен СЭС үшін құжаттарды тапсырамыз.'))]
    frames = "".join(f'<div class="frame{" on" if i == 0 else ""}"><div class="big">0{i+1}</div><div class="sic">{fl(p, icn)}</div><h3>{a}</h3><p>{b}</p></div>' for i, (icn, a, b) in enumerate(st))
    dots = "".join(f'<i class="{"on" if i == 0 else ""}"></i>' for i in range(len(st)))
    steps = "".join(f'<div class="sstep{" on" if i == 0 else ""}" data-i="{i}"><span class="n">0{i+1}</span><b>{a}</b><p>{b}</p></div>' for i, (icn, a, b) in enumerate(st))
    return f"""<section class="paper lift story" id="process"><div class="wrap">
  <div class="head reveal"><div><div class="kicker">{t('Как мы работаем','Жұмыс тәртібі')}</div><h2>{t('Понятный процесс<br><em>от первого выезда</em>','Алғашқы сапардан бастап<br><em>түсінікті процесс</em>')}</h2></div>
  <p class="lead">{t('Каждый этап прозрачен: вы заранее знаете график, объём работ и стоимость.','Әр кезең ашық: кестені, жұмыс көлемін және құнын алдын ала білесіз.')}</p></div>
  <div class="sgrid2">
    <div class="stage" aria-hidden="true">{frames}<div class="sdots">{dots}</div></div>
    <div class="slist">{steps}</div>
  </div>
</div></section>"""


def faq_block(p, items, title_html, lead):
    t = p.t
    d = "".join(f'<details{" open" if i == 0 else ""}><summary>{E(q)}</summary><p>{E(a)}</p></details>' for i, (q, a) in enumerate(items))
    return f"""<section class="faq" id="faq"><div class="wrap grid">
  <div class="reveal"><div class="kicker">{t('Вопросы','Сұрақтар')}</div><h2>{title_html}</h2><p class="lead">{lead}</p></div>
  <div class="reveal">{d}</div>
</div></section>"""


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def crumbs_ld(p, items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "KazSan Expert",
       "legalName": LEGAL["name"], "taxID": LEGAL["bin"], "telephone": PHONE_TEL,
       "url": SITE_URL, "logo": SITE_URL + "/logo_black.png",
       "contactPoint": {"@type": "ContactPoint", "telephone": PHONE_TEL, "contactType": "customer service", "availableLanguage": ["ru", "kk"]}}


def service_card(p, s, num=None, cls="scard", big=False):
    l = p.l
    top = f'<div class="illu-wrap{"" if big else " sm"}">{fl(p, FL_SVC[s["slug"]])}</div>'
    n = f'<span class="num">0{num}</span>' if num else ""
    tags = "".join(f"<li>{x}</li>" for x in s["tags"][l])
    return f"""<a class="{cls} reveal" href="{p.base}uslugi/{s['slug']}.html">{n}{top}<h3>{s['title'][l]}</h3><p>{s['short'][l]}</p><ul class="tags">{tags}</ul><span class="more">{p.t('Подробнее','Толығырақ')} {ic('i-arrow')}</span></a>"""


def band(p, href):
    t = p.t
    return f"""<section class="band dark lift"><div class="rings"><span style="width:700px;top:-60%;right:-10%"></span></div><div class="wrap">
  <h2>{t('Подготовим программу обработки <em>под ваш объект</em>','Нысаныңызға арнап <em>өңдеу бағдарламасын</em> дайындаймыз')}</h2>
  <a href="{href}" class="btn btn-accent">{t('Собрать программу','Бағдарлама құру')} {ic('i-arrow')}</a>
</div></section>"""



# ---------- trust / why / proof ----------
def ph(p, text):
    return f'<div class="ph">{text}<small>{p.t("заполните в content.py","content.py ішінде толтырыңыз")}</small></div>'


def stats_block(p):
    t, l = p.t, p.l
    cells = []
    for st in STATS:
        if st["value"] is not None:
            cells.append(f'<div><b><span class="count" data-to="{st["value"]}">{st["value"]}</span>{st["suffix"]}</b><p>{st["label"][l]}</p></div>')
        elif DRAFT:
            cells.append(f'<div class="is-ph"><b>—</b><p>{st["label"][l]}</p>{ph(p, t("Цифра","Сан"))}</div>')
    if len(cells) < 2:   # нет данных — показываем факты вместо цифр
        facts = [(t('Разрешительные документы','Рұқсат құжаттары'), t('Выданы уполномоченными госорганами','Уәкілетті мемлекеттік органдар берген')),
                 (t('Средства с СГР','СГР бар құралдар'), t('Только зарегистрированные в РК препараты','Тек ҚР-да тіркелген препараттар')),
                 (t('Акты в день работ','Жұмыс күні актілер'), t('Полный пакет для проверок СЭС','СЭС тексерулері үшін толық пакет')),
                 (t('Гарантия','Кепілдік'), t('Отвечаем за результат каждой обработки','Әр өңдеудің нәтижесіне жауап береміз'))]
        return '<div class="trust"><div class="wrap">' + "".join(f'<div><b>{a}</b><p>{b}</p></div>' for a, b in facts) + '</div></div>'
    return f'<div class="stats"><div class="wrap" data-stagger>{"".join(cells)}</div></div>'


def why_block(p):
    t = p.t
    items = [("shield", t('Один подрядчик вместо пяти','Бестің орнына бір мердігер'), t('Все санитарные обработки объекта — в одном договоре.','Нысанның барлық санитариялық өңдеуі — бір шартта.')),
             ("clipboard", t('Документы в день работ','Жұмыс күні құжаттар'), t('Акты и пакет для СЭС передаём сразу после обработки.','Актілер мен СЭС пакетін өңдеуден кейін бірден тапсырамыз.')),
             ("spiral_calendar", t('Плановость вместо авралов','Асығыстықтың орнына жоспарлылық'), t('Обработки раз в квартал по согласованному графику.','Келісілген кесте бойынша тоқсанына бір рет өңдеу.')),
             ("locked", t('Фиксированная стоимость','Тіркелген құн'), t('Цена закреплена в договоре на весь срок, без доплат.','Баға бүкіл мерзімге шартта бекітілген, қосымша төлемсіз.')),
             ("test_tube", t('Сертифицированные препараты','Сертификатталған препараттар'), t('Только средства, зарегистрированные в РК, с действующим СГР.','Тек ҚР-да тіркелген, қолданыстағы СГР бар құралдар.')),
             ("check_mark_button", t('Гарантия на работы','Жұмыстарға кепілдік'), t('Отвечаем за результат каждой обработки.','Әр өңдеудің нәтижесіне жауап береміз.'))]
    cards = "".join(f'<div class="wcard"><div class="flic">{fl(p, i)}</div><b>{a}</b><p>{b}</p></div>' for i, a, b in items)
    return f"""<section class="why" id="why"><div class="wrap grid">
  <div class="why-l reveal"><div class="kicker">{t('Почему KazSan Expert','Неге KazSan Expert')}</div>
    <h2>{t('Проверка СЭС не должна быть <em>сюрпризом</em>','СЭС тексеруі <em>тосынсый</em> болмауы керек')}</h2>
    <p class="lead">{t('Мы делаем так, чтобы ваш объект был готов к ней в любой день — по годовому договору и с полным пакетом документов.','Нысаныңыз оған кез келген күні дайын болуы үшін жұмыс істейміз — жылдық шарт бойынша және құжаттардың толық пакетімен.')}</p>
    <a href="#calc" class="btn btn-dark">{t('Собрать программу','Бағдарлама құру')} {ic('i-arrow')}</a></div>
  <div class="wgrid" data-stagger>{cards}</div>
</div></section>"""


def proof_block(p):
    t, l = p.t, p.l
    if LICENSE_IMAGE:
        lic = (f'<button class="lic reveal" type="button" data-open="licDlg" aria-label="{t("Открыть лицензию","Лицензияны ашу")}">'
               f'<img src="{p.R}{LICENSE_IMAGE}" alt="{t("Лицензия KazSan Expert","KazSan Expert лицензиясы")}" loading="lazy"><span>{ic("i-zoom")}{t("Открыть лицензию","Лицензияны ашу")}</span></button>'
               f'<dialog id="licDlg" class="dlg"><img src="{p.R}{LICENSE_IMAGE}" alt=""><form method="dialog"><button aria-label="{t("Закрыть","Жабу")}">×</button></form></dialog>')
    else:
        stack = (f'<div class="sheet s1"><small>{t("Приложение к договору","Шартқа қосымша")}</small><b class="h4">{t("Свидетельство о гос. регистрации","Мемлекеттік тіркеу куәлігі")}</b><i style="width:90%"></i><i style="width:70%"></i><i style="width:80%"></i></div>'
                 f'<div class="sheet s2"><small>{t("Программа обработки","Өңдеу бағдарламасы")}</small><b class="h4">{t("График на год","Жылдық кесте")}</b><i style="width:85%"></i><i style="width:60%"></i><i style="width:75%"></i></div>'
                 f'<div class="sheet s3"><small>{t("Документ для СЭС","СЭС құжаты")}</small><b class="h4">{t("Акт выполненных работ","Орындалған жұмыстар актісі")}</b><i style="width:92%"></i><i style="width:66%"></i><i style="width:84%"></i><i style="width:50%"></i><i style="width:40%"></i><div class="stamp">KAZSAN<br>EXPERT</div></div>')
        lic = f'<div class="paperstack reveal">{stack}{ph(p, t("Скан лицензии","Лицензия сканы")) if DRAFT else ""}</div>'
    docs = [t('Договор на годовое обслуживание','Жылдық қызмет көрсету шарты'), t('Программа и график обработок','Өңдеу бағдарламасы мен кестесі'),
            t('Акты выполненных работ в день обработки','Өңдеу күні орындалған жұмыстар актілері'), t('Копии разрешительных документов','Рұқсат құжаттарының көшірмелері'),
            t('СГР на применяемые препараты','Қолданылатын препараттардың СГР')]
    dl = "".join(f'<li>{ic("i-doc")}{d}</li>' for d in docs)
    if CLIENTS:
        cl = "".join(f'<div class="logo-cell"><img src="{p.R}clients/{c["file"]}" alt="{E(c["name"])}" loading="lazy"></div>' for c in CLIENTS)
    elif DRAFT:
        cl = "".join(f'<div class="logo-cell is-ph">{ph(p, t("Логотип клиента","Клиент логотипі"))}</div>' for _ in range(6))
    else:
        cl = ""
    clients = f'<div class="clients"><h3 class="mini">{t("Нам доверяют","Бізге сенеді")}</h3><div class="logos" data-stagger>{cl}</div></div>' if cl else ""
    if REVIEWS:
        rv = "".join(f'<figure class="review"><blockquote>«{E(r["text"][l])}»</blockquote><figcaption><b>{E(r["name"])}</b>{E(r["role"][l])}</figcaption></figure>' for r in REVIEWS)
    elif DRAFT:
        rv = "".join(f'<figure class="review is-ph">{ph(p, t("Отзыв клиента","Клиент пікірі"))}</figure>' for _ in range(3))
    else:
        rv = ""
    reviews = f'<div class="reviews"><h3 class="mini">{t("Отзывы","Пікірлер")}</h3><div class="rvgrid" data-stagger>{rv}</div></div>' if rv else ""
    return f"""<section class="proof" id="docs"><div class="wrap">
  <div class="grid">
    {lic}
    <div class="reveal"><div class="kicker">{t('Документы и законность','Құжаттар және заңдылық')}</div>
      <h2>{t('Работаем строго <em>по закону</em>','Тек <em>заң бойынша</em> жұмыс істейміз')}</h2>
      <p class="lead">{t('Деятельность ведётся в соответствии с Кодексом РК «О здоровье народа и системе здравоохранения» и санитарными правилами Республики Казахстан.','Қызмет ҚР «Халық денсаулығы және денсаулық сақтау жүйесі туралы» Кодексіне және Қазақстан Республикасының санитариялық қағидаларына сәйкес жүргізіледі.')}</p>
      <ul class="doclist">{dl}</ul>
      <p class="legal-note">{t('Копии разрешительных документов и СГР предоставляются по запросу и прилагаются к договору.','Рұқсат құжаттары мен СГР көшірмелері сұрау бойынша беріледі және шартқа қоса беріледі.')}</p></div>
  </div>
  {clients}{reviews}
</div></section>"""


# ---------- constructor ----------
def constructor(p):
    t, l = p.t, p.l
    types = SECTORS + [OTHER]
    topts = "".join(f'<label class="opt"><input type="radio" name="otype" value="{s["slug"]}" data-label="{E(s["opt"][l])}"><span><i class="box"></i>{s["opt"][l]}</span></label>' for s in types)
    sopts = "".join(f'<label class="opt"><input type="checkbox" name="svc" value="{s["slug"]}" data-label="{E(s["chip"][l])}"><span><i class="box"></i>{s["chip"][l]}<em class="rec" hidden>{t("Рекомендуем","Ұсынамыз")}</em></span></label>' for s in SERVICES)
    pers = [("q", t('Раз в квартал','Тоқсанына бір рет'), True), ("m", t('Раз в месяц','Айына бір рет'), False), ("o", t('Разовая обработка','Бір реттік өңдеу'), False)]
    popts = "".join(f'<label class="opt"><input type="radio" name="per" value="{v}" data-label="{E(n)}"{" checked" if c else ""}><span><i class="box"></i>{n}</span></label>' for v, n, c in pers)
    always = [t('Сертифицированные препараты с СГР','СГР бар сертификатталған препараттар'), t('Акты и документы для СЭС в день обработки','Өңдеу күні актілер мен СЭС құжаттары'), t('Гарантия и фиксированная стоимость','Кепілдік және тіркелген құн')]
    al = "".join(f'<li>{ic("i-check")}{a}</li>' for a in always)
    return f"""<section class="calc dark lift" id="calc"><div class="wrap">
  <div class="head reveal"><div><div class="kicker">{t('Конструктор программы','Бағдарлама конструкторы')}</div><h2>{t('Соберите программу<br><em>за минуту</em>','Бағдарламаны<br><em>бір минутта құрыңыз</em>')}</h2></div>
  <p class="lead">{t('Выберите объект и нужные услуги — мы подготовим программу обработки и зафиксируем стоимость в договоре.','Нысанды және қажетті қызметтерді таңдаңыз — біз өңдеу бағдарламасын дайындап, құнын шартта бекітеміз.')}</p></div>
  <div class="grid">
    <div class="reveal">
      <div class="cstep"><h3><span>01</span>{t('Тип объекта','Нысан түрі')}</h3><div class="opts">{topts}</div></div>
      <div class="cstep"><h3><span>02</span>{t('Площадь','Аудан')}</h3>
        <div class="area"><input type="range" id="areaRange" min="50" max="20000" step="50" value="500" aria-label="{t('Площадь','Аудан')}"><label><input type="number" id="areaNum" min="1" value="500" aria-label="{t('Площадь, м²','Аудан, м²')}">м²</label></div></div>
      <div class="cstep"><h3><span>03</span>{t('Услуги','Қызметтер')}</h3><div class="opts two">{sopts}</div></div>
      <div class="cstep"><h3><span>04</span>{t('Периодичность','Кезеңділік')}</h3><div class="opts">{popts}</div></div>
    </div>
    <aside class="summary reveal">
      <h3>{t('Ваша программа','Сіздің бағдарламаңыз')}</h3><p class="sub">{t('Обновляется по мере выбора','Таңдауыңызға қарай жаңарады')}</p>
      <div class="sumrow"><span>{t('Объект','Нысан')}</span><b id="sType">—</b></div>
      <div class="sumrow"><span>{t('Площадь','Аудан')}</span><b id="sArea">—</b></div>
      <div class="sumrow"><span>{t('Периодичность','Кезеңділік')}</span><b id="sPer">—</b></div>
      <div class="sumsvc" id="sSvc"></div>
      <ul class="always">{al}</ul>
      <form id="lead" novalidate>
        <input type="text" name="name" autocomplete="name" placeholder="{t('Ваше имя','Атыңыз')}" aria-label="{t('Ваше имя','Атыңыз')}">
        <input type="tel" name="phone" autocomplete="tel" placeholder="{t('Телефон','Телефон')}" aria-label="{t('Телефон','Телефон')}">
        <input type="text" name="company" autocomplete="organization" placeholder="{t('Организация (необязательно)','Ұйым (міндетті емес)')}" aria-label="{t('Организация','Ұйым')}">
        <button class="btn btn-accent" type="submit">{ic('i-wa')}{t('Отправить программу','Бағдарламаны жіберу')}</button>
        <div class="form-msg" id="formMsg" role="status"></div>
        <p class="hint">{t('Нажимая кнопку, вы соглашаетесь с','Батырманы басу арқылы сіз')} <a href="{p.base}privacy.html">{t('политикой обработки персональных данных','дербес деректерді өңдеу саясатымен келісесіз')}</a></p>
      </form>
    </aside>
  </div>
</div></section>"""


def ks_data(p):
    t = p.t
    rec = {s["slug"]: s["services"] for s in SECTORS + [OTHER]}
    return {"rec": rec, "t": {
        "title": t("Заявка с сайта KazSan Expert", "KazSan Expert сайтынан өтінім"),
        "name": t("Имя", "Аты"), "phone": t("Телефон", "Телефон"), "company": t("Организация", "Ұйым"),
        "type": t("Объект", "Нысан"), "area": t("Площадь", "Аудан"), "svc": t("Услуги", "Қызметтер"), "per": t("Периодичность", "Кезеңділік"),
        "need": t("Укажите имя и телефон", "Атыңыз бен телефоныңызды көрсетіңіз"),
        "noSvc": t("Выберите хотя бы одну услугу", "Кем дегенде бір қызметті таңдаңыз"),
        "sent": t("Открываем WhatsApp для отправки заявки…", "Өтінімді жіберу үшін WhatsApp ашылуда…"),
        "noWa": t("Форма пока не подключена: укажите номер WhatsApp в настройках сайта.", "Форма әлі қосылмаған: сайт баптауларында WhatsApp нөмірін көрсетіңіз."),
    }}


# ---------- pages ----------
def index(l):
    p = Page(l, "index.html"); t = p.t
    title = t("KazSan Expert — дезинфекция, дезинсекция и дератизация по годовому договору",
              "KazSan Expert — жылдық шарт бойынша дезинфекция, дезинсекция және дератизация")
    desc = t("Санитарно-эпидемиологическое обслуживание объектов под ключ: дезинфекция, дезинсекция, дератизация, камерная дезинфекция и дезинфекция резервуаров питьевой воды. Документы для СЭС в день обработки.",
             "Нысандарға кілтін тапсыра санитариялық-эпидемиологиялық қызмет көрсету: дезинфекция, дезинсекция, дератизация, камералық дезинфекция және ауыз су резервуарларын дезинфекциялау. Өңдеу күні СЭС үшін құжаттар.")
    faq = [(t('Как часто проводятся обработки?','Өңдеу қаншалықты жиі жүргізіледі?'), t('Плановые обработки проводятся раз в квартал. Точный график согласовываем с режимом работы вашего объекта и фиксируем в договоре.','Жоспарлы өңдеу тоқсанына бір рет жүргізіледі. Нақты кестені нысаныңыздың жұмыс режимімен келісіп, шартта бекітеміз.')),
           (t('Нужно ли закрывать объект на время обработки?','Өңдеу кезінде нысанды жабу керек пе?'), t('Обработки проводим в согласованное время, чтобы не останавливать работу объекта. Специалист заранее объяснит, что нужно подготовить.','Нысанның жұмысын тоқтатпау үшін өңдеуді келісілген уақытта жүргіземіз. Маман не дайындау керектігін алдын ала түсіндіреді.')),
           (t('Какие документы я получу?','Қандай құжаттар аламын?'), t('Договор, программу обработок, акты выполненных работ в день обработки, а также копии разрешительных документов и СГР на применяемые препараты.','Шарт, өңдеу бағдарламасы, өңдеу күні орындалған жұмыстар актілері, сондай-ақ рұқсат құжаттарының көшірмелері мен қолданылатын препараттардың СГР.')),
           (t('Безопасны ли препараты?','Препараттар қауіпсіз бе?'), t('Мы используем только официально зарегистрированные в Республике Казахстан средства с действующим СГР и работаем по утверждённым методикам.','Біз тек Қазақстан Республикасында ресми тіркелген, қолданыстағы СГР бар құралдарды қолданамыз және бекітілген әдістемелер бойынша жұмыс істейміз.')),
           (t('Как формируется стоимость?','Құн қалай қалыптасады?'), t('Стоимость зависит от площади и типа объекта, а также состава работ. После обследования мы фиксируем её в договоре на весь срок обслуживания.','Құн нысанның ауданы мен түріне, сондай-ақ жұмыс құрамына байланысты. Тексеруден кейін оны бүкіл қызмет көрсету мерзіміне шартта бекітеміз.')),
           (t('Можно ли заказать только одну услугу?','Тек бір қызметке тапсырыс беруге бола ма?'), t('Да. Программа адаптируется под задачи заказчика — например, только камерную дезинфекцию или дезинфекцию резервуаров питьевой воды.','Иә. Бағдарлама тапсырыс берушінің міндеттеріне бейімделеді — мысалы, тек камералық дезинфекция немесе ауыз су резервуарларын дезинфекциялау.'))]
    tabs = "".join(f'<button role="tab" class="{"on" if i == 0 else ""}" data-t="{i}" aria-selected="{"true" if i == 0 else "false"}">{fl(p, FL_SEC[s["slug"]], cls="tabic")}<span>{s["title"][l]}</span></button>' for i, s in enumerate(SECTORS))
    panels = "".join(
        f'<div class="tabpanel{" on" if i == 0 else ""}" role="tabpanel">{fl(p, FL_SEC[s["slug"]], cls="panelic")}<h3>{s["title"][l]}</h3><p>{s["short"][l]}</p><div class="checks">'
        + "".join(f'<div>{ic("i-check")}{b}</div>' for b in s["bullets"][l])
        + f'</div><a class="more" href="{p.base}otrasli/{s["slug"]}.html">{t("Подробнее об обслуживании","Қызмет көрсету туралы толығырақ")} {ic("i-arrow")}</a></div>'
        for i, s in enumerate(SECTORS))
    cards = "".join(service_card(p, s, i + 1, big=True) for i, s in enumerate(SERVICES))
    chips = "".join(f"<span>{s['chip'][l]}</span>" for s in SERVICES)
    body = f"""
<section class="hero dark" id="top">
  <div class="rings"><span style="width:900px"></span><span style="width:640px;right:-4%;top:-14%;border-color:rgba(60,198,188,.3)"></span><span style="width:380px;right:4%;top:0;border-color:rgba(60,198,188,.45)"></span></div>
  <div class="wrap">
    <div>
      <div class="kicker">{t('Санитарно-эпидемиологическое обслуживание','Санитариялық-эпидемиологиялық қызмет')}</div>
      <h1>{t('Санитарная безопасность вашего объекта — <em>под ключ</em>','Нысаныңыздың санитариялық қауіпсіздігі — <em>толық көлемде</em>')}</h1>
      <p class="lead">{t('Дезинфекция, дезинсекция, дератизация, камерная обработка и дезинфекция резервуаров питьевой воды. Годовой договор, фиксированная стоимость и документы для СЭС в день обработки.','Дезинфекция, дезинсекция, дератизация, камералық өңдеу және ауыз су резервуарларын дезинфекциялау. Жылдық шарт, тіркелген құн және өңдеу күні СЭС үшін құжаттар.')}</p>
      <div class="ctas"><a href="#calc" class="btn btn-accent">{t('Собрать программу','Бағдарлама құру')} {ic('i-arrow')}</a><a href="#services" class="btn btn-ghost">{t('Смотреть услуги','Қызметтерді көру')}</a></div>
      <div class="chips">{chips}</div>
    </div>
    {hero_art(t, p.R)}
  </div>
</section>
{stats_block(p)}
<section class="paper lift" id="services"><div class="wrap">
  <div class="head reveal"><div><div class="kicker">{t('Наши услуги','Біздің қызметтер')}</div><h2>{t('Пять направлений —<br><em>один подрядчик</em>','Бес бағыт —<br><em>бір мердігер</em>')}</h2></div>
  <p class="lead">{t('Закрываем все санитарно-эпидемиологические задачи объекта: от профилактики до обработки инвентаря и систем водоснабжения.','Нысанның барлық санитариялық-эпидемиологиялық міндеттерін шешеміз: профилактикадан бастап мүкәммал мен сумен жабдықтау жүйелерін өңдеуге дейін.')}</p></div>
  <div class="sgrid" data-stagger>{cards}</div>
</div></section>
{why_block(p)}
<section class="dark lift" id="sectors"><div class="wrap">
  <div class="head reveal"><div><div class="kicker">{t('Для кого','Кімге')}</div><h2>{t('Программа под<br><em>специфику объекта</em>','Нысан ерекшелігіне<br><em>арналған бағдарлама</em>')}</h2></div>
  <p class="lead">{t('У клиники, гостиницы и склада разные риски и требования. Мы составляем программу обработки под конкретный объект.','Клиниканың, қонақүйдің және қойманың тәуекелдері мен талаптары әртүрлі. Біз өңдеу бағдарламасын нақты нысанға арнап құрамыз.')}</p></div>
  <div class="tabs reveal"><div class="tablist" role="tablist">{tabs}</div><div>{panels}</div></div>
</div></section>
{process(p)}
{proof_block(p)}
{faq_block(p, faq, t('Частые<br><em>вопросы</em>','Жиі қойылатын<br><em>сұрақтар</em>'), t('Не нашли ответ? Соберите программу — и мы проконсультируем.','Жауап таппадыңыз ба? Бағдарлама құрыңыз — біз кеңес береміз.'))}
{constructor(p)}"""
    svc_ld = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": f"{SITE_URL}/{'' if l == 'ru' else 'kz/'}uslugi/{s['slug']}.html", "name": s["title"][l]} for i, s in enumerate(SERVICES)]}
    return p, head(p, title, desc, [ORG, svc_ld, faq_ld(faq)]) + header(p) + "<main>" + body + "</main>" + footer(p, ks_data(p))


def service_page(l, s):
    p = Page(l, f"uslugi/{s['slug']}.html"); t = p.t
    T = s["title"][l]
    title = f"{T} — KazSan Expert"
    desc = s["lead"][l]
    inc = "".join(f'<li><span class="n">0{i+1}</span><div><b>{x}</b></div></li>' for i, x in enumerate(s["includes"][l]))
    when = "".join(f'<div>{ic("i-check")}{x}</div>' for x in s["when"][l])
    rel = "".join(service_card(p, o) for o in SERVICES if o["slug"] != s["slug"])
    tags = "".join(f"<span>{x}</span>" for x in s["tags"][l])
    calc = f'{p.home}?s={s["slug"]}#calc'
    body = f"""
<section class="phero dark"><div class="rings"><span style="width:760px;right:-14%;top:-40%"></span><span style="width:460px;right:-2%;top:-14%;border-color:rgba(60,198,188,.4)"></span></div><div class="wrap">
  <nav class="crumbs" aria-label="breadcrumbs"><a href="{p.home}">{t('Главная','Басты бет')}</a><span>/</span><a href="{p.home}#services">{t('Услуги','Қызметтер')}</a><span>/</span>{T}</nav>
  <div class="phero-grid"><div>
  <h1>{T}</h1>
  <p class="lead">{s['lead'][l]}</p>
  <div class="ctas"><a href="{calc}" class="btn btn-accent">{t('Собрать программу','Бағдарлама құру')} {ic('i-arrow')}</a><a href="{p.home}#services" class="btn btn-ghost">{t('Все услуги','Барлық қызметтер')}</a></div>
  <div class="chips">{tags}</div>
  </div><div class="phero-art">{fl(p, FL_SVC[s['slug']], E(T))}</div></div>
</div></section>
<section class="light lift"><div class="wrap split">
  <div class="reveal"><div class="kicker">{t('Что входит','Не кіреді')}</div><h2>{t('Состав работ','Жұмыс құрамы')}</h2><ul class="nlist">{inc}</ul></div>
  <div class="reveal"><div class="kicker">{t('Когда нужно','Қашан қажет')}</div><h2>{t('Кому и когда','Кімге және қашан')}</h2><div class="checks">{when}</div></div>
</div></section>
{included(p)}
{process(p)}
{faq_block(p, s['faq'][l], t('Вопросы<br><em>об услуге</em>','Қызмет туралы<br><em>сұрақтар</em>'), t('Остались вопросы? Соберите программу — и мы проконсультируем.','Сұрақтарыңыз бар ма? Бағдарлама құрыңыз — біз кеңес береміз.'))}
<section class="paper"><div class="wrap">
  <div class="head reveal"><div><div class="kicker">{t('Другие услуги','Басқа қызметтер')}</div><h2>{t('Всё в рамках<br><em>одного договора</em>','Бәрі<br><em>бір шарт аясында</em>')}</h2></div></div>
  <div class="rgrid" data-stagger>{rel}</div>
</div></section>
{band(p, calc)}"""
    lds = [ORG,
           {"@context": "https://schema.org", "@type": "Service", "name": T, "description": desc, "serviceType": T,
            "provider": {"@type": "Organization", "name": "KazSan Expert", "url": SITE_URL}, "areaServed": {"@type": "Country", "name": "Kazakhstan"}, "url": p.url()},
           crumbs_ld(p, [(t('Главная', 'Басты бет'), Page(l, "index.html").url()), (t('Услуги', 'Қызметтер'), Page(l, "index.html").url() + "#services"), (T, p.url())]),
           faq_ld(s["faq"][l])]
    return p, head(p, title, desc, lds) + header(p) + "<main>" + body + "</main>" + footer(p)


def sector_page(l, s):
    p = Page(l, f"otrasli/{s['slug']}.html"); t = p.t
    T = s["title"][l]
    title = t(f"Дезинфекция для объектов: {T.lower()} — KazSan Expert", f"{T}: санитариялық қызмет көрсету — KazSan Expert")
    desc = s["lead"][l]
    bl = "".join(f'<div>{ic("i-check")}{x}</div>' for x in s["bullets"][l])
    cards = "".join(service_card(p, SVC[x]) for x in s["services"])
    calc = f'{p.home}?o={s["slug"]}#calc'
    body = f"""
<section class="phero dark"><div class="rings"><span style="width:760px;right:-14%;top:-40%"></span><span style="width:460px;right:-2%;top:-14%;border-color:rgba(60,198,188,.4)"></span></div><div class="wrap">
  <nav class="crumbs" aria-label="breadcrumbs"><a href="{p.home}">{t('Главная','Басты бет')}</a><span>/</span><a href="{p.home}#sectors">{t('Для кого','Кімге')}</a><span>/</span>{T}</nav>
  <div class="phero-grid"><div>
  <div class="kicker">{t('Санитарное обслуживание','Санитариялық қызмет көрсету')}</div>
  <h1>{T}</h1>
  <p class="lead">{s['lead'][l]}</p>
  <div class="ctas"><a href="{calc}" class="btn btn-accent">{t('Собрать программу','Бағдарлама құру')} {ic('i-arrow')}</a><a href="{p.home}#sectors" class="btn btn-ghost">{t('Другие объекты','Басқа нысандар')}</a></div>
  </div><div class="phero-art">{fl(p, FL_SEC[s['slug']], E(T))}</div></div>
</div></section>
<section class="light lift"><div class="wrap split">
  <div class="reveal"><div class="kicker">{t('Особенности объекта','Нысан ерекшеліктері')}</div><h2>{t('Что важно<br><em>для вашего объекта</em>','Нысаныңыз үшін<br><em>не маңызды</em>')}</h2><p class="lead">{s['short'][l]}</p></div>
  <div class="reveal checks">{bl}</div>
</div></section>
<section class="paper"><div class="wrap">
  <div class="head reveal"><div><div class="kicker">{t('Рекомендуемые услуги','Ұсынылатын қызметтер')}</div><h2>{t('Что входит<br><em>в программу</em>','Бағдарламаға<br><em>не кіреді</em>')}</h2></div></div>
  <div class="rgrid" data-stagger>{cards}</div>
</div></section>
{process(p)}
{faq_block(p, s['faq'][l], t('Частые<br><em>вопросы</em>','Жиі қойылатын<br><em>сұрақтар</em>'), t('Остались вопросы? Соберите программу — и мы проконсультируем.','Сұрақтарыңыз бар ма? Бағдарлама құрыңыз — біз кеңес береміз.'))}
{band(p, calc)}"""
    lds = [ORG,
           crumbs_ld(p, [(t('Главная', 'Басты бет'), Page(l, "index.html").url()), (t('Для кого', 'Кімге'), Page(l, "index.html").url() + "#sectors"), (T, p.url())]),
           faq_ld(s["faq"][l])]
    return p, head(p, title, desc, lds) + header(p) + "<main>" + body + "</main>" + footer(p)


# ---------- политика конфиденциальности ----------
def privacy_page(l):
    p = Page(l, "privacy.html"); t = p.t
    T = t("Политика конфиденциальности", "Құпиялылық саясаты")
    contacts = ", ".join(x for x in [LEGAL.get("phone"), LEGAL.get("email"), LEGAL.get("address")] if x) \
        or t("через контакты, указанные на Сайте", "Сайтта көрсетілген байланыс деректері арқылы")
    op = LEGAL["name"] + (f", {t('БИН','БСН')} {LEGAL['bin']}" if LEGAL.get("bin") else "")
    vals = {"site": SITE_URL.replace("https://", ""), "operator": op, "contacts": contacts, "updated": UPDATED}
    body = ""
    for h, paras in PRIVACY[l]:
        items, html_ = [], ""
        for x in paras:
            x = E(x.format(**vals))
            if x.startswith("• "): items.append(f"<li>{x[2:]}</li>"); continue
            if items: html_ += "<ul>" + "".join(items) + "</ul>"; items = []
            html_ += f"<p>{x}</p>"
        if items: html_ += "<ul>" + "".join(items) + "</ul>"
        body += f"<h2>{E(h)}</h2>{html_}"
    main_ = f"""
<section class="phero dark"><div class="rings"><span style="width:760px;right:-14%;top:-40%"></span></div><div class="wrap">
  <nav class="crumbs" aria-label="breadcrumbs"><a href="{p.home}">{t('Главная','Басты бет')}</a><span>/</span>{T}</nav>
  <h1>{T}</h1>
  <p class="lead">{t('Как мы собираем, используем и защищаем персональные данные посетителей сайта.','Сайтқа кірушілердің дербес деректерін қалай жинайтынымыз, пайдаланатынымыз және қорғайтынымыз.')}</p>
</div></section>
<section class="light lift"><div class="wrap"><article class="doc">{body}</article></div></section>"""
    desc = t("Политика обработки персональных данных KazSan Expert в соответствии с Законом РК «О персональных данных и их защите».",
             "Қазақстан Республикасының «Дербес деректер және оларды қорғау туралы» Заңына сәйкес KazSan Expert дербес деректерді өңдеу саясаты.")
    return p, head(p, f"{T} — KazSan Expert", desc, [ORG]) + header(p) + "<main>" + main_ + "</main>" + footer(p)


def page_404():
    return f"""<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Страница не найдена — KazSan Expert</title><meta name="robots" content="noindex">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="preload" href="/fonts/manrope-cyrillic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">{analytics_head()}</head>
<body class="nf">{analytics_body()}
<main class="nf-wrap">
  <div class="rings"><span style="width:900px;right:-20%;top:-40%"></span><span style="width:560px;right:-6%;top:-14%"></span></div>
  <a href="/" class="nf-logo"><img src="/logo_white.png" alt="KazSan Expert" width="160" height="30"></a>
  <div class="nf-box">
    <img class="nf-ic" src="/img/fluent/microbe.webp" alt="" width="256" height="256">
    <div class="nf-code">404</div>
    <h1>Страница не найдена</h1>
    <p class="lead">Возможно, ссылка устарела или в адресе опечатка. Но с остальным мы справимся.</p>
    <p class="nf-kz">Бет табылмады. Сілтеме ескірген немесе мекенжайда қате болуы мүмкін.</p>
    <div class="ctas"><a href="/" class="btn btn-accent">На главную</a><a href="/kz/" class="btn btn-ghost">Басты бетке</a><a href="/#calc" class="btn btn-ghost">Собрать программу</a></div>
  </div>
</main>
</body></html>"""


def minify_css(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,>])\s*", r"\1", css)
    css = re.sub(r":\s+", ":", css)
    return css.replace(";}", "}").strip()


HTACCESS = """ErrorDocument 404 /404.html

<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css application/javascript text/plain image/svg+xml application/xml
</IfModule>

<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType text/html "access plus 0 seconds"
  ExpiresByType text/css "access plus 30 days"
  ExpiresByType application/javascript "access plus 30 days"
  ExpiresByType image/webp "access plus 180 days"
  ExpiresByType image/png "access plus 180 days"
  ExpiresByType font/woff2 "access plus 365 days"
</IfModule>
"""


# ---------- assets ----------
def make_images():
    from PIL import Image, ImageDraw, ImageFont
    import numpy as np
    logo_w = Image.open(os.path.join(OUT, "logo_white.png")).convert("RGBA")
    logo_b = Image.open(os.path.join(OUT, "logo_black.png")).convert("RGBA")
    # фон
    W, H = 1200, 630
    y, x = np.mgrid[0:H, 0:W].astype(float)
    d = np.sqrt(((x - .85 * W) / (1.2 * W)) ** 2 + ((y - .05 * H) / (.9 * H)) ** 2)
    st = [(0, (22, 48, 95)), (.35, (15, 33, 72)), (.75, (8, 20, 43)), (9, (8, 20, 43))]
    arr = np.stack([np.interp(d, [s[0] for s in st], [s[1][c] for s in st]) for c in range(3)], -1)
    og = Image.fromarray(arr.astype("uint8")).convert("RGBA")
    dr = ImageDraw.Draw(og)
    for r, a in ((420, 60), (300, 90), (180, 130)):
        dr.ellipse((1020 - r, 40 - r, 1020 + r, 40 + r), outline=(60, 198, 188, a), width=2)
    lw = logo_w.resize((360, int(360 * logo_w.height / logo_w.width)), Image.LANCZOS)
    og.alpha_composite(lw, (80, 80))
    def font(sz, bold=True):
        for f in (["segoeuib.ttf", "arialbd.ttf"] if bold else ["segoeui.ttf", "arial.ttf"]):
            try: return ImageFont.truetype(os.path.join(os.environ.get("WINDIR", "C:/Windows"), "Fonts", f), sz)
            except OSError: pass
        return ImageFont.load_default()
    dr.text((80, 300), "Санитарная безопасность", font=font(64), fill="white")
    dr.text((80, 375), "вашего объекта — под ключ", font=font(64), fill=(60, 198, 188))
    dr.text((80, 490), "Дезинфекция · Дезинсекция · Дератизация · Камерная дезинфекция · Резервуары", font=font(24, False), fill=(183, 194, 214))
    og.convert("RGB").save(os.path.join(OUT, "og.png"), optimize=True)
    # favicon: левая квадратная часть логотипа (знак)
    a = np.array(logo_b)[:, :, 3]
    cols = np.where(a.max(0) == 0)[0]
    gap = next((c for c in cols if c > 60), logo_b.width)
    mark = logo_b.crop((0, 0, gap, logo_b.height)); mark = mark.crop(mark.getbbox())
    side = max(mark.size) + 24
    fav = Image.new("RGBA", (side, side), (255, 255, 255, 255))
    fav.alpha_composite(mark, ((side - mark.width) // 2, (side - mark.height) // 2))
    fav.resize((64, 64), Image.LANCZOS).save(os.path.join(OUT, "favicon.png"))
    fav.resize((180, 180), Image.LANCZOS).save(os.path.join(OUT, "apple-touch-icon.png"))


def main():
    os.makedirs(OUT, exist_ok=True)
    shutil.copy(os.path.join(HERE, "main.js"), os.path.join(OUT, "main.js"))
    for fn in os.listdir(os.path.join(HERE, "static")):          # логотипы и прочие статичные файлы
        shutil.copy(os.path.join(HERE, "static", fn), os.path.join(OUT, fn))
    os.makedirs(os.path.join(OUT, "fonts"), exist_ok=True)
    for fn in os.listdir(os.path.join(HERE, "fonts")):
        if fn.endswith(".woff2"): shutil.copy(os.path.join(HERE, "fonts", fn), os.path.join(OUT, "fonts", fn))
    faces = open(os.path.join(HERE, "fonts", "fonts.css.tpl"), encoding="utf-8").read().replace("__R__", "")
    with open(os.path.join(OUT, "style.css"), "w", encoding="utf-8") as f:
        f.write(minify_css(faces + open(os.path.join(HERE, "style.css"), encoding="utf-8").read()))
    shutil.copytree(os.path.join(HERE, "img"), os.path.join(OUT, "img"), dirs_exist_ok=True)
    lic = open(os.path.join(HERE, "img", "fluent", "LICENSE.txt"), encoding="utf-8").read()
    with open(os.path.join(OUT, "LICENSES.txt"), "w", encoding="utf-8") as f:
        f.write("3D-иконки: Microsoft Fluent Emoji — https://github.com/microsoft/fluentui-emoji\n\n" + lic)
    pages = []
    for l in ("ru", "kz"):
        pages.append(index(l))
        pages += [service_page(l, s) for s in SERVICES]
        pages += [sector_page(l, s) for s in SECTORS]
        pages.append(privacy_page(l))
    for p, htm in pages:
        path = os.path.join(OUT, p.full)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f: f.write(htm)
    today = date.today().isoformat()
    urls = "".join(
        f'<url><loc>{p.url()}</loc><lastmod>{today}</lastmod>'
        f'<xhtml:link rel="alternate" hreflang="ru" href="{p.url("ru")}"/><xhtml:link rel="alternate" hreflang="kk" href="{p.url("kz")}"/></url>'
        for p, _ in pages)
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}</urlset>')
    with open(os.path.join(OUT, "CNAME"), "w", encoding="utf-8") as f:
        f.write(DOMAIN + "\n")
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
        f.write(page_404())
    with open(os.path.join(OUT, ".htaccess"), "w", encoding="utf-8") as f:
        f.write(HTACCESS)
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    make_images()
    miss = [x["label"]["ru"] for x in STATS if x["value"] is None]
    if miss: print("! Нет цифр:", ", ".join(miss))
    if not CLIENTS: print("! Нет логотипов клиентов")
    if not REVIEWS: print("! Нет отзывов")
    if not LICENSE_IMAGE: print("! Нет скана лицензии")
    if not (LEGAL.get("bin") and (LEGAL.get("phone") or LEGAL.get("email"))): print("! В LEGAL нет БИН/контактов для политики конфиденциальности")
    if not (YANDEX_METRIKA_ID or GA4_ID): print("! Аналитика не подключена (YANDEX_METRIKA_ID / GA4_ID)")
    print("Режим:", "ЧЕРНОВИК (заглушки видны)" if DRAFT else "РАБОЧИЙ")
    print(f"OK: {len(pages)} страниц -> {os.path.abspath(OUT)}")


if __name__ == "__main__":
    main()
