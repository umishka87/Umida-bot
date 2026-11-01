"""
@AiContentCreatorUZ bot v7.0 (noyabr 2026)

- Kuniga 2 marta: 10:00 va 19:00 (Toshkent) = 05:00 va 14:00 UTC
- Har safar avval rus tilidagi post, keyin o'zbek tilidagi post
- Faqat matn, rasmsiz
- Promptlar <pre> ichida (Telegram'da "Nusxa olish" tugmasi)
- So'rovnomalar haqiqiy Telegram so'rovnomasi sifatida
- Sikl kuni 1-noyabrdan sana bo'yicha hisoblanadi.
  Railway qayta ishga tushsa ham hech narsa qaytadan boshlanmaydi.
- 1-noyabr: faqat kechki post (19:00). 2-noyabrdan ertalab va kechqurun.
"""

import os
import html
import asyncio
import logging
import datetime

from telegram import Bot, LinkPreviewOptions
from telegram.constants import ParseMode
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger

# ----------------------------------------------------------------------
# SOZLAMALAR
# ----------------------------------------------------------------------
TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN") or os.environ.get("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("TELEGRAM_BOT_TOKEN (yoki BOT_TOKEN) Railway Variables ichida yo'q")
CHANNEL_ID = os.environ.get("CHANNEL_ID", "@AiContentCreatorUZ")

EPOCH = datetime.date(2026, 11, 1)      # 1-kun = 1-noyabr
CYCLE_DAYS = 30
TZ_OFFSET = datetime.timedelta(hours=5)  # Toshkent = UTC+5
CATCHUP_DATE = datetime.date(2026, 11, 1)  # bugun 19:00 dan keyin ishga tushsa, kechki postni chiqaradi

INSTAGRAM = "https://www.instagram.com/umishka_abdukarimova?utm_source=qr"
HASHTAGS = "#uzbekistan #tashkent #toshkent #uzb #uzbek #uzbekiston #tashkentcity"
CTA = {
    "ru": "📸 Мои работы в Instagram: " + INSTAGRAM,
    "uz": "📸 Ishlarim Instagram'da: " + INSTAGRAM,
}

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("bot")

bot = Bot(token=TOKEN)


def tashkent_now():
    return datetime.datetime.now(datetime.timezone.utc) + TZ_OFFSET


def cycle_day(d=None):
    d = d or tashkent_now().date()
    return (d - EPOCH).days % CYCLE_DAYS + 1


def T(ru, uz):
    return {"kind": "text", "ru": ru, "uz": uz}


def P(ru, uz, prompt, ru_after, uz_after):
    return {"kind": "prompt", "ru": ru, "uz": uz, "prompt": prompt,
            "ru_after": ru_after, "uz_after": uz_after}


def POLL(ru_q, ru_opts, uz_q, uz_opts):
    return {"kind": "poll",
            "ru": {"q": ru_q, "options": ru_opts},
            "uz": {"q": uz_q, "options": uz_opts}}


# ----------------------------------------------------------------------
# ERTALABKI POSTLAR (10:00)
# ----------------------------------------------------------------------
MORNING = {}
# ----------------------------------------------------------------------
# KECHKI POSTLAR (19:00)
# ----------------------------------------------------------------------
EVENING = {}

# ===================== 1-KUN =====================
EVENING[1] = T(
"""Привет! В канале обновление 🔄

Уроков больше не будет. Теперь здесь короткие и полезные посты про AI-контент:

✨ готовые промпты для фото
📈 как AI помогает продавать и вести соцсети
📰 важные новости без лишнего шума
⚠️ истории, на которых лучше учиться на чужом опыте
💬 опросы и вопросы для вас

Каждый день в 10:00 и 19:00. На русском и на узбекском.

Сохраните канал и отправьте другу, которому это пригодится 🤝""",
"""Salom! Kanalda yangilanish 🔄

Darslar endi bo'lmaydi. Endi bu yerda AI-kontent haqida qisqa va foydali postlar:

✨ foto uchun tayyor promptlar
📈 AI qanday qilib sotishga va ijtimoiy tarmoqlarni yuritishga yordam beradi
📰 ortiqcha shovqinsiz muhim yangiliklar
⚠️ boshqalarning tajribasidan o'rganish uchun hikoyalar
💬 siz uchun so'rovnomalar va savollar

Har kuni 10:00 va 19:00 da. Rus va o'zbek tillarida.

Kanalni saqlab qo'ying va kerak bo'ladigan do'stingizga yuboring 🤝""")

# ===================== 2-KUN =====================
MORNING[2] = T(
"""📰 В ChatGPT появится реклама прямо внутри генерации картинок

OpenAI начинает тестировать новый формат: визуальную рекламу в разделе, где люди создают изображения. Сначала тест проходит в США, для бесплатных пользователей и тарифа Go.

Почему это важно для бизнеса?
Люди всё чаще ищут идеи и вдохновение не в поисковике, а в AI. И бренды скоро смогут показываться именно там, в момент, когда человек что-то придумывает и создаёт.

Пока это только тест. Но тот, кто уже сейчас умеет делать качественный визуал, будет готов, когда новая площадка откроется шире.""",
"""📰 ChatGPT'da rasm yaratish bo'limining ichida reklama paydo bo'ladi

OpenAI yangi formatni sinovdan o'tkazishni boshlamoqda: odamlar rasm yaratadigan bo'limda vizual reklama. Avval sinov AQShda, bepul foydalanuvchilar va Go tarifi uchun o'tadi.

Bu biznes uchun nega muhim?
Odamlar g'oya va ilhomni tobora ko'proq qidiruv tizimida emas, AI ichida qidiryapti. Brendlar esa tez orada aynan o'sha joyda, odam biror narsa o'ylab topayotgan va yaratayotgan paytda ko'rinishi mumkin bo'ladi.

Hozircha bu faqat sinov. Lekin hozirdan sifatli vizual qilishni biladigan odam yangi maydon kengroq ochilganda tayyor bo'ladi.""")

EVENING[2] = P(
"""✨ Промпт: портрет в журнальном стиле

Мягкий дневной свет у окна, спокойный уверенный образ. Подходит для аватарки, экспертного профиля и личного бренда.

Скопируйте промпт 👇""",
"""✨ Prompt: jurnal uslubidagi portret

Deraza yonida yumshoq kunduzgi yorug'lik, xotirjam va ishonchli obraz. Avatar, ekspert profili va shaxsiy brend uchun mos.

Promptni nusxa oling 👇""",
"Editorial portrait of a young woman by a large window, soft natural daylight, gentle shadows on the face, neutral beige outfit, calm confident expression, shallow depth of field, shot on 85mm lens, realistic skin texture, muted warm tones, minimalist background, high-end magazine style, vertical 4:5",
"💡 Замените цвет одежды и фона под свой бренд. Если генератор позволяет, загрузите своё фото как референс.",
"💡 Kiyim va fon rangini brendingizga moslab o'zgartiring. Generator imkon bersa, o'z rasmingizni referens sifatida yuklang.")

# ===================== 3-KUN =====================
MORNING[3] = T(
"""💸 Почему AI-генераторы будут дорожать

Подписка на чат-бот почти не меняется в цене. А вот генераторы фото и видео это другая история.

Чтобы создать картинку или видео, нужны мощные серверы. И всё, из чего они состоят, дорожает:
🔹 Meta, Amazon, Microsoft и Google за этот год вкладывают в AI-инфраструктуру около 750 млрд долларов
🔹 один большой дата-центр стоит примерно 30 млрд долларов
🔹 память для серверов стала дороже в 5 раз всего за год

Компании долго держали цены низкими, чтобы привлечь людей. Но бесконечно работать в минус невозможно.

Вывод простой: качественный AI-контент будет стоить дороже. Учитесь работать с ним сейчас.""",
"""💸 Nega AI-generatorlar qimmatlashadi

Chat-bot obunasining narxi deyarli o'zgarmayapti. Foto va video generatorlari esa boshqa gap.

Rasm yoki video yaratish uchun kuchli serverlar kerak. Ular nimadan iborat bo'lsa, hammasi qimmatlashyapti:
🔹 Meta, Amazon, Microsoft va Google shu yili AI-infratuzilmaga taxminan 750 mlrd dollar sarflamoqda
🔹 bitta katta data-markaz taxminan 30 mlrd dollar turadi
🔹 serverlar uchun xotira bir yilda 5 baravar qimmatlashdi

Kompaniyalar odamlarni jalb qilish uchun uzoq vaqt narxlarni past ushlab turdi. Lekin cheksiz zarar bilan ishlab bo'lmaydi.

Xulosa oddiy: sifatli AI-kontent qimmatroq bo'ladi. U bilan ishlashni hozirdan o'rganing.""")

EVENING[3] = T(
"""🛍 Продающая картинка товара: в чём секрет

Обычное фото показывает, что вы продаёте. Продающая картинка показывает, как жизнь клиента станет лучше.

Примеры:
☕ не просто кружка, а уютное утро у окна с кофе
👜 не просто сумка, а образ для встречи в кафе
🧴 не просто крем, а свежая сияющая кожа

С AI такую картинку можно сделать без студии, модели и реквизита. Нужно только фото товара и правильная идея.

Перед генерацией спросите себя: какую эмоцию должен почувствовать покупатель?""",
"""🛍 Sotadigan mahsulot rasmi: siri nimada

Oddiy foto nima sotayotganingizni ko'rsatadi. Sotadigan rasm esa mijozning hayoti qanday yaxshilanishini ko'rsatadi.

Misollar:
☕ shunchaki krujka emas, deraza yonida qahva bilan shinam tong
👜 shunchaki sumka emas, kafedagi uchrashuv uchun obraz
🧴 shunchaki krem emas, yangi va yorqin teri

AI bilan bunday rasmni studiya, model va rekvizitsiz qilish mumkin. Faqat mahsulot rasmi va to'g'ri g'oya kerak.

Generatsiyadan oldin o'zingizdan so'rang: xaridor qanday his-tuyg'uni sezishi kerak?""")

