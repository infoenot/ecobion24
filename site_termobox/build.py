#!/usr/bin/env python3
"""Termobox — генератор статического сайта.

python3 build.py  →  dist/    (для домена: ссылки /kvartiry/)
                     preview/ (для просмотра без сервера: ссылки kvartiry/index.html)
"""
import json, os, re, shutil, html as H
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, 'src')
DOMAIN = 'https://termoboxpro.ru'
BRAND = 'Termobox'
TEL = '+79219503860'
TEL_H = '+7 921 950-38-60'
FORM_ENDPOINT = ''  # URL Apps Script / обработчика заявок — подключим при выкладке
TODAY = date(2026, 12, 16).isoformat()
IMG = json.load(open(os.path.join(SRC, 'img.json')))

LEGAL = 'ООО «Меркурий‑групп», ИНН 5916035699'
ADDR = {'streetAddress': 'ул. Большая Очаковская, д. 6, стр. 2', 'addressLocality': 'Москва', 'addressCountry': 'RU'}

NAV = [('kvartiry', 'Для квартиры'), ('biznes', 'Для бизнеса'), ('uslugi/termokoroba', 'Термокороба'),
       ('uslugi/shumoizolyaciya', 'Шумоизоляция'), ('ceny', 'Цены'), ('raboty', 'Работы'), ('kontakty', 'Контакты')]

# ---------------------------------------------------------------- helpers
class Ctx:
    mode = 'dist'
    depth = 0
    slug = ''

def url(slug):
    """Ссылка на страницу slug ('' — главная)."""
    if Ctx.mode == 'dist':
        return '/' + (slug + '/' if slug else '')
    up = '../' * Ctx.depth
    return up + (slug + '/' if slug else '') + 'index.html'

def asset(p):
    return '../' * Ctx.depth + p

def canon(slug):
    return DOMAIN + '/' + (slug + '/' if slug else '')

def pic(name, alt, sizes='100vw', eager=False, cls=''):
    ws, w, h = IMG[name]
    srcset = ', '.join(f"{asset(f'img/{name}-{x}.webp')} {x}w" for x in ws)
    mid = [x for x in ws if x <= 960][-1]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return (f'<img{c} src="{asset(f"img/{name}-{mid}.webp")}" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{H.escape(alt)}" {load}>')

ARROW = ''
LOGO_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" aria-hidden="true">'
            '<rect x="4" y="3" width="16" height="18"/><path d="M12 3v18M4 12h16"/></svg>')
BURGER = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">'
          '<path d="M3 7h18M3 12h18M3 17h18"/></svg>')

def btn(text, href=None, cls=''):
    href = href or '#zayavka'
    return f'<a class="btn {cls}" href="{href}">{text}</a>'

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + '</script>'

ORG_ID = DOMAIN + '/#org'
def org():
    return {
        '@context': 'https://schema.org', '@type': 'HomeAndConstructionBusiness', '@id': ORG_ID,
        'name': BRAND, 'url': DOMAIN + '/', 'telephone': TEL, 'image': DOMAIN + '/img/hero-moskva-1600.webp',
        'logo': DOMAIN + '/favicon.svg', 'priceRange': '₽₽',
        'description': 'Утепление и шумоизоляция панорамных окон, балконов и лоджий в Москве: термокороба на стойки, вклейка стекла и стеклопакетов.',
        'address': {'@type': 'PostalAddress', **ADDR},
        'areaServed': [{'@type': 'City', 'name': 'Москва'}, {'@type': 'AdministrativeArea', 'name': 'Московская область'}],
        'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification',
            'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
            'opens': '09:00', 'closes': '21:00'}],
        'legalName': 'ООО «Меркурий-групп»', 'taxID': '5916035699',
    }

def crumbs_ld(items):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': canon(s)} for i, (s, n) in enumerate(items)]}

def faq_ld(qa):
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for q, a in qa]}

def service_ld(name, desc, slug, price=None):
    o = {'@context': 'https://schema.org', '@type': 'Service', 'name': name, 'description': desc,
         'provider': {'@id': ORG_ID}, 'areaServed': {'@type': 'City', 'name': 'Москва'}, 'url': canon(slug)}
    if price:
        o['offers'] = {'@type': 'Offer', 'priceCurrency': 'RUB', 'priceSpecification': {
            '@type': 'UnitPriceSpecification', 'price': price[0], 'priceCurrency': 'RUB', 'unitText': price[1],
            'description': 'цена от'}}
    return o

# ---------------------------------------------------------------- типографика
SHORT = r'(?:в|во|и|с|со|к|ко|о|об|у|а|но|на|до|от|по|за|из|не|ни|без|для|при|под|над|про|или|что|как|это|же)'
def typo(s):
    s = re.sub(r'(?<![\w-])(' + SHORT + r') ', '\\1\u00a0', s, flags=re.I)
    s = re.sub(r'(\d) (₽|мм|м²|м|см|кг|дн|дня|дней|ч|°C|%|шт|пог\.|окна|окон|раз|лет|года|год|цветов|плёнок|часа|часов|мин)', '\\1\u00a0\\2', s)
    s = re.sub(r'(\d) (\d{3})', '\\1\u00a0\\2', s)
    s = re.sub(r' — ', '\u00a0— ', s)
    s = s.replace('П-', 'П\u2011').replace('Г-', 'Г\u2011')
    return s

def typo_html(doc):
    out = []
    for part in re.split(r'(<script.*?</script>|<style.*?</style>|<[^>]+>)', doc, flags=re.S):
        out.append(part if part.startswith('<') else typo(part))
    return ''.join(out)

# ---------------------------------------------------------------- общие блоки
def header():
    links = ''.join(
        f'<a href="{url(s)}"{" aria-current=\"page\"" if Ctx.slug == s or Ctx.slug.startswith(s + "/") else ""}>{n}</a>'
        for s, n in NAV)
    return f'''<a class="skip" href="#main">К содержимому</a>
<header class="hdr">
  <a class="logo" href="{url('')}" aria-label="{BRAND} — на главную"><i>{LOGO_SVG}</i><span>{BRAND}<small>тёплые панорамные окна</small></span></a>
  <nav class="nav" id="nav" aria-label="Основное меню">{links}</nav>
  <a class="tel" href="tel:{TEL}"><span>{TEL_H}</span><b class="vh">Позвонить</b></a>
  {btn('Вызвать замерщика')}
  <button class="burger" type="button" aria-controls="nav" aria-expanded="false" aria-label="Меню">{BURGER}</button>
</header>'''

def footer():
    col = lambda t, items: f'<div><h2>{t}</h2><ul>' + ''.join(f'<li><a href="{url(s)}">{n}</a></li>' for s, n in items) + '</ul></div>'
    return f'''<footer class="ftr">
  <div><h2>{BRAND}</h2><p><a class="tel" href="tel:{TEL}">{TEL_H}</a></p>
  <p class="muted" style="margin-top:8px;color:var(--c-on-dark-2)">Ежедневно 9:00–21:00. Замер по Москве и области — бесплатно.</p></div>
  {col('Клиентам', [('kvartiry', 'Для квартиры'), ('biznes', 'Для бизнеса'), ('ceny', 'Цены'), ('raboty', 'Наши работы')])}
  {col('Услуги', [('uslugi/termokoroba', 'Термокороба на стойки'), ('uslugi/shumoizolyaciya', 'Шумоизоляция окон'), ('uslugi/balkony-i-lodzhii', 'Балконы и лоджии')])}
  {col('Компания', [('kontakty', 'Контакты'), ('politika', 'Политика конфиденциальности')])}
  <div class="legal"><span>© 2026 {BRAND}. {LEGAL}. Москва, {ADDR['streetAddress']}</span><span>Цены на сайте — не публичная оферта. Точную стоимость называем после замера.</span></div>
</footer>
<nav class="mbar" aria-label="Быстрые действия"><a href="tel:{TEL}">Позвонить</a><a href="#zayavka">Замер бесплатно</a></nav>'''

