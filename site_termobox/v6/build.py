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
 ('01','Тёплые<br>стойки','П‑образный короб закрывает алюминиевую стойку. Внутри — шумоизоляция.', None),
 ('02','Тише<br>с улицы','Изнутри вклеиваем шумозащитное стекло 6&nbsp;мм или стеклопакет в&nbsp;глухие поля.', 'ph:гостиная с окнами в пол, вечер'),
 ('', '10&nbsp;мм','Максимум, на&nbsp;который уменьшается световой проём.', 'num'),
 ('03','Без<br>альпинистов','Работаем изнутри квартиры. Фасад и&nbsp;профиль не&nbsp;трогаем.', None),
 ('05','На чистовую<br>отделку','Короба делаем по&nbsp;замеру в&nbsp;цехе, на&nbsp;объекте клеим. Без перфоратора и&nbsp;пыли.', 'ph:стойка с коробом крупно'),
 ('04','В цвет<br>интерьера','800 цветов RAL и&nbsp;200 вариантов ламинации. Образцы привозим на&nbsp;замер.', None),
]
tiles=[tiles0[i] for i in (0,1,2,3,5,4)]
def tile(t):
    n,h,p,kind = t
    if kind=='num':
        return f'<article class="tl tl-num"><b>{h}</b><p>{p}</p></article>'
    if kind and kind.startswith('ph:'):
        return f'<article class="tl tl-ph">{ph(kind[3:],"sm")}<div class="tl-in"><span class="lb">[{n}]</span><h3>{h}</h3><p>{p}</p></div></article>'
    return f'<article class="tl"><span class="lb">[{n}]</span><h3>{h}</h3><p>{p}</p></article>'

steps = [
 ('Фото и&nbsp;смета','Присылаете фото окна и&nbsp;название ЖК. Считаем ориентировочную смету.','30 мин'),
 ('Замер','Инженер приезжает с&nbsp;образцами цветов, фиксирует размеры и&nbsp;цену.','бесплатно'),
 ('Договор','Подписываем договор со&nbsp;сметой и&nbsp;чертежом окон.','предоплата 70&nbsp;%'),
 ('Изготовление','Короба и&nbsp;стекло делаем по&nbsp;размерам замера.','по замеру'),
 ('Монтаж','Клеим короба и&nbsp;стекло изнутри. Мебель накрываем, мусор увозим.','1–3 дня'),
 ('Приёмка','Подписываем акт, оплачиваете остаток.','оплата 30&nbsp;%'),
]
faq = [
 ('Как посчитать смету без выезда?','Нужны фото окна целиком и&nbsp;стойки вблизи, название ЖК и&nbsp;примерные размеры. По&nbsp;ним считаем ориентировочную смету за&nbsp;30&nbsp;минут. Точную цену фиксируем после замера&nbsp;— он бесплатный.'),
 ('Что именно вы делаете с&nbsp;окном?','Закрываем холодные стойки и&nbsp;ригели утеплёнными коробами из&nbsp;ПВХ‑сэндвича 10&nbsp;мм. Внутрь&nbsp;— шумоизоляция. Для тишины с&nbsp;улицы вклеиваем изнутри шумозащитное стекло или стеклопакет в&nbsp;глухие поля.'),
 ('Меняется ли вид из&nbsp;окна?','Стекло и&nbsp;рамы остаются на&nbsp;месте, створки открываются как раньше. Проём уменьшается максимум на&nbsp;10&nbsp;мм.'),
 ('Нужно ли согласование с&nbsp;управляющей компанией?','Работаем изнутри квартиры, фасад не&nbsp;трогаем и&nbsp;профиль не&nbsp;сверлим. Правила ЖК соблюдаем: время работ, пропуска, вывоз мусора.'),
 ('Сколько длится монтаж?','1–3&nbsp;дня на&nbsp;квартиру. Короба делаем заранее по&nbsp;замеру, на&nbsp;объекте только клеим&nbsp;— без перфоратора и&nbsp;пыли.'),
 ('Можно сделать в&nbsp;цвет интерьера?','Да: белый, 800 цветов RAL или 200 вариантов ламинации под дерево. Образцы привозим на&nbsp;замер.'),
 ('Работаете с&nbsp;коммерческими помещениями?','Да: салоны, клиники, рестораны, офисы. Договор с&nbsp;юрлицом, оплата по&nbsp;счёту. Монтируем по&nbsp;секциям, чтобы помещение продолжало работать.'),
]
vids = [('okno-zakat-960.webp','Окно в&nbsp;пол','Короба на&nbsp;стойках после монтажа'),
        ('montazh-koroba-506.webp','Монтаж','Короб клеим на&nbsp;стойку без сверления'),
        ('butil-lenta-506.webp','Шумоизоляция','Что внутри короба'),
        ('posle-506.webp','Лоджия','Готовый результат')]