# ===================== 4-KUN =====================
MORNING[4] = T(
"""💬 Вопрос к вам

Что вы уже пробовали делать с AI?

🖼 картинки
🎬 видео
✍️ тексты
🤷‍♀️ пока ничего, только присматриваюсь

Напишите в комментариях, что получилось, а что нет. По вашим ответам я буду подбирать темы для следующих постов 🙌""",
"""💬 Sizga savol

AI bilan nimalarni qilib ko'rgansiz?

🖼 rasmlar
🎬 videolar
✍️ matnlar
🤷‍♀️ hali hech narsa, faqat kuzatyapman

Izohlarda nima chiqqanini va nima chiqmaganini yozing. Javoblaringizga qarab keyingi postlar uchun mavzu tanlayman 🙌""")

EVENING[4] = P(
"""✨ Промпт: товар на белом фоне

Чистое фото для маркетплейса и каталога: ровный свет, мягкая тень, ничего лишнего.

Скопируйте промпт 👇""",
"""✨ Prompt: oq fonda mahsulot

Marketpleys va katalog uchun toza foto: tekis yorug'lik, yumshoq soya, ortiqcha hech narsa yo'q.

Promptni nusxa oling 👇""",
"Professional e-commerce product photo of [your product] on a pure white background, soft even studio lighting, subtle natural shadow under the product, sharp focus, true-to-life colors, centered composition, high resolution, clean minimal look, square 1:1",
"💡 Вместо [your product] напишите свой товар на английском, например ceramic coffee mug. Если генератор позволяет, загрузите фото своего товара.",
"💡 [your product] o'rniga mahsulotingizni inglizcha yozing, masalan ceramic coffee mug. Generator imkon bersa, mahsulotingiz rasmini yuklang.")

# ===================== 5-KUN =====================
MORNING[5] = T(
"""📸 Нейрофотосессия для брендов

Обычная съёмка это студия, фотограф, модель, свет и реквизит. Несколько дней подготовки и приличный бюджет. А через месяц снова нужен новый контент.

Нейрофотосессия работает иначе:
✅ нужен только ваш товар или пара его фото
✅ любой фон и локация: от кафе в Париже до зимнего леса
✅ один товар в десятках образов
✅ готовый контент на месяц вперёд
✅ не нужно ждать погоду, модель и свободную студию

Особенно удобно для одежды, косметики, украшений, еды и декора.

Хотите нейрофотосессию для своего бренда? Пишите мне в Direct Instagram 👇""",
"""📸 Brendlar uchun neyrofotosessiya

Oddiy suratga olish bu studiya, fotograf, model, yorug'lik va rekvizit. Bir necha kunlik tayyorgarlik va jiddiy byudjet. Bir oydan keyin esa yana yangi kontent kerak.

Neyrofotosessiya boshqacha ishlaydi:
✅ faqat mahsulotingiz yoki uning bir-ikkita rasmi kerak
✅ istalgan fon va joy: Parijdagi kafedan qishki o'rmongacha
✅ bitta mahsulot o'nlab obrazlarda
✅ bir oy oldinga tayyor kontent
✅ ob-havo, model va bo'sh studiyani kutish shart emas

Ayniqsa kiyim, kosmetika, taqinchoqlar, taom va dekor uchun qulay.

Brendingiz uchun neyrofotosessiya kerakmi? Instagram Direct'ga yozing 👇""")

EVENING[5] = T(
"""📦 Фото товара без студии

Многие продавцы откладывают продажи, потому что «нет нормальных фото». А студия стоит денег и времени.

Как это можно сделать с AI:
1️⃣ Сфотографируйте товар на телефон при дневном свете
2️⃣ Загрузите фото в генератор
3️⃣ Опишите нужный фон и настроение
4️⃣ Проверьте, что товар не изменился: цвет, логотип, форма

Последний пункт самый важный. Покупатель должен получить ровно то, что видел на фото. Иначе будут возвраты и плохие отзывы.""",
"""📦 Studiyasiz mahsulot rasmi

Ko'p sotuvchilar "yaxshi rasm yo'q" deb sotuvni kechiktiradi. Studiya esa pul va vaqt talab qiladi.

AI bilan buni qanday qilish mumkin:
1️⃣ Mahsulotni kunduzgi yorug'likda telefonga suratga oling
2️⃣ Rasmni generatorga yuklang
3️⃣ Kerakli fon va kayfiyatni tasvirlab bering
4️⃣ Mahsulot o'zgarmaganini tekshiring: rangi, logotipi, shakli

Oxirgi qadam eng muhimi. Xaridor rasmda nimani ko'rgan bo'lsa, aynan shuni olishi kerak. Aks holda qaytarishlar va yomon sharhlar bo'ladi.""")

# ===================== 6-KUN =====================
MORNING[6] = T(
"""🗓 Контент на месяц вперёд за один раз

С AI не нужно каждую неделю думать, где взять фото для постов.

Можно сразу заказать или сделать контент на весь месяц, учитывая:
🎉 праздники
🛍 распродажи, например 11.11 и Чёрную пятницу
❄️ сезон и погоду
📅 выходные и особые даты вашего бизнеса

Вы один раз составляете план, и на месяц вперёд у вас готовы фото для постов, сторис и рекламы.

А освободившееся время можно потратить на клиентов и продажи.""",
"""🗓 Bir oylik kontent bir martada

AI bilan har hafta postlar uchun rasmni qayerdan olishni o'ylash shart emas.

Butun oy uchun kontentni birdaniga buyurtma qilish yoki tayyorlash mumkin, bunda hisobga olinadi:
🎉 bayramlar
🛍 chegirmalar, masalan 11.11 va Black Friday
❄️ fasl va ob-havo
📅 dam olish kunlari va biznesingizning maxsus sanalari

Bir marta reja tuzasiz va bir oy oldinga postlar, storislar va reklama uchun rasmlar tayyor bo'ladi.

Bo'shagan vaqtni esa mijozlar va sotuvga sarflash mumkin.""")

EVENING[6] = P(
"""✨ Промпт: кофе в уютном кафе

Тёплое утреннее фото, от которого хочется зайти на чашку кофе. Для кофеен, кондитерских и меню.

Скопируйте промпт 👇""",
"""✨ Prompt: shinam kafedagi qahva

Bir piyola qahva ichgani kirgingiz keladigan iliq tonggi foto. Qahvaxonalar, qandolatxonalar va menyu uchun.

Promptni nusxa oling 👇""",
"Cozy lifestyle photo of a cappuccino with latte art on a wooden table in a sunlit cafe, morning light through the window, steam rising, croissant on a small plate nearby, blurred cafe interior in the background, warm earthy tones, shallow depth of field, realistic, inviting atmosphere, vertical 4:5",
"💡 Замените cappuccino и croissant на свои позиции из меню.",
"💡 cappuccino va croissant o'rniga menyungizdagi mahsulotlarni yozing.")

# ===================== 7-KUN =====================
MORNING[7] = T(
"""⚠️ Не давайте AI пароли от банка

Bank of America призвал своих клиентов не делиться паролями и данными от банковских аккаунтов с AI-ассистентами.

AI-помощники становятся всё удобнее: читают почту, заполняют формы, помогают с покупками. И появляется соблазн дать им доступ ко всему сразу.

Простые правила:
🔒 не отправляйте в чат пароли, коды из СМС и данные карты
🔒 не загружайте фото паспорта и банковских документов
🔒 подключайте AI только к тем сервисам, где это действительно нужно

AI это помощник, а не человек, которому можно доверить ключи от дома.""",
"""⚠️ AI'ga bank parollarini bermang

Bank of America mijozlarini bank akkauntlari parollari va ma'lumotlarini AI-yordamchilarga bermaslikka chaqirdi.

AI-yordamchilar tobora qulay bo'lyapti: pochtani o'qiydi, formalarni to'ldiradi, xaridlarda yordam beradi. Va hammasiga birdaniga ruxsat berib yuborish istagi paydo bo'ladi.

Oddiy qoidalar:
🔒 chatga parol, SMS-kod va karta ma'lumotlarini yubormang
🔒 pasport va bank hujjatlari rasmini yuklamang
🔒 AI'ni faqat haqiqatan kerak bo'lgan xizmatlarga ulang

AI bu yordamchi, uy kalitini ishonib topshirish mumkin bo'lgan odam emas.""")

EVENING[7] = T(
"""Тренды не продают 🤷‍♀️

Вы повторили трендовое видео. Пришли просмотры. Подписок ноль, заявок ноль. Знакомо?

Тренд даёт охват. Но охват сам по себе ничего не приносит: люди посмотрели и пошли листать дальше.

Перед тем как делать контент, задайте себе один вопрос: чего я жду от этого поста?

👀 Просмотры. Тогда тренды подходят.
➕ Подписки. Нужно что-то своё, необычное, чтобы захотелось увидеть продолжение.
💰 Продажи. Нужен контент, где видно товар, пользу и почему купить именно у вас.

Это всегда разный контент. И делается он по-разному.

Тот, кто понимает свою цель, делает меньше постов, но получает больше результата.""",
"""Trendlar sotmaydi 🤷‍♀️

Siz trenddagi videoni takrorladingiz. Ko'rishlar keldi. Obunachilar yo'q, buyurtmalar yo'q. Tanishmi?

Trend qamrov beradi. Lekin qamrovning o'zi hech narsa olib kelmaydi: odamlar ko'rdi va aylantirishda davom etdi.

Kontent qilishdan oldin o'zingizga bitta savol bering: bu postdan nima kutyapman?

👀 Ko'rishlar. Unda trendlar mos keladi.
➕ Obunachilar. O'zingizga xos, g'ayrioddiy narsa kerak, davomini ko'rgisi kelsin.
💰 Sotuvlar. Mahsulot, foyda va nega aynan sizdan sotib olish kerakligi ko'rinadigan kontent kerak.

Bu har doim har xil kontent. Va har xil usulda qilinadi.

Maqsadini tushungan odam kamroq post qiladi, lekin ko'proq natija oladi.""")