def crumbs(items):
    lis = ''.join(
        (f'<li><a href="{url(s)}">{n}</a></li>' if i < len(items) - 1 else f'<li aria-current="page">{n}</li>')
        for i, (s, n) in enumerate(items))
    return f'<nav class="crumbs" aria-label="Хлебные крошки"><ol>{lis}</ol></nav>'

def form(title='Замер и смета бесплатно', sub=None, who='kv', dark=True):
    sub = sub or 'Приедем, измерим каждую стойку, покажем образцы отделки. Перезвоним в течение 30 минут в рабочее время, договоримся о дне замера.'
    opts = ('<option value="kv"%s>Квартира</option><option value="biz"%s>Коммерческое помещение</option>'
            % ((' selected', '') if who == 'kv' else ('', ' selected')))
    return f'''<section class="sec{' dark' if dark else ''}" id="zayavka" aria-labelledby="zayavka-h">
  <div class="cta">
    <div><span class="label">Заявка</span><h2 class="h2 wide" id="zayavka-h" style="margin-top:20px">{title}</h2>
    <p class="lead muted" style="margin-top:20px">{sub}</p></div>
    <form class="lead-form" data-endpoint="{FORM_ENDPOINT}" novalidate>
      <label><span>Имя</span><input name="name" autocomplete="name" required></label>
      <label><span>Телефон</span><input name="phone" type="tel" autocomplete="tel" inputmode="tel" placeholder="+7" required></label>
      <label><span>Объект</span><select name="type">{opts}</select></label>
      <button class="btn" type="submit">Отправить</button>
      <input type="hidden" name="page" value="{Ctx.slug or 'home'}">
      <p class="note">Нажимая «Отправить», вы соглашаетесь с <a href="{url('politika')}">политикой конфиденциальности</a>. Или позвоните: <a href="tel:{TEL}">{TEL_H}</a></p>
    </form>
  </div>
</section>'''

def faq(qa, title='Ответы на частые вопросы', label='Вопросы'):
    items = ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><div class="a">{a}</div></details>'
                    for i, (q, a) in enumerate(qa))
    return f'''<section class="sec" aria-labelledby="faq-h"><div class="sec-hd"><div><span class="label">{label}</span>
<h2 class="h2" id="faq-h">{title}</h2></div></div><div class="faq">{items}</div></section>'''

def page(slug, title, desc, body, h_crumbs=None, extra_ld=(), og_img='hero-moskva', robots='index,follow'):
    Ctx.slug = slug
    Ctx.depth = slug.count('/') + 1 if slug else 0
    lds = [org()] if slug == '' else []
    if h_crumbs:
        lds.append(crumbs_ld(h_crumbs))
    lds += list(extra_ld)
    w = IMG[og_img][0][-1]
    doc = f'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{H.escape(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon(slug)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ru_RU">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{H.escape(title)}">
<meta property="og:description" content="{H.escape(desc)}">
<meta property="og:url" content="{canon(slug)}">
<meta property="og:image" content="{DOMAIN}/img/{og_img}-{w}.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#161616">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="{asset('favicon.svg')}" type="image/svg+xml">
<link rel="preload" href="{asset('fonts/onest.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{asset('site.css')}">
{''.join(ld(x) for x in lds)}
</head>
<body>
{header()}
<main id="main">
{crumbs(h_crumbs) if h_crumbs else ''}
{body}
</main>
{footer()}
<script src="{asset('site.js')}" defer></script>
</body>
</html>
'''
    return typo_html(doc)

# ---------------------------------------------------------------- секции-конструкторы
def hero(img, label, h1, lead, facts, short=False, cta='Вызвать замерщика'):
    f = ''.join(f'<span><b>{a}</b> {b}</span>' for a, b in facts)
    return f'''<section class="hero{' short' if short else ''}">
  {pic(img, '', '100vw', eager=True)}
  <div class="hero-in"><div><span class="label">{label}</span>
    <h1 class="h1" style="margin-top:20px">{h1}</h1>
    <p class="lead">{lead}</p><div class="facts">{f}</div></div>
    <div>{btn(cta)}</div></div>