# сечение стойки: тонкие линии, номера-выноски
SECTION = '''<svg class="sect" viewBox="0 0 520 300" aria-labelledby="sect-t" role="img"><title id="sect-t">Сечение стойки с термокоробом</title>
<g fill="none" stroke="currentColor" stroke-width="1">
 <path d="M20 70H228M292 70H500" stroke-width="1"/><path d="M20 76H228M292 76H500" stroke-width="1"/>
 <path d="M20 104H210M310 104H500" stroke-dasharray="4 3" opacity=".7"/>
 <rect x="228" y="40" width="64" height="120"/>
 <path d="M228 40l64 120M228 70l48 90M244 40l48 90M260 40l32 60M228 100l32 60" opacity=".35"/>
 <path d="M216 30v150h88V30" stroke-width="2.2"/>
 <path d="M222 36v138h76V36" opacity=".5"/>
 <path d="M196 180h128" opacity=".25"/>
</g>
<g font-family="Inter,Arial" font-size="11" fill="currentColor">
 <text x="20" y="62">улица</text><text x="20" y="262" opacity=".7">комната</text>
 <text x="20" y="122" opacity=".7">шумозащитное стекло 6 мм</text>
</g>
<g font-family="Inter,Arial" font-size="11" fill="currentColor"><circle cx="352" cy="58" r="11" fill="none" stroke="currentColor"/><text x="352" y="62" text-anchor="middle">1</text><path d="M341 58h-48" stroke="currentColor"/>
<circle cx="352" cy="130" r="11" fill="none" stroke="currentColor"/><text x="352" y="134" text-anchor="middle">2</text><path d="M341 130h-42" stroke="currentColor"/>
<circle cx="352" cy="200" r="11" fill="none" stroke="currentColor"/><text x="352" y="204" text-anchor="middle">3</text><path d="M341 200l-41-22" stroke="currentColor"/>
<circle cx="168" cy="122" r="11" fill="none" stroke="currentColor"/><text x="168" y="126" text-anchor="middle">4</text><path d="M179 116l30-10" stroke="currentColor"/></g>
</svg>'''