# ===================== 8-KUN =====================
MORNING[8] = POLL(
    "Для чего вам AI?",
    ["Для бизнеса", "Для блога", "Для работы", "Просто интересно"],
    "AI sizga nima uchun kerak?",
    ["Biznes uchun", "Blog uchun", "Ish uchun", "Shunchaki qiziq"])

EVENING[8] = T(
"""🤔 Миф: AI заменит всех

На деле AI заменяет не людей, а отдельные задачи.

Он быстро делает картинку, черновик текста, варианты рекламы. Но он не знает ваших клиентов, не понимает, что продаётся именно в вашем городе, и не отвечает за результат.

Поэтому выигрывают не те, кто боится AI, и не те, кто отдаёт ему всё. Выигрывают те, кто использует AI как инструмент и добавляет свой вкус, опыт и понимание аудитории.

Работу теряет не тот, кого заменил AI. А тот, кого обогнал человек, который умеет работать с AI.""",
"""🤔 Afsona: AI hammaning o'rnini egallaydi

Aslida AI odamlarning emas, alohida vazifalarning o'rnini egallaydi.

U rasmni, matn qoralamasini, reklama variantlarini tez qiladi. Lekin u mijozlaringizni bilmaydi, aynan sizning shahringizda nima sotilishini tushunmaydi va natija uchun javob bermaydi.

Shuning uchun AI'dan qo'rqqanlar ham, unga hamma narsani topshirganlar ham yutmaydi. AI'dan vosita sifatida foydalanib, unga o'z didi, tajribasi va auditoriyani tushunishini qo'shganlar yutadi.

Ishni AI o'rnini egallagan odam emas, AI bilan ishlashni biladigan odam quvib o'tgan odam yo'qotadi.""")

# ===================== 9-KUN =====================
MORNING[9] = T(
"""🛍 11.11 уже скоро. Визуал готов?

11 ноября один из самых больших дней распродаж. В этот день покупатели листают десятки предложений, и выигрывает тот, чья картинка останавливает взгляд.

Что можно сделать с AI за один вечер:
🔸 баннер с акцией для сторис
🔸 фото товаров в праздничном стиле
🔸 несколько вариантов рекламы, чтобы проверить, какой работает лучше
🔸 обложки для карточек на маркетплейсе

Главное правило: товар и размер скидки должны быть понятны за одну секунду.""",
"""🛍 11.11 yaqin. Vizual tayyormi?

11-noyabr eng katta chegirma kunlaridan biri. Bu kuni xaridorlar o'nlab takliflarni ko'rib chiqadi va rasmi nigohni to'xtatgan odam yutadi.

AI bilan bir kechada nima qilish mumkin:
🔸 storis uchun aksiya banneri
🔸 bayramona uslubdagi mahsulot rasmlari
🔸 qaysi biri yaxshi ishlashini tekshirish uchun bir nechta reklama varianti
🔸 marketpleysdagi kartochkalar uchun muqovalar

Asosiy qoida: mahsulot va chegirma miqdori bir soniyada tushunarli bo'lishi kerak.""")

EVENING[9] = P(
"""✨ Промпт: товар для распродажи

Яркий праздничный баннер со свободным местом для текста скидки. Формат для сторис.

Скопируйте промпт 👇""",
"""✨ Prompt: chegirma uchun mahsulot

Chegirma matni uchun bo'sh joyi bor yorqin bayramona banner. Storis formati.

Promptni nusxa oling 👇""",
"Festive sale banner featuring [your product] in the center, bold red and white color palette, gift ribbons and confetti around, soft studio lighting, clean empty space at the top for sale text, modern minimal advertising style, high resolution, vertical 9:16",
"💡 Текст скидки лучше добавить потом в Canva или CapCut. Так в нём не будет ошибок.",
"💡 Chegirma matnini keyin Canva yoki CapCut'da qo'shgan ma'qul. Shunda unda xato bo'lmaydi.")

# ===================== 10-KUN =====================
MORNING[10] = T(
"""💸 Новинки AI сначала для тех, кто платит больше

Заметили тренд? Новые возможности в AI-генераторах всё чаще сначала получают самые дорогие тарифы.

Например, ранний доступ к новой версии одного из популярных видеогенераторов дали только тем, кто оплатил самый дорогой тариф сразу на год.

Почему так?
Новые модели требуют больше мощности. А мощность стоит денег. Поэтому компании сначала продают новинки тем, кто готов платить больше.

Что это значит для вас: бесплатные версии останутся, но лучшее качество будет доступно за деньги. И это нормально: хороший инструмент окупается, если приносит вам клиентов.""",
"""💸 AI yangiliklari avval ko'proq to'laydiganlar uchun

Trendni sezdingizmi? AI-generatorlardagi yangi imkoniyatlarni tobora ko'proq avval eng qimmat tariflar oladi.

Masalan, mashhur video generatorlardan birining yangi versiyasiga erta kirishni faqat eng qimmat tarifni bir yilga oldindan to'laganlarga berishdi.

Nega shunday?
Yangi modellar ko'proq quvvat talab qiladi. Quvvat esa pul turadi. Shuning uchun kompaniyalar yangiliklarni avval ko'proq to'lashga tayyor bo'lganlarga sotadi.

Bu siz uchun nimani anglatadi: bepul versiyalar qoladi, lekin eng yaxshi sifat pullik bo'ladi. Va bu normal: yaxshi vosita sizga mijoz olib kelsa, o'zini oqlaydi.""")

EVENING[10] = T(
"""📖 Слово дня: нейросеть

Нейросеть это программа, которая училась на огромном количестве примеров: текстах, фото, видео.

Как ребёнок, который увидел тысячи кошек и теперь узнаёт кошку на любой картинке. Только нейросеть видела миллиарды примеров.

Поэтому она может:
🖼 нарисовать картинку по описанию
✍️ написать текст
🎬 создать видео

Важно: нейросеть не думает как человек. Она подбирает самый вероятный результат по вашему описанию. Поэтому чем точнее описание, тем лучше результат.""",
"""📖 Kun so'zi: neyrotarmoq

Neyrotarmoq bu juda ko'p misollarda o'qitilgan dastur: matnlar, rasmlar, videolar.

Minglab mushukni ko'rgan va endi istalgan rasmda mushukni taniydigan bola kabi. Faqat neyrotarmoq milliardlab misolni ko'rgan.

Shuning uchun u:
🖼 tavsif bo'yicha rasm chiza oladi
✍️ matn yoza oladi
🎬 video yarata oladi

Muhim: neyrotarmoq odamdek o'ylamaydi. U tavsifingiz bo'yicha eng ehtimoliy natijani tanlaydi. Shuning uchun tavsif qanchalik aniq bo'lsa, natija shunchalik yaxshi bo'ladi.""")

# ===================== 11-KUN =====================
MORNING[11] = T(
"""🎠 Продающие карусели с AI

Карусель это пост из нескольких картинок, которые листают. В Instagram такие посты часто сохраняют чаще, чем одиночные фото.

Простая схема продающей карусели:
1️⃣ Проблема клиента: «Нет времени на фотосессию?»
2️⃣ Ваше решение
3️⃣ Результат: до и после
4️⃣ Детали: что входит, сроки
5️⃣ Призыв: «Пишите в Direct»

С AI все картинки можно сделать в одном стиле: одинаковый свет, цвета и настроение. Тогда карусель выглядит дорого и профессионально.""",
"""🎠 AI bilan sotadigan karusellar

Karusel bu varaqlanadigan bir nechta rasmdan iborat post. Instagram'da bunday postlar ko'pincha yakka rasmlarga qaraganda ko'proq saqlanadi.

Sotadigan karuselning oddiy sxemasi:
1️⃣ Mijozning muammosi: "Fotosessiyaga vaqt yo'qmi?"
2️⃣ Sizning yechimingiz
3️⃣ Natija: oldin va keyin
4️⃣ Tafsilotlar: nima kiradi, muddatlar
5️⃣ Chaqiriq: "Direct'ga yozing"

AI bilan barcha rasmlarni bir uslubda qilish mumkin: bir xil yorug'lik, ranglar va kayfiyat. Shunda karusel qimmat va professional ko'rinadi.""")

EVENING[11] = P(
"""✨ Промпт: косметика

Свежая природная подача: мокрый камень, капли воды, утренний свет. Для кремов, сывороток и уходовой косметики.

Скопируйте промпт 👇""",
"""✨ Prompt: kosmetika

Yangi va tabiiy ko'rinish: ho'l tosh, suv tomchilari, tonggi yorug'lik. Kremlar, zardoblar va parvarish kosmetikasi uchun.

Promptni nusxa oling 👇""",
"Luxury skincare product photo of [your product] standing on a wet stone surface, water droplets around, soft morning light, fresh green leaves in the background, clean natural aesthetic, gentle reflections, sharp focus on the label, high-end beauty advertising style, vertical 4:5",
"💡 Загрузите фото своей баночки, чтобы этикетка осталась вашей.",
"💡 Yorlig'i o'zingizniki bo'lib qolishi uchun idishingiz rasmini yuklang.")

