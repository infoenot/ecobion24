# Термобокс v6 — лендинг в стиле SYLVA (светлый, архитектурный)
import re, pathlib
OUT = pathlib.Path(__file__).with_name('index.html')
NB = lambda s: re.sub(r'(?<=[\s>(«])([а-яёА-ЯЁa-zA-Z]{1,2}) ', r'\1&nbsp;', s)

JK = ["Хайд","Симфония 34","Триколор","Шагал","Хедлайнер","Победа","Прайд","Репаблик","Царская площадь","Достояние","I‑LOVE","Вэри","Emotion","Аквамарин","Планерный квартал","Легенда Цветного","На Мосфильмовской","Доминион","Level Мичуринский","Скай Гарден","Рихард","WOW","Символ","Город на реке Тушино","Режиссёр","Серебряный берег","Афи Тауэр","Форст"]
AD = {"Симфония 34":"2‑я Хуторская","Триколор":"пр. Мира","Шагал":"наб. Марка Шагала","Хедлайнер":"Шмитовский пр.","Победа":"Поклонная","Прайд":"ул. Полковая","Репаблик":"Пресненский вал","Царская площадь":"Ленинградский пр.","Emotion":"2‑й Силикатный пр.","Аквамарин":"Озерковская наб.","Доминион":"Ломоносовский пр.","Level Мичуринский":"Озёрная","Рихард":"ул. Зорге","Афи Тауэр":"Ботанический сад","Форст":"Автозаводская"}
TEL = '+79219503860'; TEL_H = '+7 921 950‑38‑60'

def ph(label, cls=''):
    """заглушка под фото: тонкая сетка фасада + подпись, какое фото нужно"""
    return f'<div class="ph {cls}" role="img" aria-label="Фото: {label}"><svg class="ph-g" aria-hidden="true"><use href="#facade"/></svg><span class="ph-l">[ фото ] {label}</span></div>'

tiles0 = [
 ('01','Стойки<br>под коробом','П‑образный короб из&nbsp;ПВХ‑сэндвича 10&nbsp;мм закрывает холодную стойку. Под ним&nbsp;— шумоизоляция.', None),
 ('02','Тише<br>с улицы','Изнутри вклеиваем шумозащитное стекло 6&nbsp;мм или стеклопакет в&nbsp;глухие поля.', 'noise'),
 ('', '10&nbsp;мм','На&nbsp;столько максимум сужается световой проём.', 'num'),
 ('03','Без<br>альпинистов','Работаем изнутри помещения. Фасад не&nbsp;трогаем, профиль не&nbsp;сверлим.', None),
 ('05','Можно<br>после ремонта','Короба делаем по&nbsp;замеру в&nbsp;цехе, на&nbsp;объекте клеим. Без перфоратора и&nbsp;пыли.', 'draw'),
 ('04','В цвет<br>интерьера','800 цветов RAL и&nbsp;200 вариантов ламинации. Образцы привозим на&nbsp;замер.', None),
]
tiles=[tiles0[i] for i in (0,1,2,3,5,4)]
import random; random.seed(7)
NOISE=[(.25+.75*abs(random.gauss(.5,.3))%1, random.random()) for _ in range(44)]
DRAW='''<svg class="sheet-d" viewBox="0 0 200 240" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1"><path class="dr" d="M20 20H180V220H20Z"/><path class="dr" d="M60 20V220M100 20V220M140 20V220M20 150H180"/><path class="dr" d="M95 20V220H105V20" stroke-width="2"/><path class="dr" d="M55 20V220H65V20" stroke-width="2"/><path class="dr" d="M135 20V220H145V20" stroke-width="2"/><path d="M20 230H180M20 226v8M180 226v8" opacity=".5"/></g></svg><span class="stamp">лист 05 · м 1:50 · термобокс</span>'''
def tile(t):
    n,h,p,kind = t
    if kind=='num':
        return f'<article class="tl tl-num"><span class="lb">[факт]</span><b>{h}</b><span class="dim" aria-hidden="true"></span><p>{p}</p></article>'
    if kind=='noise':
        bars=''.join(f'<i style="--h:{h_:.2f};--d:{d_:.2f}"></i>' for h_,d_ in NOISE)
        return f'<article class="tl tl-noise"><span class="lb">[{n}]</span><h3>{h}</h3><div class="meter" aria-hidden="true">{bars}</div><div class="mlab" aria-hidden="true"><span>улица</span><span>дома</span></div><p>{p}</p></article>'
    if kind=='draw':
        return f'<article class="tl tl-draw"><span class="lb">[{n}]</span><h3>{h}</h3>{DRAW}<p>{p}</p></article>'
    return f'<article class="tl"><span class="lb">[{n}]</span><h3>{h}</h3><p>{p}</p></article>'

steps = [
 ('Фото и&nbsp;смета','Присылаете фото окна и&nbsp;название ЖК. Считаем ориентировочную смету.','30 мин'),
 ('Замер','Инженер приезжает с&nbsp;образцами цветов, снимает размеры и&nbsp;называет точную цену.','бесплатно'),
 ('Договор','Подписываем договор со&nbsp;сметой и&nbsp;чертежом окон.','предоплата 70&nbsp;%'),
 ('Изготовление','Короба и&nbsp;стекло делаем по&nbsp;размерам замера.','7–10 дней'),
 ('Монтаж','Клеим короба и&nbsp;стекло изнутри. Мебель накрываем, мусор увозим.','1–3 дня'),
 ('Приёмка','Подписываем акт, оплачиваете остаток.','оплата 30&nbsp;%'),
]
stages=[
 ('01','Фото и&nbsp;смета','Присылаете фото окна целиком, стойку вблизи и&nbsp;название ЖК. Считаем ориентировочную смету.',['Фото в&nbsp;мессенджер или через форму','Смета за&nbsp;30&nbsp;минут, с&nbsp;9:00 до&nbsp;21:00','Без выезда и&nbsp;оплаты'],'30 мин','img:okno-zakat-960.webp'),
 ('02','Замер и&nbsp;договор','Инженер приезжает с&nbsp;образцами цветов, снимает размеры и&nbsp;называет точную цену.',['Замер бесплатный','Образцы RAL и&nbsp;ламинации на&nbsp;месте','Договор со&nbsp;сметой и&nbsp;чертежом окон, предоплата 70&nbsp;%'],'1 визит','swatch'),
 ('03','Изготовление','Короба и&nbsp;стекло делаем в&nbsp;цехе по&nbsp;размерам замера, каждую деталь из&nbsp;цельной полосы.',['ПВХ‑сэндвич 10&nbsp;мм','Покраска по&nbsp;RAL или ламинация','Стекло 6&nbsp;мм в&nbsp;размер глухих полей'],'7–10 раб. дней','draw'),
 ('04','Монтаж и&nbsp;приёмка','Клеим короба и&nbsp;стекло изнутри. Мебель накрываем, мусор увозим. Подписываем акт.',['Без сверления профиля','Без перфоратора и&nbsp;пыли','Остаток 30&nbsp;% после акта'],'1–3 дня','img:montazh-koroba-506.webp'),
]
SW='<div class="swatch" aria-hidden="true"><i style="--c:#F4F3EF"><b>белый</b></i><i style="--c:#2B2B2D"><b>RAL 7021</b></i><i style="--c:#B08A5E"><b>дуб</b></i><i style="--c:#8E8C86"><b>RAL 7039</b></i></div>'
def stage(s,k):
    n,h,t,ul,d,v=s
    if v.startswith('img:'): vis=f'<div class="st-v"><img src="../mvp5/img/{v[4:]}" alt="" loading="lazy"></div>'
    elif v=='swatch': vis=f'<div class="st-v st-sw">{SW}</div>'
    else: vis=f'<div class="st-v st-dr"><span class="stamp">лист 03 · м 1:50</span>{DRAW.split("<span class")[0]}</div>'
    lis=''.join(f'<li>{x}</li>' for x in ul)
    return f'<li class="stage {"dk" if k%2==0 else "lt"}"><div class="st-t"><span class="st-n">{n}</span><div class="st-b"><h3>{h}</h3><p>{t}</p><ul>{lis}</ul><span class="chip">{d}</span></div></div>{vis}</li>'
faq = [
 ('Как посчитать смету без выезда?','Нужны фото окна целиком и&nbsp;стойки вблизи, название ЖК и&nbsp;примерные размеры. По&nbsp;ним считаем ориентировочную смету за&nbsp;30&nbsp;минут. Точную цену фиксируем после замера&nbsp;— он бесплатный.'),
 ('Сколько стоит?','Короб на&nbsp;стойку&nbsp;— 5&nbsp;500&nbsp;₽ за&nbsp;погонный метр с&nbsp;монтажом, по&nbsp;периметру&nbsp;— 5&nbsp;000&nbsp;₽, шумозащитное стекло&nbsp;— 16&nbsp;500&nbsp;₽ за&nbsp;м² с&nbsp;монтажом. Стойка высотой 2,7&nbsp;м обходится в&nbsp;14&nbsp;850&nbsp;₽. Точную цену фиксируем в&nbsp;договоре после замера.'),
 ('Какая гарантия?','24 месяца на&nbsp;работы и&nbsp;материалы, срок прописываем в&nbsp;договоре. Если короб отойдёт или под ним появится влага, приезжаем и&nbsp;исправляем бесплатно.'),
 ('Сохранится ли гарантия застройщика?','Да. Профиль окна не&nbsp;сверлим, стекло и&nbsp;уплотнители не&nbsp;трогаем: короб клеится поверх стойки, стекло&nbsp;— изнутри в&nbsp;глухое поле.'),
 ('Меняется ли вид из&nbsp;окна?','Стекло и&nbsp;рамы остаются на&nbsp;месте, створки открываются как раньше. Проём уменьшается максимум на&nbsp;10&nbsp;мм.'),
 ('Нужно ли согласование с&nbsp;управляющей компанией?','Фасад не&nbsp;меняется, профиль не&nbsp;сверлим&nbsp;— работаем изнутри помещения. Сами оформляем пропуска, работаем в&nbsp;часы, разрешённые ЖК, вывозим мусор.'),
 ('Сколько длится монтаж?','Изготовление&nbsp;— 7–10 рабочих дней после договора, с&nbsp;покраской по&nbsp;RAL&nbsp;— до&nbsp;15. Монтаж&nbsp;— 1–3&nbsp;дня на&nbsp;квартиру, на&nbsp;объекте только клеим&nbsp;— без перфоратора и&nbsp;пыли. От&nbsp;заявки до&nbsp;готовых окон&nbsp;— 2–3 недели.'),
 ('Можно сделать в&nbsp;цвет интерьера?','Да: белый, 800 цветов RAL или 200 вариантов ламинации под дерево. Образцы привозим на&nbsp;замер.'),
 ('Работаете с&nbsp;коммерческими помещениями?','Да: салоны, клиники, рестораны, офисы. Договор с&nbsp;юрлицом, оплата по&nbsp;счёту. Монтируем по&nbsp;секциям, чтобы помещение продолжало работать.'),
]
vids = [('okno-zakat-960.webp','Окно в&nbsp;пол','Короба на&nbsp;стойках после монтажа'),
        ('montazh-koroba-506.webp','Монтаж','Короб клеим на&nbsp;стойку без сверления'),
        ('butil-lenta-506.webp','Под коробом','Шумоизоляционная лента на&nbsp;стойке'),
        ('posle-506.webp','Лоджия','Короба в&nbsp;цвет рамы после монтажа')]