</section>'''

def sec_hd(label, h2, aside='', hid=None):
    hid = hid or 'h-' + re.sub(r'\W+', '-', label.lower()).strip('-')
    a = f'<p class="lead muted">{aside}</p>' if aside else ''
    return f'<div class="sec-hd"><div><span class="label">{label}</span><h2 class="h2" id="{hid}">{h2}</h2></div>{a}</div>', hid

def section(label, h2, inner, aside='', dark=False, wide=False):
    hd, hid = sec_hd(label, h2, aside)
    if wide:
        hd = hd.replace('class="h2"', 'class="h2 wide"')
    return f'<section class="sec{" dark" if dark else ""}" aria-labelledby="{hid}">{hd}{inner}</section>'

def cards(items, cols=3, numbered=True):
    out = []
    for i, it in enumerate(items):
        t, p = it[0], it[1]
        link = f'<a class="more" href="{url(it[2])}">Подробнее</a>' if len(it) > 2 and it[2] is not None else ''
        n = f'<span class="n">{i + 1:02d}</span>' if numbered else ''
        out.append(f'<article>{n}<h3 class="h3">{t}</h3><p>{p}</p>{link}</article>')
    return f'<div class="cards" style="--cols:{cols}">' + ''.join(out) + '</div>'

def nums(items):
    return '<div class="nums">' + ''.join(f'<div><div class="num">{a}</div><p>{b}</p></div>' for a, b in items) + '</div>'

def steps(items):
    return '<ol class="steps">' + ''.join(f'<li><b>{a}</b>{b}</li>' for a, b in items) + '</ol>'

def split(img, alt, inner, rev=False):
    return (f'<section class="split{" rev" if rev else ""}"><div class="ph-col">{pic(img, alt, "(max-width:860px) 100vw, 50vw")}</div>'
            f'<div class="txt">{inner}</div></section>')

def gallery(items):
    out = []
    for name, cap, cls in items:
        out.append(f'<figure class="{cls}">{pic(name, cap, "(max-width:860px) 50vw, 25vw" if not cls else "(max-width:860px) 100vw, 50vw")}<figcaption>{cap}</figcaption></figure>')
    return '<div class="gal bleed">' + ''.join(out) + '</div>'

JK = [('Симфония 34', 'Савёловский'), ('Hide', 'Дорогомилово'), ('Триколор', 'Алексеевский'), ('Шагал', 'Даниловский'),
      ('Pride', 'Савёловский'), ('Победа', 'Хорошёво-Мнёвники')]
def jk():
    return '<ul class="jk">' + ''.join(f'<li>ЖК «{a}»<span>{b}</span></li>' for a, b in JK) + '</ul>'

FINISH = cards([
    ('Белый', 'Базовый цвет ПВХ-сэндвича, как у пластикового окна. Без дополнительной отделки — самый короткий срок.'),
    ('Покраска по RAL', '800+ цветов по шкале RAL: графит, чёрный матовый, серый, коричневый. Покраска добавляет несколько дней к сроку.'),
    ('Плёнка под дерево', '200+ плёнок: светлый и золотой дуб, орех, ясень, однотонные. Короба, откосы и подоконник — в одной плёнке.'),
])

STEPS = steps([
    ('Заявка', 'Звоните или оставляете телефон на сайте. Перезваниваем, договариваемся о дне замера.'),
    ('Бесплатный замер', 'Приезжаем, меряем каждую стойку и ригель, показываем образцы отделки. Смету присылаем в мессенджер.'),
    ('Изготовление', 'Гнём короба из цельной полосы ПВХ-сэндвича 10 мм: на внешнем ребре нет стыка.'),
    ('Монтаж 1–3 дня', 'Закрываем металл бутиловой лентой, утепляем стойку, сажаем короб на клей. Профиль окна не сверлим.'),
])

# ---------------------------------------------------------------- страницы
QA_HOME = [
    ('Сколько стоит утепление панорамного окна?',
     '<p>Короба с утеплением и монтажом — от 5 000 ₽ за погонный метр стойки или ригеля в белом цвете. Шумоизоляция полостей — от 1 500 ₽ за погонный метр. Окно в пол 3 × 2,7 м с тремя стойками и нижним ригелем — около 11 погонных метров, от 55 000 ₽.</p><p>Точную цену называем на замере: она зависит от числа стоек, высоты и отделки.</p>'),
    ('Меняется ли вид из окна?', '<p>Стекло и рамы остаются на месте. Короб надевается на стойку, световой проём уменьшается максимум на 10 мм с каждой стороны стойки.</p>'),
    ('Нужно ли согласование с управляющей компанией?', '<p>Мы работаем изнутри квартиры и не трогаем фасад: не сверлим профиль, не меняем остекление. Такая работа — отделка помещения, отдельное согласование фасада для неё не требуется. Если в ЖК есть правила проведения работ, соблюдаем их: время, пропуска, вывоз мусора.</p>'),
    ('Сколько длится монтаж?', '<p>Квартира — 1–3 дня. Короба изготавливаем заранее по замеру, на объекте только клеим. Без перфоратора, без пыли.</p>'),
    ('Уберёт ли короб конденсат?', '<p>Конденсат появляется на холодном металле. Мы закрываем металл бутиловой лентой или жидкой резиной, сверху — утеплитель и короб. Холодной поверхности, на которой собирается влага, в комнате не остаётся.</p>'),
    ('Работаете в Московской области?', '<p>Да. Замер в Москве и ближнем Подмосковье — бесплатно. Работали и в других городах: Чебоксары, Санкт-Петербург.</p>'),
]

def p_home():
    body = hero('hero-moskva', 'Москва · ЖК и бизнес-центры',
                'Утепление и шумоизоляция панорамных окон',
                'Закрываем холодные алюминиевые стойки утеплёнными коробами из ПВХ-сэндвича 10 мм. Остекление не меняем, профиль не сверлим.',
                [('0 ₽', 'замер и расчёт'), ('1–3 дня', 'монтаж'), ('до 10 мм', 'уменьшается проём')])
    body += f'''<div class="panel">
  <a href="{url('kvartiry')}"><span class="label">Для квартиры</span><span class="h3">Окна в пол, балконы и лоджии</span><p>У окна можно поставить стол, кресло или детскую кровать</p><span class="more">Смотреть</span></a>
  <a href="{url('biznes')}"><span class="label">Для бизнеса</span><span class="h3">Салоны, клиники, рестораны, офисы</span><p>Клиенты сидят у окна без верхней одежды</p><span class="more">Смотреть</span></a>
</div>'''
    body += section('Знакомая ситуация', 'Зимой у панорамного окна холодно, летом — шумно', cards([
        ('Холодные стойки', 'Зимой алюминиевые стойки холодные. Стол или кресло у окна не ставят — от металла тянет холодом.'),
        ('Конденсат на металле', 'На холодном профиле собирается влага: темнеют уплотнители и откосы, под окном мокрый пол.'),
        ('Шум через профиль', 'Полые стойки проходят через этажи и передают звук улицы и соседей.'),
    ]), aside='Стойки несущие, их не меняют. Заменить фасад дорого и нельзя без согласования. Второй ряд окон съедает площадь и вид.')
    body += f'''<section class="bento" aria-label="Коротко о результате">
  <div class="ph">{pic('kvartira-okna-v-pol', 'Окна в пол с белыми коробами на стойках', '(max-width:560px) 100vw, 33vw')}<span class="label" style="align-self:flex-start">Тепло</span><p class="h3">Утеплитель и короб закрывают холодный металл</p></div>
  <div class="tile acc-bg"><div class="num">1–3<small>дня</small></div><p>монтаж в квартире: короба делаем заранее, на объекте только клеим</p></div>
  <div class="tile"><div class="num">10<small>мм</small></div><p>максимум теряет световой проём — стекло и рамы остаются на месте</p></div>
  <div class="tile dark-bg"><div class="num">800+</div><p>цветов RAL и 200+ плёнок под дерево — короб в тон стенам, полу или мебели</p></div>
  <div class="ph">{pic('korob-grafit', 'Графитовые короба на стойках панорамного окна', '(max-width:560px) 100vw, 33vw')}<span class="label" style="align-self:flex-start">Красиво</span><p class="h3">Короба в цвет интерьера скрывают следы стройки</p></div>
  <div class="ph">{pic('lodzhiya-belaya', 'Белые короба на стойках и ригелях лоджии', '(max-width:560px) 100vw, 33vw')}<span class="label" style="align-self:flex-start">Тихо</span><p class="h3">Заполняем пустоты стоек — шум с улицы тише</p></div>
</section>'''
    body += section('Услуги', 'Три работы, которые делают панорамное окно тёплым и тихим', cards([
        ('Термокороба на стойки', 'Утепляем стойки и ригели, закрываем коробами по размеру. От 5 000 ₽ за погонный метр с монтажом.', 'uslugi/termokoroba'),
        ('Шумоизоляция', 'Заполняем полости профиля, вклеиваем второе стекло или стеклопакет в глухие поля.', 'uslugi/shumoizolyaciya'),
        ('Балконы и лоджии', 'Короба на стойки лоджии, порталы балконного блока, откосы и подоконники в одном стиле.', 'uslugi/balkony-i-lodzhii'),
    ]))
    body += split('montazh-koroba', 'Монтаж утеплённого короба на стойку панорамного окна',
        f'''<span class="label">Как устроен короб</span><h2 class="h2">Три слоя между комнатой и холодным металлом</h2>