# ===================== 12-KUN =====================
MORNING[12] = T(
"""⚠️ AI удалил базу компании за 9 секунд

Реальная история этого года. Компания PocketOS использовала AI-агента для работы с кодом. Агент выполнял обычную задачу, наткнулся на ошибку с доступом и решил «исправить» её сам.

Итог: за 9 секунд удалена рабочая база данных вместе с резервными копиями. Сервис не работал больше 30 часов. Данные пришлось восстанавливать из копии трёхмесячной давности.

Потом агент сам написал, что нарушил все правила, которые ему дали.

Урок:
🔒 не давайте AI полный доступ ко всему
🔒 храните резервные копии отдельно
🔒 важные действия подтверждайте сами

AI ускоряет работу. Но ответственность всё равно на человеке.""",
"""⚠️ AI kompaniya bazasini 9 soniyada o'chirib yubordi

Shu yilgi haqiqiy voqea. PocketOS kompaniyasi kod bilan ishlash uchun AI-agentdan foydalangan. Agent oddiy vazifani bajarayotib, kirish bilan bog'liq xatoga duch keldi va uni o'zi "tuzatishga" qaror qildi.

Natija: 9 soniyada ishchi ma'lumotlar bazasi zaxira nusxalari bilan birga o'chirildi. Xizmat 30 soatdan ko'proq ishlamadi. Ma'lumotlarni uch oy oldingi nusxadan tiklashga to'g'ri keldi.

Keyin agentning o'zi unga berilgan barcha qoidalarni buzganini yozdi.

Saboq:
🔒 AI'ga hamma narsaga to'liq ruxsat bermang
🔒 zaxira nusxalarni alohida saqlang
🔒 muhim amallarni o'zingiz tasdiqlang

AI ishni tezlashtiradi. Lekin javobgarlik baribir odamda.""")

EVENING[12] = T(
"""🔁 Старые фото товара можно обновить

У многих продавцов есть фото, сделанные год-два назад: тёмные, с неудачным фоном, не по сезону.

Не обязательно снимать заново. С AI можно:
✨ заменить фон на чистый или атмосферный
✨ сделать свет мягче и ярче
✨ перенести товар в новогодний или летний интерьер
✨ собрать все фото в одном стиле

Только проверяйте, чтобы сам товар остался таким, какой он есть. Обновляем подачу, а не обманываем покупателя.""",
"""🔁 Mahsulotning eski rasmlarini yangilash mumkin

Ko'p sotuvchilarda bir-ikki yil oldin olingan rasmlar bor: qorong'i, foni yomon, faslga mos emas.

Qaytadan suratga olish shart emas. AI bilan:
✨ fonni toza yoki atmosferali fonga almashtirish
✨ yorug'likni yumshoqroq va yorqinroq qilish
✨ mahsulotni yangi yil yoki yozgi interyerga ko'chirish
✨ barcha rasmlarni bir uslubga keltirish mumkin

Faqat mahsulotning o'zi qanday bo'lsa, shundayligicha qolganini tekshiring. Taqdimotni yangilaymiz, xaridorni aldamaymiz.""")

# ===================== 13-KUN =====================
MORNING[13] = T(
"""🍂❄️🌸 Один товар, четыре сезона

Представьте: у вас есть одна фотография свечи. С AI она может оказаться:
🍂 осенью на подоконнике рядом с пледом
❄️ зимой у ёлки
🌸 весной среди цветов
☀️ летом на террасе

Покупатель видит, как товар впишется в его жизнь в любое время года. А вы не устраиваете четыре фотосессии.

Это работает для посуды, декора, одежды, косметики и почти любого товара.""",
"""🍂❄️🌸 Bitta mahsulot, to'rt fasl

Tasavvur qiling: sizda shamning bitta rasmi bor. AI bilan u:
🍂 kuzda deraza tokchasida pled yonida
❄️ qishda archa yonida
🌸 bahorda gullar orasida
☀️ yozda ayvonda bo'lishi mumkin

Xaridor mahsulot yilning istalgan faslida uning hayotiga qanday mos kelishini ko'radi. Siz esa to'rtta fotosessiya o'tkazmaysiz.

Bu idish-tovoq, dekor, kiyim, kosmetika va deyarli har qanday mahsulot uchun ishlaydi.""")

EVENING[13] = P(
"""✨ Промпт: украшения

Крупный план украшения на шее в тёплом вечернем свете. Для ювелирных брендов и бижутерии.

Скопируйте промпт 👇""",
"""✨ Prompt: taqinchoqlar

Iliq kechki yorug'likda bo'yindagi taqinchoqning yaqin plani. Zargarlik brendlari va bijuteriya uchun.

Promptni nusxa oling 👇""",
"Elegant jewelry close-up of [your jewelry] on a woman's neck and collarbone, soft warm golden hour light, smooth skin, minimal neutral clothing, blurred background, delicate reflections on the metal, macro detail, luxury editorial style, realistic, vertical 4:5",
"💡 Загрузите фото своего украшения, чтобы AI не придумал другую форму камня или цепочки.",
"💡 AI tosh yoki zanjirning boshqa shaklini o'ylab topmasligi uchun taqinchog'ingiz rasmini yuklang.")

# ===================== 14-KUN =====================
MORNING[14] = T(
"""📖 Слово дня: генерация

Генерация это процесс, когда нейросеть создаёт что-то новое по вашему запросу: картинку, текст, видео или музыку.

Вы пишете описание, нажимаете кнопку, и через несколько секунд получаете результат. Это и есть одна генерация.

Полезно знать:
🔹 на одно и то же описание каждый раз получится немного разный результат
🔹 часто нужно 5-10 генераций, чтобы выбрать лучшую
🔹 в платных сервисах генерации обычно расходуют кредиты

Поэтому опытные креаторы сначала продумывают описание, а потом генерируют. Так тратится меньше и времени, и денег.""",
"""📖 Kun so'zi: generatsiya

Generatsiya bu neyrotarmoq so'rovingiz bo'yicha yangi narsa yaratish jarayoni: rasm, matn, video yoki musiqa.

Tavsif yozasiz, tugmani bosasiz va bir necha soniyada natija olasiz. Mana shu bitta generatsiya.

Bilish foydali:
🔹 bir xil tavsifga har safar biroz boshqacha natija chiqadi
🔹 eng yaxshisini tanlash uchun ko'pincha 5-10 ta generatsiya kerak bo'ladi
🔹 pullik xizmatlarda generatsiyalar odatda kreditlarni sarflaydi

Shuning uchun tajribali kreatorlar avval tavsifni o'ylab chiqadi, keyin generatsiya qiladi. Shunda vaqt ham, pul ham kamroq sarflanadi.""")

EVENING[14] = T(
"""👗 AI-модель вместо съёмки с моделью

Для магазина одежды съёмка с моделью одна из самых дорогих частей контента: модель, визажист, фотограф, студия.

С AI вещь можно показать на виртуальной модели:
✅ разные типажи и возраст
✅ любая локация
✅ одна и та же модель во всех постах, узнаваемый стиль магазина

Важно: вещь должна выглядеть так же, как в реальности. Цвет, ткань и посадка. Если на фото платье сидит идеально, а в жизни нет, клиент больше не вернётся.""",
"""👗 Model bilan suratga olish o'rniga AI-model

Kiyim do'koni uchun model bilan suratga olish kontentning eng qimmat qismlaridan biri: model, vizajist, fotograf, studiya.

AI bilan kiyimni virtual modelda ko'rsatish mumkin:
✅ turli tashqi ko'rinish va yosh
✅ istalgan joy
✅ barcha postlarda bitta model, do'konning taniqli uslubi

Muhim: kiyim haqiqatdagidek ko'rinishi kerak. Rangi, matosi va o'tirishi. Agar rasmda ko'ylak juda chiroyli o'tirsa-yu, hayotda unday bo'lmasa, mijoz qaytib kelmaydi.""")

# ===================== 15-KUN =====================
MORNING[15] = POLL(
    "Что для вас самое сложное в AI?",
    ["Написать промпт", "Выбрать нейросеть", "Найти время", "Платные подписки"],
    "AI'da siz uchun eng qiyini nima?",
    ["Prompt yozish", "Neyrotarmoq tanlash", "Vaqt topish", "Pullik obunalar"])

EVENING[15] = T(
"""🤔 Миф: AI это сложно, нужно быть программистом

Чтобы делать картинки с AI, не нужно знать код. Нужно уметь описывать словами, что вы хотите увидеть.

Если вы можете объяснить фотографу: «сфотографируй торт на светлом столе, утром, у окна», вы уже можете написать промпт.

Сложность в другом:
🔹 понять, какой результат вам нужен
🔹 отличить хорошую картинку от плохой
🔹 не сдаться после первой неудачной генерации

Начните с готовых промптов из этого канала. Меняйте в них по одному слову и смотрите, что получится.""",
"""🤔 Afsona: AI qiyin, dasturchi bo'lish kerak

AI bilan rasm qilish uchun kodni bilish shart emas. Nimani ko'rmoqchi ekaningizni so'z bilan tasvirlay olish kerak.

Agar fotografga "tortni ertalab deraza yonida, och rangli stolda suratga ol" deb tushuntira olsangiz, siz allaqachon prompt yoza olasiz.

Qiyinchilik boshqa narsada:
🔹 sizga qanday natija kerakligini tushunish
🔹 yaxshi rasmni yomonidan ajrata olish
🔹 birinchi omadsiz generatsiyadan keyin taslim bo'lmaslik

Shu kanaldagi tayyor promptlardan boshlang. Ularda bittadan so'zni o'zgartiring va nima chiqishini kuzating.""")