# сечение стойки: тонкие линии, номера-выноски
SECTION = '''<svg class="sect" viewBox="0 0 520 300" aria-labelledby="sect-t" role="img"><title id="sect-t">Сечение стойки с термокоробом, вид сверху</title>
<defs><linearGradient id="warm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9B48A" stop-opacity="0"/><stop offset="1" stop-color="#E9B48A" stop-opacity=".45"/></linearGradient>
<linearGradient id="cold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7FA3C8" stop-opacity=".45"/><stop offset="1" stop-color="#7FA3C8" stop-opacity="0"/></linearGradient>
<pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V6" stroke="#7FA3C8" stroke-width="1.2"/></pattern></defs>
<rect class="z-cold" x="0" y="0" width="520" height="70" fill="url(#cold)"/>
<rect class="z-warm" x="0" y="176" width="520" height="124" fill="url(#warm)"/>
<g fill="none" stroke="currentColor" stroke-width="1">
 <path d="M20 70H228M292 70H500M20 76H228M292 76H500"/>
 <g data-s="1"><rect class="alu" x="228" y="40" width="64" height="120" fill="url(#hatch)"/></g>
 <g data-s="2"><path class="dr" d="M222 40V166H298V40" stroke-width="5" stroke="#B8BEC6" stroke-linejoin="miter"/></g>
 <g data-s="3" class="box"><path class="dr" d="M212 40V176H308V40" stroke-width="2.4"/><path d="M212 196H308M212 190v12M308 190v12" opacity=".6"/></g>
 <g data-s="4"><path class="dr" d="M20 104H210M310 104H500" stroke-dasharray="5 4"/></g>
</g>
<g font-family="Inter,Arial" font-size="13" fill="currentColor">
 <text x="20" y="58" letter-spacing="1">УЛИЦА</text><text x="20" y="290" letter-spacing="1">КОМНАТА</text>
 <text x="20" y="94" opacity=".75">шумозащитное стекло 6 мм</text>
 <text x="260" y="216" text-anchor="middle" opacity=".7">120 мм</text>
</g>
<g class="co" font-family="Inter,Arial" font-size="13" fill="currentColor" stroke="currentColor">
 <g data-c="1"><path d="M292 100H352" fill="none"/><rect x="352" y="89" width="22" height="22" fill="var(--bg2)"/><text x="363" y="104" text-anchor="middle" stroke="none">1</text></g>
 <g data-c="2"><path d="M298 140H352" fill="none"/><rect x="352" y="129" width="22" height="22" fill="var(--bg2)"/><text x="363" y="144" text-anchor="middle" stroke="none">2</text></g>
 <g data-c="3"><path d="M308 176L352 176" fill="none"/><rect x="352" y="165" width="22" height="22" fill="var(--bg2)"/><text x="363" y="180" text-anchor="middle" stroke="none">3</text></g>
 <g data-c="4"><path d="M130 104V126" fill="none"/><rect x="119" y="126" width="22" height="22" fill="var(--bg2)"/><text x="130" y="141" text-anchor="middle" stroke="none">4</text></g>
</g>
</svg>'''