<div class="prose"><p><b>Гидроизоляция.</b> Металл стойки закрываем бутиловой лентой или жидкой резиной. На этом слое конденсат не образуется.</p>
<p><b>Утеплитель.</b> Заполняем пустоты стойки и зазор между стойкой и коробом.</p>
<p><b>Короб из ПВХ-сэндвича 10 мм.</b> Гнём из цельной полосы по замеру каждой стойки — на внешнем ребре нет стыка. Сажаем на клей, без саморезов в профиль.</p></div>
<div><a class="more" href="{url('uslugi/termokoroba')}">Подробнее о коробах</a></div>''')
    body += section('Как работаем', 'От звонка до готовых окон — 4 шага', STEPS, dark=True,
                    aside='Изготовление коробов — 5–10 рабочих дней после замера, с покраской по RAL — дольше на несколько дней.')
    body += section('Наши работы', 'Белые, цветные и под дерево — под любой интерьер', gallery([
        ('erker-korob', 'Эркер: белые короба на стойках', 'w2'),
        ('podokonnik-dub', 'Подоконник под дуб на ригеле', ''),
        ('spalnya-okna-v-pol', 'Спальня: окна до пола', ''),
        ('portal-dub', 'Портал балконного блока под дуб', ''),
        ('fitnes-panorama', 'Фитнес-клуб: короба на стойках', ''),
        ('stol-u-okna', 'Подоконник-столешница вдоль окна', 'w2'),
    ]) + f'<p style="margin-top:28px"><a class="more" href="{url("raboty")}">Все работы</a></p>')
    body += section('Где работали', 'Делали окна в жилых комплексах Москвы', jk(),
                    aside='Знаем устройство фасадов этих домов: размеры стоек, ригелей и глухих полей.')
    body += faq(QA_HOME)
    body += form()
    return page('', 'Утепление и шумоизоляция панорамных окон в Москве — Termobox',
                'Утепляем холодные стойки панорамных окон, балконов и лоджий в квартирах и коммерческих помещениях Москвы. Короба из ПВХ-сэндвича 10 мм, монтаж 1–3 дня, замер бесплатно.',
                body, extra_ld=[faq_ld(QA_HOME)])

QA_KV = [
    ('Можно ли сделать только одну комнату?', '<p>Да. Минимальный заказ — одно окно. Часто начинают со спальни или детской, остальные комнаты делают позже в той же отделке.</p>'),
    ('Будет ли шум и грязь при монтаже?', '<p>Короба изготавливаем заранее. На объекте клеим без перфоратора, мусор увозим. Мебель от окон отодвигаем сами и ставим обратно.</p>'),
    ('Можно ли сделать короба под цвет пола?', '<p>Да. Есть 200+ плёнок под дерево и однотонных. Короба, откосы, подоконник и плинтус делаем в одной плёнке. Образцы привозим на замер.</p>'),
    ('Что с гарантией?', '<p>Гарантию на работы и материалы прописываем в договоре. Если короб отойдёт или появится влага под ним, приезжаем и исправляем бесплатно.</p>'),
    ('Квартира под сдачу — имеет смысл?', '<p>Аккуратные окна без следов стройки лучше смотрятся на фото в объявлении. Короба в белом цвете — самый короткий срок и бюджет.</p>'),
]

def p_kv():
    crumbs_ = [('', 'Главная'), ('kvartiry', 'Для квартиры')]
    body = hero('spalnya-okna-v-pol', 'Для квартиры', 'Тёплые окна в пол в квартире',
                'Утепляем стойки панорамных окон, балконов и лоджий изнутри квартиры. Фасад не трогаем, вид не меняется.',
                [('0 ₽', 'замер'), ('1–3 дня', 'монтаж'), ('от 5 000 ₽', 'за пог. м')], short=True)
    body += section('Что изменится', 'Пространство у окна становится частью квартиры', cards([
        ('Стол у окна', 'Стойка зимой не холодит, у окна можно работать, ставить кресло, детскую кровать или диван.'),
        ('Сухие откосы', 'Металл закрыт гидроизоляцией и утеплителем — на нём не собирается конденсат, уплотнители не темнеют.'),
        ('Тише соседи и улица', 'Заполняем пустоты стоек, по которым звук идёт через этажи.'),
        ('Окна в тон интерьеру', 'Металл застройщика с царапинами закрыт коробом в цвет стен, пола или мебели.'),
        ('Лоджия как комната', 'Вместе с утеплением пола и потолка лоджия становится кабинетом или детским уголком.'),
        ('Дороже аренда', 'Аккуратные окна хорошо смотрятся на фото объявления о сдаче.'),
    ]), aside='Стойки несущие, их не меняют. Мы утепляем их и закрываем бесшовными коробами по размеру.')
    body += f'''<section class="sec" aria-labelledby="h-plans">{sec_hd('Варианты', 'Два варианта: только тепло или тепло и тишина', 'Цены — ориентир для окна в пол. Точную смету присылаем после замера.', 'h-plans')[0]}
<div class="plans">
  <div class="plan"><span class="label" style="align-self:flex-start">Вариант 1</span><h3 class="h3">Тёплые стойки</h3>
    <ul><li>Гидроизоляция металла бутиловой лентой</li><li>Утеплитель в пустотах и под коробом</li><li>Короба из ПВХ-сэндвича 10 мм по замеру</li><li>Заполнение полостей профиля от шума</li><li class="no">Стекло не меняем</li></ul>
    <p class="price">от 6 500 ₽ <small>за погонный метр стойки или ригеля, с монтажом, белый цвет</small></p></div>
  <div class="plan"><span class="label" style="align-self:flex-start;background:var(--c-accent);color:#fff">Вариант 2</span><h3 class="h3">Тепло и тишина</h3>
    <ul><li>Всё из варианта 1</li><li>Второе стекло 8 мм или стеклопакет в глухие поля изнутри</li><li>Между стёклами — воздушная прослойка: улица слышна тише</li><li>Стекло режем по размеру каждого поля</li></ul>
    <p class="price">+ от 12 500 ₽ <small>за м² стекла с монтажом к варианту 1</small></p></div>
</div></section>'''
    body += f'''<section class="sec" style="padding-top:0" aria-labelledby="h-ba">{sec_hd('До и после', 'Лоджия до и после коробов', 'Короб гнём из цельной полосы — на внешнем ребре нет стыка. Следы монтажной пены и царапины скрыты.', 'h-ba')[0]}
<div class="ba">
 <figure>{pic('do', 'Лоджия до утепления: голый алюминиевый профиль', '(max-width:860px) 50vw, 380px')}<figcaption>До</figcaption></figure>
 <figure>{pic('posle', 'Лоджия после установки белых коробов', '(max-width:860px) 50vw, 380px')}<figcaption>После</figcaption></figure>