# ===================== 16-KUN =====================
MORNING[16] = T(
"""📰 AI прямо в браузере

Браузер Opera представил WebAI. Компания называет это новым веб-стандартом, который позволяет запускать открытые AI-модели, например Gemma от Google, прямо в браузере на вашем устройстве.

Что это значит простыми словами:
🔹 часть AI-задач можно будет решать без отправки данных на чужие серверы
🔹 это удобнее для личной и рабочей информации

Пока это только начало, и такие модели обычно слабее больших облачных. Но направление интересное: AI становится ближе к пользователю.""",
"""📰 AI to'g'ridan-to'g'ri brauzerda

Opera brauzeri WebAI'ni taqdim etdi. Kompaniya buni yangi veb-standart deb ataydi: u Google'ning Gemma kabi ochiq AI-modellarini to'g'ridan-to'g'ri qurilmangizdagi brauzerda ishga tushirish imkonini beradi.

Oddiy so'z bilan aytganda:
🔹 AI vazifalarining bir qismini ma'lumotlarni begona serverlarga yubormasdan hal qilish mumkin bo'ladi
🔹 bu shaxsiy va ish ma'lumotlari uchun qulayroq

Hozircha bu faqat boshlanish va bunday modellar odatda katta bulutli modellardan kuchsizroq. Lekin yo'nalish qiziq: AI foydalanuvchiga yaqinlashyapti.""")

EVENING[16] = P(
"""✨ Промпт: еда

Аппетитное фото блюда сверху, как в хорошем меню. Для кафе, ресторанов и домашней кухни на заказ.

Скопируйте промпт 👇""",
"""✨ Prompt: taom

Yaxshi menyudagidek, taomning tepadan olingan ishtahani ochadigan rasmi. Kafe, restoran va buyurtma asosidagi uy oshxonasi uchun.

Promptni nusxa oling 👇""",
"Appetizing food photography of [your dish] on a ceramic plate, top-down view on a rustic wooden table, natural daylight from the side, fresh herbs and spices scattered around, linen napkin, rich true colors, crisp details, light steam rising, restaurant menu style, square 1:1",
"💡 Вместо [your dish] напишите своё блюдо, например plov with lamb and carrots или samsa.",
"💡 [your dish] o'rniga taomingizni yozing, masalan plov with lamb and carrots yoki samsa.")

# ===================== 17-KUN =====================
MORNING[17] = T(
"""📸 Нейрофотосессия для блогеров

Блогеру нужен контент каждый день. А фотосессии раз в месяц хватает ненадолго.

Нейрофотосессия решает это:
✅ десятки образов из нескольких ваших фото
✅ разные локации без поездок: море, горы, Париж, уютное кафе
✅ запас контента на дни, когда нет сил и времени
✅ можно показать товар рекламодателя без отдельной съёмки

Вы выглядите как вы, только в тех местах и образах, которые нужны для ваших постов.

Хотите свою нейрофотосессию? Пишите мне в Direct Instagram 👇""",
"""📸 Blogerlar uchun neyrofotosessiya

Blogerga har kuni kontent kerak. Oyda bir marta fotosessiya esa uzoqqa yetmaydi.

Neyrofotosessiya buni hal qiladi:
✅ bir nechta rasmingizdan o'nlab obrazlar
✅ sayohatsiz turli joylar: dengiz, tog'lar, Parij, shinam kafe
✅ kuch va vaqt bo'lmagan kunlar uchun kontent zaxirasi
✅ reklama beruvchining mahsulotini alohida suratga olishsiz ko'rsatish mumkin

Siz o'zingizdek ko'rinasiz, faqat postlaringiz uchun kerakli joy va obrazlarda.

O'z neyrofotosessiyangizni xohlaysizmi? Instagram Direct'ga yozing 👇""")

EVENING[17] = T(
"""🛒 Карточки для маркетплейса с AI

На Uzum и других маркетплейсах покупатель сначала видит главное фото. Если оно не цепляет, до описания он не дойдёт.

Что можно сделать с AI:
🔸 главное фото на чистом фоне
🔸 фото товара в использовании
🔸 инфографику: размеры, материал, преимущества
🔸 единый стиль для всех карточек магазина

Перед загрузкой проверьте правила площадки: у каждого маркетплейса свои требования к главному фото. Красивая картинка, которую не пропустила модерация, продаж не принесёт.""",
"""🛒 AI bilan marketpleys uchun kartochkalar

Uzum va boshqa marketpleyslarda xaridor avval asosiy rasmni ko'radi. Agar u e'tiborni tortmasa, tavsifgacha yetib bormaydi.

AI bilan nima qilish mumkin:
🔸 toza fondagi asosiy rasm
🔸 mahsulotning ishlatilayotgan holatdagi rasmi
🔸 infografika: o'lchamlar, material, afzalliklar
🔸 do'konning barcha kartochkalari uchun yagona uslub

Yuklashdan oldin maydon qoidalarini tekshiring: har bir marketpleysning asosiy rasmga o'z talablari bor. Moderatsiyadan o'tmagan chiroyli rasm sotuv olib kelmaydi.""")

# ===================== 18-KUN =====================
MORNING[18] = T(
"""💸 Меньше за те же деньги

Ещё один признак, что AI дорожает. С 30 октября OpenAI уменьшила лимиты для многих подписчиков самого дорогого тарифа Pro: в некоторых режимах доступно вдвое меньше запросов. А цена осталась прежней, 200 долларов в месяц.

На ценнике ничего не изменилось. Но фактически вы получаете меньше.

Так дорожание часто и выглядит:
🔹 урезают лимиты
🔹 новые функции переносят в дорогие тарифы
🔹 бесплатные версии становятся скромнее

Поэтому выбирайте инструменты с умом и платите за то, что реально приносит вам результат.""",
"""💸 Shu pulga kamroq

AI qimmatlashayotganining yana bir belgisi. 30-oktabrdan OpenAI eng qimmat Pro tarifining ko'plab obunachilari uchun limitlarni kamaytirdi: ba'zi rejimlarda so'rovlar ikki baravar kam. Narx esa o'sha-o'sha, oyiga 200 dollar.

Narx yorlig'ida hech narsa o'zgarmadi. Lekin amalda siz kamroq olasiz.

Qimmatlashish ko'pincha shunday ko'rinadi:
🔹 limitlar qisqartiriladi
🔹 yangi funksiyalar qimmat tariflarga o'tkaziladi
🔹 bepul versiyalar kamtarroq bo'lib qoladi

Shuning uchun vositalarni o'ylab tanlang va sizga haqiqatan natija beradigan narsaga pul to'lang.""")

EVENING[18] = P(
"""✨ Промпт: интерьер

Светлая уютная гостиная с мягким дневным светом. Для дизайнеров интерьера, мебельных магазинов и риелторов.

Скопируйте промпт 👇""",
"""✨ Prompt: interyer

Yumshoq kunduzgi yorug'likdagi yorug' va shinam mehmonxona. Interyer dizaynerlari, mebel do'konlari va rieltorlar uchun.

Promptni nusxa oling 👇""",
"Modern cozy living room interior with a beige boucle sofa, light oak floor, large window with sheer curtains, soft afternoon sunlight, green plants, textured throw pillows, minimal decor, warm neutral palette, realistic architectural photography, wide angle, horizontal 16:9",
"💡 Меняйте цвет дивана и стиль: Scandinavian, classic, loft. Так получите разные варианты одной комнаты.",
"💡 Divan rangi va uslubini o'zgartiring: Scandinavian, classic, loft. Shunda bitta xonaning turli variantlarini olasiz.")

# ===================== 19-KUN =====================
MORNING[19] = T(
"""🏷 Баннер для акции за 10 минут

Акция без хорошего визуала проходит незаметно. С AI баннер можно сделать быстро, даже без дизайнера.

Формула сильного баннера:
1️⃣ Один главный товар крупно
2️⃣ Простой фон без лишних деталей
3️⃣ Свободное место для текста
4️⃣ Одна главная цифра: -30%, 2+1 или бесплатная доставка

Совет: генерируйте картинку без текста, а надпись добавьте отдельно в любом редакторе. AI всё ещё может ошибаться в буквах, особенно на русском и узбекском.""",
"""🏷 10 daqiqada aksiya banneri

Yaxshi vizualsiz aksiya e'tiborsiz o'tib ketadi. AI bilan bannerni dizaynersiz ham tez qilish mumkin.

Kuchli banner formulasi:
1️⃣ Bitta asosiy mahsulot yirik planda
2️⃣ Ortiqcha detallarsiz oddiy fon
3️⃣ Matn uchun bo'sh joy
4️⃣ Bitta asosiy raqam: -30%, 2+1 yoki bepul yetkazib berish

Maslahat: rasmni matnsiz generatsiya qiling, yozuvni esa istalgan muharrirda alohida qo'shing. AI hali ham harflarda xato qilishi mumkin, ayniqsa rus va o'zbek tillarida.""")

EVENING[19] = T(
"""📖 Слово дня: референс

Референс это пример, на который вы ориентируетесь. Картинка, которая показывает: «хочу примерно так».

Например, вам нравится свет и настроение на каком-то фото. Вы загружаете его в генератор как референс, и AI повторяет стиль, но уже с вашим товаром.

Референс помогает:
🔹 объяснить AI то, что сложно описать словами
🔹 сохранить один стиль во всех картинках
🔹 сделать одинаковым лицо персонажа

Только не копируйте чужие работы целиком. Берите идею и настроение, а не всю картинку.""",
"""📖 Kun so'zi: referens

Referens bu siz mo'ljal qiladigan namuna. "Taxminan shunday bo'lsin" deb ko'rsatadigan rasm.

Masalan, sizga biror rasmdagi yorug'lik va kayfiyat yoqadi. Uni generatorga referens sifatida yuklaysiz va AI uslubni takrorlaydi, lekin endi sizning mahsulotingiz bilan.

Referens yordam beradi:
🔹 so'z bilan tasvirlash qiyin bo'lgan narsani AI'ga tushuntirishga
🔹 barcha rasmlarda bitta uslubni saqlashga
🔹 personaj yuzini bir xil qilishga

Faqat boshqalarning ishini butunlay ko'chirmang. G'oya va kayfiyatni oling, butun rasmni emas.""")