CSS = r'''
:root{--bg:#fff;--bg2:#F2F3F4;--ink:#111316;--mut:#6B7078;--line:#E1E3E6;--navy:#0F0F10;--navy2:#1C1C1E;--acc:#8A6E47;--acc2:#CBB08A;--sand:#E9E1D3;--r:2px;
--fh:"Zen Maru Gothic","Inter",system-ui,sans-serif;--ft:"Inter",system-ui,sans-serif;--g:16px}
@media(min-width:900px){:root{--g:32px}}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{background:var(--bg);color:var(--ink);font:400 15px/1.55 var(--ft);-webkit-font-smoothing:antialiased}
body.lock{overflow:hidden}
img{display:block;max-width:100%}a{color:inherit}button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}
h1,h2,h3,p,li,dd,summary,.lb,.cap{text-wrap:balance}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.wrap{max-width:1280px;margin:0 auto;padding:0 var(--g)}
.lb{font:500 11px/1 var(--ft);letter-spacing:.08em;color:var(--acc);text-transform:uppercase}
.H{font:300 clamp(34px,8.6vw,92px)/.98 var(--fh);letter-spacing:-.01em;text-transform:uppercase}
.H .g{color:#A6ABB2}
.split{display:grid;gap:0}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:12px;height:52px;padding:0 22px;border-radius:var(--r);background:var(--ink);color:#fff;font:500 12px/1 var(--ft);letter-spacing:.1em;text-transform:uppercase;text-decoration:none;transition:opacity .2s}
.btn:hover{opacity:.85}.btn svg{width:18px;height:18px}
.btn.w{background:#fff;color:var(--ink)}.btn.o{background:transparent;border:1px solid currentColor}
.chip{display:inline-flex;align-items:center;height:30px;padding:0 12px;border:1px solid var(--line);border-radius:var(--r);font:500 11px/1 var(--ft);letter-spacing:.08em;text-transform:uppercase;text-decoration:none;background:var(--bg2)}
/* заглушка фото */
.ph{position:relative;overflow:hidden;background:linear-gradient(180deg,#C9D2DC 0%,#AEB9C6 55%,#8E9AA8 100%);color:#fff}
.ph.dk{background:linear-gradient(180deg,#2B3646 0%,#1A2331 60%,#121821 100%)}
.ph-g{position:absolute;inset:0;width:100%;height:100%;opacity:.55}
.ph.sm .ph-l{font-size:0}.ph.sm .ph-l::before{content:"[ фото ]";font-size:10px}
.ph-l{position:absolute;left:12px;bottom:10px;font:500 10px/1.3 var(--ft);letter-spacing:.08em;text-transform:uppercase;opacity:.9;max-width:80%}
/* шапка */
.hdr{position:fixed;inset:0 0 auto;z-index:20;transition:background .25s,border-color .25s;border-bottom:1px solid transparent}
.hdr.s{background:rgba(255,255,255,.94);backdrop-filter:blur(10px);border-color:var(--line)}
.hdr .wrap{display:flex;align-items:center;justify-content:space-between;height:60px;gap:16px}
.logo{font:500 15px/1 var(--fh);letter-spacing:.24em;text-decoration:none;text-transform:uppercase;color:#fff}
.hdr.s .logo{color:var(--ink)}
.hdr nav{display:none;gap:28px;font:500 11px/1 var(--ft);letter-spacing:.1em;text-transform:uppercase;color:#fff}
.hdr.s nav{color:var(--ink)}.hdr nav a{text-decoration:none;opacity:.8}.hdr nav a:hover{opacity:1}
.hr{display:flex;align-items:center;gap:8px}
.ic{display:grid;place-items:center;width:38px;height:38px;border:1px solid rgba(255,255,255,.45);border-radius:var(--r);color:#fff}
.hdr.s .ic{border-color:var(--line);color:var(--ink)}.ic svg{width:17px;height:17px}
.hdr.s .btn{background:var(--ink);color:#fff}.hdr .btn{height:38px;padding:0 14px;font-size:11px;display:none}
.htel{display:none;font:500 13px/1 var(--ft);text-decoration:none;color:#fff;letter-spacing:.02em}.hdr.s .htel{color:var(--ink)}
@media(min-width:900px){.hdr nav,.htel,.hdr .btn{display:flex}.hdr .ic{display:none}}
/* первый экран */
.hero{position:relative;min-height:100svh;color:#fff;display:flex;flex-direction:column}
.hero>.ph{position:absolute;inset:0}.ph.bg{background:#0d1118}.ph.bg img{width:100%;height:100%;object-fit:cover;object-position:70% 50%;filter:brightness(.62) saturate(.8)}.end-bg img{object-position:20% 60%}.hero>.ph .ph-l,.end>.ph .ph-l{top:72px;bottom:auto;left:auto;right:var(--g);text-align:right;max-width:46%}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(8,11,16,.88) 0%,rgba(8,11,16,.6) 45%,rgba(8,11,16,.25) 100%),linear-gradient(180deg,rgba(8,11,16,.5) 0%,rgba(8,11,16,0) 30%,rgba(8,11,16,.75) 100%)}
.hero-in{position:relative;z-index:1;flex:1;display:flex;flex-direction:column;justify-content:flex-end;padding-top:96px;padding-bottom:28px;width:100%}
.hero .H{font-size:clamp(30px,min(8.6vw,9.4vh),96px)}
.hh{margin-top:22px}.ln{display:block;overflow:hidden;padding-bottom:.04em}.ln>span{display:block}
.hero .note{font:400 12px/1.5 var(--ft);max-width:30ch;margin-top:16px;opacity:.85;letter-spacing:.01em}
.hero .t2{color:rgba(255,255,255,.5)}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:auto;padding-top:40px}
.tags span{font:500 10.5px/1 var(--ft);letter-spacing:.1em;text-transform:uppercase;padding:8px 10px;border:1px solid rgba(255,255,255,.5);border-radius:var(--r);background:rgba(255,255,255,.08);backdrop-filter:blur(6px)}
.hero .sub{font:400 15px/1.6 var(--ft);margin-top:18px;max-width:46ch;opacity:.9}
.cta{display:grid;grid-template-columns:1fr;gap:8px;margin-top:22px}
.cta .btn.o{color:#fff;border-color:rgba(255,255,255,.55)}
@media(min-width:640px){.cta{grid-template-columns:auto auto;justify-content:start}}
@media(min-width:900px){.hero-in{padding-top:120px;padding-bottom:40px}.hero .note{font-size:13px}}
/* блоки */
.sec{padding:72px 0}@media(min-width:900px){.sec{padding:120px 0}}
.shead{display:grid;gap:20px;margin-bottom:32px}
.shead .lead{color:var(--mut);max-width:46ch;font-size:15px}
@media(min-width:900px){.shead{grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:48px;align-items:end;margin-bottom:56px}.shead .lead{padding-bottom:6px}}
/* плитки */
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:2px;background:var(--bg)}
.tl{position:relative;background:var(--bg2);min-height:200px;padding:16px;display:flex;flex-direction:column}
.tl h3{font:300 clamp(20px,5.2vw,30px)/1.02 var(--fh);text-transform:uppercase;margin-top:10px;letter-spacing:-.005em}
.tl p{margin-top:auto;padding-top:20px;font:500 10.5px/1.45 var(--ft);letter-spacing:.06em;text-transform:uppercase;color:var(--mut)}
.tl-ph{padding:0;color:#fff;min-height:260px}.tl-ph .ph{position:absolute;inset:0}
.tl-ph::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,14,20,.45),rgba(10,14,20,0) 40%,rgba(10,14,20,.55))}
.tl-ph .tl-in{position:relative;z-index:1;padding:16px;display:flex;flex-direction:column;height:100%}
.tl-ph .lb{color:#fff;opacity:.85}.tl-ph p{color:#fff;opacity:.9}.tl-ph .ph-l{top:12px;right:12px;left:auto;bottom:auto;text-align:right;max-width:45%;z-index:2}
.tl-num{background:var(--navy);color:#fff}.tl-num b{font:300 clamp(44px,13vw,84px)/1 var(--fh);letter-spacing:-.02em}
.tl-num p{color:#A3A3A8}
.tiles .tl:nth-child(2){grid-row:span 2}.tiles .tl:nth-child(6){grid-column:span 2}
@media(min-width:900px){.tiles{grid-template-columns:repeat(4,1fr)}.tl{min-height:260px;padding:20px}.tl-ph .tl-in{padding:20px}
 .tiles .tl:nth-child(2){grid-row:span 2}.tiles .tl:nth-child(6){grid-column:span 2}}
/* ЖК */
.jk{background:var(--navy);color:#fff}
.jk .H .g{color:#5A5A5E}.jk .lead{color:#A3A3A8}
.jk-g{display:grid;gap:40px}
.jk-list{list-style:none;border-top:1px solid #2A2A2D}
.jk-list li{display:flex;justify-content:space-between;gap:16px;padding:13px 0;border-bottom:1px solid #2A2A2D;font:400 15px/1.3 var(--ft)}
.jk-list li span{color:#8C8C91;font-size:12px;letter-spacing:.04em;text-align:right}
.jk-list li.x{display:none}.jk-list.all li.x{display:flex}
.jk-side{display:flex;flex-direction:column;justify-content:space-between;gap:28px}
.jk-big b{display:block;font:300 clamp(80px,22vw,168px)/.9 var(--fh);letter-spacing:-.03em}
.jk-big span{display:block;font:500 11px/1.5 var(--ft);letter-spacing:.1em;text-transform:uppercase;color:#A3A3A8;margin-top:10px;max-width:26ch}
.jk .btn.w{justify-self:start}
.jk-ph{aspect-ratio:4/5}
@media(min-width:900px){.jk-g{grid-template-columns:1.1fr .9fr;gap:64px}.jk-list{columns:2;column-gap:40px;border-top:0}.jk-list li{break-inside:avoid;border-top:0}}
/* устройство */
.dev{display:grid;gap:2px}
.dev-d{background:var(--bg2);padding:20px 12px;color:var(--ink)}.sect{width:100%;height:auto}
.spec{display:grid;align-content:start}
.spec div{display:grid;grid-template-columns:36px 1fr;gap:4px 12px;padding:16px 0;border-bottom:1px solid var(--line)}
.spec div:first-child{border-top:1px solid var(--line)}
.spec dt{font:500 11px/1.6 var(--ft);color:var(--acc);letter-spacing:.06em}
.spec dd b{display:block;font:400 17px/1.3 var(--ft)}.spec dd span{display:block;color:var(--mut);font-size:13.5px;margin-top:4px}
@media(min-width:900px){.dev{grid-template-columns:1.25fr 1fr;gap:56px;align-items:start}.dev-d{padding:40px}}
/* видео */
.vids{display:grid;grid-auto-flow:column;grid-auto-columns:72%;gap:2px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;margin:0 calc(var(--g)*-1);padding:0 var(--g)}
.vids::-webkit-scrollbar{display:none}
.vid{position:relative;aspect-ratio:9/16;overflow:hidden;scroll-snap-align:start;background:#222;color:#fff;text-align:left}
.vid img{width:100%;height:100%;object-fit:cover;filter:saturate(.85);transition:transform .6s}.vid:hover img{transform:scale(1.03)}
.vid::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 55%,rgba(0,0,0,.7))}
.vid .cap{position:absolute;z-index:1;left:14px;right:14px;bottom:14px}.vid .cap b{display:block;font:300 22px/1.05 var(--fh);text-transform:uppercase}
.vid .cap span{display:block;font:500 10.5px/1.45 var(--ft);letter-spacing:.06em;text-transform:uppercase;opacity:.85;margin-top:6px}
.vid .pl{position:absolute;z-index:1;top:14px;right:14px;width:38px;height:38px;border:1px solid rgba(255,255,255,.6);border-radius:50%;display:grid;place-items:center}
.vid .pl::before{content:"";border-left:9px solid #fff;border-top:6px solid transparent;border-bottom:6px solid transparent;margin-left:3px}
@media(min-width:900px){.vids{grid-auto-flow:row;grid-template-columns:repeat(4,1fr);overflow:visible;margin:0;padding:0}}
/* порядок */
.proc{list-style:none;border-top:1px solid var(--line)}
.proc li{display:grid;grid-template-columns:40px 1fr;gap:4px 12px;padding:20px 0;border-bottom:1px solid var(--line)}
.proc .n{font:500 11px/1.9 var(--ft);color:var(--acc);letter-spacing:.06em}
.proc h3{font:400 20px/1.25 var(--ft);letter-spacing:-.01em}
.proc p{grid-column:2;color:var(--mut);font-size:14px;max-width:52ch}
.proc .d{grid-column:2;justify-self:start;margin-top:8px}
@media(min-width:900px){.proc li{grid-template-columns:80px 1fr auto;padding:26px 0}.proc p{grid-column:2}.proc .d{grid-column:3;grid-row:1/span 2;align-self:start;margin:0}}
.bar{display:grid;grid-template-columns:repeat(6,1fr);gap:4px;margin-top:28px}.bar i{height:5px;background:var(--ink)}.bar i:nth-child(1),.bar i:nth-child(5){background:var(--acc)}
.tot{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;margin-top:22px}
.tot .k{font:500 11px/1.5 var(--ft);letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}
.tot b{display:block;font:300 clamp(64px,18vw,120px)/.9 var(--fh);letter-spacing:-.03em;margin-top:8px}.tot b small{font-size:.3em;letter-spacing:0;margin-left:8px;color:var(--mut)}
.tot .r{font:500 11px/1.7 var(--ft);letter-spacing:.1em;text-transform:uppercase;color:var(--mut);max-width:20ch}
/* вопросы */
.faq{border-top:1px solid var(--line)}
.faq details{border-bottom:1px solid var(--line)}
.faq summary{list-style:none;display:flex;justify-content:space-between;gap:16px;align-items:center;padding:20px 0;cursor:pointer;font:400 17px/1.35 var(--ft)}
.faq summary::-webkit-details-marker{display:none}
.faq summary i{flex:none;width:28px;height:28px;border:1px solid var(--line);border-radius:var(--r);position:relative}
.faq summary i::before,.faq summary i::after{content:"";position:absolute;left:50%;top:50%;width:10px;height:1px;background:currentColor;transform:translate(-50%,-50%)}
.faq summary i::after{transform:translate(-50%,-50%) rotate(90deg);transition:transform .2s}
.faq details[open] summary i::after{transform:translate(-50%,-50%) rotate(0)}
.faq .a{padding:0 0 22px;color:var(--mut);max-width:62ch}
@media(min-width:900px){.faq-g{display:grid;grid-template-columns:1fr 1.4fr;gap:64px}}
/* финал */
.end{position:relative;color:#fff;min-height:560px;display:flex}
.end>.ph{position:absolute;inset:0}.end::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(8,11,16,.9),rgba(8,11,16,.55) 55%,rgba(8,11,16,.3))}
.end .wrap{position:relative;z-index:1;display:flex;flex-direction:column;justify-content:space-between;padding-top:64px;padding-bottom:40px;width:100%}
.end .H .g{color:rgba(255,255,255,.55)}
.end .sub{max-width:40ch;opacity:.9;margin-top:18px}
.ftr{background:var(--ink);color:#fff;padding:48px 0 32px}
.ftr-g{display:grid;gap:28px}.ftr .t{font:300 clamp(30px,7vw,48px)/1 var(--fh);text-decoration:none;letter-spacing:-.01em}
.ftr p{color:#9AA0A8;font-size:13px;margin-top:10px}.ftr .row{display:flex;gap:6px;flex-wrap:wrap}
.ftr .chip{background:transparent;border-color:#33373D;color:#fff}
.ftr .bot{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;color:#6E747C;font-size:12px;border-top:1px solid #26292E;padding-top:20px}
@media(min-width:900px){.ftr-g{grid-template-columns:1fr auto;align-items:end}.ftr .bot{grid-column:1/-1}}
/* смета — белая страница */
.sheet{position:fixed;inset:0;z-index:50;background:#fff;overflow-y:auto}
.sh-top{display:flex;justify-content:space-between;align-items:center;height:60px;padding:0 var(--g);border-bottom:1px solid var(--line);position:sticky;top:0;background:#fff;z-index:1}
.sh-top .logo{color:var(--ink)}
.sh-x{width:38px;height:38px;border:1px solid var(--line);border-radius:var(--r);font-size:22px;line-height:1}
.sh-in{max-width:560px;margin:0 auto;padding:40px var(--g) 56px}
.sh-t{font:300 clamp(34px,9vw,52px)/1 var(--fh);text-transform:uppercase}
.sh-s{color:var(--mut);margin:14px 0 28px}
.field{display:block;margin-bottom:10px}
.field input,.q input[type=text]{width:100%;height:56px;border:1px solid var(--line);border-radius:var(--r);padding:0 16px;font:400 16px/1 var(--ft);background:var(--bg2);outline:none}
.field input:focus,.q input:focus{border-color:var(--ink);background:#fff}.field input.bad{border-color:#C8412F}
.err{color:#C8412F;font-size:13px;min-height:20px}
.sheet .btn{width:100%;margin-top:6px}
.agree{font-size:12px;color:var(--mut);margin-top:12px}
.alt{margin-top:28px;padding-top:20px;border-top:1px solid var(--line);font-size:13px;color:var(--mut);display:flex;flex-wrap:wrap;align-items:center;gap:6px}
.ok{font:500 11px/1 var(--ft);letter-spacing:.1em;text-transform:uppercase;color:var(--acc)}
.step2 h3,.done h3{font:400 22px/1.25 var(--ft);margin:10px 0 18px}
.q{margin-bottom:20px}.q>p{font:500 11px/1 var(--ft);letter-spacing:.1em;text-transform:uppercase;color:var(--mut);margin-bottom:10px}
.opts{display:flex;flex-wrap:wrap;gap:6px}.opt input{position:absolute;opacity:0}
.opt span{display:inline-flex;align-items:center;height:40px;padding:0 14px;border:1px solid var(--line);border-radius:var(--r);font-size:14px;cursor:pointer}
.opt input:checked+span{background:var(--ink);color:#fff;border-color:var(--ink)}.opt input:focus-visible+span{outline:2px solid var(--acc)}
.drop{display:flex;gap:14px;align-items:center;padding:16px;border:1px dashed #BFC4CA;border-radius:var(--r);cursor:pointer}
.drop span{font-size:15px}.drop small{display:block;color:var(--mut);font-size:12px;margin-top:2px}
.thumbs{display:flex;gap:6px;margin-top:8px}.thumbs img{width:56px;height:56px;object-fit:cover}
.s2-actions{display:grid;gap:6px}.skip{height:44px;color:var(--mut);font-size:13px}
/* нижняя панель */
.sticky{position:fixed;left:0;right:0;bottom:0;z-index:30;display:grid;grid-template-columns:1fr 1.4fr;gap:6px;padding:8px var(--g) calc(8px + env(safe-area-inset-bottom));background:rgba(255,255,255,.95);backdrop-filter:blur(10px);border-top:1px solid var(--line);transform:translateY(110%);transition:transform .3s}
.sticky.show{transform:none}.sticky .btn{height:46px;padding:0 10px;font-size:11px}
.sticky .btn.o{color:var(--ink);border-color:var(--line)}
@media(min-width:900px){.sticky{display:none}}

/* ===== движение и детали ===== */
.prog{position:fixed;inset:0 0 auto;height:2px;z-index:40;pointer-events:none}.prog i{display:block;height:100%;transform-origin:left;transform:scaleX(var(--p,0));background:linear-gradient(90deg,#7FA3C8,#E9B48A)}
.grid-l{position:fixed;inset:0;pointer-events:none;z-index:15;max-width:1280px;margin:0 auto;padding:0 var(--g);display:grid;grid-template-columns:repeat(2,1fr)}
.grid-l i{border-left:1px solid rgba(130,140,152,.09)}.grid-l i:last-child{border-right:1px solid rgba(130,140,152,.09)}
.grid-l i:nth-child(n+3){display:none}
@media(min-width:900px){.grid-l{grid-template-columns:repeat(4,1fr)}.grid-l i:nth-child(n+3){display:block}}
/* hero */
.hero .ph.bg img{animation:kb 14s cubic-bezier(.2,.6,.2,1) both}@keyframes kb{from{transform:scale(1.1)}to{transform:scale(1)}}
.js .hh .ln>span{transform:translateY(105%);animation:up 1.1s cubic-bezier(.16,1,.3,1) forwards}
.hh .ln:nth-child(1)>span{animation-delay:.25s}.hh .ln:nth-child(2)>span{animation-delay:.35s}.hh .ln:nth-child(3)>span{animation-delay:.45s}.hh .ln:nth-child(4)>span{animation-delay:.55s}
@keyframes up{to{transform:none}}
.js .hero .tags,.js .hero .sub,.js .hero .cta,.js .hero .stats{opacity:0;animation:fi .9s ease forwards}.js .hero .stats{animation-delay:1.15s}.js .hero .tags{animation-delay:.1s}.js .hero .sub{animation-delay:.8s}.js .hero .cta{animation-delay:.95s}
@keyframes fi{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
/* заголовки секций: маска построчно */
.H .ln{display:block;overflow:hidden;padding-bottom:.05em}.H .ln>span{display:block}
.js h2.H .ln>span{transform:translateY(105%);transition:transform 1.1s cubic-bezier(.16,1,.3,1) calc(var(--i)*110ms)}
.js h2.H.in .ln>span{transform:none}
/* появление */
.js [data-rv]{opacity:0;transform:translateY(22px);transition:opacity .8s ease calc(var(--d,0)*90ms),transform .9s cubic-bezier(.16,1,.3,1) calc(var(--d,0)*90ms)}
.js [data-rv].in{opacity:1;transform:none}
/* ригель над секцией */
.shead{position:relative}.js .shead::before{content:"";position:absolute;left:0;right:0;top:-28px;height:1px;background:currentColor;opacity:.14;transform:scaleX(0);transform-origin:left;transition:transform 1.2s cubic-bezier(.2,.7,.1,1)}
.js .shead.in::before{transform:none}
/* кнопки */
.btn{position:relative;overflow:hidden;isolation:isolate;transition:color .35s,border-color .35s}.btn:hover{opacity:1}
.btn::before{content:"";position:absolute;inset:0;z-index:-1;background:var(--hv,var(--acc));transform:scaleY(0);transform-origin:bottom;transition:transform .45s cubic-bezier(.7,0,.2,1)}
.btn:hover::before,.btn:focus-visible::before{transform:none}
.btn.w{--hv:var(--ink)}.btn.w:hover{color:#fff}
.btn.o{--hv:#fff}.btn.o:hover{color:var(--ink)}
.jk .btn.o:hover{color:var(--navy)}.sticky .btn.o{--hv:var(--ink)}.sticky .btn.o:hover{color:#fff}
.btn:hover svg{animation:arr .55s cubic-bezier(.7,0,.2,1)}
@keyframes arr{45%{transform:translateX(16px);opacity:0}55%{transform:translateX(-16px);opacity:0}to{transform:none;opacity:1}}
.btn:active{transform:translateY(1px)}
.btn:focus-visible,.faq summary:focus-visible,a:focus-visible{outline:2px solid var(--acc);outline-offset:3px}
.hdr nav a{position:relative}.hdr nav a::after{content:"";position:absolute;left:0;right:0;bottom:-6px;height:1px;background:currentColor;transform:scaleX(0);transform-origin:right;transition:transform .35s}.hdr nav a:hover::after{transform:none;transform-origin:left}
/* плитки */
.tl p{font:400 14px/1.5 var(--ft);letter-spacing:0;text-transform:none}
.tl{transition:background .4s}.tl:not(.tl-num):hover{background:#ECEEF0}
.tl-noise{min-height:400px}.meter{display:flex;gap:3px;align-items:center;height:110px;margin-top:auto;padding-top:24px;color:var(--ink);--k:1}
.meter i{flex:1;max-width:2px;height:100%;background:currentColor;transform:scaleY(calc(var(--h)*var(--k)));transition:transform 1.8s cubic-bezier(.2,.7,.1,1)}
.meter.live i{animation:nz .9s ease-in-out infinite alternate;animation-delay:calc(var(--d)*-1s)}
@keyframes nz{to{transform:scaleY(calc(var(--h)*var(--k)*.3))}}
.meter.quiet{--k:.16;color:var(--acc)}.meter:not(.on) i{animation-play-state:paused}
.mlab{display:flex;justify-content:space-between;margin-top:10px;font:500 10.5px/1 var(--ft);letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}
.mlab span:last-child{opacity:.3;transition:opacity .6s}.tl-noise.q .mlab span:first-child{opacity:.3}.tl-noise.q .mlab span:last-child{opacity:1;color:var(--acc)}
.mlab span:first-child{transition:opacity .6s}
.tl-draw{color:var(--ink);overflow:hidden}.sheet-d{width:62%;max-width:180px;margin:18px 0 0 auto;color:var(--mut)}
.stamp{position:absolute;right:16px;top:16px;font:500 9.5px/1 var(--ft);letter-spacing:.1em;text-transform:uppercase;color:var(--mut);border:1px solid var(--line);padding:5px 7px}
.dr{stroke-dasharray:var(--l,800);stroke-dashoffset:var(--l,800);transition:stroke-dashoffset 1.8s cubic-bezier(.4,0,.2,1)}
.tl-draw.in .dr{stroke-dashoffset:0}.tl-draw .dr:nth-child(2){transition-delay:.3s}.tl-draw g>.dr:nth-child(n+3){transition-delay:.7s}
.tl-num .lb{color:var(--acc2)}.tl-num b{margin-top:auto}.dim{display:block;position:relative;height:11px;margin-top:14px;width:100%;max-width:220px;border:solid #E9B48A;border-width:0 1px;transform:scaleX(.04);transform-origin:left;transition:transform 1.4s cubic-bezier(.2,.7,.1,1) .2s}
.dim::before{content:"";position:absolute;left:0;right:0;top:5px;height:1px;background:#E9B48A}.tl-num.in .dim{transform:none}
.tl-num p{margin-top:14px;padding-top:0}
/* разрез */
.sect [data-s],.sect .co [data-c]{opacity:.08;transition:opacity .7s,transform .9s cubic-bezier(.2,.7,.1,1)}
.sect .box{transform:translateY(-16px)}
.sect.s1 [data-s="1"],.sect.s2 [data-s="2"],.sect.s3 [data-s="3"],.sect.s4 [data-s="4"]{opacity:1;transform:none}
.sect.s1 [data-c="1"],.sect.s2 [data-c="2"],.sect.s3 [data-c="3"],.sect.s4 [data-c="4"]{opacity:1}
.sect.s2 [data-s="2"] .dr,.sect.s3 [data-s="3"] .dr,.sect.s4 [data-s="4"] .dr{stroke-dashoffset:0}
.sect .z-warm{opacity:0;transition:opacity 1.2s}.sect.s3 .z-warm{opacity:1}
.sect .alu{transition:stroke .8s}.sect.s3 .alu{stroke:#7FA3C8}
.dev-st{position:relative}.dev-cap{display:flex;justify-content:space-between;margin-top:10px;font:500 10.5px/1 var(--ft);letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}
.spec div{transition:opacity .5s}.js .spec div{opacity:.35}.js .spec div.on{opacity:1}
.spec div.on dt{color:var(--acc)}
@media(max-width:899px){.dev-d{position:sticky;top:60px;z-index:3;padding:14px 12px 10px}}
@media(min-width:900px){.dev-d{position:sticky;top:100px}.spec div{padding:40px 0}}
/* ЖК: бегущая строка */
.marq-w{overflow:hidden;margin:-24px 0 48px;border-block:1px solid #2A2A2D;padding:18px 0}
.marq{display:flex;width:max-content;gap:28px;animation:mq 90s linear infinite;font:300 clamp(40px,8vw,104px)/1 var(--fh);text-transform:uppercase;white-space:nowrap}
.marq b{font-weight:300;color:transparent;-webkit-text-stroke:1px rgba(255,255,255,.35);transition:color .4s}.marq i{font-style:normal;color:#5A5A5E}
.marq b.hit{color:#fff;-webkit-text-stroke-color:#fff}
@keyframes mq{to{transform:translateX(-50%)}}.marq-w:hover .marq{animation-play-state:paused}
.jk-list li{transition:padding .3s,color .3s;cursor:default}.jk-list li:hover{padding-left:8px;color:#fff}
.jk .btn.o{color:#fff;border-color:rgba(255,255,255,.5);justify-self:start;align-self:flex-start}
.jk-g{align-items:start}
/* одометр */
.jk-big b.odo{display:flex}.jk-big b.odo>span{display:flex;font:inherit;color:inherit;margin:0;max-width:none;letter-spacing:inherit;text-transform:none}.odo{display:inline-flex;overflow:hidden;height:1em;line-height:1;vertical-align:top}
.odo>span{display:flex;flex-direction:column;transition:transform 1.8s cubic-bezier(.2,.8,.1,1) calc(var(--i)*140ms)}
.odo>span>em{font-style:normal;display:block;height:1em;line-height:1}
/* порядок */
.proc li{transition:opacity .5s}.js .proc li{opacity:.45}.js .proc li.on{opacity:1}
.proc .n{transition:color .4s}.proc li.on .n{color:var(--acc)}
.bar i{background:var(--line);position:relative;overflow:hidden}.bar i::after{content:"";position:absolute;inset:0;background:var(--ink);transform:scaleX(0);transform-origin:left;transition:transform .7s cubic-bezier(.2,.7,.1,1)}
.bar i.pay::after{background:var(--acc)}.bar i.on::after{transform:none}
.bar i:nth-child(1),.bar i:nth-child(5){background:var(--line)}
.legend{display:flex;align-items:center;gap:8px;margin-top:12px;font-size:13px;color:var(--mut)}.legend i{width:16px;height:5px;background:var(--acc)}
.tot{flex-wrap:wrap}
/* видео */
.vid .pl{border-radius:0;transition:background .3s}.vid:hover .pl{background:rgba(255,255,255,.18)}
.vid img{transition:transform 1.2s cubic-bezier(.2,.7,.1,1),filter .6s}.vid:hover img{transform:scale(1.05);filter:saturate(1)}
/* вопросы */
.faq-g{display:block}.faq-g>.H{margin-bottom:32px}
@media(min-width:900px){.faq-g>.H{margin-bottom:56px}.faq{max-width:900px}}
.faq details[open] .a{animation:fi .45s ease}
.faq summary{transition:padding .3s}.faq summary:hover{padding-left:6px}
.faq summary i::before,.faq summary i::after{transition:transform .3s}.faq details[open] summary i{transform:rotate(180deg)}.faq summary i{transition:transform .35s}
/* финал */
.end .ph.bg img{transform:scale(1.35);transform-origin:80% 30%}
.ftr .t{background:linear-gradient(currentColor,currentColor) 0 100%/0 1px no-repeat;transition:background-size .5s}.ftr .t:hover{background-size:100% 1px}

/* ===== UX-правки */
html{scroll-padding-top:76px}
.H .g{color:#7A7F87}.jk .H .g{color:#7C7C82}.end .H .g{color:rgba(255,255,255,.62)}.hero .t2{color:rgba(255,255,255,.62)}
@media(min-width:900px){.shead{grid-template-columns:1fr;gap:24px;align-items:start}.shead .lead{max-width:52ch}}
.jk-list li{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:12px}.jk-list li span{text-align:left}
@media(min-width:900px){.proc .d{grid-column:2;grid-row:auto;margin-top:10px}}
.tot{flex-direction:column;align-items:flex-start}.tot .r{max-width:none}
.hero :focus-visible,.jk :focus-visible,.end :focus-visible,.ftr :focus-visible{outline-color:#fff}
.field input,.q input[type=text]{background:#fff;border-color:#C4C8CD}.opt span{border-color:#C4C8CD;height:44px}
.drop:focus-within{outline:2px solid var(--acc);outline-offset:2px}
@media(max-width:899px){body{padding-bottom:calc(62px + env(safe-area-inset-bottom))}}
.sticky{visibility:hidden;transition:transform .3s,visibility 0s .3s}.sticky.show{visibility:visible;transition:transform .3s}
.ic,.sh-x{width:44px;height:44px}.ftr .chip,.alt .chip{height:44px;padding:0 16px}.ftr .bot a{padding:12px 0}
.ftr .bot{color:#8A9098}
.lb{font-size:12px}.tot .k,.tot .r,.jk-big span{font-size:12px}.jk-big span{max-width:32ch}
.sheet{overscroll-behavior:contain}
.err:empty{display:none}
.sect{font-size:14px}
@media(min-width:600px) and (max-width:899px){.vids{grid-auto-columns:40%}.jk-list{columns:2;column-gap:32px;border-top:0}.jk-list li{break-inside:avoid}}
#video{padding-top:24px}
/* мобильное меню */
.burger{display:grid;place-items:center;width:44px;height:44px;border:1px solid rgba(255,255,255,.45);border-radius:var(--r);color:#fff}
.hdr.s .burger{border-color:var(--line);color:var(--ink)}.burger i,.burger i::before,.burger i::after{display:block;width:16px;height:1px;background:currentColor;position:relative;transition:transform .3s}
.burger i::before,.burger i::after{content:"";position:absolute;left:0}.burger i::before{top:-5px}.burger i::after{top:5px}
.menu-open .burger i{background:transparent}.menu-open .burger i::before{transform:translateY(5px) rotate(45deg)}.menu-open .burger i::after{transform:translateY(-5px) rotate(-45deg)}
.mnav{position:fixed;inset:60px 0 0;z-index:19;background:var(--navy);color:#fff;padding:24px var(--g);display:flex;flex-direction:column;visibility:hidden;opacity:0;transform:translateY(-8px);transition:opacity .3s,transform .3s,visibility 0s .3s}
.menu-open .mnav{visibility:visible;opacity:1;transform:none;transition:opacity .3s,transform .3s}
.menu-open .hdr{background:var(--navy);border-color:#2A2A2D}.menu-open .hdr .logo,.menu-open .hdr .burger,.menu-open .hdr .ic{color:#fff;border-color:rgba(255,255,255,.45)}
.mnav a{font:400 34px/1.05 var(--fh);text-transform:uppercase;text-decoration:none;padding:14px 0;border-bottom:1px solid #2A2A2D;display:flex;gap:14px;align-items:baseline}
.mnav a small{font:500 11px/1 var(--ft);color:#8C8C91;letter-spacing:.08em;margin-left:auto;order:2}
.mnav .btn{margin-top:auto;margin-bottom:12px}
@media(min-width:900px){.burger,.mnav{display:none}}

/* ===== премиум: цифры, этапы, листы */
.stats{display:grid;grid-template-columns:repeat(2,1fr);margin-top:28px;border-top:1px solid rgba(255,255,255,.22)}
.stats div{padding:16px 12px 0 0;display:flex;flex-direction:column-reverse;gap:6px}
.stats div+div{border-left:1px solid rgba(255,255,255,.14);padding-left:12px}.stats div:nth-child(3){border-left:0;padding-left:0}
.stats dd{font:300 clamp(30px,7vw,48px)/1 var(--fh)}.stats dt{font:500 10.5px/1.3 var(--ft);letter-spacing:.08em;text-transform:uppercase;color:rgba(255,255,255,.6)}
@media(max-width:599px){.stats div:nth-child(n+3){border-top:1px solid rgba(255,255,255,.14);margin-top:14px}}
@media(min-width:600px){.stats{grid-template-columns:repeat(4,1fr)}.stats div:nth-child(3){border-left:1px solid rgba(255,255,255,.14);padding-left:16px}.stats div+div{padding-left:16px}}
.hero-in{padding-bottom:32px}
.stages{list-style:none;display:grid;gap:10px}
.stage{display:grid;overflow:hidden;border-radius:var(--r)}
.stage.dk{background:var(--navy);color:#fff}.stage.lt{background:var(--sand);color:var(--ink)}
.st-t{padding:22px 20px 24px;display:flex;flex-direction:column;gap:28px}
.st-n{font:300 clamp(64px,16vw,120px)/.85 var(--fh);letter-spacing:-.03em;opacity:.55}
.stage h3{font:400 clamp(24px,5.6vw,34px)/1.1 var(--fh);text-transform:uppercase;letter-spacing:-.005em}
.stage p{margin-top:12px;font-size:15px;opacity:.75;max-width:46ch}
.stage ul{list-style:none;margin-top:18px;display:grid;gap:8px;font-size:14px}
.stage li{display:flex;gap:12px;align-items:baseline}.stage li::before{content:"";flex:none;width:6px;height:6px;background:currentColor;transform:translateY(-2px)}
.stage .chip{margin-top:22px;background:transparent;border-color:currentColor;opacity:.8}
.st-v{position:relative;min-height:240px;overflow:hidden}.st-v img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scale(1.12);transition:transform 1.6s cubic-bezier(.2,.7,.1,1)}
.stage.in .st-v img{transform:scale(1)}
.st-sw{display:grid;place-items:center;background:#DCD2C1}.swatch{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;width:86%}
.swatch i{aspect-ratio:3/5;background:var(--c);box-shadow:0 1px 0 rgba(0,0,0,.06),0 18px 30px -18px rgba(0,0,0,.35);position:relative;transform:translateY(24px);opacity:0;transition:transform 1s cubic-bezier(.2,.7,.1,1),opacity .8s}
.swatch i:nth-child(2){transition-delay:.12s}.swatch i:nth-child(3){transition-delay:.24s}.swatch i:nth-child(4){transition-delay:.36s}
.stage.in .swatch i{transform:none;opacity:1}
.swatch b{position:absolute;left:0;bottom:-20px;font:500 9.5px/1 var(--ft);letter-spacing:.08em;text-transform:uppercase;color:#6B6458}
.st-dr{display:grid;place-items:center;color:rgba(255,255,255,.55);background:#161618}.st-dr .sheet-d{width:48%;max-width:200px;margin:24px 0}.st-dr .stamp{color:rgba(255,255,255,.5);border-color:rgba(255,255,255,.2)}
.stage.in .dr{stroke-dashoffset:0}
@media(min-width:900px){.stage{grid-template-columns:1.05fr 1fr;min-height:440px}.st-t{padding:36px 40px 40px;justify-content:space-between}.st-v{min-height:0}
 .stage:nth-child(even) .st-v{order:-1}}
.dev-hd{display:flex;justify-content:space-between;font:500 10.5px/1 var(--ft);letter-spacing:.08em;text-transform:uppercase;color:var(--mut);padding-bottom:12px;margin-bottom:14px;border-bottom:1px solid var(--line)}
.mnav .mtel{margin-top:auto;font:400 20px/1 var(--ft);border:0;text-decoration:none;padding:18px 0 14px}.mnav .btn{margin-top:0}
.jk{background:var(--navy)}
.ftr{background:#0A0A0B}

/* ===== цены, калькулятор, сроки */
.tl-w{margin-top:56px}.tl-h{font:400 clamp(26px,6vw,40px)/1 var(--fh);text-transform:uppercase;margin-bottom:24px}
.tline{list-style:none;border-top:1px solid var(--line)}
.tline li{display:grid;grid-template-columns:minmax(0,1fr) 72px;gap:6px 14px;align-items:center;padding:14px 0;border-bottom:1px solid var(--line)}
.tline span{font-size:14px;grid-column:1/-1}.tline b{font:500 12px/1.2 var(--ft);color:var(--mut);text-align:left}
.tline i{height:14px;background:var(--bg2);position:relative}.tline i::after{content:"";position:absolute;inset:0;right:auto;width:max(var(--w),6px);background:var(--ink);transform:scaleX(0);transform-origin:left;transition:transform 1.2s cubic-bezier(.2,.7,.1,1)}
.tline li:nth-child(4) i::after{background:var(--acc)}
.tl-w.in .tline i::after{transform:none}.tline li:nth-child(2) i::after{transition-delay:.1s}.tline li:nth-child(3) i::after{transition-delay:.2s}.tline li:nth-child(4) i::after{transition-delay:.3s}.tline li:nth-child(5) i::after{transition-delay:.4s}.tline li:nth-child(6) i::after{transition-delay:.5s}
.tl-t{margin-top:22px;font-size:15px;color:var(--mut);max-width:52ch}.tl-t b{font:300 56px/1 var(--fh);color:var(--ink);display:flex;margin-bottom:8px}
@media(min-width:900px){.tline li{grid-template-columns:200px minmax(0,1fr) 140px}.tline span{grid-column:auto}}
.pr{background:var(--navy);color:#fff}.pr .H .g{color:#7C7C82}.pr .lead{color:#A3A3A8}
.pr-g{display:grid;gap:40px}
.plist{list-style:none;border-top:1px solid #2A2A2D}
.plist li{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:16px;align-items:start;padding:20px 0;border-bottom:1px solid #2A2A2D;transition:padding .3s}
.plist li:hover{padding-left:8px}
.plist h3{font:400 17px/1.3 var(--ft)}.plist p{color:#8C8C91;font-size:13.5px;margin-top:4px}
.plist b{font:300 clamp(24px,5.4vw,32px)/1 var(--fh);white-space:nowrap;text-align:left}.plist b small{display:block;font:500 11px/1 var(--ft);letter-spacing:.08em;text-transform:uppercase;color:#8C8C91;margin-top:6px}
.calc{background:#18181A;border:1px solid #2A2A2D;padding:22px 18px;display:grid;gap:14px;align-content:start}
.calc-top h3{font:400 26px/1.1 var(--fh);text-transform:uppercase;margin-top:8px}.calc .lb{color:var(--acc2)}
.stp{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px 0;border-bottom:1px solid #2A2A2D;font-size:14px;color:#C9C9CD}
.stp>div{display:flex;align-items:center;border:1px solid #3A3A3E}
.stp button{width:44px;height:44px;font-size:18px;color:#fff;transition:background .2s}.stp button:hover{background:#2A2A2D}
.stp output{min-width:52px;text-align:center;font:400 16px/1 var(--ft)}
.tg{display:flex;align-items:center;gap:12px;font-size:14px;color:#C9C9CD;cursor:pointer;padding:6px 0}
.tg input{position:absolute;opacity:0}.tg span{flex:none;width:40px;height:22px;border:1px solid #5A5A5E;position:relative;transition:background .25s,border-color .25s}
.tg span::after{content:"";position:absolute;top:3px;left:3px;width:14px;height:14px;background:#8C8C91;transition:transform .25s,background .25s}
.tg input:checked+span{background:var(--acc);border-color:var(--acc)}.tg input:checked+span::after{transform:translateX(18px);background:#fff}
.tg input:focus-visible+span{outline:2px solid #fff;outline-offset:2px}
.calc-res{padding-top:10px}.sum{font:300 clamp(30px,7.6vw,44px)/1.05 var(--fh);margin-top:8px;font-variant-numeric:tabular-nums}
.calc-n{color:#8C8C91;font-size:13px;margin-top:6px}
.calc-rows{display:grid;border-top:1px solid #2A2A2D}.calc-rows div{display:flex;justify-content:space-between;gap:12px;padding:9px 0;border-bottom:1px solid #222225;font-size:13.5px}
.calc-rows dt{color:#A3A3A8}.calc-rows dd{font-variant-numeric:tabular-nums}
.calc .btn{margin-top:6px;width:100%}.calc-f{font-size:12px;color:#8C8C91}
@media(min-width:900px){.pr-g{grid-template-columns:1.15fr 1fr;gap:56px;align-items:start}.calc{padding:32px;position:sticky;top:96px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important}
 .js [data-rv],.js .proc li,.js .spec div{opacity:1;transform:none}.js h2.H .ln>span,.js .hh .ln>span{transform:none}.js .hero .tags,.js .hero .sub,.js .hero .cta,.js .hero .stats{opacity:1}.st-v img,.swatch i{transform:none!important;opacity:1!important}.dr{stroke-dashoffset:0}}
'''