</div></section>'''
    body += section('Отделка', 'Белый, 800+ цветов RAL или 200+ плёнок под дерево', FINISH, dark=True,
                    aside='Короб, откос и подоконник делаем в тон стенам, полу или мебели. Образцы покажем на замере.')
    body += section('Ещё можем', 'Откосы, подоконники и порталы — в одном стиле с коробами', cards([
        ('Порталы балконного блока', 'Обрамление проёма на лоджию и 3D‑откосы под дуб.'),
        ('Подоконники', 'Подоконник-столешница вдоль окна, с боковинами вокруг радиатора.'),
        ('Откосы входной двери', 'В одной плёнке с коробами и плинтусом.'),
        ('Фальшбалки и реечные стены', 'Из П‑профилей под светлый дуб или в цвет RAL.'),
    ], cols=2))
    body += gallery([('erker-belyj', 'Эркер: короба на стойках граней', 'w2'), ('gostinaya-dub', 'Гостиная: короба под дуб', ''),
                     ('okna-v-pol-belye', 'Окна в пол с белыми коробами', ''), ('portal-lodzhii', 'Портал лоджии', ''),
                     ('otkos-dub', 'Откос под дуб', ''), ('stol-u-okna', 'Столешница у окна', 'w2')]).replace('class="gal bleed"', 'class="gal"')
    body += section('Как работаем', 'Замер, изготовление и монтаж за 1–3 дня', STEPS)
    body += section('Где работали', 'Жилые комплексы, где делали окна', jk())
    body += faq(QA_KV)
    body += form(who='kv')
    return page('kvartiry', 'Утепление панорамных окон в квартире — короба на стойки | Termobox',
                'Утепление окон в пол, балконов и лоджий в квартирах Москвы: короба на холодные стойки, шумоизоляция, второе стекло. От 5 000 ₽ за пог. м, монтаж 1–3 дня, замер бесплатно.',
                body, crumbs_, extra_ld=[faq_ld(QA_KV), service_ld('Утепление панорамных окон в квартире', 'Короба на стойки и ригели панорамных окон с утеплением и гидроизоляцией.', 'kvartiry', (5000, 'погонный метр'))],
                og_img='spalnya-okna-v-pol')

QA_BIZ = [
    ('Можно ли работать, не закрывая салон или ресторан?', '<p>Да. Монтаж делаем по секциям: закрываем одно окно, остальной зал работает. По договорённости работаем вечером, после закрытия, или в выходные.</p>'),
    ('Работаете с юрлицами по безналу?', '<p>Да. Договор с юрлицом или ИП, оплата по счёту, закрывающие документы.</p>'),
    ('Помещение арендное — что скажет собственник?', '<p>Короба клеим изнутри, профиль не сверлим, остекление не меняем. При выезде короба снимаются без следов на профиле. Если договор аренды требует согласовать отделку, готовим описание работ и фото образцов.</p>'),
    ('Сделаете в фирменный цвет?', '<p>Да. Красим по шкале RAL — 800+ цветов. Пришлите код цвета из брендбука, подберём ближайший.</p>'),
]

def p_biz():
    crumbs_ = [('', 'Главная'), ('biznes', 'Для бизнеса')]
    body = hero('fitnes-panorama', 'Для бизнеса', 'Утепление панорамных окон в коммерческих помещениях',
                'Салоны красоты, клиники, рестораны, кофейни, офисы и фитнес-клубы на первых этажах ЖК и в бизнес-центрах.',
                [('по безналу', 'договор с юрлицом'), ('по секциям', 'зал продолжает работать'), ('RAL', 'в фирменный цвет')], short=True)
    body += section('Кому делаем', 'Где холодное окно стоит денег', cards([
        ('Салоны красоты', 'Клиент 2–3 часа сидит в кресле у витрины. От холодной стойки тянет — мастер ставит обогреватель или пересаживает клиента.'),
        ('Клиники и кабинеты', 'Пациент раздевается для процедуры. У панорамного окна зимой холодно, на профиле конденсат.'),
        ('Рестораны и кофейни', 'Столы у окна — лучшие места в зале. Зимой гости за них не садятся или сидят в куртках.'),
        ('Офисы', 'Рабочие места вдоль окна. Сотрудники жалуются на холод от стоек и шум проспекта.'),
        ('Фитнес и студии', 'Высокие витражи, влажный воздух — на холодном металле собирается вода.'),
        ('Шоурумы и магазины', 'Витрина — лицо магазина. Короб в фирменном цвете скрывает металл и следы стройки.'),
    ]))
    body += f'''<section class="sec dark" aria-labelledby="h-cases">{sec_hd('Примеры', 'Сколько стоило утепление окон у наших клиентов', 'Стоимость зависит от числа стоек, высоты и отделки. Точную цену называем после замера.', 'h-cases')[0]}
{nums([('3<small>окна</small>', 'Салон маникюра, ул. Профсоюзная: короба на стойки, шумоизоляция — 222 000 ₽'),
       ('2<small>окна</small>', 'Офис в БЦ «Ботаника»: короба и второе стекло в глухие поля — 370 740 ₽'),
       ('1–3<small>дня</small>', 'монтаж на объекте после изготовления коробов'),
       ('0<small>₽</small>', 'выезд на замер и расчёт сметы')])}</section>'''
    body += split('ofis-kolonna', 'Короба на стойках панорамного остекления в офисе', f'''<span class="label">Как работаем с бизнесом</span>
<h2 class="h2">Монтаж без остановки работы</h2>
<div class="prose"><ul>
<li>Выезжаем на замер в удобное время, в том числе вечером.</li>
<li>Присылаем смету с разбивкой по окнам: можно делать зал по частям.</li>
<li>Монтируем по секциям, закрываем рабочую зону плёнкой, мусор увозим.</li>
<li>Работаем вечером и в выходные, если днём идёт приём клиентов.</li>
<li>Договор с юрлицом или ИП, оплата по счёту, закрывающие документы.</li></ul></div>''', rev=True)
    body += section('Что делаем', 'Тепло, тишина и внешний вид окна — в одном заказе', cards([
        ('Термокороба', 'Утепляем стойки и ригели витража, закрываем коробами из ПВХ-сэндвича 10 мм.', 'uslugi/termokoroba'),
        ('Шумоизоляция', 'Второе стекло или стеклопакет в глухие поля: шум проспекта тише.', 'uslugi/shumoizolyaciya'),
        ('Фирменный цвет', 'Покраска по RAL или плёнка под дерево. Короба, откосы, подоконники — в одной отделке.', None),
    ]), dark=False)
    body += faq(QA_BIZ)
    body += form('Замер бесплатно в удобное для вас время', 'Оставьте телефон: перезвоним, уточним адрес и часы работы помещения. Смету пришлём в мессенджер с разбивкой по окнам.', who='biz')
    return page('biznes', 'Утепление панорамных окон для бизнеса: салоны, клиники, рестораны | Termobox',
                'Утепление и шумоизоляция витражей и панорамных окон в салонах красоты, клиниках, ресторанах и офисах Москвы. Работаем по безналу, монтаж по секциям без остановки работы.',
                body, crumbs_, extra_ld=[faq_ld(QA_BIZ), service_ld('Утепление панорамных окон в коммерческих помещениях', 'Термокороба и шумоизоляция витражей в салонах, клиниках, ресторанах и офисах.', 'biznes', (5000, 'погонный метр'))],
                og_img='fitnes-panorama')

QA_TK = [
    ('Из чего сделан короб?', '<p>ПВХ-сэндвич 10 мм: два слоя пластика с вспененным ПВХ внутри. Не гниёт, не боится влаги, моется обычными средствами.</p>'),
    ('Как крепится короб?', '<p>На монтажный клей. Профиль окна не сверлим — гарантия застройщика на остекление сохраняется.</p>'),
    ('Можно ли потом снять короб?', '<p>Да. Короб снимается целиком, на профиле остаются следы клея, их счищают.</p>'),
    ('Насколько уменьшится проём?', '<p>Максимум на 10 мм с каждой стороны стойки. Стекло и створки остаются открытыми, створки открываются как раньше.</p>'),
]

def p_tk():
    slug = 'uslugi/termokoroba'
    crumbs_ = [('', 'Главная'), (slug, 'Термокороба на стойки')]
    body = hero('erker-korob', 'Услуга', 'Термокороба на стойки панорамных окон',
                'Утепляем стойки и ригели изнутри и закрываем бесшовными коробами по размеру. Остекление не меняем.',
                [('ПВХ 10 мм', 'сэндвич-панель'), ('без сверления', 'профиль цел'), ('от 5 000 ₽', 'за пог. м')], short=True)
    body += split('butil-lenta', 'Бутиловая лента на алюминиевой стойке перед установкой короба', '''<span class="label">Устройство</span>
<h2 class="h2">Короб — это гидроизоляция, утеплитель и ПВХ-оболочка</h2>
<div class="prose"><p><b>1. Гидроизоляция.</b> Металл стойки закрываем бутиловой лентой или жидкой резиной. Влажный воздух комнаты не касается холодного металла — конденсату негде образоваться.</p>
<p><b>2. Утеплитель.</b> Заполняем пустоты стойки и зазор под коробом.</p>
<p><b>3. Короб.</b> Гнём из цельной полосы ПВХ-сэндвича 10 мм по замеру каждой стойки: на внешнем ребре нет стыка. Сажаем на клей.</p></div>''')
    body += section('Где ставим', 'Короб закрывает любой холодный металл окна', cards([
        ('Вертикальные стойки', 'Основной источник холода: стойка проходит через этажи и остывает от фасада.'),
        ('Ригели', 'Горизонтальные перемычки. На нижнем ригеле делаем подоконник-столешницу.'),
        ('Угловые стойки эркера', 'Короб гнём под угол грани — 90°, 135° или другой по замеру.'),
        ('Порталы балконного блока', 'Обрамление дверного проёма на лоджию, в одном стиле с коробами.'),
    ], cols=2))
    body += section('Отделка', 'Короб делаем в любом из трёх вариантов отделки', FINISH, dark=True)
    body += f'''<section class="sec" aria-labelledby="h-tk-price">{sec_hd('Цена', 'Стоимость считаем в погонных метрах', 'Окно в пол высотой 2,7 м с тремя стойками и ригелем — около 9–10 погонных метров.', 'h-tk-price')[0]}