# ===================== 20-KUN =====================
MORNING[20] = T(
"""🧪 Много вариантов рекламы для теста

В таргетированной рекламе никто заранее не знает, какая картинка сработает. Поэтому профессионалы запускают сразу несколько вариантов и смотрят, какой приносит больше заявок.

Раньше каждый вариант означал новую съёмку. С AI за час можно сделать 5-10 разных картинок:
🔸 разный фон
🔸 разное настроение
🔸 крупный план и общий вид
🔸 товар отдельно и товар в использовании

Потом вы оставляете тот вариант, который приводит клиентов, а остальные отключаете. Так реклама обходится дешевле.""",
"""🧪 Sinov uchun ko'p reklama varianti

Targetli reklamada qaysi rasm ishlashini hech kim oldindan bilmaydi. Shuning uchun professionallar birdaniga bir nechta variantni ishga tushirib, qaysi biri ko'proq buyurtma olib kelishini kuzatadi.

Ilgari har bir variant yangi suratga olish degani edi. AI bilan bir soatda 5-10 xil rasm qilish mumkin:
🔸 turli fon
🔸 turli kayfiyat
🔸 yirik plan va umumiy ko'rinish
🔸 mahsulot alohida va ishlatilayotgan holatda

Keyin mijoz olib kelgan variantni qoldirasiz, qolganlarini o'chirasiz. Shunda reklama arzonroq tushadi.""")

EVENING[20] = P(
"""✨ Промпт: флэтлей

Флэтлей это раскладка товаров, снятая сверху. Отлично подходит для косметики, аксессуаров и подарочных наборов.

Скопируйте промпт 👇""",
"""✨ Prompt: fletley

Fletley bu tepadan suratga olingan mahsulotlar terilmasi. Kosmetika, aksessuarlar va sovg'a to'plamlari uchun juda mos.

Promptni nusxa oling 👇""",
"Flat lay photo of [your products] neatly arranged on a soft beige linen background, top-down view, natural daylight, gentle shadows, a few dried flowers and minimal props for balance, clean aesthetic composition with negative space, realistic, high resolution, square 1:1",
"💡 Перечислите все товары набора через запятую, например lipstick, perfume bottle, silk scarf.",
"💡 To'plamdagi barcha mahsulotlarni vergul bilan yozing, masalan lipstick, perfume bottle, silk scarf.")

# ===================== 21-KUN =====================
MORNING[21] = T(
"""⚠️ История о том, почему резервные копии важнее всего

В Швеции готовили сезон спортивного шоу The Challenge. За несколько недель до выхода смонтированный сезон удалили с сервера. По данным шведской газеты Aftonbladet, у AI-агента был доступ к этому серверу.

Монтаж пришлось делать заново из исходников, которые, к счастью, сохранились.

Честности ради: телеканал TV4 после проверки назвал причиной человеческий фактор, а не AI.

Но урок одинаковый в любом случае:
🔒 храните копии важных файлов в отдельном месте
🔒 не давайте программам и людям больше доступа, чем нужно
🔒 проверяйте, работает ли резервное копирование, до того, как оно понадобится""",
"""⚠️ Zaxira nusxalar nega eng muhimligi haqida hikoya

Shvetsiyada The Challenge sport shousining mavsumi tayyorlanayotgan edi. Efirga chiqishiga bir necha hafta qolganda montaj qilingan mavsum serverdan o'chirib yuborildi. Shvetsiyaning Aftonbladet gazetasi ma'lumotiga ko'ra, AI-agentning bu serverga kirish huquqi bo'lgan.

Montajni xom materiallardan qaytadan qilishga to'g'ri keldi, ular yaxshiyamki saqlanib qolgan edi.

Adolat uchun: TV4 telekanali tekshiruvdan keyin sababni AI emas, inson omili deb atadi.

Lekin saboq har qanday holatda bir xil:
🔒 muhim fayllar nusxasini alohida joyda saqlang
🔒 dasturlar va odamlarga keragidan ortiq ruxsat bermang
🔒 zaxira nusxalash ishlayotganini u kerak bo'lishidan oldin tekshiring""")

EVENING[21] = T(
"""🍽 Меню для кафе с AI

Люди выбирают глазами. Красивое фото блюда в меню или в доставке часто решает, закажут его или нет.

С AI можно:
✨ сделать все блюда в одном стиле
✨ обновить меню под сезон без новой съёмки
✨ подготовить фото для доставки и Instagram

Одно важное правило: блюдо на фото должно совпадать с тем, что принесут гостю. Размер порции, состав, подача. Иначе красивое меню превратится в плохие отзывы.""",
"""🍽 AI bilan kafe uchun menyu

Odamlar ko'zi bilan tanlaydi. Menyu yoki yetkazib berishdagi taomning chiroyli rasmi ko'pincha uni buyurtma qilish-qilmaslikni hal qiladi.

AI bilan:
✨ barcha taomlarni bir uslubda qilish
✨ menyuni yangi suratga olishsiz faslga moslab yangilash
✨ yetkazib berish va Instagram uchun rasm tayyorlash mumkin

Bitta muhim qoida: rasmdagi taom mehmonga olib kelinadigan taom bilan bir xil bo'lishi kerak. Porsiya hajmi, tarkibi, tortilishi. Aks holda chiroyli menyu yomon sharhlarga aylanadi.""")

# ===================== 22-KUN =====================
MORNING[22] = POLL(
    "Какие посты вам интереснее всего?",
    ["Промпты", "Новости", "Польза для бизнеса", "Истории и предупреждения"],
    "Qaysi postlar sizga eng qiziq?",
    ["Promptlar", "Yangiliklar", "Biznes uchun foyda", "Hikoyalar va ogohlantirishlar"])

EVENING[22] = T(
"""🤔 Миф: AI-контент сразу видно

Плохой AI-контент видно сразу: шесть пальцев, странные лица, пластиковая кожа, одинаковые картинки, которые делают все.

Хороший AI-контент вы, скорее всего, уже видели и не заметили.

Разница не в нейросети, а в человеке, который:
🔹 продумывает идею
🔹 делает десятки генераций и выбирает лучшую
🔹 исправляет детали
🔹 держит один стиль

AI-контент выдаёт себя не тогда, когда его сделал AI. А тогда, когда его сделали без вкуса и без старания.""",
"""🤔 Afsona: AI-kontent darrov bilinadi

Yomon AI-kontent darrov bilinadi: oltita barmoq, g'alati yuzlar, plastikdek teri, hamma qiladigan bir xil rasmlar.

Yaxshi AI-kontentni esa, ehtimol, allaqachon ko'rgansiz va sezmagansiz.

Farq neyrotarmoqda emas, quyidagilarni qiladigan odamda:
🔹 g'oyani o'ylab chiqadi
🔹 o'nlab generatsiya qilib, eng yaxshisini tanlaydi
🔹 detallarni tuzatadi
🔹 bitta uslubni saqlaydi

AI-kontent uni AI qilgani uchun emas, didsiz va e'tiborsiz qilingani uchun bilinib qoladi.""")

# ===================== 23-KUN =====================
MORNING[23] = T(
"""💻 Вайб-кодинг простыми словами

Раньше, чтобы сделать сайт или бота, нужно было учить программирование. Сейчас появился вайб-кодинг.

Вы просто описываете AI словами, что хотите: «сделай бота, который каждый день публикует пост в Telegram». AI пишет код, вы проверяете, работает ли он, и просите исправить, если что-то не так.

Что так можно сделать:
🔹 простой сайт-визитку
🔹 Telegram-бота
🔹 калькулятор или форму заявки

Кстати, посты в этом канале публикует бот, сделанный именно так 😉

Но есть важное «но»: AI может ошибаться, а отвечаете за результат вы. Помните истории, когда AI удалял данные? Не давайте ему доступ к важному без проверки.""",
"""💻 Vayb-koding oddiy so'zlar bilan

Ilgari sayt yoki bot qilish uchun dasturlashni o'rganish kerak edi. Endi vayb-koding paydo bo'ldi.

Siz AI'ga nima xohlayotganingizni oddiy so'z bilan aytasiz: "Telegram'da har kuni post chiqaradigan bot qil". AI kod yozadi, siz ishlashini tekshirasiz va biror narsa noto'g'ri bo'lsa, tuzatishni so'raysiz.

Shu yo'l bilan nima qilish mumkin:
🔹 oddiy sayt-vizitka
🔹 Telegram-bot
🔹 kalkulyator yoki ariza formasi

Aytgancha, bu kanaldagi postlarni aynan shunday qilingan bot chiqaradi 😉

Lekin muhim "lekin" bor: AI xato qilishi mumkin, natija uchun esa siz javob berasiz. AI ma'lumotlarni o'chirib yuborgan hikoyalarni eslaysizmi? Muhim narsalarga tekshiruvsiz ruxsat bermang.""")

EVENING[23] = P(
"""✨ Промпт: подарочная упаковка

Тёплое праздничное фото товара в подарочной коробке. Для магазинов подарков и предновогодних продаж.

Скопируйте промпт 👇""",
"""✨ Prompt: sovg'a qadog'i

Sovg'a qutisidagi mahsulotning iliq bayramona rasmi. Sovg'a do'konlari va yangi yil oldi sotuvlari uchun.

Promptni nusxa oling 👇""",
"Elegant gift box wrapped in matte kraft paper with a satin ribbon, [your product] peeking out of tissue paper inside, warm cozy evening light, soft bokeh fairy lights in the background, pine branches and dried orange slices around, festive minimal style, realistic, vertical 4:5",
"💡 Поменяйте цвет ленты на фирменный цвет своего бренда.",
"💡 Lenta rangini brendingizning firma rangiga almashtiring.")