head = f'''<!doctype html>
<html lang="ru"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Утепление и шумоизоляция панорамного остекления — Термобокс</title>
<meta name="description" content="Утепляем и шумоизолируем панорамное остекление изнутри: термокороба на стойки, шумозащитное стекло 6 мм. Смета по фото за 30 минут.">
<meta name="theme-color" content="#0F0F10">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500&family=Zen+Maru+Gothic:wght@300;400;500&display=swap" rel="stylesheet">
<style>{CSS}</style><script>document.documentElement.classList.add("js")</script></head><body><div class="grid-l" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="arr" viewBox="0 0 20 20"><path d="M3 10h13M11 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="tel" viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2" fill="none" stroke="currentColor" stroke-width="1.5"/></symbol>
<pattern id="fp" width="64" height="48" patternUnits="userSpaceOnUse"><path d="M0 0H64M0 0V48M0 40H64" fill="none" stroke="#fff" stroke-width=".6" opacity=".55"/><path d="M32 0V40" stroke="#fff" stroke-width=".4" opacity=".3"/></pattern>
<symbol id="facade" viewBox="0 0 400 600" preserveAspectRatio="xMidYMid slice"><rect width="400" height="600" fill="url(#fp)"/></symbol>
</defs></svg>
'''

hdr = f'''<div class="prog" aria-hidden="true"><i></i></div><header class="hdr" id="hdr"><div class="wrap">
<a class="logo" href="#top">Термобокс</a>
<nav aria-label="Разделы"><a href="#what">Что делаем</a><a href="#dev">Устройство</a><a href="#video">Видео</a><a href="#jk">ЖК</a><a href="#price">Цены</a><a href="#proc">Порядок</a><a href="#faq">Вопросы</a></nav>
<div class="hr"><a class="htel" href="tel:{TEL}">{TEL_H}</a><a class="ic" href="tel:{TEL}" aria-label="Позвонить: {TEL_H}"><svg><use href="#tel"/></svg></a>
<button class="btn w" type="button" data-open>Смета по&nbsp;фото за&nbsp;30&nbsp;мин</button><button class="burger" type="button" aria-label="Меню" aria-expanded="false" aria-controls="mnav"><i></i></button></div>
</div></header>
<nav class="mnav" id="mnav" aria-label="Разделы"><a href="#what"><small>01</small>Что делаем</a><a href="#dev"><small>02</small>Устройство</a><a href="#video"><small>03</small>Видео</a><a href="#jk"><small>04</small>ЖК</a><a href="#price"><small>05</small>Цены</a><a href="#proc"><small>06</small>Порядок</a><a href="#faq"><small>07</small>Вопросы</a><a class="mtel" href="tel:{TEL}">{TEL_H}</a><button class="btn w" type="button" data-open>Смета по&nbsp;фото за&nbsp;30&nbsp;мин</button></nav>'''