CSS = r'''
:root{--bg:#fff;--bg2:#F2F3F4;--ink:#111316;--mut:#6B7078;--line:#E1E3E6;--navy:#0F1B2D;--navy2:#1B2A40;--acc:#2C63D6;--r:2px;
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
.split{display:grid;gap:4px}.split .r{justify-self:end;text-align:right}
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
.hero>.ph{position:absolute;inset:0}.ph.bg{background:#0d1118}.ph.bg img{width:100%;height:100%;object-fit:cover;object-position:70% 50%}.end-bg img{object-position:20% 60%}.hero>.ph .ph-l,.end>.ph .ph-l{top:72px;bottom:auto;left:auto;right:var(--g);text-align:right;max-width:46%}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,14,20,.55) 0%,rgba(10,14,20,.1) 38%,rgba(10,14,20,.35) 60%,rgba(10,14,20,.85) 100%)}
.hero-in{position:relative;z-index:1;flex:1;display:flex;flex-direction:column;padding-top:96px;padding-bottom:24px;width:100%}
.hero .H{font-size:clamp(30px,min(8.9vw,10.5vh),104px)}
.hero .t1{max-width:12ch}
.hero .note{font:400 12px/1.5 var(--ft);max-width:30ch;margin-top:16px;opacity:.85;letter-spacing:.01em}
.hero .t2{margin-top:auto;padding-top:48px;text-align:right;align-self:stretch;overflow-wrap:anywhere}
.tags{display:flex;flex-wrap:wrap;gap:6px;justify-content:flex-end;margin-top:18px}
.tags span{font:500 10.5px/1 var(--ft);letter-spacing:.1em;text-transform:uppercase;padding:8px 10px;border:1px solid rgba(255,255,255,.5);border-radius:var(--r);background:rgba(255,255,255,.08);backdrop-filter:blur(6px)}
.hero .sub{font:400 15px/1.55 var(--ft);margin:22px 0 0 auto;max-width:44ch;text-align:right;opacity:.92}
.cta{display:grid;grid-template-columns:1fr;gap:8px;margin-top:22px}
.cta .btn.o{color:#fff;border-color:rgba(255,255,255,.55)}
@media(min-width:640px){.cta{grid-template-columns:auto auto;justify-content:end}}
@media(min-width:900px){.hero-in{padding-top:120px;padding-bottom:40px}.hero .note{font-size:13px}}
/* блоки */
.sec{padding:72px 0}@media(min-width:900px){.sec{padding:120px 0}}
.shead{display:grid;gap:20px;margin-bottom:32px}
.shead .lead{color:var(--mut);max-width:46ch;font-size:15px}
@media(min-width:900px){.shead{gap:28px;margin-bottom:56px}.shead .lead{justify-self:end;text-align:right}.split{grid-template-columns:auto auto;justify-content:space-between;align-items:end}.split .r{align-self:end}}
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
.tl-num p{color:#AAB4C2}
.tiles .tl:nth-child(2){grid-row:span 2}.tiles .tl:nth-child(6){grid-column:span 2}
@media(min-width:900px){.tiles{grid-template-columns:repeat(4,1fr)}.tl{min-height:260px;padding:20px}.tl-ph .tl-in{padding:20px}
 .tiles .tl:nth-child(2){grid-row:span 2}.tiles .tl:nth-child(6){grid-column:span 2}}
/* ЖК */
.jk{background:var(--navy);color:#fff}
.jk .H .g{color:#5E6D82}.jk .lead{color:#AAB4C2}
.jk-g{display:grid;gap:40px}
.jk-list{list-style:none;border-top:1px solid #2A3A52}
.jk-list li{display:flex;justify-content:space-between;gap:16px;padding:13px 0;border-bottom:1px solid #2A3A52;font:400 15px/1.3 var(--ft)}
.jk-list li span{color:#8593A6;font-size:12px;letter-spacing:.04em;text-align:right}
.jk-list li.x{display:none}.jk-list.all li.x{display:flex}
.jk-side{display:flex;flex-direction:column;justify-content:space-between;gap:28px}
.jk-big b{display:block;font:300 clamp(80px,22vw,168px)/.9 var(--fh);letter-spacing:-.03em}
.jk-big span{display:block;font:500 11px/1.5 var(--ft);letter-spacing:.1em;text-transform:uppercase;color:#AAB4C2;margin-top:10px;max-width:26ch}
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
.tot .r{text-align:right;font:500 11px/1.7 var(--ft);letter-spacing:.1em;text-transform:uppercase;color:var(--mut);max-width:20ch}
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
.end>.ph{position:absolute;inset:0}.end::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,14,20,.6),rgba(10,14,20,.25) 45%,rgba(10,14,20,.8))}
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
'''

head = f'''<!doctype html>
<html lang="ru"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Утепление и шумоизоляция панорамного остекления — Термобокс</title>
<meta name="description" content="Утепляем и заглушаем панорамное остекление изнутри: термокороба на стойки, шумозащитное стекло. Смета за 30 минут по фото.">
<meta name="theme-color" content="#111316">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500&family=Zen+Maru+Gothic:wght@300;400;500&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="arr" viewBox="0 0 20 20"><path d="M3 10h13M11 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="tel" viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2" fill="none" stroke="currentColor" stroke-width="1.5"/></symbol>
<pattern id="fp" width="64" height="48" patternUnits="userSpaceOnUse"><path d="M0 0H64M0 0V48M0 40H64" fill="none" stroke="#fff" stroke-width=".6" opacity=".55"/><path d="M32 0V40" stroke="#fff" stroke-width=".4" opacity=".3"/></pattern>
<symbol id="facade" viewBox="0 0 400 600" preserveAspectRatio="xMidYMid slice"><rect width="400" height="600" fill="url(#fp)"/></symbol>
</defs></svg>
'''

hdr = f'''<header class="hdr" id="hdr"><div class="wrap">
<a class="logo" href="#top">Термобокс</a>
<nav aria-label="Разделы"><a href="#what">Что делаем</a><a href="#jk">ЖК</a><a href="#dev">Устройство</a><a href="#video">Объекты</a><a href="#proc">Порядок</a><a href="#faq">Вопросы</a></nav>
<div class="hr"><a class="htel" href="tel:{TEL}">{TEL_H}</a><a class="ic" href="tel:{TEL}" aria-label="Позвонить: {TEL_H}"><svg><use href="#tel"/></svg></a>
<button class="btn w" type="button" data-open>Смета за&nbsp;30&nbsp;мин</button></div>
</div></header>'''

