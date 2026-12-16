# Lead quality: quiz vs form vs calls vs messengers (home services, Russia + international)

Research date: 2026-12-16. Note: almost all sources are agency cases or call-tracking vendors (Callibri, Invoca, etc.). These are commercially interested, usually single-client, and seldom audited. No independent or academic study comparing quiz and form leads downstream was found.

## 1. Дозвон/недозвон and "мусорные" лиды: quiz vs forms

### Takeaway
No source gives a measured дозвон rate for quiz leads versus form leads. Agencies report that недозвоны can be 50%+ of web leads in some niches, and that a quiz's offer, especially a discount bait, decides how much junk it brings. The one A/B test found (2021, niche not named) showed quiz leads were cheaper but somewhat worse in quality and in conversion to contract.

### Cited Findings
- An agency says недозвоны are sometimes "больше половины" of all leads, and reach 50–70% in some niches (niches not named). It re-called 60 недозвоны for a car dealer (Changan), and 21 (~35%) picked up and confirmed interest. The agency argues "недозвон ≠ нецелевой". This is a single case from a vendor of that service. — [Sostav, «Заявки Шрёдингера»](https://www.sostav.ru/blogs/280801/70164); related: [Sostav, обработка недозвонов](https://www.sostav.ru/blogs/280801/90722)
- Habr A/B test, landing form vs quiz (2021, niche not disclosed, sample not given): CPL was 1,058 ₽ for the quiz vs 1,932 ₽ for the landing. Early "quality" was 33% for the quiz vs 30% for the landing. The later Data Studio report showed quiz lead quality 17% lower. Lead→contract stage was 3.7% for the quiz vs 4.6% for the landing (later "5% less often"), and successful deals were 4% fewer. The author's conclusion: "Высокая конверсия — это не показатель того, что стало лучше, а всего лишь промежуточный показатель." The numbers are internally inconsistent: "2–3x cheaper" is claimed, but the CPLs give ~1.8x. — [Habr](https://habr.com/en/articles/510984)
- Detailing studio (high-ticket service): the quiz with a discount bait drew mostly irrelevant leads. After the quiz was rebuilt with filtering questions and no discount, the share of quality leads went from 28% (96/349, June) to 52% (175/337, July). Cost per lead "fell almost by half". No sale conversion is given. — [ppc.world](https://ppc.world/articles/kviz-obognal-kontekstnuyu-reklamu-po-kachestvu-lidov-keys/)
- Metal stairs, Яндекс Директ: quiz leads at ~600 ₽, but more than half of the обращения were нецелевые. — [Sostav](https://www.sostav.ru/blogs/277032/51045)
- Sostav overview: a quiz with ~10 hard questions can convert worse than a plain form. The upside it names is that the manager gets context (goal, budget, urgency) before calling. — [Sostav, «Квиз или классическая форма»](https://www.sostav.ru/blogs/288361/92383)
- Quiz lead context can be wasted: managers drop the call without reading the quiz answers (bankruptcy-niche example). — [Sostav](https://www.sostav.ru/blogs/285038/72037)
- eLama/Marquiz: a quiz case with 60% qualified leads, but with no comparison against a form (vendor content). — [eLama](https://elama.ru/blog/issleduem-progrevaem-prodaem-s-pomoschyu-kvizov-keysy-i-sovety-ot-eksperta/)
- Showing prices explicitly on a landing page cut lead volume by about 50% but raised lead quality. This is the same trade-off as filter questions. — [Habr](https://habr.com/en/articles/833368)

### Inferences
- The quiz mechanic itself does not reliably make leads better or worse. The offer and the filter questions do. A "discount/gift" quiz inflates volume and недозвон. A quiz with qualifying questions and no bait lowers volume and raises quality.
- Expect a lower CPL from a quiz but a smaller gap in cost per sale. The single A/B test suggests roughly 1.8x cheaper leads with about 5–17% worse downstream quality. Cost per contract was probably still somewhat better for the quiz, but the source does not compute it.

### Gaps
- No Russian dataset (Calltouch, CoMagic/UIS, Roistat, amoCRM, Bitrix24) with measured дозвон % by lead source type (quiz vs form vs call) was found.
- No windows/balconies-specific quiz-vs-form A/B test with CRM outcomes was found.

## 2. Lead-to-замер and lead-to-sale rates in renovation/windows/balconies

### Takeaway
Public Russian cases for balconies and windows show about 45–50% from (target) lead to замер, and 20–40% from замер to contract. That gives roughly 9–20% lead→contract for qualified leads. Renovation "под ключ" runs at about 5–6% lead→contract. None of these cases isolates quiz vs form.

### Cited Findings
- Тёплые балконы, Tyumen, VK ads, 2025 (Jul–Sep): a chat-bot with 3 questions (house type, balcony area, glazing type) replaced the lead form. Results: 208 leads at CPL 471 ₽ on a 90,000 ₽ budget. 61% of dialogues gave a phone number (126 numbers, 714 ₽ each). 45% of those booked a замер (56). 40% of замеры became contracts (22). Average check 120,000 ₽, revenue 2.64M ₽. Cost per sale ≈ 4,091 ₽ (my calculation). Lead (dialogue)→contract ≈ 10.6%, phone→contract ≈ 17.5%. — [Workspace case](https://workspace.ru/cases/balkony-pod-klyuch-kak-my-nashli-klientov-cherez-target-vk/)
- BESTERS (balcony glazing) reports CR "замер / целевой лид" = 50% (from a search snippet; the page returned 503 to fetch). — [Workspace case](https://workspace.ru/cases/rost-x1-5-v-mesyac-na-osteklenii-balkonov-kak-my-masshtabiruem-proekt-s-pomoschyu-voronok/)
- A balcony-glazing promotion guide uses ~20% замер→договор as a benchmark (search snippet). — [Workspace blog](https://workspace.ru/blog/kak-prodvigatsya-v-internete-kompanii-po-ostekleniyu-i-remontu-balkonov/)
- Renovation of flats/houses "под ключ", Подмосковье, Яндекс Директ, Jul–Nov 2025: leads (calls plus forms via Callibri) went from 84 to 117 per month, and CPL from 1,714 to 923 ₽. Site CR was 3.5–6.5%. Contracts were 5–6 objects per month, which is ~5–6% lead→contract (calculated). Cost per contract was about 18–29k ₽ (calculated). No channel split was given. — [Callibri case](https://callibri.ru/blog/keys-reklamy-remonta-kvartir-i-domov-pod-klyuch-v-yandeks-direkt-6-stabilnyh-obektov-v-mesyac)
- A Yandex Direct windows/balconies case (Formula Prodvizheniya) used a quiz plus step goals. The agency itself notes weak conversion and that "wins whoever has the bigger budget" (snippet). — [Workspace](https://workspace.ru/cases/keys-prodvizheniya-okon-ostekleniya-balkonov-i-lodzhiy-v-yandeks-direkt/)
- Roistat-related commentary: cost of a "real client" can differ from CPL by 3–5x (search snippet, agency claim). — [Sostav](https://www.sostav.ru/blogs/284320/83221)

### Inferences
- For a balcony/insulation business, a working planning benchmark is: target lead→замер 45–50%, замер→contract 20–40%, so lead→contract ~10–20%. Cost per sale at a 400–1,000 ₽ CPL lands in the low thousands to ~10k ₽ in regions.
- The Tyumen case suggests that a short qualifying flow (3 questions on type/area/glazing) inside a messenger or chat gives good downstream rates (45% замер, 40% close). This is indirect evidence that collecting object data helps, but there was no control group.

### Gaps
- No case reports quiz vs form lead→замер→sale side by side in windows/balconies.
- The kitchens-quiz case (smeta before замер, 2026) had no outcome numbers. — [Workspace](https://workspace.ru/cases/lending-kuhon-na-zakaz-s-kvizom-smeta-schitaetsya-na-stranice-do-zamera/)

## 3. Share of calls vs forms vs messengers (Russia, services)

### Takeaway
Calls still dominate inbound leads to Russian service SMBs: about 61–65% calls, about 20% forms, and about 6–15% messengers and chats. Urgent home niches (ремонт) are reported at 70%+ calls. Chats and callbacks lose a large share of leads.

### Cited Findings
- Callibri 2024 (2M+ обращений, 3,443 projects, Jan–Jun 2024, SMB outside Moscow/SPb/federal players, all service niches): calls 65%, website forms 19.8%, chat 4.2%, email 3.5%, WhatsApp 3%, VK 2.4%, Telegram 1.2%, callback 0.6%, Avito 0.2%, Viber 0.1%. Messengers total ≈ 6.7%. The form share grew ~6 p.p. over 3 years. Headline: business loses "до 51%" of обращения in chats and callbacks. About 60% of traffic comes from smartphones. — [Callibri 2024](https://callibri.ru/blog/issledovanie-uslugi-2024)
- Callibri B2C 2025 (712k обращений, Jun 2024–Jun 2025): calls ~61% (434,778), messengers and chats ~14.5% (100k+). 16.8% of calls were missed (73k+), and about every third chat dialogue went unanswered (12k+). In urgent niches (ремонт, грузоперевозки, доставка) the call share is "выше 70%" (stated, not shown). — [Callibri B2C 2025](https://callibri.ru/blog/issledovanie-klientskih-obrashchenij-rynka-uslug-b2c-2025)
- Developer case (Kokoc + Calltouch): website forms "don't reflect real demand". Shifting to calls gave x4.1 conversions and -4.5x CPL. — [Kokoc](https://kokoc.com/keysi/kogda-zvonki-rabotayut-luchshe-lid-form-na-sayte-keys-kompanii-developera/)
- A non-home-services case where forms were removed in favour of messengers: the form gave only ~10% of leads. After the switch the channel mix was WhatsApp 40%, Telegram 25%, calls 15% (search snippet). — [T-Bank Secrets](https://secrets.tbank.ru/blogi-kompanij/ubrali-formy-s-sajta/)

### Inferences
- For a home-improvement site, plan for calls as the largest single channel unless the page pushes forms/quiz/messenger hard. Track calls with call-tracking, or quiz/form comparisons will miss most of the demand.
- Messenger share is growing (from 6.7% in H1 2024 to ~14.5% including chats in 2024–25 in Callibri data), but response discipline in chats is poor. This is a bigger risk than lead quality itself.

### Gaps
- No Calltouch or CoMagic/UIS public breakdown of calls vs forms specifically for windows, balconies or renovation was found. The Calltouch research found covers developers and macro "business health" indices.
- No data on MAX messenger lead performance was found.

## 4. Does collecting extra info (размеры, тип объекта, сроки) improve sales conversion? Messenger leads?

### Takeaway
The evidence is suggestive, not proven. Cases where qualifying questions were added or rebuilt show higher quality shares (28%→52%) and good downstream rates (45% замер, 40% close in a balcony chat-bot). But no controlled comparison exists, and longer quizzes cut volume.

### Cited Findings
- Rebuilding a quiz with filtering questions (no discount) raised the quality-lead share from 28% to 52%. — [ppc.world](https://ppc.world/articles/kviz-obognal-kontekstnuyu-reklamu-po-kachestvu-lidov-keys/)
- Balcony chat-bot with 3 object questions: 61% gave a phone number, 45% of those booked a замер, 40% of замеры closed. — [Workspace](https://workspace.ru/cases/balkony-pod-klyuch-kak-my-nashli-klientov-cherez-target-vk/)
- A window company's Telegram bot nearly doubled conversion from inbound обращение to заявка (snippet). — [Teletype](https://teletype.in/@e_gantimurov/windows)
- A federal window maker found that audiences already familiar with the product don't want a long quiz, so the quiz was shortened for VK (snippet). — [Workspace](https://workspace.ru/cases/lidogeneraciya-dlya-federalnogo-postavschika-plastikovyh-okon/)
- Quiz context is lost if managers don't read it before calling. — [Sostav](https://www.sostav.ru/blogs/285038/72037)

### Inferences
- Collecting object data helps mainly if the sales script uses it: a first call that references the client's answers, and a pre-estimate before the замер. Otherwise the quiz only raises CPL-efficiency, not close rates.

### Gaps
- No A/B evidence isolating "extra fields" against close rate.

## 5. International evidence (US home services)

### Takeaway
US vendor data consistently shows calls closing several times better than web forms (roughly 2x to 10x). Self-qualified digital channels (online booking, chat) "match" to jobs far better than forms. No quiz-specific study was found.

### Cited Findings
- Data Driven Trades (US HVAC, article dated 2022, 16k+ PPC/Facebook leads cited; the channel counts given total ~5.5k): calls 3,785 leads, match rate to a CRM job 29.6%, avg ticket $4,343, $10.9M closed revenue (65%). Online booking: 824 leads, 73.0% match, $5,023. Chat: 390 leads, 70.7% match, $6,033. Forms: 471 leads, only 23.6% match. — [Data Driven Trades](https://thedatadriventrades.substack.com/p/the-way-that-customers-convert-on)
- Invoca 2026 Home Services Benchmarks (Invoca platform, part of 70M+ calls): 38% of answered calls are leads, 45% of leads convert on the call (paid search 48%). Only 52% of inbound calls are answered by a person, ranging 32–74% across sub-industries. Doors & windows is a sub-industry, but its figures are only in charts. — [Invoca](https://invoca.com/reports/the-invoca-home-services-lead-conversion-benchmarks-report-2026)
- PipelineOn (agency blog, numbers conflict between its pages): calls 25–30% vs forms 10–15% to booked jobs on one page; calls 30–50%, chat 5–15%, forms 2–5% on another. — [PipelineOn form vs chat vs call](https://pipelineon.com/blog/form-vs-chat-vs-call/); [PipelineOn chatbot vs form vs phone](https://pipelineon.com/blog/chatbot-vs-form-vs-phone/)
- Single-contractor examples (from search snippets, not verified in full text): a plumber with 42% phone close vs 8% form close; Modernize/Maverick case with 54% booking on calls vs ~10% on form leads. — [Modernize Maverick case](https://modernize.com/contractor-resources/maverick-case-study)

### Inferences
- The international pattern (calls close best, forms worst, structured self-qualification such as booking/chat close well) supports designing a quiz as a self-qualification step plus a quick hand-off to a call or messenger, rather than as a bare contact capture.

### Gaps
- No US/EU data on quiz-funnel leads specifically vs plain forms in home services. HomeAdvisor/Angi shared-lead quality data was not found in public form.