hero = f'''<section class="hero" id="top" aria-labelledby="h1">
<div class="ph bg"><picture><source media="(max-width:700px)" srcset="hero-city-m.webp"><img src="hero-city.webp" width="1672" height="941" alt="Вечерний город: жилые башни с панорамным остеклением" fetchpriority="high"></picture></div>
<div class="wrap hero-in">
 <div class="tags"><span>Окна не&nbsp;меняем</span><span>Монтаж 1–3&nbsp;дня</span><span>Замер бесплатно</span><span>Москва и&nbsp;область</span></div>
 <h1 class="H hh" id="h1"><span class="ln"><span>Утепление</span></span><span class="ln"><span>и&nbsp;шумоизоляция</span></span><span class="ln t2"><span>панорамного</span></span><span class="ln t2"><span>остекления</span></span></h1>
 <p class="sub">{NB("Закрываем холодные алюминиевые стойки термокоробами и вклеиваем шумозащитное стекло изнутри — в квартире или коммерческом помещении.")}</p>
 <div class="cta"><button class="btn w" type="button" data-open id="heroCta">Смета по&nbsp;фото за&nbsp;30&nbsp;мин <svg aria-hidden="true"><use href="#arr"/></svg></button>
 <a class="btn o" href="tel:{TEL}">Позвонить</a></div>
 <dl class="stats"><div><dt>ЖК Москвы</dt><dd>28</dd></div><div><dt>Монтаж, дней</dt><dd>1–3</dd></div><div><dt>Сужение проёма, мм</dt><dd>≤10</dd></div><div><dt>Гарантия, мес</dt><dd>24</dd></div></dl>
</div></section>'''