hero = f'''<section class="hero" id="top" aria-labelledby="h1">
<div class="ph bg"><picture><source media="(max-width:700px)" srcset="hero-city-m.webp"><img src="hero-city.webp" width="1672" height="941" alt="Вечерний город: жилые башни с панорамным остеклением" fetchpriority="high"></picture></div>
<div class="wrap hero-in">
 <h1 id="h1" class="vh">Утепление и шумоизоляция панорамного остекления</h1>
 <p class="H t1" aria-hidden="true">Утепление и&nbsp;шумоизоляция</p>
 <p class="note">Для квартир и&nbsp;коммерческих помещений в&nbsp;домах со&nbsp;стоечно‑ригельным остеклением.</p>
 <p class="H t2" aria-hidden="true">панорамного остекления</p>
 <div class="tags"><span>Без замены остекления</span><span>Без альпинистов</span></div>
 <p class="sub">{NB("Утеплим алюминиевое панорамное остекление изнутри — в квартире или коммерческом помещении. Короба подберём под интерьер: 800 цветов RAL и 200 вариантов ламинации.")}</p>
 <div class="cta"><button class="btn w" type="button" data-open id="heroCta">Смета за&nbsp;30&nbsp;мин <svg aria-hidden="true"><use href="#arr"/></svg></button>
 <a class="btn o" href="tel:{TEL}">Консультация</a></div>
</div></section>'''

what = f'''<section class="sec" id="what" aria-labelledby="what-h"><div class="wrap">
<div class="shead"><h2 class="H split" id="what-h"><span>Что меняется</span><span class="r g">в&nbsp;квартире</span></h2>
<p class="lead">Стекло и&nbsp;рамы остаются на&nbsp;месте. Меняем то, что пропускает холод и&nbsp;шум: стойки, примыкания и&nbsp;глухие поля.</p></div>
<div class="tiles">{''.join(tile(t) for t in tiles)}</div>
</div></section>'''

jk = f'''<section class="sec jk" id="jk" aria-labelledby="jk-h"><div class="wrap">
<div class="shead"><h2 class="H split" id="jk-h"><span>Работаем</span><span class="r g">в&nbsp;ЖК Москвы</span></h2>
<p class="lead">Знаем устройство окон в&nbsp;этих домах: размеры стоек, ригелей и&nbsp;глухих полей. Поэтому смету считаем по&nbsp;фото.</p></div>
<div class="jk-g">
 <div><ul class="jk-list" id="jk-list"></ul></div>
 <div class="jk-side">
  <div class="jk-big"><b class="js-jkn">28</b><span>жилых комплексов, где мы считали и&nbsp;монтировали короба</span></div>
  <button class="btn w show-all" type="button">Все ЖК <svg aria-hidden="true"><use href="#arr"/></svg></button>
  <p class="lead" style="font-size:13px">Вашего ЖК нет в&nbsp;списке&nbsp;— пришлите фото, посчитаем так&nbsp;же.</p>
 </div>
</div></div></section>'''

dev = f'''<section class="sec" id="dev" aria-labelledby="dev-h"><div class="wrap">
<div class="shead"><h2 class="H split" id="dev-h"><span>Термокороб</span><span class="r g">в&nbsp;разрезе</span></h2>
<p class="lead">Короб надевается на&nbsp;стойку изнутри. Тёплый воздух комнаты больше не&nbsp;касается холодного алюминия.</p></div>
<div class="dev">
 <div class="dev-d">{SECTION}</div>
 <dl class="spec">
  <div><dt>[1]</dt><dd><b>Стойка остекления</b><span>Алюминиевый профиль не&nbsp;сверлим и&nbsp;не&nbsp;меняем.</span></dd></div>
  <div><dt>[2]</dt><dd><b>Шумоизоляция</b><span>Обклеиваем стойку перед монтажом короба: профиль меньше передаёт звук с&nbsp;улицы.</span></dd></div>
  <div><dt>[3]</dt><dd><b>Короб из&nbsp;ПВХ‑сэндвича 10&nbsp;мм</b><span>На&nbsp;стойки&nbsp;— П‑образный 120×70×120, по&nbsp;периметру&nbsp;— Г‑образный 120×50.</span></dd></div>
  <div><dt>[4]</dt><dd><b>Шумозащитное стекло 6&nbsp;мм</b><span>Вклеиваем изнутри в&nbsp;глухие поля. Между стёклами остаётся воздушный слой.</span></dd></div>
 </dl>
</div></div></section>'''