<div class="tbl-wrap"><table class="price"><thead><tr><th>Работа</th><th class="r">Цена</th></tr></thead><tbody>
<tr><td><b>Короб с утеплением и монтажом</b><span class="muted">белый, ПВХ-сэндвич 10 мм</span></td><td class="r">от 5 000 ₽ / пог. м</td></tr>
<tr><td><b>Шумоизоляция полостей профиля</b><span class="muted">заполнение пустот стоек</span></td><td class="r">от 1 500 ₽ / пог. м</td></tr>
<tr><td><b>Покраска по RAL или плёнка</b><span class="muted">считаем после выбора цвета</span></td><td class="r">по замеру</td></tr>
</tbody></table></div><p style="margin-top:24px"><a class="more" href="{url('ceny')}">Все цены</a></p></section>'''
    body += faq(QA_TK)
    body += form()
    return page(slug, 'Термокороба на стойки панорамных окон — цена от 5 000 ₽/пог. м | Termobox',
                'Утеплённые короба из ПВХ-сэндвича 10 мм на стойки и ригели панорамных окон. Гидроизоляция от конденсата, монтаж без сверления профиля. Москва, замер бесплатно.',
                body, crumbs_, extra_ld=[faq_ld(QA_TK), service_ld('Термокороба на стойки панорамных окон', 'Утепление стоек и ригелей, короба из ПВХ-сэндвича 10 мм.', slug, (5000, 'погонный метр'))],
                og_img='erker-korob')

QA_SH = [
    ('Насколько тише станет?', '<p>Зависит от источника шума. Заполнение полостей убирает звук, который идёт по стойкам от соседей. Второе стекло снижает шум улицы через стекло. На замере смотрим окно и говорим, что из этого даст результат в вашем случае.</p>'),
    ('Стекло или стеклопакет — что выбрать?', '<p>Стекло 8 мм — тоньше и дешевле. Стеклопакет — толще, дополнительно утепляет поле. Выбор зависит от глубины профиля: на замере меряем и предлагаем вариант, который встанет.</p>'),
    ('А открывающиеся створки?', '<p>Второе стекло вклеиваем только в глухие поля. Створки остаются как есть и открываются.</p>'),
]

def p_sh():
    slug = 'uslugi/shumoizolyaciya'
    crumbs_ = [('', 'Главная'), (slug, 'Шумоизоляция окон')]
    body = hero('gostinaya-panorama', 'Услуга', 'Шумоизоляция панорамных окон',
                'Заполняем полости стоек и вклеиваем второе стекло или стеклопакет в глухие поля изнутри квартиры.',
                [('от 1 500 ₽', 'пог. м полостей'), ('от 12 500 ₽', 'м² стекла'), ('фасад', 'не трогаем')], short=True)
    body += section('Откуда шум', 'Звук идёт двумя путями — по профилю и через стекло', cards([
        ('По профилю', 'Полые алюминиевые стойки проходят через этажи. По ним передаётся звук соседей и вибрация. Решение — заполнить полости и закрыть стойку коробом.'),
        ('Через стекло', 'В небоскрёбах часто стоит одинарный стеклопакет. Улица и проспект слышны через стекло. Решение — второе стекло с воздушной прослойкой.'),
    ], cols=2))
    body += f'''<section class="sec dark" aria-labelledby="h-sh-what">{sec_hd('Что делаем', 'Три способа сделать окно тише', '', 'h-sh-what')[0]}
<div class="plans"><div class="plan" style="background:#fff;color:var(--c-ink)"><span class="label" style="align-self:flex-start">Полости</span><h3 class="h3">Заполнение стоек</h3>
<ul><li>Заполняем пустоты профиля</li><li>Закрываем стойку коробом</li><li>Делаем вместе с утеплением</li></ul><p class="price">от 1 500 ₽ <small>за погонный метр</small></p></div>
<div class="plan" style="border-color:var(--c-graphite-2)"><span class="label" style="align-self:flex-start;background:var(--c-accent);color:#fff">Стекло</span><h3 class="h3">Второе стекло или стеклопакет</h3>
<ul><li>Вклеиваем изнутри в глухие поля</li><li>Стекло 8 мм или стеклопакет по размеру поля</li><li>Между стёклами — воздушная прослойка</li></ul><p class="price">от 12 500 ₽ <small>за м² с монтажом</small></p></div></div></section>'''
    body += split('gostinaya-panorama', 'Гостиная с панорамными окнами', '''<span class="label">Кому нужно</span>
<h2 class="h2">Квартиры у проспекта и офисы над дорогой</h2>
<div class="prose"><p>Чаще всего заказывают жильцы нижних 15 этажей над ТТК, МКАД и вылетными магистралями, и офисы, где идут переговоры и звонки.</p>
<p>На замере стоим у окна, слушаем, смотрим профиль и стеклопакет. Говорим, какой из способов даст результат, и что можно не делать.</p></div>''', rev=True)
    body += faq(QA_SH)
    body += form()
    return page(slug, 'Шумоизоляция панорамных окон в Москве — второе стекло и стойки | Termobox',
                'Шумоизоляция панорамных окон в квартирах и офисах Москвы: заполнение полостей стоек, второе стекло или стеклопакет в глухие поля изнутри. Без замены фасада.',
                body, crumbs_, extra_ld=[faq_ld(QA_SH), service_ld('Шумоизоляция панорамных окон', 'Заполнение полостей стоек и вклейка второго стекла в глухие поля.', slug, (1500, 'погонный метр'))],
                og_img='gostinaya-panorama')

QA_BL = [
    ('Утепляете ли пол и потолок лоджии?', '<p>Основная работа — окна: стойки, ригели, порталы. Пол и потолок делаем вместе с окнами по отдельной смете.</p>'),
    ('Лоджия в небоскрёбе: что не трогать?', '<p>Фасадное остекление, его крепления и водоотвод — общее имущество дома. Мы работаем только изнутри: на стойки надеваем короба, профиль не сверлим.</p>'),
]

def p_bl():
    slug = 'uslugi/balkony-i-lodzhii'
    crumbs_ = [('', 'Главная'), (slug, 'Балконы и лоджии')]
    body = hero('lodzhiya-korob', 'Услуга', 'Утепление балконов и лоджий с панорамным остеклением',
                'Короба на стойки и ригели лоджии, порталы балконного блока, подоконники и откосы — в одной отделке.',
                [('1–3 дня', 'монтаж'), ('без сверления', 'фасад цел'), ('0 ₽', 'замер')], short=True)
    body += section('Что делаем', 'Лоджия из склада становится комнатой', cards([
        ('Короба на стойки и ригели', 'Утепляем холодный металл остекления и закрываем коробами по размеру.', 'uslugi/termokoroba'),
        ('Портал балконного блока', 'Обрамление проёма между комнатой и лоджией, 3D‑откосы под дуб или в цвет RAL.'),
        ('Подоконник-столешница', 'Вдоль нижнего ригеля — место под рабочий стол или цветы.'),
        ('Шумоизоляция', 'Второе стекло в глухие поля, если лоджия выходит на дорогу.', 'uslugi/shumoizolyaciya'),
    ], cols=2))
    body += gallery([('lodzhiya-belaya', 'Лоджия: белые короба на стойках и ригелях', 'w2'), ('portal-lodzhii', 'Портал лоджии', ''),
                     ('balkonnyj-blok', 'Балконный блок с порталом', ''), ('portal-dub', 'Портал под дуб', 'w2'),
                     ('podokonnik-dub', 'Подоконник под дуб', ''), ('lodzhiya-korob', 'Короба на лоджии', '')]).replace('class="gal bleed"', 'class="gal"')
    body += section('Как работаем', 'Замер, изготовление и монтаж за 1–3 дня', STEPS, dark=True)
    body += faq(QA_BL)
    body += form()
    return page(slug, 'Утепление балконов и лоджий с панорамным остеклением в Москве | Termobox',
                'Утепление лоджий и балконов с панорамным остеклением в ЖК Москвы: короба на стойки, порталы балконного блока, подоконники. Монтаж 1–3 дня без сверления фасада.',
                body, crumbs_, extra_ld=[faq_ld(QA_BL), service_ld('Утепление балконов и лоджий', 'Короба на стойки остекления лоджий, порталы, подоконники.', slug, (5000, 'погонный метр'))],
                og_img='lodzhiya-korob')

def p_ceny():
    slug = 'ceny'
    crumbs_ = [('', 'Главная'), (slug, 'Цены')]
    rows = [
        ('Короб на стойку или ригель с утеплением и монтажом', 'белый, ПВХ-сэндвич 10 мм, гидроизоляция', 'от 5 000 ₽ / пог. м'),
        ('Шумоизоляция полостей профиля', 'заполнение пустот стоек', 'от 1 500 ₽ / пог. м'),
        ('Покраска по RAL', '800+ цветов, срок +несколько дней', 'по замеру'),
        ('Ламинация плёнкой', '200+ плёнок под дерево и однотонных', 'по замеру'),
        ('Второе стекло 8 мм в глухое поле', 'с монтажом', 'от 12 500 ₽ / м²'),
        ('Стеклопакет в глухое поле', 'с монтажом', 'от 14 500 ₽ / м²'),
        ('Подоконник, откосы, портал', 'в одной отделке с коробами', 'по замеру'),
        ('Замер и смета', 'Москва и ближнее Подмосковье', '0 ₽'),
    ]
    tbl = ''.join(f'<tr><td><b>{a}</b><span class="muted">{b}</span></td><td class="r">{c}</td></tr>' for a, b, c in rows)
    body = f'''<section class="sec" aria-labelledby="h1-ceny"><span class="label">Цены</span>