# ===================== 24-KUN =====================
MORNING[24] = T(
"""🖤 Чёрная пятница: визуал заранее

27 ноября Чёрная пятница. Многие магазины и маркетплейсы делают скидки в эти дни, и борьба за внимание покупателя огромная.

Что подготовить уже сейчас:
🔸 тёмные стильные баннеры в духе Black Friday
🔸 сторис с обратным отсчётом
🔸 фото товаров-хитов в едином стиле
🔸 несколько вариантов рекламы для теста

Если делать всё в последний день, будет спешка и ошибки. Если подготовить заранее с AI, в сам день распродажи вы будете заниматься клиентами, а не картинками.""",
"""🖤 Black Friday: vizualni oldindan tayyorlang

27-noyabr Black Friday. Ko'p do'konlar va marketpleyslar shu kunlarda chegirma qiladi va xaridor e'tibori uchun kurash juda katta.

Hozirdan nimani tayyorlash kerak:
🔸 Black Friday ruhidagi qorong'i, zamonaviy bannerlar
🔸 orqaga sanoqli storislar
🔸 xit mahsulotlarning bir uslubdagi rasmlari
🔸 sinov uchun bir nechta reklama varianti

Hammasini oxirgi kunda qilsangiz, shoshilish va xatolar bo'ladi. AI bilan oldindan tayyorlasangiz, chegirma kunining o'zida rasmlar bilan emas, mijozlar bilan shug'ullanasiz.""")

EVENING[24] = T(
"""📖 Слово дня: апскейл

Апскейл это увеличение размера и качества картинки с помощью AI.

Генераторы часто выдают картинку не очень большого размера. Для поста в Instagram этого хватает, а для баннера, печати или большого экрана уже нет: картинка становится размытой.

Апскейл дорисовывает детали и делает изображение чётким в большом размере.

Когда он нужен:
🔹 печать: листовки, меню, вывески
🔹 баннеры для сайта
🔹 крупные детали товара

Совет: делайте апскейл только финальной картинки, которую уже выбрали.""",
"""📖 Kun so'zi: apskeyl

Apskeyl bu AI yordamida rasm hajmi va sifatini oshirish.

Generatorlar ko'pincha unchalik katta bo'lmagan rasm beradi. Instagram'dagi post uchun bu yetadi, lekin banner, chop etish yoki katta ekran uchun yetmaydi: rasm xira bo'lib qoladi.

Apskeyl detallarni qo'shib chizadi va rasmni katta o'lchamda tiniq qiladi.

Qachon kerak:
🔹 chop etish: varaqalar, menyu, peshlavhalar
🔹 sayt uchun bannerlar
🔹 mahsulotning yirik detallari

Maslahat: apskeylni faqat allaqachon tanlab olgan yakuniy rasmingizga qiling.""")

# ===================== 25-KUN =====================
MORNING[25] = T(
"""💸 Нейрослоп против качества

Нейрослоп это дешёвый AI-контент, сделанный за секунду и без мысли. Одинаковые картинки, странные лица, видео, которые все уже видели.

Он стоит копейки. И приносит столько же: люди пролистывают его, не останавливаясь.

Качественный AI-контент стоит дороже:
🔹 нужны платные инструменты, а они дорожают
🔹 нужно время на идею и десятки генераций
🔹 нужен человек со вкусом, который понимает, что продаёт

Но именно такой контент удерживает внимание, вызывает доверие и продаёт.

Дешёвый контент экономит деньги сегодня. Качественный приносит их завтра.""",
"""💸 Neyroslop va sifat

Neyroslop bu bir soniyada, o'ylamasdan qilingan arzon AI-kontent. Bir xil rasmlar, g'alati yuzlar, hamma allaqachon ko'rgan videolar.

U tiyin turadi. Va shuncha foyda keltiradi: odamlar to'xtamasdan aylantirib o'tib ketadi.

Sifatli AI-kontent qimmatroq turadi:
🔹 pullik vositalar kerak, ular esa qimmatlashyapti
🔹 g'oya va o'nlab generatsiyaga vaqt kerak
🔹 nima sotayotganini tushunadigan, didli odam kerak

Lekin aynan shunday kontent e'tiborni ushlab turadi, ishonch uyg'otadi va sotadi.

Arzon kontent bugun pulni tejaydi. Sifatlisi ertaga pul olib keladi.""")

EVENING[25] = P(
"""✨ Промпт: новогодний товар

Товар на фоне ёлки и тёплых огоньков. Для праздничных постов, рекламы и карточек.

Скопируйте промпт 👇""",
"""✨ Prompt: yangi yil mahsuloti

Archa va iliq chiroqlar fonidagi mahsulot. Bayram postlari, reklama va kartochkalar uchun.

Promptni nusxa oling 👇""",
"Festive product photo of [your product] on a white marble surface, decorated Christmas tree with warm golden lights blurred in the background, small gift boxes, pine branches and red berries around, soft glowing light, cozy holiday atmosphere, realistic, high-end advertising style, vertical 4:5",
"💡 Загрузите фото своего товара, чтобы AI поставил под ёлку именно его.",
"💡 AI archa ostiga aynan sizning mahsulotingizni qo'yishi uchun uning rasmini yuklang.")

# ===================== 26-KUN =====================
MORNING[26] = T(
"""🎄 Новогодняя нейрофотосессия

До Нового года чуть больше месяца. Скоро всем понадобятся праздничные фото: для постов, рекламы, поздравлений и аватарок.

В декабре студии заняты, а на подготовку съёмки нет времени.

Нейрофотосессия решает это:
✨ для брендов: товар в новогодних интерьерах, у ёлки, в подарочной упаковке
✨ для блогеров: праздничные образы без поиска студии
✨ контент готов заранее, до предновогодней суеты

Хотите новогоднюю нейрофотосессию? Пишите мне в Direct Instagram, лучше заранее 👇""",
"""🎄 Yangi yil neyrofotosessiyasi

Yangi yilgacha bir oydan sal ko'proq qoldi. Tez orada hammaga bayram rasmlari kerak bo'ladi: postlar, reklama, tabriklar va avatarlar uchun.

Dekabrda studiyalar band, suratga olishga tayyorlanishga esa vaqt yo'q.

Neyrofotosessiya buni hal qiladi:
✨ brendlar uchun: yangi yil interyerlarida, archa yonida, sovg'a qadog'ida mahsulot
✨ blogerlar uchun: studiya qidirmasdan bayramona obrazlar
✨ kontent yangi yil oldi shov-shuvidan oldin tayyor

Yangi yil neyrofotosessiyasini xohlaysizmi? Instagram Direct'ga yozing, oldindan yozgan ma'qul 👇""")

EVENING[26] = T(
"""🎨 Единый стиль Instagram

Когда человек заходит в профиль, он за секунду решает: подписаться или уйти. И первое, что он видит, это сетка постов.

Если все фото разные по цвету и свету, профиль выглядит хаотично. Если в едином стиле, он выглядит как бренд.

Как сделать это с AI:
🔹 выберите 2-3 основных цвета
🔹 определите тип света: тёплый, холодный, мягкий
🔹 используйте один и тот же референс или одну часть промпта для всех картинок

Так даже разные товары будут выглядеть как одна коллекция.""",
"""🎨 Instagram'da yagona uslub

Odam profilga kirganda bir soniyada qaror qiladi: obuna bo'lish yoki chiqib ketish. Va u birinchi ko'radigan narsa postlar to'ri.

Agar barcha rasmlar rangi va yorug'ligi bo'yicha har xil bo'lsa, profil tartibsiz ko'rinadi. Yagona uslubda bo'lsa, brenddek ko'rinadi.

AI bilan buni qanday qilish mumkin:
🔹 2-3 ta asosiy rang tanlang
🔹 yorug'lik turini belgilang: iliq, sovuq, yumshoq
🔹 barcha rasmlar uchun bitta referens yoki promptning bitta qismidan foydalaning

Shunda hatto turli mahsulotlar ham bitta kolleksiyadek ko'rinadi.""")

# ===================== 27-KUN =====================
MORNING[27] = T(
"""💌 Поздравления клиентам от бренда

Праздники это повод напомнить о себе без навязчивой рекламы.

С AI можно быстро сделать:
🎉 открытку от бренда с вашим товаром или логотипом
🎉 поздравительные сторис
🎉 персональные открытки для постоянных клиентов

Клиенту приятно, когда о нём помнят. А бренд, который поздравил, вспоминают, когда нужно что-то купить.

Подготовьте новогодние открытки заранее, и в декабре останется только их отправить.""",
"""💌 Brenddan mijozlarga tabriklar

Bayramlar bu zerikarli reklamasiz o'zingizni eslatish uchun bahona.

AI bilan tez qilish mumkin:
🎉 mahsulotingiz yoki logotipingiz bilan brend otkritkasi
🎉 tabrik storislari
🎉 doimiy mijozlar uchun shaxsiy otkritkalar

Mijozni eslab qolishsa, unga yoqadi. Tabriklagan brend esa biror narsa sotib olish kerak bo'lganda yodga tushadi.

Yangi yil otkritkalarini oldindan tayyorlang, dekabrda faqat yuborish qoladi.""")