video = f'''<section class="sec" id="video" aria-labelledby="vid-h" style="padding-top:0"><div class="wrap">
<div class="shead"><h2 class="H split" id="vid-h"><span>Объекты</span><span class="r g">до&nbsp;и&nbsp;после</span></h2>
<p class="lead">Короткие видео с&nbsp;наших монтажей.</p></div>
<div class="vids">{''.join(f'<button class="vid" type="button" aria-label="Видео: {b}"><img src="../mvp5/img/{i}" alt="" loading="eager"><span class="pl"></span><span class="cap"><b>{b}</b><span>{c}</span></span></button>' for i,b,c in vids)}</div>
</div></section>'''

proc = f'''<section class="sec" id="proc" aria-labelledby="proc-h" style="background:var(--bg2)"><div class="wrap">
<div class="shead"><h2 class="H" id="proc-h">Порядок<br><span class="g">шаг за&nbsp;шагом</span></h2></div>
<ol class="proc">{''.join(f'<li><span class="n">[0{k}]</span><h3>{h}</h3><p>{p}</p><span class="chip d">{d}</span></li>' for k,(h,p,d) in enumerate(steps,1))}</ol>
<div class="bar" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div>
<div class="tot"><div><span class="k">От&nbsp;фото до&nbsp;сметы</span><b>30<small>минут</small></b></div><p class="r">Монтаж 1–3&nbsp;дня · изнутри квартиры</p></div>
</div></section>'''

faqs = f'''<section class="sec" id="faq" aria-labelledby="faq-h"><div class="wrap faq-g">
<h2 class="H" id="faq-h">Частые<br><span class="g">вопросы</span></h2>
<div class="faq">{''.join(f'<details><summary>{q}<i></i></summary><div class="a"><p>{a}</p></div></details>' for q,a in faq)}</div>
</div></section>'''

end = f'''<section class="end" aria-labelledby="end-h"><div class="ph bg end-bg"><img src="hero-city.webp" width="1672" height="941" alt="" loading="lazy"></div>
<div class="wrap"><div><h2 class="H" id="end-h">Пришлите фото<br><span class="g">окна</span></h2>
<p class="sub">Посчитаем смету за&nbsp;30&nbsp;минут и&nbsp;пришлём в&nbsp;мессенджер. Замер&nbsp;— бесплатно.</p></div>
<div class="cta" style="justify-content:start"><button class="btn w" type="button" data-open>Смета за&nbsp;30&nbsp;мин <svg aria-hidden="true"><use href="#arr"/></svg></button><a class="btn o" href="tel:{TEL}">Консультация</a></div>
</div></section>
<footer class="ftr"><div class="wrap ftr-g">
<div><a class="t" href="tel:{TEL}">{TEL_H}</a><p>Ежедневно с&nbsp;9:00 до&nbsp;21:00. Москва и&nbsp;область.</p></div>
<div class="row"><a class="chip" href="#" data-todo="MAX">MAX</a><a class="chip" href="https://t.me/{TEL}" target="_blank" rel="noopener">Telegram</a><a class="chip" href="https://wa.me/{TEL[1:]}" target="_blank" rel="noopener">WhatsApp</a></div>
<div class="bot"><span>© 2026 Термобокс</span><a href="#">Политика обработки данных</a></div>
</div></footer>'''

src5 = (pathlib.Path(__file__).parent.parent/'mvp5'/'index.html').read_text()
a = src5.index('<div class="sheet" id="sheet"'); b = src5.index('<div class="sticky"')
sheet = src5[a:b].replace('<span class="logo">Termobox</span>','<span class="logo">Термобокс</span>')
sticky = f'<div class="sticky" id="sticky"><a class="btn o" href="tel:{TEL}">Консультация</a><button class="btn" type="button" data-open>Смета за&nbsp;30&nbsp;мин</button></div>'
js = re.findall(r'<script>(.*?)</script>', src5, flags=re.S)[-1]
js = re.sub(r'// индикатор разделов.*?dots\.forEach\(d=>io\.observe\(document\.getElementById\(d\.dataset\.s\)\)\);\n', '', js, flags=re.S)
js = js.replace("const LIM=12","const LIM=10").replace("sa.textContent=`Все ${JK.length} ЖК`;","sa.firstChild.textContent=`Все ${JK.length} ЖК `;")
js = js.replace("sa.addEventListener('click',()=>{jl.classList.add('all');sa.remove()});","sa.addEventListener('click',()=>{jl.classList.add('all');sa.remove()});\nconst hd=$('#hdr');const sc=()=>hd.classList.toggle('s',scrollY>40);addEventListener('scroll',sc,{passive:true});sc();")
html = head + hdr + '<main>' + hero + what + jk + dev + video + proc + faqs + end + '</main>' + sheet + sticky + '<script>' + js + '</script></body></html>'
OUT.write_text(html); print(len(html))