what = f'''<section class="sec" id="what" aria-labelledby="what-h"><div class="wrap">
<div class="shead"><h2 class="H split" id="what-h"><span>Что меняется</span><span class="r g">у&nbsp;окна</span></h2>
<p class="lead">Стекло и&nbsp;рамы остаются на&nbsp;месте. Закрываем то, что пропускает холод и&nbsp;шум: стойки, периметр рамы и&nbsp;глухие поля.</p></div>
<div class="tiles">{''.join(tile(t) for t in tiles)}</div>
</div></section>'''

MQ=''.join(f'<b>{n}</b><i>·</i>' for n in JK)
jk = f'''<section class="sec jk" id="jk" aria-labelledby="jk-h"><div class="marq-w" aria-hidden="true"><div class="marq">{MQ}{MQ}</div></div><div class="wrap">
<div class="shead"><h2 class="H split" id="jk-h"><span class="js-jkn2">28&nbsp;ЖК Москвы</span><span class="r g">окна уже знаем</span></h2>
<p class="lead">Знаем устройство окон в&nbsp;этих домах: размеры стоек, ригелей и&nbsp;глухих полей. Поэтому смету считаем по&nbsp;фото.</p></div>
<div class="jk-g">
 <div><ul class="jk-list" id="jk-list"></ul></div>
 <div class="jk-side">
  <div class="jk-big"><b class="js-jkn" data-odo>28</b><span>жилых комплексов, где мы считали и&nbsp;монтировали короба</span></div>
  <button class="btn o show-all" type="button">Все ЖК <svg aria-hidden="true"><use href="#arr"/></svg></button>
  <p class="lead" style="font-size:13px">Вашего ЖК нет в&nbsp;списке&nbsp;— пришлите фото, посчитаем так&nbsp;же.</p>
 </div>
</div></div></section>'''