<h1 class="h1" id="h1-ceny" style="margin-top:20px;max-width:16ch">Цены на утепление панорамных окон</h1>
<p class="lead muted" style="margin-top:20px">Считаем в погонных метрах стоек и ригелей и в квадратных метрах стекла. Цены — минимальные, для белого короба. Точную смету присылаем после бесплатного замера.</p></section>
<section class="sec" style="padding-top:0" aria-label="Прайс"><div class="tbl-wrap"><table class="price"><thead><tr><th>Работа</th><th class="r">Цена</th></tr></thead><tbody>{tbl}</tbody></table></div></section>'''
    body += section('Пример расчёта', 'Окно в пол 3 × 2,7 м с тремя стойками — от 55 000 ₽', nums([
        ('8,1<small>м</small>', '3 стойки по 2,7 м'),
        ('3<small>м</small>', 'нижний ригель'),
        ('11,1<small>м</small>', 'итого погонных метров'),
        ('55 500<small>₽</small>', 'короба с монтажом: 11,1 × 5 000 ₽'),
    ]), dark=True, aside='Пример для расчёта, не оферта. В вашем окне может быть другое число стоек и ригелей.')
    body += section('От чего зависит цена', 'Четыре параметра, которые меняют смету', cards([
        ('Число стоек и ригелей', 'Считаем каждую стойку и перемычку по замеру.'),
        ('Высота окна', 'В небоскрёбах — от 2,5 до 3,2 м от пола до потолка.'),
        ('Отделка', 'Белый — базовая цена. RAL и плёнка — дороже, срок дольше.'),
        ('Стекло', 'Второе стекло или стеклопакет считаем по площади глухих полей.'),
    ], cols=2))
    body += form()
    return page(slug, 'Цены на утепление и шумоизоляцию панорамных окон в Москве | Termobox',
                'Цены на термокороба для стоек панорамных окон — от 5 000 ₽/пог. м с монтажом, шумоизоляция от 1 500 ₽/пог. м, второе стекло от 12 500 ₽/м². Пример расчёта, замер бесплатно.',
                body, crumbs_)

def p_raboty():
    slug = 'raboty'
    crumbs_ = [('', 'Главная'), (slug, 'Наши работы')]
    body = f'''<section class="sec" aria-labelledby="h1-rab"><span class="label">Работы</span>
<h1 class="h1" id="h1-rab" style="margin-top:20px;max-width:18ch">Утеплённые панорамные окна в квартирах и офисах</h1>
<p class="lead muted" style="margin-top:20px">Белые, цветные и под дерево короба на стойках, эркеры, лоджии и порталы. Фото с объектов в Москве.</p></section>'''
    body += gallery([
        ('kvartira-okna-v-pol', 'Окна в пол: короба под светлый дуб', 'w2'), ('erker-belyj', 'Эркер: короба на стойках граней', ''),
        ('korob-grafit', 'Графитовые короба на стойках', ''), ('spalnya-okna-v-pol', 'Спальня: окна до пола', ''),
        ('podokonnik-dub', 'Подоконник под дуб на ригеле', ''), ('okna-v-pol-belye', 'Окна в пол: белые короба', 'w2'),
        ('lodzhiya-belaya', 'Лоджия: короба на стойках и ригелях', 'w2'), ('stol-u-okna', 'Подоконник-столешница', ''),
        ('portal-dub', 'Портал балконного блока под дуб', ''), ('ofis-kolonna', 'Офис: короба на стойках витража', ''),
        ('fitnes-panorama', 'Фитнес-клуб', ''), ('gostinaya-dub', 'Гостиная под дуб', 'w2'),
        ('otkos-dub', 'Откос под дуб', ''), ('balkonnyj-blok', 'Балконный блок', ''), ('erker-korob', 'Эркер: белые короба', 'w2'),
    ]).replace('class="gal bleed"', 'class="gal"')
    body += f'''<section class="sec" aria-labelledby="h-ba">{sec_hd('До и после', 'Лоджия до и после коробов', 'Голый профиль застройщика с монтажной пеной и белые короба на стойках.', 'h-ba')[0]}
<div class="ba"><figure>{pic('do', 'Стойка до утепления', '50vw')}<figcaption>До</figcaption></figure><figure>{pic('posle', 'Стойка после установки короба', '50vw')}<figcaption>После</figcaption></figure></div></section>'''
    body += section('Где работали', 'Жилые комплексы Москвы', jk(), dark=False)
    body += form()
    return page(slug, 'Наши работы: утепление панорамных окон в Москве — фото | Termobox',
                'Фото утеплённых панорамных окон в квартирах, офисах и фитнес-клубах Москвы: короба на стойках, эркеры, лоджии, порталы под дуб. До и после.',
                body, crumbs_, og_img='kvartira-okna-v-pol')

def p_kont():
    slug = 'kontakty'
    crumbs_ = [('', 'Главная'), (slug, 'Контакты')]
    body = f'''<section class="sec" aria-labelledby="h1-k"><span class="label">Контакты</span>