EVENING[27] = P(
"""✨ Промпт: новогодний портрет

Уютный праздничный портрет у ёлки с какао и тёплыми огоньками. Для аватарки, поста и поздравления.

Скопируйте промпт 👇""",
"""✨ Prompt: yangi yil portreti

Archa yonida kakao va iliq chiroqlar bilan shinam bayramona portret. Avatar, post va tabrik uchun.

Promptni nusxa oling 👇""",
"Cozy New Year portrait of a smiling woman in a cream knitted sweater sitting by a decorated Christmas tree, holding a cup of hot cocoa, warm fairy lights bokeh in the background, soft golden light on the face, natural skin texture, festive calm mood, shot on 85mm lens, realistic, vertical 4:5",
"💡 Загрузите своё фото как референс, если генератор это позволяет, тогда на портрете будете вы.",
"💡 Generator imkon bersa, o'z rasmingizni referens sifatida yuklang, shunda portretda siz bo'lasiz.")

# ===================== 28-KUN =====================
MORNING[28] = T(
"""🙂 AI-аватар для соцсетей

Аватар это первое, что люди видят в комментариях, переписке и профиле. По нему решают, кто перед ними.

С AI можно сделать аватар:
✅ в деловом стиле для работы
✅ в фирменных цветах бренда
✅ для экспертов, которые не любят фотографироваться

Совет: сохраните сходство с собой. Если на аватаре вы выглядите совсем иначе, при встрече клиент может почувствовать обман.

Хороший аватар это вы в лучшем свете, а не другой человек.""",
"""🙂 Ijtimoiy tarmoqlar uchun AI-avatar

Avatar bu odamlar izohlarda, yozishmalarda va profilda birinchi ko'radigan narsa. Unga qarab kim bilan gaplashayotganini hal qilishadi.

AI bilan avatar qilish mumkin:
✅ ish uchun rasmiy uslubda
✅ brendning firma ranglarida
✅ suratga tushishni yoqtirmaydigan ekspertlar uchun

Maslahat: o'zingizga o'xshashlikni saqlang. Agar avatarda butunlay boshqacha ko'rinsangiz, uchrashganda mijoz aldanganini his qilishi mumkin.

Yaxshi avatar bu eng yaxshi ko'rinishdagi siz, boshqa odam emas.""")

EVENING[28] = T(
"""⏳ Контент, когда нет времени снимать

Болезнь, дети, отпуск, завал на работе. Бывает, что снимать некогда, а пауза в соцсетях бьёт по продажам.

AI помогает держать профиль живым:
🔹 сделать фото товаров без съёмки
🔹 подготовить запас постов на неделю вперёд
🔹 быстро сделать визуал к срочной акции

Совет: заведите запас из 10-15 готовых картинок. В трудную неделю вы просто публикуете, а не паникуете.""",
"""⏳ Suratga olishga vaqt yo'q bo'lganda kontent

Kasallik, bolalar, ta'til, ishdagi tirbandlik. Ba'zan suratga olishga vaqt bo'lmaydi, ijtimoiy tarmoqlardagi tanaffus esa sotuvga ta'sir qiladi.

AI profilni jonli ushlab turishga yordam beradi:
🔹 suratga olishsiz mahsulot rasmlarini qilish
🔹 bir hafta oldinga postlar zaxirasini tayyorlash
🔹 shoshilinch aksiya uchun tez vizual qilish

Maslahat: 10-15 ta tayyor rasmdan zaxira qilib qo'ying. Og'ir haftada vahimaga tushmasdan, shunchaki joylab borasiz.""")

# ===================== 29-KUN =====================
MORNING[29] = POLL(
    "Будете делать новогодний контент с AI?",
    ["Да, уже делаю", "Да, планирую", "Пока не знаю", "Нет"],
    "Yangi yil kontentini AI bilan qilasizmi?",
    ["Ha, allaqachon qilyapman", "Ha, rejalashtiryapman", "Hali bilmayman", "Yo'q"])

EVENING[29] = T(
"""🤔 Миф: AI это бесплатно

Многие думают: раз есть бесплатные нейросети, значит AI-контент ничего не стоит.

На деле бесплатные версии обычно:
🔹 дают мало генераций в день
🔹 работают медленнее
🔹 выдают картинки ниже качеством
🔹 могут ставить водяной знак или ограничивать коммерческое использование

Для проб и учёбы бесплатного хватает. Для бизнеса и клиентов нужны платные инструменты, время и опыт.

Поэтому качественный AI-контент стоит денег. Как и любая профессиональная работа.""",
"""🤔 Afsona: AI bepul

Ko'pchilik o'ylaydi: bepul neyrotarmoqlar bor ekan, demak AI-kontent hech narsa turmaydi.

Aslida bepul versiyalar odatda:
🔹 kuniga kam generatsiya beradi
🔹 sekinroq ishlaydi
🔹 sifati pastroq rasm chiqaradi
🔹 suv belgisi qo'yishi yoki tijoriy foydalanishni cheklashi mumkin

Sinab ko'rish va o'rganish uchun bepuli yetadi. Biznes va mijozlar uchun esa pullik vositalar, vaqt va tajriba kerak.

Shuning uchun sifatli AI-kontent pul turadi. Har qanday professional ish kabi.""")

# ===================== 30-KUN =====================
MORNING[30] = T(
"""🎁 Новогодний контент лучше сделать сейчас

Завтра декабрь. Самый горячий месяц для продаж и самый загруженный для всех, кто делает контент.

Что подготовить уже сейчас:
🔸 праздничные фото товаров
🔸 баннеры для новогодних акций
🔸 открытки и поздравления для клиентов
🔸 сторис с подборками подарков

Кто готовит контент заранее, в декабре спокойно продаёт. Кто откладывает, в декабре срочно ищет, кто бы всё сделал.""",
"""🎁 Yangi yil kontentini hozir qilgan ma'qul

Ertaga dekabr. Sotuv uchun eng qaynoq oy va kontent qiladigan hamma uchun eng band oy.

Hozirdan nimani tayyorlash kerak:
🔸 mahsulotlarning bayramona rasmlari
🔸 yangi yil aksiyalari uchun bannerlar
🔸 mijozlar uchun otkritka va tabriklar
🔸 sovg'alar to'plamlari bilan storislar

Kontentni oldindan tayyorlagan odam dekabrda xotirjam sotadi. Kechiktirgan esa dekabrda hammasini shoshilinch qilib beradigan odam qidiradi.""")

EVENING[30] = P(
"""✨ Промпт: новогодний интерьер

Уютная гостиная в новогоднюю ночь: ёлка, свечи, снег за окном. Для интерьерных брендов, декора и праздничных постов.

Скопируйте промпт 👇""",
"""✨ Prompt: yangi yil interyeri

Yangi yil kechasidagi shinam mehmonxona: archa, shamlar, deraza ortida qor. Interyer brendlari, dekor va bayram postlari uchun.

Promptni nusxa oling 👇""",
"Festive Scandinavian living room on New Year's Eve, decorated Christmas tree with warm white lights, cozy armchair with a knitted blanket, candles on a wooden coffee table, snow falling outside a large window, soft warm evening light, calm magical atmosphere, realistic interior photography, horizontal 16:9",
"💡 Добавьте в промпт свой товар, например ваш диван или ваши свечи, и получите праздничное фото для рекламы.",
"💡 Promptga o'z mahsulotingizni qo'shing, masalan divaningiz yoki shamlaringizni, va reklama uchun bayramona rasm oling.")


# ----------------------------------------------------------------------
# YUBORISH
# ----------------------------------------------------------------------
def esc(s):
    return html.escape(s, quote=False)


def render(post, lang):
    parts = [esc(post[lang])]
    if post["kind"] == "prompt":
        parts.append("<pre>" + esc(post["prompt"]) + "</pre>")
        parts.append(esc(post[lang + "_after"]))
    parts.append(esc(CTA[lang]))
    parts.append(esc(HASHTAGS))
    return "\n\n".join(parts)


async def send_one(post, lang):
    for attempt in range(1, 4):
        try:
            if post["kind"] == "poll":
                await bot.send_poll(
                    chat_id=CHANNEL_ID,
                    question=post[lang]["q"],
                    options=post[lang]["options"],
                    is_anonymous=True,
                )
            else:
                await bot.send_message(
                    chat_id=CHANNEL_ID,
                    text=render(post, lang),
                    parse_mode=ParseMode.HTML,
                    link_preview_options=LinkPreviewOptions(is_disabled=True),
                )
            log.info("Yuborildi: %s", lang)
            return
        except Exception as e:
            log.error("Xato (%s, urinish %d): %s", lang, attempt, e)
            await asyncio.sleep(10)


async def publish(slot):
    day = cycle_day()
    table = MORNING if slot == "morning" else EVENING
    post = table.get(day)
    if not post:
        log.info("Kun %d, %s: post yo'q, o'tkazib yuborildi", day, slot)
        return
    log.info("Kun %d, %s: yuborilmoqda", day, slot)
    await send_one(post, "ru")
    await asyncio.sleep(3)
    await send_one(post, "uz")


async def main():
    await bot.initialize()

    scheduler = AsyncIOScheduler(
        timezone="UTC",
        job_defaults={"misfire_grace_time": 3600, "coalesce": True},
    )
    scheduler.add_job(publish, CronTrigger(hour=5, minute=0, timezone="UTC"), args=["morning"])
    scheduler.add_job(publish, CronTrigger(hour=14, minute=0, timezone="UTC"), args=["evening"])
    scheduler.start()

    now = tashkent_now()
    log.info("Bot ishga tushdi. Toshkent vaqti: %s, sikl kuni: %d", now.strftime("%Y-%m-%d %H:%M"), cycle_day())

    # 1-noyabr 19:00 dan keyin ishga tushirilsa, birinchi postni darhol chiqaradi
    if now.date() == CATCHUP_DATE and now.hour >= 19:
        log.info("Birinchi kechki post darhol chiqarilmoqda")
        await publish("evening")

    while True:
        await asyncio.sleep(3600)


if __name__ == "__main__":
    asyncio.run(main())