dev = f'''<section class="sec" id="dev" aria-labelledby="dev-h"><div class="wrap">
<div class="shead"><h2 class="H split" id="dev-h"><span>4 слоя</span><span class="r g">на&nbsp;каждой стойке</span></h2>
<p class="lead">Короб надеваем на&nbsp;стойку изнутри. Со&nbsp;стороны комнаты&nbsp;— ПВХ, а&nbsp;не&nbsp;холодный алюминий: у&nbsp;окна не&nbsp;тянет холодом.</p></div>
<div class="dev">
 <div class="dev-d"><div class="dev-hd" aria-hidden="true"><span>Сечение стойки</span><span>М 1:2</span></div><div class="dev-st">{SECTION}<p class="dev-cap" aria-hidden="true"><span>вид сверху</span><span class="js-st">шаг 1 / 4</span></p></div></div>
 <dl class="spec">
  <div data-n="1"><dt>[1]</dt><dd><b>Стойка остекления</b><span>Алюминиевый профиль не&nbsp;сверлим и&nbsp;не&nbsp;меняем.</span></dd></div>
  <div data-n="2"><dt>[2]</dt><dd><b>Шумоизоляция</b><span>Обклеиваем стойку перед монтажом короба: профиль меньше передаёт звук с&nbsp;улицы.</span></dd></div>
  <div data-n="3"><dt>[3]</dt><dd><b>Короб из&nbsp;ПВХ‑сэндвича 10&nbsp;мм</b><span>На&nbsp;стойки&nbsp;— П‑образный 120×70×120, по&nbsp;периметру&nbsp;— Г‑образный 120×50.</span></dd></div>
  <div data-n="4"><dt>[4]</dt><dd><b>Шумозащитное стекло 6&nbsp;мм</b><span>Вклеиваем изнутри в&nbsp;глухие поля. Родное стекло, воздушная камера и&nbsp;второе стекло вместе гасят уличный шум.</span></dd></div>
 </dl>
</div></div></section>'''

video = f'''<section class="sec" id="video" aria-labelledby="vid-h"><div class="wrap">
<div class="shead"><h2 class="H split" id="vid-h"><span>Монтаж</span><span class="r g">на&nbsp;видео</span></h2>
<p class="lead">Снимали на&nbsp;своих объектах: от&nbsp;голой стойки до&nbsp;готового короба.</p></div>
<div class="vids">{''.join(f'<button class="vid" type="button" aria-label="Видео: {b}"><img src="../mvp5/img/{i}" alt="" loading="eager"><span class="pl"></span><span class="cap"><b>{b}</b><span>{c}</span></span></button>' for i,b,c in vids)}</div>
</div></section>'''

proc = f'''<section class="sec" id="proc" aria-labelledby="proc-h"><div class="wrap">
<div class="shead"><h2 class="H" id="proc-h">4 этапа<br><span class="g">от&nbsp;фото до&nbsp;акта</span></h2><p class="lead">Каждый этап с&nbsp;понятным результатом. Оплата в&nbsp;два платежа: 70&nbsp;% после договора, 30&nbsp;% после акта.</p></div>
<ol class="stages">{''.join(stage(s,k) for k,s in enumerate(stages))}</ol>
<div class="tl-w"><h3 class="tl-h">Сроки</h3><ul class="tline">
<li style="--w:4%"><span>Фото и&nbsp;смета</span><i></i><b>30 мин</b></li>
<li style="--w:14%"><span>Замер</span><i></i><b>1–3 дня</b></li>
<li style="--w:4%"><span>Договор</span><i></i><b>в&nbsp;день замера</b></li>
<li style="--w:100%"><span>Изготовление</span><i></i><b>7–10 дней</b></li>
<li style="--w:28%"><span>Монтаж</span><i></i><b>1–3 дня</b></li>
<li style="--w:6%"><span>Приёмка</span><i></i><b>в&nbsp;день монтажа</b></li></ul>
<p class="tl-t"><b data-odo>18</b> дней в&nbsp;среднем от&nbsp;заявки до&nbsp;готовых окон. С&nbsp;покраской по&nbsp;RAL&nbsp;— до&nbsp;25.</p></div>
</div></section>'''


price = f'''<section class="sec pr" id="price" aria-labelledby="pr-h"><div class="wrap">
<div class="shead"><h2 class="H split" id="pr-h"><span>Цены</span><span class="r g">за&nbsp;метр и&nbsp;за&nbsp;окно</span></h2>
<p class="lead">Цены с&nbsp;монтажом и&nbsp;материалами. Белый цвет в&nbsp;цене, RAL и&nbsp;ламинацию считаем на&nbsp;замере. Цену фиксируем в&nbsp;договоре.</p></div>
<div class="pr-g">
 <ul class="plist">
  <li><div><h3>Короб на&nbsp;стойку</h3><p>П‑образный 120×70×120, под ним шумоизоляция</p></div><b>5&nbsp;500&nbsp;₽<small>за&nbsp;пог.&nbsp;м</small></b></li>
  <li><div><h3>Короб по&nbsp;периметру</h3><p>Г‑образный 120×50: верх, низ и&nbsp;боковые примыкания</p></div><b>5&nbsp;000&nbsp;₽<small>за&nbsp;пог.&nbsp;м</small></b></li>
  <li><div><h3>Шумозащитное стекло 6&nbsp;мм</h3><p>Вклеиваем изнутри в&nbsp;глухие поля</p></div><b>16&nbsp;500&nbsp;₽<small>за&nbsp;м²</small></b></li>
  <li><div><h3>Доставка</h3><p>Короба и&nbsp;стекло на&nbsp;объект, подъём на&nbsp;этаж</p></div><b>7&nbsp;500&nbsp;₽<small>за&nbsp;рейс</small></b></li>
  <li><div><h3>Замер и&nbsp;смета по&nbsp;фото</h3><p>Инженер приезжает с&nbsp;образцами</p></div><b>0&nbsp;₽</b></li>
 </ul>
 <form class="calc" id="calc" aria-labelledby="calc-h" onsubmit="return false">
  <div class="calc-top"><span class="lb">Расчёт стоимости</span><h3 id="calc-h">Ваше окно</h3></div>
  <div class="stp"><span>Стоек</span><div><button type="button" data-k="n" data-d="-1" aria-label="Меньше стоек">−</button><output data-v="n">5</output><button type="button" data-k="n" data-d="1" aria-label="Больше стоек">+</button></div></div>
  <div class="stp"><span>Высота окна, м</span><div><button type="button" data-k="h" data-d="-0.1" aria-label="Ниже">−</button><output data-v="h">2,7</output><button type="button" data-k="h" data-d="0.1" aria-label="Выше">+</button></div></div>
  <div class="stp"><span>Ширина остекления, м</span><div><button type="button" data-k="l" data-d="-0.5" aria-label="Уже">−</button><output data-v="l">8</output><button type="button" data-k="l" data-d="0.5" aria-label="Шире">+</button></div></div>
  <label class="tg"><input type="checkbox" data-k="g" checked><span></span>Шумозащитное стекло в&nbsp;глухие поля</label>
  <div class="calc-res"><span class="lb">Ориентировочно</span><p class="sum" aria-live="polite"><span class="js-sum">—</span></p><p class="calc-n js-meta"></p></div>
  <dl class="calc-rows js-rows"></dl>
  <button class="btn w" type="button" data-open>Зафиксировать цену на&nbsp;замере <svg aria-hidden="true"><use href="#arr"/></svg></button>
  <p class="calc-f">Точную цену называет инженер на&nbsp;замере и&nbsp;фиксирует в&nbsp;договоре.</p>
 </form>
</div></div></section>'''

faqs = f'''<section class="sec" id="faq" aria-labelledby="faq-h"><div class="wrap faq-g">
<h2 class="H" id="faq-h">Что спрашивают<br><span class="g">перед замером</span></h2>
<div class="faq">{''.join(f'<details><summary>{q}<i></i></summary><div class="a"><p>{a}</p></div></details>' for q,a in faq)}</div>
</div></section>'''

end = f'''<section class="end" aria-labelledby="end-h"><div class="ph bg end-bg"><img src="hero-city.webp" width="1672" height="941" alt="" loading="lazy"></div>
<div class="wrap"><div><h2 class="H" id="end-h">Пришлите фото<br><span class="g">получите смету</span></h2>
<p class="sub">Посчитаем смету за&nbsp;30&nbsp;минут с&nbsp;9:00 до&nbsp;21:00 и&nbsp;пришлём в&nbsp;мессенджер. Замер бесплатный, предоплата&nbsp;— только после договора.</p></div>
<div class="cta" style="justify-content:start"><button class="btn w" type="button" data-open>Смета по&nbsp;фото за&nbsp;30&nbsp;мин <svg aria-hidden="true"><use href="#arr"/></svg></button><a class="btn o" href="tel:{TEL}">Позвонить</a></div>
</div></section>
<footer class="ftr"><div class="wrap ftr-g">
<div><a class="t" href="tel:{TEL}">{TEL_H}</a><p>Ежедневно с&nbsp;9:00 до&nbsp;21:00. Москва и&nbsp;область.</p></div>
<div class="row"><a class="chip" href="#" data-todo="MAX">MAX</a><a class="chip" href="https://t.me/{TEL}" target="_blank" rel="noopener">Telegram</a><a class="chip" href="https://wa.me/{TEL[1:]}" target="_blank" rel="noopener">WhatsApp</a></div>
<div class="bot"><span>© 2026 Термобокс</span><a href="#">Политика обработки данных</a></div>
</div></footer>'''

src5 = (pathlib.Path(__file__).parent.parent/'mvp5'/'index.html').read_text()
a = src5.index('<div class="sheet" id="sheet"'); b = src5.index('<div class="sticky"')
sheet = src5[a:b].replace('<span class="logo">Termobox</span>','<span class="logo">Термобокс</span>')
sticky = f'<div class="sticky" id="sticky"><a class="btn o" href="tel:{TEL}">Позвонить</a><button class="btn" type="button" data-open>Смета по&nbsp;фото за&nbsp;30&nbsp;мин</button></div>'
js = re.findall(r'<script>(.*?)</script>', src5, flags=re.S)[-1]
js = re.sub(r'// индикатор разделов.*?dots\.forEach\(d=>io\.observe\(document\.getElementById\(d\.dataset\.s\)\)\);\n', '', js, flags=re.S)
js = js.replace("const LIM=12","const LIM=10").replace("sa.textContent=`Все ${JK.length} ЖК`;","sa.firstChild.textContent=`Все ${JK.length} ЖК `;")
js = js.replace("sa.addEventListener('click',()=>{jl.classList.add('all');sa.remove()});","sa.addEventListener('click',()=>{jl.classList.add('all');sa.remove()});\nconst hd=$('#hdr');const sc=()=>hd.classList.toggle('s',scrollY>40);addEventListener('scroll',sc,{passive:true});sc();")

js = js.replace("const open=e=>{if(e)e.preventDefault();last=document.activeElement;sh.hidden=false;document.body.classList.add('lock');setTimeout(()=>$('input[name=name]',sh).focus(),50)};",
 "const bg=()=>[$('main'),$('#sticky'),$('#hdr'),$('#mnav')].filter(Boolean);let sy=0;\nconst open=e=>{if(e)e.preventDefault();document.documentElement.classList.remove('menu-open');last=document.activeElement;sh.hidden=false;bg().forEach(x=>x.inert=true);sy=scrollY;document.body.classList.add('lock');document.body.style.cssText=`position:fixed;top:${-sy}px;left:0;right:0`;if(done&&!done.hidden){done.hidden=true;s1.hidden=false;$('.sh-s',sh).hidden=false;$('.js-step1',sh).reset()}setTimeout(()=>$('input[name=name]',sh).focus(),50)};")