<h1 class="h1" id="h1-k" style="margin-top:20px">Контакты {BRAND}</h1>
<div class="cards" style="--cols:3;margin-top:48px">
<article><span class="n">Телефон</span><h2 class="h3"><a href="tel:{TEL}" style="text-decoration:none">{TEL_H}</a></h2><p>Вячеслав — замер, смета, договор. Звонки и мессенджеры.</p></article>
<article><span class="n">Часы работы</span><h2 class="h3">Ежедневно 9:00–21:00</h2><p>Замер — в удобное время, в том числе вечером и в выходные.</p></article>
<article><span class="n">Где работаем</span><h2 class="h3">Москва и область</h2><p>Замер бесплатно. Другие города — по договорённости.</p></article>
</div>
<div class="prose" style="margin-top:40px"><p class="muted small">{LEGAL}<br>Юридический адрес: Москва, {ADDR['streetAddress']}</p></div></section>'''
    body += form()
    return page(slug, 'Контакты — Termobox, утепление панорамных окон в Москве',
                f'Телефон {TEL_H}, ежедневно 9:00–21:00. Бесплатный замер панорамных окон в Москве и области.',
                body, crumbs_)

def p_pol():
    slug = 'politika'
    crumbs_ = [('', 'Главная'), (slug, 'Политика конфиденциальности')]
    body = f'''<section class="sec"><h1 class="h1" style="font-size:clamp(30px,4.4vw,56px)">Политика конфиденциальности</h1>
<div class="prose" style="margin-top:32px">
<p>Оператор персональных данных — {LEGAL}, Москва, {ADDR['streetAddress']}.</p>
<p><b>Какие данные собираем.</b> Имя и телефон, которые вы указываете в форме заявки, тип объекта и адрес страницы, с которой отправлена заявка.</p>
<p><b>Зачем.</b> Чтобы перезвонить, договориться о замере и прислать смету. Данные не продаём и не передаём третьим лицам, кроме случаев, предусмотренных законом.</p>
<p><b>Сколько храним.</b> До выполнения заказа и 3 года после — для гарантийных обращений. Или до вашего запроса на удаление.</p>
<p><b>Как удалить данные.</b> Позвоните по телефону <a href="tel:{TEL}">{TEL_H}</a> или напишите в мессенджер — удалим в течение 10 дней.</p>
<p><b>Cookies и статистика.</b> Сайт использует сервис веб-аналитики для подсчёта посещений. Он собирает обезличенные данные: страницы, время, тип устройства.</p>
<p>Отправляя форму, вы соглашаетесь на обработку персональных данных по Федеральному закону № 152-ФЗ.</p>
</div></section>'''
    return page(slug, 'Политика конфиденциальности — Termobox', 'Как Termobox обрабатывает персональные данные из заявок на сайте.', body, crumbs_)

def p_404():
    body = f'''<section class="sec" style="min-height:60vh"><span class="label">Ошибка 404</span>
<h1 class="h1" style="margin-top:20px">Страница не найдена</h1>
<p class="lead muted" style="margin-top:20px">Адрес изменился или в нём опечатка. Начните с главной или позвоните: <a href="tel:{TEL}">{TEL_H}</a></p>
<p style="margin-top:32px">{btn('На главную', url(''))}</p></section>'''
    return page('404', 'Страница не найдена — Termobox', 'Страница не найдена.', body, robots='noindex,follow')

PAGES = [('', p_home), ('kvartiry', p_kv), ('biznes', p_biz), ('uslugi/termokoroba', p_tk), ('uslugi/shumoizolyaciya', p_sh),
         ('uslugi/balkony-i-lodzhii', p_bl), ('ceny', p_ceny), ('raboty', p_raboty), ('kontakty', p_kont), ('politika', p_pol)]

JS = r'''(()=>{
const b=document.querySelector('.burger'),n=document.getElementById('nav');
if(b&&n){b.addEventListener('click',()=>{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});
n.addEventListener('click',e=>{if(e.target.closest('a')){n.classList.remove('open');b.setAttribute('aria-expanded',false)}})}
document.querySelectorAll('.faq').forEach(f=>f.addEventListener('toggle',e=>{if(e.target.open)f.querySelectorAll('details[open]').forEach(d=>{if(d!==e.target)d.open=false})},true));
document.querySelectorAll('.lead-form').forEach(f=>{
 const tel=f.querySelector('[name=phone]');
 tel.addEventListener('input',()=>{let d=tel.value.replace(/\D/g,'');if(d.startsWith('8'))d='7'+d.slice(1);if(!d.startsWith('7'))d='7'+d;d=d.slice(0,11);
  const p=[d.slice(1,4),d.slice(4,7),d.slice(7,9),d.slice(9,11)];tel.value='+7'+(p[0]?' '+p[0]:'')+(p[1]?' '+p[1]:'')+(p[2]?'-'+p[2]:'')+(p[3]?'-'+p[3]:'')});
 f.addEventListener('submit',async e=>{e.preventDefault();
  const nm=f.querySelector('[name=name]');const digits=tel.value.replace(/\D/g,'');
  nm.setCustomValidity(nm.value.trim()?'':'Укажите имя');tel.setCustomValidity(digits.length===11?'':'Номер из 11 цифр');
  if(!f.reportValidity())return;
  const data=Object.fromEntries(new FormData(f));const ep=f.dataset.endpoint;const btn=f.querySelector('button');btn.disabled=true;
  let ok=false;
  if(ep){try{await fetch(ep,{method:'POST',mode:'no-cors',body:new URLSearchParams(data)});ok=true}catch(_){}}
  const m=document.createElement('p');m.className='ok';m.setAttribute('role','status');
  m.textContent=ok?'Заявка отправлена. Перезвоним в течение 30 минут в рабочее время.':'Форма подключается. Позвоните: +7 921 950-38-60 — договоримся о замере.';
  f.querySelector('.note').before(m);btn.disabled=false;
  if(ok&&window.ym)try{ym(window.YM_ID,'reachGoal','lead')}catch(_){}
 });
});
})();
'''

FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#FE4F31"/><g fill="none" stroke="#fff" stroke-width="2.6"><rect x="8" y="6" width="16" height="20"/><path d="M16 6v20M8 16h16"/></g></svg>'

def build(mode):
    Ctx.mode = mode
    out = os.path.join(ROOT, mode)
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(os.path.join(SRC, 'img'), os.path.join(out, 'img'))
    shutil.copytree(os.path.join(SRC, 'fonts'), os.path.join(out, 'fonts'))
    shutil.copy(os.path.join(SRC, 'site.css'), out)
    open(os.path.join(out, 'site.js'), 'w').write(JS)
    open(os.path.join(out, 'favicon.svg'), 'w').write(FAVICON)
    for slug, fn in PAGES:
        Ctx.slug, Ctx.depth = slug, (slug.count('/') + 1 if slug else 0)
        d = os.path.join(out, slug)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w').write(fn())
    Ctx.slug, Ctx.depth = '404', 0
    open(os.path.join(out, '404.html'), 'w').write(p_404().replace('href="../', 'href="/').replace('src="../', 'src="/'))
    if mode == 'dist':
        open(os.path.join(out, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /404.html\n\nSitemap: {DOMAIN}/sitemap.xml\n')
        pri = {'': '1.0', 'kvartiry': '0.9', 'biznes': '0.9', 'ceny': '0.8', 'politika': '0.2'}
        urls = ''.join(f'<url><loc>{canon(s)}</loc><lastmod>{TODAY}</lastmod><priority>{pri.get(s, "0.7")}</priority></url>' for s, _ in PAGES)
        open(os.path.join(out, 'sitemap.xml'), 'w').write(
            f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    print(mode, 'ok')

if __name__ == '__main__':
    build('dist')
    build('preview')