js = js.replace("const close=()=>{sh.hidden=true;document.body.classList.remove('lock');if(last)last.focus()};",
 "const close=()=>{sh.hidden=true;bg().forEach(x=>x.inert=false);document.body.classList.remove('lock');document.body.style.cssText='';scrollTo(0,sy);if(last)last.focus({preventScroll:true})};")
js = js.replace("const card=$('#card'), s1=$('.step1',card), s2=$('.step2',card), done=$('.done',card);","")
js = js.replace("const sh=$('#sheet'); let last=null;","const sh=$('#sheet'); let last=null;const card=$('#card'), s1=$('.step1',card), s2=$('.step2',card), done=$('.done',card);")
js = js.replace("s1.hidden=true; s2.hidden=false; $('input[name=jk]',s2).focus({preventScroll:true}); b.disabled=false;",
 "s1.hidden=true; $('.sh-s',sh).hidden=true; s2.hidden=false; const h3=$('h3',s2); h3.tabIndex=-1; h3.focus({preventScroll:true}); b.disabled=false;")
js = js.replace("n.classList.toggle('bad',!ok1); t.classList.toggle('bad',!ok2);","n.classList.toggle('bad',!ok1); t.classList.toggle('bad',!ok2); n.setAttribute('aria-invalid',!ok1); t.setAttribute('aria-invalid',!ok2);")
js = js.replace("sa.addEventListener('click',()=>{jl.classList.add('all');sa.remove()});","sa.addEventListener('click',()=>{jl.classList.add('all');const f=jl.children[LIM];sa.remove();if(f){f.tabIndex=-1;f.focus()}});")
js += r"""
(()=>{const b=document.querySelector('.burger'),R=document.documentElement;if(!b)return;const t=v=>{R.classList.toggle('menu-open',v);b.setAttribute('aria-expanded',v);document.getElementById('hdr').classList.toggle('s',v||scrollY>40)};
b.addEventListener('click',()=>t(!R.classList.contains('menu-open')));document.querySelectorAll('.mnav a').forEach(a=>a.addEventListener('click',()=>t(false)));
addEventListener('keydown',e=>{if(e.key==='Escape')t(false)})})();
"""
sheet = sheet.replace('<p class="err" aria-live="polite"></p>','<p class="err" id="e1" role="alert"></p>').replace('placeholder="Имя" required>','placeholder="Имя" required aria-describedby="e1">').replace('placeholder="Телефон" required>','placeholder="Телефон" required aria-describedby="e1">')
sheet = sheet.replace('<div class="q"><p>Какой ЖК</p><input type="text" name="jk"','<div class="q"><p><label for="jk">Какой ЖК</label></p><input type="text" id="jk" name="jk"')
sheet = sheet.replace('Смета за&nbsp;30&nbsp;минут</h2>','Смета по&nbsp;фото за&nbsp;30&nbsp;минут</h2>').replace('Без выезда на&nbsp;объект. Оставьте имя и&nbsp;телефон&nbsp;— пришлём смету в&nbsp;мессенджер.','Без выезда на&nbsp;объект. Оставьте имя и&nbsp;телефон, на&nbsp;следующем шаге прикрепите фото окна. Смету пришлём в&nbsp;мессенджер за&nbsp;30&nbsp;минут, с&nbsp;9:00 до&nbsp;21:00.')

JS_ADD = r'''
// калькулятор: цены из сметы (₽): П 3500+2000 монтаж, Г 3000+2000, стекло 12000+4500, доставка 7500/рейс
(()=>{const f=document.getElementById('calc');if(!f)return;const S={n:5,h:2.7,l:8,g:true},LIM={n:[1,30],h:[2.2,4.5],l:[1,40]};
const R=v=>Math.round(v/100)*100,F=v=>v.toLocaleString('ru-RU').replace(/\s/g,'\u00a0')+'\u00a0₽',fm=v=>(''+(+v.toFixed(1))).replace('.',',');
let shown=0,raf;const anim=(el,to)=>{cancelAnimationFrame(raf);const from=shown,t0=performance.now();const st=t=>{const k=Math.min(1,(t-t0)/500),e=1-Math.pow(1-k,3);const v=from+(to-from)*e;el.textContent='от\u00a0'+F(R(v*.92))+' до\u00a0'+F(R(v*1.08));if(k<1)raf=requestAnimationFrame(st);else shown=to};raf=requestAnimationFrame(st)};
const calc=()=>{const P=S.n*S.h,G=2*(S.l+S.h),A=S.l*S.h;const rows=[['Короба на&nbsp;стойки, '+fm(P)+'&nbsp;м',P*5500],['Короба по&nbsp;периметру, '+fm(G)+'&nbsp;м',G*5000]];
 if(S.g)rows.push(['Стекло 6&nbsp;мм, '+fm(A)+'&nbsp;м²',A*16500]);const trips=S.g&&A>20?2:1;rows.push(['Доставка, '+trips+'&nbsp;рейс'+(trips>1?'а':''),trips*7500]);
 const tot=rows.reduce((s,r)=>s+r[1],0);f.querySelector('.js-rows').innerHTML=rows.map(r=>`<div><dt>${r[0]}</dt><dd>${F(R(r[1]))}</dd></div>`).join('');
 f.querySelector('.js-meta').innerHTML=`${S.n}&nbsp;стоек, окно ${fm(S.l)}×${fm(S.h)}&nbsp;м. Монтаж 1–3&nbsp;дня.`;
 f.querySelectorAll('[data-v]').forEach(o=>o.textContent=fm(S[o.dataset.v]));anim(f.querySelector('.js-sum'),tot)};
f.addEventListener('click',e=>{const b=e.target.closest('button[data-k]');if(!b)return;const k=b.dataset.k;S[k]=Math.min(LIM[k][1],Math.max(LIM[k][0],+(S[k]+ +b.dataset.d).toFixed(1)));calc()});
f.querySelector('[data-k=g]').addEventListener('change',e=>{S.g=e.target.checked;calc()});calc()})();

// ===== движение
(()=>{const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;const D=document;
// заголовки секций построчно
D.querySelectorAll('h2.H').forEach(h=>{let parts=h.innerHTML.split(/<br\s*\/?>/i);if(parts.length<2)parts=[...h.children].map(c=>c.outerHTML);
 h.innerHTML=parts.map((s,i)=>`<span class="ln" style="--i:${i}"><span>${s}</span></span>`).join('')});
// что появляется
const rv=[...D.querySelectorAll('.plist li,.calc,.stage,.tl,.vid,.faq details,.jk-side,.jk-list,.shead .lead,.end .sub,.end .cta,.tot,.legend')];
D.querySelectorAll('.tiles .tl,.vids .vid,.faq details').forEach((e,i,a)=>{e.style.setProperty('--d',[...e.parentNode.children].indexOf(e)%4)});
rv.forEach(e=>e.setAttribute('data-rv',''));
D.querySelectorAll('.dr').forEach(p=>{try{p.style.setProperty('--l',Math.ceil(p.getTotalLength())+2)}catch(e){}});
const odo=el=>{const v=el.textContent.trim();el.setAttribute('aria-label',v);el.textContent='';el.classList.add('odo');
 [...v].forEach((c,i)=>{const s=D.createElement('span');s.style.setProperty('--i',i);s.setAttribute('aria-hidden','true');
 s.innerHTML=/\d/.test(c)?[...Array(10).keys()].map(n=>`<em>${n}</em>`).join(''):`<em>${c}</em>`;s.dataset.v=c;el.append(s)})};
D.querySelectorAll('[data-odo]').forEach(odo);
const runOdo=el=>el.querySelectorAll('.odo>span').forEach(s=>{if(/\d/.test(s.dataset.v))s.style.transform=`translateY(-${s.dataset.v}em)`});
const tgt=[...D.querySelectorAll('h2.H,.shead,[data-rv],.tl,.jk-big,.tot,.tl-w')];
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const t=e.target;t.classList.add('in');io.unobserve(t);
 t.querySelectorAll&&t.querySelectorAll('.odo').forEach(runOdo);
 if(t.classList.contains('tl-noise'))noise(t)}),{threshold:.2,rootMargin:'0px 0px -8% 0px'});
// шумомер
function noise(t){const m=t.querySelector('.meter');m.classList.add('on');if(RM){m.classList.add('quiet');t.classList.add('q');return}
 m.classList.add('live');setTimeout(()=>{m.classList.add('quiet');t.classList.add('q')},1800);
 new IntersectionObserver(([e])=>m.classList.toggle('on',e.isIntersecting)).observe(m)}
// разрез по шагам
const sv=D.querySelector('.sect'),it=[...D.querySelectorAll('.spec [data-n]')],st=D.querySelector('.js-st');
const setS=n=>{for(let i=1;i<=4;i++)sv.classList.toggle('s'+i,i<=n);it.forEach(x=>x.classList.toggle('on',+x.dataset.n<=n&&+x.dataset.n>=n));if(st)st.textContent=`шаг ${n} / 4`};
setS(1);
const io2=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)setS(+e.target.dataset.n)}),{rootMargin:'-45% 0px -45% 0px'});
it.forEach(x=>io2.observe(x));
// порядок работ
const li=[...D.querySelectorAll('.proc li')],bi=[...D.querySelectorAll('.bar i')];
const io3=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const k=li.indexOf(e.target);li.forEach((x,i)=>x.classList.toggle('on',i<=k));bi.forEach((x,i)=>x.classList.toggle('on',i<=k))}),{rootMargin:'-40% 0px -50% 0px'});
li.forEach(x=>io3.observe(x));
// ЖК: подсветка в строке
const mb=[...D.querySelectorAll('.marq b')];D.getElementById('jk-list').addEventListener('mouseover',e=>{const l=e.target.closest('li');if(!l)return;const n=l.firstChild.textContent.trim();mb.forEach(b=>b.classList.toggle('hit',b.textContent===n))});
// прогресс
const pr=D.querySelector('.prog i');let raf;const upd=()=>{raf=0;pr.style.setProperty('--p',scrollY/Math.max(1,D.documentElement.scrollHeight-innerHeight))};
addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(upd)},{passive:true});upd();
if(RM||!('IntersectionObserver' in window)){tgt.forEach(t=>t.classList.add('in'));D.querySelectorAll('.odo').forEach(runOdo);D.querySelectorAll('.tl-noise').forEach(noise);setS(4);li.forEach(x=>x.classList.add('on'));bi.forEach(x=>x.classList.add('on'));return}
tgt.forEach(t=>io.observe(t));
})();
'''
html = head + hdr + '<main>' + hero + what + dev + video + jk + price + proc + faqs + end + '</main>' + sheet + sticky + '<script>' + js + JS_ADD + '</script></body></html>'
OUT.write_text(html); print(len(html))
