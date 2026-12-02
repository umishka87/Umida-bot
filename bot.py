"""
@AiContentCreatorUZ bot v8.0 (dekabr 2026)

- Kuniga 2 marta: 10:00 va 19:00 (Toshkent) = 05:00 va 14:00 UTC
- Har safar avval rus tilidagi post, keyin o'zbek tilidagi post
- Faqat matn, rasmsiz
- Promptlar <pre> ichida (Telegram'da "Nusxa olish" tugmasi)
- So'rovnomalar haqiqiy Telegram so'rovnomasi sifatida
- Kun sanadan hisoblanadi: 1-dekabr = 1-kun.
- Postlar 2-dekabr 10:00 dan 30-dekabr 19:00 gacha.
- 31-dekabr va undan keyin bot HECH NARSA chiqarmaydi (takrorlamaydi).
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

START_DATE = datetime.date(2026, 12, 1)   # 1-kun = 1-dekabr
TZ_OFFSET = datetime.timedelta(hours=5)   # Toshkent = UTC+5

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


def day_number(d=None):
    d = d or tashkent_now().date()
    return (d - START_DATE).days + 1   # siklsiz: takrorlanmaydi


def T(ru, uz):
    return {"kind": "text", "ru": ru, "uz": uz}


def P(ru, uz, prompt, ru_after, uz_after):
    return {"kind": "prompt", "ru": ru, "uz": uz, "prompt": prompt,
            "ru_after": ru_after, "uz_after": uz_after}


def POLL(ru_q, ru_opts, uz_q, uz_opts):
    return {"kind": "poll",
            "ru": {"q": ru_q, "options": ru_opts},
            "uz": {"q": uz_q, "options": uz_opts}}


MORNING = {}   # 10:00
EVENING = {}   # 19:00

DM_RU = "Хотите так же? Пишите мне в Direct Instagram 👇"
DM_UZ = "Sizga ham shunday kerakmi? Instagram Direct'ga yozing 👇"

# ===================== 2-DEKABR (Ср) =====================
MORNING[2] = T(
"""📰 Instagram режет охваты AI-профилям без метки

С конца августа Instagram ввёл новое правило. Если главный герой профиля это человек, созданный AI, у аккаунта должна стоять метка «AI-generated profile». Без неё профиль хуже попадает в рекомендации.

Важно понять:
🔹 правило касается профилей, где сам «человек» придуман AI
🔹 если вы просто делаете контент с помощью AI для своего бренда, метка на весь профиль не нужна
🔹 тем, кто поставил метку честно, охваты не режут

Вывод: AI-контент не запрещён. Запрещено выдавать придуманного человека за настоящего. Честность теперь влияет на охваты.""",
"""📰 Instagram belgisiz AI-profillarning qamrovini kesmoqda

Avgust oxiridan Instagram yangi qoida kiritdi. Agar profilning asosiy qahramoni AI yaratgan odam bo'lsa, akkauntda "AI-generated profile" belgisi turishi kerak. Belgisiz profil tavsiyalarga yomonroq tushadi.

Tushunish muhim:
🔹 qoida "odam"ning o'zi AI tomonidan o'ylab topilgan profillarga tegishli
🔹 agar brendingiz uchun AI yordamida kontent qilsangiz, butun profilga belgi shart emas
🔹 belgini halol qo'yganlarning qamrovi kesilmaydi

Xulosa: AI-kontent taqiqlanmagan. O'ylab topilgan odamni haqiqiy deb ko'rsatish taqiqlangan. Endi halollik qamrovga ta'sir qiladi.""")

EVENING[2] = P(
"""✨ Промпт: зимний портрет

Снег, тёплый шарф, мягкий свет. Красивая зимняя аватарка или пост без выезда на природу.

Скопируйте промпт 👇""",
"""✨ Prompt: qishki portret

Qor, iliq sharf, yumshoq yorug'lik. Tabiatga chiqmasdan chiroyli qishki avatar yoki post.

Promptni nusxa oling 👇""",
"Winter portrait of a young woman outdoors, gentle snowfall, cream knitted scarf and beige wool coat, soft overcast daylight, snowflakes on her hair, warm natural smile, blurred snowy trees in the background, realistic skin texture, shot on 85mm lens, cinematic soft tones, vertical 4:5",
"💡 Загрузите своё фото как референс, если генератор это позволяет, тогда на портрете будете вы.",
"💡 Generator imkon bersa, o'z rasmingizni referens sifatida yuklang, shunda portretda siz bo'lasiz.")

# ===================== 3-DEKABR (Чт) =====================
MORNING[3] = T(
"""📸 Новогодняя нейрофотосессия: почему заказывать сейчас

В декабре всем нужны праздничные фото: для постов, поздравлений, аватарок и рекламы. Студии забиты, фотографы расписаны, а времени на подготовку нет.

Нейрофотосессия решает это:
✨ нужны только несколько ваших фото
✨ любые образы: у ёлки, в зимнем лесу, в уютной гостиной
✨ без студии, без костюмов, без поездок
✨ готовый праздничный контент на весь декабрь и январь

Чем раньше закажете, тем больше успеете опубликовать до праздников.

""" + DM_RU,
"""📸 Yangi yil neyrofotosessiyasi: nega hozir buyurtma qilish kerak

Dekabrda hammaga bayram rasmlari kerak: postlar, tabriklar, avatarlar va reklama uchun. Studiyalar band, fotograflarning vaqti yo'q, tayyorlanishga esa vaqt yetmaydi.

Neyrofotosessiya buni hal qiladi:
✨ faqat bir nechta rasmingiz kerak
✨ istalgan obraz: archa yonida, qishki o'rmonda, shinam mehmonxonada
✨ studiyasiz, kostyumsiz, safarsiz
✨ butun dekabr va yanvar uchun tayyor bayram kontenti

Qanchalik erta buyurtma qilsangiz, bayramgacha shuncha ko'p joylashga ulgurasiz.

""" + DM_UZ)

EVENING[3] = T(
"""⏳ Отсчёт до Нового года в сторис

Простая идея, которая каждый день возвращает людей в ваш профиль.

Как сделать:
🔹 с AI заранее сделайте 10-14 праздничных картинок в одном стиле
🔹 на каждой крупная цифра: сколько дней до Нового года
🔹 добавьте к каждой маленький повод: совет, скидку дня, подарок, вопрос

Люди начинают ждать следующую сторис. А вы один раз готовите картинки и потом просто публикуете.

Совет: цифры и текст добавляйте в Canva или CapCut, а не в генераторе. Так не будет ошибок в буквах.""",
"""⏳ Storislarda Yangi yilgacha orqaga sanoq

Odamlarni har kuni profilingizga qaytaradigan oddiy g'oya.

Qanday qilish kerak:
🔹 AI bilan oldindan bir uslubdagi 10-14 ta bayram rasmini tayyorlang
🔹 har birida katta raqam: Yangi yilgacha necha kun qoldi
🔹 har biriga kichik sabab qo'shing: maslahat, kun chegirmasi, sovg'a, savol

Odamlar keyingi storisni kuta boshlaydi. Siz esa rasmlarni bir marta tayyorlaysiz va keyin shunchaki joylab borasiz.

Maslahat: raqam va matnni generatorda emas, Canva yoki CapCut'da qo'shing. Shunda harflarda xato bo'lmaydi.""")

# ===================== 4-DEKABR (Пт) =====================
MORNING[4] = T(
"""💍 Love story на свадьбу с помощью AI

На свадьбах часто показывают Love story: короткий фильм о паре. Раньше для этого нужна была отдельная съёмка.

Теперь его можно сделать из старых фото:
✨ детские фото жениха и невесты оживают
✨ на экране они «растут» и становятся взрослыми
✨ история приводит к их встрече и свадьбе
✨ можно показать, как взрослые жених и невеста обнимают себя в детстве

Гости плачут, родители вспоминают, пара получает фильм, который останется на всю жизнь.

Свадьба скоро? """ + DM_RU,
"""💍 AI yordamida to'y uchun Love story

To'ylarda ko'pincha Love story ko'rsatiladi: juftlik haqida qisqa film. Ilgari buning uchun alohida suratga olish kerak edi.

Endi uni eski rasmlardan qilish mumkin:
✨ kuyov va kelinning bolalikdagi rasmlari jonlanadi
✨ ekranda ular "o'sib" katta bo'ladi
✨ hikoya ularning uchrashuvi va to'yiga olib keladi
✨ katta bo'lgan kuyov va kelin bolalikdagi o'zini quchoqlashini ko'rsatish mumkin

Mehmonlar yig'laydi, ota-onalar eslaydi, juftlik bir umrga qoladigan filmga ega bo'ladi.

To'y yaqinmi? """ + DM_UZ)

EVENING[4] = P(
"""✨ Промпт: товар у ёлки

Ваш товар на фоне праздничной ёлки и тёплых огоньков. Для постов, рекламы и карточек на маркетплейсе.

Скопируйте промпт 👇""",
"""✨ Prompt: archa yonidagi mahsulot

Bayram archasi va iliq chiroqlar fonidagi mahsulotingiz. Postlar, reklama va marketpleys kartochkalari uchun.

Promptni nusxa oling 👇""",
"Festive product photo of [your product] standing on a wooden surface next to a decorated Christmas tree, warm golden fairy lights softly blurred in the background, small wrapped gifts and pine branches around, cozy holiday atmosphere, soft warm light, sharp focus on the product, realistic, high-end advertising style, vertical 4:5",
"💡 Вместо [your product] напишите свой товар на английском и, если можно, загрузите его фото.",
"💡 [your product] o'rniga mahsulotingizni inglizcha yozing va imkon bo'lsa, rasmini yuklang.")

# ===================== 5-DEKABR (Сб) =====================
MORNING[5] = T(
"""⚠️ Мошенникам хватает 3 секунд вашего голоса

Перед праздниками мошенники активнее всего. Новая схема: AI копирует голос близкого человека и звонит с просьбой срочно перевести деньги.

Факты:
🔹 по тестам компании McAfee, 3 секунд записи хватает, чтобы сделать похожую копию голоса
🔹 голос берут из видео в соцсетях и голосовых сообщений
🔹 в опросе McAfee 70% людей не смогли отличить копию от настоящего голоса

Если «родственник» звонит в панике и просит деньги:
❗ положите трубку и перезвоните ему сами на знакомый номер
❗ задайте вопрос, ответ на который знает только он

Перешлите этот пост родителям. Им такие звонки делают чаще всего.""",
"""⚠️ Firibgarlarga ovozingizning 3 soniyasi yetadi

Bayramlar oldidan firibgarlar eng faol bo'ladi. Yangi sxema: AI yaqin odamning ovozini nusxalaydi va zudlik bilan pul o'tkazishni so'rab qo'ng'iroq qiladi.

Faktlar:
🔹 McAfee kompaniyasi testlariga ko'ra, ovozning o'xshash nusxasini qilish uchun 3 soniyalik yozuv yetadi
🔹 ovozni ijtimoiy tarmoqlardagi videolar va ovozli xabarlardan olishadi
🔹 McAfee so'rovida odamlarning 70% nusxani haqiqiy ovozdan ajrata olmagan

Agar "qarindosh" vahima bilan qo'ng'iroq qilib, pul so'rasa:
❗ go'shakni qo'ying va unga o'zingiz tanish raqamga qayta qo'ng'iroq qiling
❗ javobini faqat u biladigan savol bering

Bu postni ota-onangizga yuboring. Bunday qo'ng'iroqlar ko'pincha ularga qilinadi.""")

EVENING[5] = T(
"""🤔 Зачем вам контент в декабре?

Декабрь самый шумный месяц в соцсетях. Все публикуют ёлки, огоньки и поздравления. И всё это сливается в одно.

Прежде чем делать новогодний пост, ответьте себе:
👀 хочу просто напомнить о себе? Тогда хватит красивой праздничной картинки
💰 хочу продать? Тогда в посте должен быть товар, подарок или предложение
➕ хочу новых подписчиков? Тогда нужно что-то своё, чего нет у других

Красивая ёлка ничего не продаёт. Продаёт понятное предложение в красивой подаче.""",
"""🤔 Dekabrda kontent sizga nima uchun kerak?

Dekabr ijtimoiy tarmoqlardagi eng shovqinli oy. Hamma archa, chiroqlar va tabriklarni joylaydi. Va bularning hammasi bir xil bo'lib ketadi.

Yangi yil postini qilishdan oldin o'zingizga javob bering:
👀 shunchaki o'zimni eslatmoqchimanmi? Unda chiroyli bayram rasmi yetadi
💰 sotmoqchimanmi? Unda postda mahsulot, sovg'a yoki taklif bo'lishi kerak
➕ yangi obunachilar kerakmi? Unda boshqalarda yo'q, o'zingizga xos narsa kerak

Chiroyli archa hech narsa sotmaydi. Chiroyli taqdim etilgan tushunarli taklif sotadi.""")

# ===================== 6-DEKABR (Вс) =====================
MORNING[6] = POLL(
    "Заказали бы себе новогоднюю нейрофотосессию?",
    ["Да, хочу", "Да, но для бизнеса", "Пока сомневаюсь", "Нет"],
    "O'zingizga Yangi yil neyrofotosessiyasini buyurtma qilarmidingiz?",
    ["Ha, xohlayman", "Ha, lekin biznes uchun", "Hali ikkilanyapman", "Yo'q"])

EVENING[6] = T(
"""🤔 Миф: на нейрофото я буду на себя не похожа

Так бывает, если делать нейрофото в бесплатном приложении за минуту. Получается красивая, но чужая девушка.

Профессиональная нейрофотосессия работает иначе:
🔹 используются несколько ваших фото с разных ракурсов
🔹 проверяется каждая деталь: черты лица, форма носа, улыбка
🔹 неудачные варианты отбрасываются, остаются только похожие

Цель не сделать вас другим человеком. Цель показать вас в лучшем свете, в тех образах и местах, где вы ещё не были.""",
"""🤔 Afsona: neyrofotoda men o'zimga o'xshamayman

Agar neyrofotoni bepul ilovada bir daqiqada qilsangiz, shunday bo'ladi. Chiroyli, lekin begona qiz chiqadi.

Professional neyrofotosessiya boshqacha ishlaydi:
🔹 turli burchakdan olingan bir nechta rasmingiz ishlatiladi
🔹 har bir detal tekshiriladi: yuz chiziqlari, burun shakli, tabassum
🔹 muvaffaqiyatsiz variantlar tashlab yuboriladi, faqat o'xshashlari qoladi

Maqsad sizni boshqa odamga aylantirish emas. Maqsad sizni eng yaxshi ko'rinishda, hali bormagan obraz va joylarda ko'rsatish.""")

# ===================== 7-DEKABR (Пн) =====================
MORNING[7] = T(
"""🎅 Поздравление от Деда Мороза с именем ребёнка

Представьте: ребёнок включает видео, а Дед Мороз обращается к нему по имени. Хвалит за то, что он научился читать, и обещает подарок под ёлкой.

С AI такое видео можно сделать:
✨ Дед Мороз называет имя ребёнка
✨ упоминает его успехи за год
✨ говорит на русском или на узбекском
✨ в сказочной зимней обстановке

Это не реклама и не открытка из интернета. Это личное чудо, которое ребёнок запомнит.

Хотите такое поздравление для своего ребёнка? """ + DM_RU,
"""🎅 Qor bobodan bolaning ismi bilan tabrik

Tasavvur qiling: bola videoni yoqadi, Qor bobo esa unga ismi bilan murojaat qiladi. O'qishni o'rgangani uchun maqtaydi va archa ostida sovg'a va'da qiladi.

AI bilan bunday video qilish mumkin:
✨ Qor bobo bolaning ismini aytadi
✨ uning bir yillik yutuqlarini eslaydi
✨ rus yoki o'zbek tilida gapiradi
✨ ertakdagi qishki muhitda

Bu reklama ham, internetdagi otkritka ham emas. Bu bola eslab qoladigan shaxsiy mo''jiza.

Farzandingiz uchun shunday tabrik xohlaysizmi? """ + DM_UZ)

EVENING[7] = P(
"""✨ Промпт: праздничный стол

Красиво накрытый новогодний стол сверху. Для кафе, кондитерских, кейтеринга и магазинов посуды.

Скопируйте промпт 👇""",
"""✨ Prompt: bayram dasturxoni

Tepadan ko'rinadigan chiroyli bezatilgan Yangi yil dasturxoni. Kafe, qandolatxona, keytering va idish-tovoq do'konlari uchun.

Promptni nusxa oling 👇""",
"Top-down photo of a festive New Year dinner table, white tablecloth, elegant plates with salads and desserts, fresh fruit, mandarins, glasses of pomegranate juice, candles and pine branches, small gold ornaments, warm evening light, rich true colors, realistic food photography, horizontal 16:9",
"💡 Замените блюда на свои позиции из меню, например plov, samsa, honey cake.",
"💡 Taomlarni menyungizdagi mahsulotlarga almashtiring, masalan plov, samsa, honey cake.")

# ===================== 8-DEKABR (Вт) =====================
MORNING[8] = T(
"""💸 AI дешевеет, а счета растут. Как так?

Звучит странно, но это правда. Стоимость одного запроса к AI во многих сервисах падает. А общие расходы у компаний и пользователей растут.

Почему так:
🔹 новые модели «думают» дольше и тратят на один ответ в разы больше мощности
🔹 люди делают с AI всё больше: не одну картинку, а десятки вариантов, видео, анимацию
🔹 лучшее качество уходит в дорогие тарифы

Для генераторов фото и видео это особенно заметно. Быстрая картинка стоит копейки. Качественный ролик требует много генераций и дорогих моделей.

Поэтому хороший AI-контент не будет стоить как бесплатное приложение.""",
"""💸 AI arzonlashyapti, hisoblar esa o'syapti. Qanday qilib?

G'alati eshitiladi, lekin bu haqiqat. Ko'p xizmatlarda AI'ga bitta so'rov narxi tushyapti. Kompaniyalar va foydalanuvchilarning umumiy xarajatlari esa o'syapti.

Nega shunday:
🔹 yangi modellar uzoqroq "o'ylaydi" va bitta javobga bir necha baravar ko'p quvvat sarflaydi
🔹 odamlar AI bilan tobora ko'proq ish qiladi: bitta rasm emas, o'nlab variant, video, animatsiya
🔹 eng yaxshi sifat qimmat tariflarga o'tadi

Foto va video generatorlarida bu ayniqsa sezilarli. Tezkor rasm tiyin turadi. Sifatli rolik esa ko'p generatsiya va qimmat modellarni talab qiladi.

Shuning uchun yaxshi AI-kontent bepul ilova narxida bo'lmaydi.""")

EVENING[8] = T(
"""📖 Слово дня: дипфейк

Дипфейк это видео, фото или голос, где AI подменил лицо или голос человека. В итоге кажется, что человек сказал или сделал то, чего на самом деле не было.

Где это используют честно:
✅ в кино и рекламе с согласия актёров
✅ в поздравлениях от выдуманных персонажей

Где нечестно:
❌ мошенничество голосом родственников
❌ фейковая реклама с лицами знаменитостей
❌ видео с реальными людьми без их согласия

Правило простое: использовать лицо и голос реального человека можно только с его разрешения.""",
"""📖 Kun so'zi: dipfeyk

Dipfeyk bu AI odamning yuzi yoki ovozini almashtirgan video, foto yoki ovoz. Natijada odam aslida bo'lmagan narsani aytgan yoki qilgandek tuyuladi.

Halol ishlatiladigan joylar:
✅ aktyorlarning roziligi bilan kino va reklamada
✅ o'ylab topilgan personajlardan tabriklarda

Nohalol ishlatiladigan joylar:
❌ qarindoshlar ovozi bilan firibgarlik
❌ mashhurlarning yuzi bilan soxta reklama
❌ haqiqiy odamlar bilan ularning roziligisiz video

Qoida oddiy: haqiqiy odamning yuzi va ovozidan faqat uning ruxsati bilan foydalanish mumkin.""")

# ===================== 9-DEKABR (Ср) =====================
MORNING[9] = T(
"""👨‍👩‍👧 Семейная нейрофотосессия без студии

Собрать всю семью на фотосессию почти невозможно. Кто-то работает, кто-то живёт в другом городе, дети капризничают, а студию нужно бронировать за недели.

С нейрофотосессией:
✨ каждый присылает свои фото, когда удобно
✨ AI собирает всех в одном кадре
✨ любой образ: у ёлки, в зимнем лесу, в одинаковых свитерах
✨ можно добавить даже тех, кто сейчас далеко

Получается семейное фото на Новый год, которое приятно поставить в рамку и отправить бабушке.

""" + DM_RU,
"""👨‍👩‍👧 Studiyasiz oilaviy neyrofotosessiya

Butun oilani fotosessiyaga yig'ish deyarli imkonsiz. Kimdir ishlaydi, kimdir boshqa shaharda yashaydi, bolalar injiqlik qiladi, studiyani esa haftalar oldin band qilish kerak.

Neyrofotosessiya bilan:
✨ har kim o'z rasmlarini qulay vaqtda yuboradi
✨ AI hammani bitta kadrga yig'adi
✨ istalgan obraz: archa yonida, qishki o'rmonda, bir xil sviterlarda
✨ hozir uzoqda bo'lganlarni ham qo'shish mumkin

Ramkaga qo'yib, buvijonga yuborish yoqimli bo'lgan Yangi yil oilaviy rasmi chiqadi.

""" + DM_UZ)

EVENING[9] = P(
"""✨ Промпт: подарки под ёлкой

Уютная сцена с подарками для поздравлений, сторис и рекламы магазина подарков.

Скопируйте промпт 👇""",
"""✨ Prompt: archa ostidagi sovg'alar

Tabriklar, storislar va sovg'a do'koni reklamasi uchun sovg'alar bilan shinam sahna.

Promptni nusxa oling 👇""",
"Cozy scene of beautifully wrapped gift boxes under a decorated Christmas tree, kraft paper and satin ribbons in cream and deep green, warm fairy lights, soft bokeh, wooden floor with a knitted blanket, a few pine cones around, warm evening glow, realistic, festive minimal style, vertical 4:5",
"💡 Поменяйте цвета лент на фирменные цвета своего бренда.",
"💡 Lenta ranglarini brendingizning firma ranglariga almashtiring.")

# ===================== 10-DEKABR (Чт) =====================
MORNING[10] = T(
"""💍 Love story: как оживают детские фото

Самый трогательный момент Love story, когда на экране оживают старые фотографии.

Как это выглядит:
🔹 маленькая невеста на детском фото улыбается и машет рукой
🔹 мальчик с фото первого класса оборачивается к камере
🔹 кадры сменяются, и дети постепенно взрослеют
🔹 в финале они встречаются уже взрослыми

Всё это делается из обычных фото из семейного альбома. Даже если фото старые, потёртые и чёрно-белые.

Родители узнают своих детей и не могут сдержать слёз. Такой ролик пересматривают годами.

""" + DM_RU,
"""💍 Love story: bolalik rasmlari qanday jonlanadi

Love story'ning eng ta'sirli lahzasi, eski rasmlar ekranda jonlanganda.

Bu qanday ko'rinadi:
🔹 bolalik rasmidagi kichkina kelin jilmayib qo'l silkitadi
🔹 birinchi sinf rasmidagi bola kameraga o'giriladi
🔹 kadrlar almashadi va bolalar asta-sekin ulg'ayadi
🔹 finalda ular katta bo'lib uchrashadi

Bularning hammasi oilaviy albomdagi oddiy rasmlardan qilinadi. Hatto rasmlar eski, ishqalangan va oq-qora bo'lsa ham.

Ota-onalar farzandlarini tanib, ko'z yoshini tiya olmaydi. Bunday rolikni yillar davomida qayta ko'rishadi.

""" + DM_UZ)

EVENING[10] = T(
"""💌 Открытки клиентам от бренда

Новый год лучший повод напомнить о себе без навязчивой рекламы.

С AI можно быстро сделать:
🎉 открытку в фирменных цветах с вашим товаром
🎉 поздравительную сторис для подписчиков
🎉 персональные открытки для постоянных клиентов с их именем

Клиенту приятно, когда о нём помнят. А бренд, который поздравил первым, вспоминают, когда нужно что-то купить.

Сделайте открытки сейчас, а 25-30 декабря просто отправьте.""",
"""💌 Brenddan mijozlarga otkritkalar

Yangi yil zerikarli reklamasiz o'zingizni eslatish uchun eng yaxshi bahona.

AI bilan tez qilish mumkin:
🎉 mahsulotingiz bilan firma ranglaridagi otkritka
🎉 obunachilar uchun tabrik storisi
🎉 doimiy mijozlar uchun ismi yozilgan shaxsiy otkritkalar

Mijozni eslab qolishsa, unga yoqadi. Birinchi bo'lib tabriklagan brend esa biror narsa sotib olish kerak bo'lganda yodga tushadi.

Otkritkalarni hozir tayyorlang, 25-30 dekabrda esa shunchaki yuboring.""")

# ===================== 11-DEKABR (Пт) =====================
MORNING[11] = T(
"""📰 Авиакомпания запретила AI-агентам покупать билеты

В ноябре американская авиакомпания United Airlines запретила AI-агентам бронировать у неё билеты.

AI-агент это помощник, который сам выполняет задачи в интернете: ищет, заполняет формы, оплачивает. Удобно. Но компании всё чаще закрывают для них двери.

Почему:
🔹 агент может ошибиться в дате, имени или тарифе
🔹 непонятно, кто отвечает за ошибку: человек или программа
🔹 мошенники тоже используют агентов

Вывод для нас: AI может подобрать варианты, но оплату и важные решения пока лучше делать самим.""",
"""📰 Aviakompaniya AI-agentlarga chipta sotib olishni taqiqladi

Noyabrda Amerikaning United Airlines aviakompaniyasi AI-agentlarga undan chipta band qilishni taqiqladi.

AI-agent bu internetda vazifalarni o'zi bajaradigan yordamchi: qidiradi, formalarni to'ldiradi, to'laydi. Qulay. Lekin kompaniyalar ularga tobora ko'proq eshikni yopmoqda.

Nega:
🔹 agent sana, ism yoki tarifda xato qilishi mumkin
🔹 xato uchun kim javob berishi noaniq: odammi yoki dasturmi
🔹 firibgarlar ham agentlardan foydalanadi

Biz uchun xulosa: AI variantlarni topib bera oladi, lekin to'lov va muhim qarorlarni hozircha o'zimiz qilganimiz ma'qul.""")

EVENING[11] = P(
"""✨ Промпт: товар на снегу

Чистая зимняя подача: товар на свежем снегу в мягком утреннем свете. Для косметики, напитков, аксессуаров.

Скопируйте промпт 👇""",
"""✨ Prompt: qor ustidagi mahsulot

Toza qishki taqdimot: tonggi yumshoq yorug'likda yangi qor ustidagi mahsulot. Kosmetika, ichimliklar, aksessuarlar uchun.

Promptni nusxa oling 👇""",
"Minimal winter product photo of [your product] placed on fresh white snow, soft morning sunlight, delicate snowflakes in the air, a few frosted pine needles around, cool blue and white palette with a warm highlight on the product, crisp details, clean premium advertising style, realistic, vertical 4:5",
"💡 Загрузите фото своего товара, чтобы AI сохранил упаковку и логотип.",
"💡 AI qadoq va logotipni saqlashi uchun mahsulotingiz rasmini yuklang.")

# ===================== 12-DEKABR (Сб) =====================
MORNING[12] = T(
"""🗓 Контент на январские праздники готовьте сейчас

С 1 по 10 января многие отдыхают. Но люди в это время много сидят в телефоне, а значит смотрят и покупают.

Если не подготовить посты заранее, профиль просто замолчит на полторы недели.

Что сделать с AI уже сейчас:
🔸 5-7 праздничных фото товаров или себя
🔸 пост-поздравление и пост «итоги года»
🔸 пару постов с предложением на январь
🔸 запас сторис на случай, если не будет сил

Сделали один раз в декабре, и в праздники вы отдыхаете, а профиль работает.""",
"""🗓 Yanvar bayramlari uchun kontentni hozir tayyorlang

1-10 yanvar kunlari ko'pchilik dam oladi. Lekin odamlar bu vaqtda telefonda ko'p o'tiradi, demak ko'radi va sotib oladi.

Agar postlarni oldindan tayyorlamasangiz, profil bir yarim hafta jim qoladi.

AI bilan hozirdan nima qilish kerak:
🔸 mahsulot yoki o'zingizning 5-7 ta bayram rasmi
🔸 tabrik posti va "yil yakunlari" posti
🔸 yanvar uchun taklif bilan bir-ikkita post
🔸 kuch bo'lmagan kunlar uchun storislar zaxirasi

Dekabrda bir marta qildingiz, bayramlarda esa siz dam olasiz, profil esa ishlaydi.""")

EVENING[12] = T(
"""💡 Свой стиль вместо новогодних трендов

В декабре все повторяют одни и те же тренды: одинаковые ёлки, одинаковые фильтры, одинаковые видео под одну музыку.

Тренд даёт просмотры, но вас не запоминают. Через неделю никто не вспомнит, чей это был ролик.

Что работает лучше:
🔹 свои цвета, которые повторяются во всех постах
🔹 узнаваемая подача: свет, ракурс, настроение
🔹 свой повод, а не общий: например, «год нашего магазина» вместо просто «с Новым годом»

AI помогает держать один стиль во всех картинках. Но сам стиль придумываете вы.""",
"""💡 Yangi yil trendlari o'rniga o'z uslubingiz

Dekabrda hamma bir xil trendlarni takrorlaydi: bir xil archalar, bir xil filtrlar, bitta musiqa ostidagi bir xil videolar.

Trend ko'rishlar beradi, lekin sizni eslab qolishmaydi. Bir haftadan keyin rolik kimniki bo'lganini hech kim eslamaydi.

Nima yaxshiroq ishlaydi:
🔹 barcha postlarda takrorlanadigan o'z ranglaringiz
🔹 taniqli taqdimot: yorug'lik, burchak, kayfiyat
🔹 umumiy emas, o'z sababingiz: masalan, shunchaki "Yangi yil bilan" emas, "do'konimizning bir yili"

AI barcha rasmlarda bitta uslubni saqlashga yordam beradi. Lekin uslubning o'zini siz o'ylab topasiz.""")

# ===================== 13-DEKABR (Вс) =====================
MORNING[13] = POLL(
    "Что хотите освоить в 2027 году?",
    ["Делать фото с AI", "Делать видео с AI", "Продвигать бизнес с AI", "Зарабатывать на AI"],
    "2027-yilda nimani o'rganmoqchisiz?",
    ["AI bilan foto qilish", "AI bilan video qilish", "AI bilan biznesni rivojlantirish", "AI'da pul ishlash"])

EVENING[13] = T(
"""🤔 Миф: AI-фото это обман

Обман это когда покупателю показывают одно, а продают другое. Это было и до AI: фотошоп, чужие фото из интернета, фильтры.

AI-фото само по себе не обман, если:
✅ товар на фото такой же, как в жизни
✅ цвет, размер и состав не изменены
✅ человек на фото не выдаётся за другого

AI меняет фон, свет и обстановку. Это как поставить товар в красивую студию, только без студии.

Обманывает не инструмент, а человек, который им пользуется.""",
"""🤔 Afsona: AI-foto bu aldov

Aldov bu xaridorga bir narsani ko'rsatib, boshqasini sotish. Bu AI'dan oldin ham bor edi: fotoshop, internetdan olingan begona rasmlar, filtrlar.

AI-foto o'z-o'zidan aldov emas, agar:
✅ rasmdagi mahsulot hayotdagidek bo'lsa
✅ rang, o'lcham va tarkib o'zgartirilmagan bo'lsa
✅ rasmdagi odam boshqa odam deb ko'rsatilmagan bo'lsa

AI fon, yorug'lik va muhitni o'zgartiradi. Bu mahsulotni chiroyli studiyaga qo'yishdek, faqat studiyasiz.

Vosita aldamaydi, undan foydalanayotgan odam aldaydi.""")

# ===================== 14-DEKABR (Пн) =====================
MORNING[14] = T(
"""💼 Нейрофотосессия для экспертов и бизнеса

Врачу, юристу, психологу, владельцу салона нужны хорошие фото для профиля, сайта и рекламы. Но времени на фотосессию нет, а результат часто не нравится.

Нейрофотосессия для эксперта:
✨ деловые образы: кабинет, переговорная, городской фон
✨ несколько стилей одежды без примерок
✨ фото для аватарки, сайта, визитки и поста «итоги года»
✨ один стиль на всех площадках

Люди сначала доверяют лицу, а потом уже читают, что вы умеете. Хорошее фото работает как первое впечатление.

""" + DM_RU,
"""💼 Ekspertlar va biznes uchun neyrofotosessiya

Shifokor, yurist, psixolog, salon egasiga profil, sayt va reklama uchun yaxshi rasmlar kerak. Lekin fotosessiyaga vaqt yo'q, natija esa ko'pincha yoqmaydi.

Ekspert uchun neyrofotosessiya:
✨ rasmiy obrazlar: kabinet, muzokaralar xonasi, shahar foni
✨ kiyib ko'rmasdan bir nechta kiyim uslubi
✨ avatar, sayt, vizitka va "yil yakunlari" posti uchun rasmlar
✨ barcha maydonlarda bitta uslub

Odamlar avval yuzga ishonadi, keyin nima qila olishingizni o'qiydi. Yaxshi rasm birinchi taassurot kabi ishlaydi.

""" + DM_UZ)

EVENING[14] = P(
"""✨ Промпт: новогодний портрет пары

Тёплый праздничный кадр для пары: огоньки, свитера, уютная атмосфера.

Скопируйте промпт 👇""",
"""✨ Prompt: juftlikning Yangi yil portreti

Juftlik uchun iliq bayramona kadr: chiroqlar, sviterlar, shinam muhit.

Promptni nusxa oling 👇""",
"Warm New Year portrait of a young couple sitting close together by a decorated Christmas tree, matching cream knitted sweaters, holding cups of hot tea, soft fairy lights bokeh in the background, warm golden light, natural happy smiles, realistic skin texture, cozy festive mood, shot on 50mm lens, vertical 4:5",
"💡 Загрузите фото пары как референс, если генератор это позволяет.",
"💡 Generator imkon bersa, juftlik rasmini referens sifatida yuklang.")

# ===================== 15-DEKABR (Вт) =====================
MORNING[15] = T(
"""⚠️ Осторожно: фейковые новогодние акции

Перед праздниками появляется много «магазинов» с огромными скидками. Раньше их было легко узнать по кривым картинкам. Сейчас AI делает красивые фото, логотипы и даже видео-отзывы.

Признаки фейка:
❗ скидка 70-90% на дорогие вещи
❗ аккаунт создан недавно, а отзывов много и все похожие
❗ просят полную предоплату на карту частного лица
❗ торопят: «осталось 2 штуки, акция до вечера»

Что делать:
✅ ищите отзывы о магазине в других местах
✅ платите через маркетплейс или при получении

Красивая картинка больше не доказывает, что магазин настоящий.""",
"""⚠️ Ehtiyot bo'ling: soxta Yangi yil aksiyalari

Bayramlar oldidan katta chegirmali ko'plab "do'konlar" paydo bo'ladi. Ilgari ularni qiyshiq rasmlaridan tanish oson edi. Endi AI chiroyli rasmlar, logotiplar va hatto video-sharhlar qiladi.

Soxta do'kon belgilari:
❗ qimmat narsalarga 70-90% chegirma
❗ akkaunt yaqinda ochilgan, sharhlar esa ko'p va hammasi o'xshash
❗ jismoniy shaxs kartasiga to'liq oldindan to'lov so'rashadi
❗ shoshiltirishadi: "2 ta qoldi, aksiya kechgacha"

Nima qilish kerak:
✅ do'kon haqida boshqa joylardan sharh qidiring
✅ marketpleys orqali yoki olganda to'lang

Chiroyli rasm endi do'kon haqiqiy ekanini isbotlamaydi.""")

EVENING[15] = T(
"""📖 Слово дня: нейрофотосессия

Нейрофотосессия это фотосессия без фотографа и студии. Вместо съёмки AI создаёт новые фото по вашим настоящим фотографиям.

Как это работает:
1️⃣ Вы присылаете несколько своих фото или фото товара
2️⃣ Выбираете образы и локации
3️⃣ AI создаёт фото, где вы или ваш товар в нужной обстановке
4️⃣ Лучшие кадры отбираются и дорабатываются

Кому подходит: блогерам, экспертам, брендам, семьям и всем, кому нужны красивые фото без долгой подготовки.""",
"""📖 Kun so'zi: neyrofotosessiya

Neyrofotosessiya bu fotograf va studiyasiz fotosessiya. Suratga olish o'rniga AI haqiqiy rasmlaringiz asosida yangi rasmlar yaratadi.

Bu qanday ishlaydi:
1️⃣ Bir nechta rasmingiz yoki mahsulot rasmini yuborasiz
2️⃣ Obraz va joylarni tanlaysiz
3️⃣ AI siz yoki mahsulotingiz kerakli muhitda bo'lgan rasmlarni yaratadi
4️⃣ Eng yaxshi kadrlar tanlanadi va mukammallashtiriladi

Kimga mos: blogerlar, ekspertlar, brendlar, oilalar va uzoq tayyorgarliksiz chiroyli rasm kerak bo'lgan hamma uchun.""")

# ===================== 16-DEKABR (Ср) =====================
MORNING[16] = T(
"""💍 Love story: что нужно от пары

Многие думают, что для Love story нужна сложная подготовка. На деле всё проще.

Что понадобится:
📷 10-20 фото: детство, школа, студенчество, первые совместные фото
📝 короткая история знакомства: где встретились, какой был первый подарок, смешной случай
🎵 любимая песня пары или настроение ролика
📅 дата свадьбы, чтобы успеть без спешки

Чем больше живых деталей, тем трогательнее получается история. Гостям интересны не красивые кадры, а то, что узнаёт каждый: «да, это точно они».

""" + DM_RU,
"""💍 Love story: juftlikdan nima kerak

Ko'pchilik Love story uchun murakkab tayyorgarlik kerak deb o'ylaydi. Aslida hammasi oddiyroq.

Nima kerak bo'ladi:
📷 10-20 ta rasm: bolalik, maktab, talabalik, birinchi birga tushgan rasmlar
📝 tanishuvning qisqa hikoyasi: qayerda uchrashgansiz, birinchi sovg'a nima bo'lgan, kulgili voqea
🎵 juftlikning sevimli qo'shig'i yoki rolik kayfiyati
📅 shoshilmasdan ulgurish uchun to'y sanasi

Jonli detallar qancha ko'p bo'lsa, hikoya shuncha ta'sirli chiqadi. Mehmonlarga chiroyli kadrlar emas, har kim taniydigan narsa qiziq: "ha, bu aniq ular".

""" + DM_UZ)

EVENING[16] = P(
"""✨ Промпт: зимний город

Вечерняя прогулка по заснеженной улице с огоньками. Для лайфстайл-постов, одежды и аксессуаров.

Скопируйте промпт 👇""",
"""✨ Prompt: qishki shahar

Chiroqli qorli ko'chada kechki sayr. Layfstayl postlari, kiyim va aksessuarlar uchun.

Promptni nusxa oling 👇""",
"Lifestyle photo of a stylish young woman walking down a snowy city street in the evening, long camel coat and warm scarf, festive string lights above the street, glowing shop windows, light snowfall, soft bokeh, cinematic warm and cool contrast, realistic, candid moment, vertical 4:5",
"💡 Опишите свою одежду или аксессуар вместо long camel coat, чтобы показать свой товар.",
"💡 Mahsulotingizni ko'rsatish uchun long camel coat o'rniga o'z kiyim yoki aksessuaringizni yozing.")

# ===================== 17-DEKABR (Чт) =====================
MORNING[17] = T(
"""📊 Итоги года бизнеса в сторис

Конец года отличное время рассказать о себе. Люди любят цифры и истории, а вам это даёт доверие.

Что можно показать:
🔹 сколько клиентов вы обслужили
🔹 самый популярный товар или услуга года
🔹 что нового появилось
🔹 планы на следующий год
🔹 спасибо клиентам

С AI можно сделать для таких сторис красивые фоны в одном стиле, праздничные обложки и картинки к каждой цифре.

Совет: пишите честные цифры. Даже скромные итоги вызывают больше доверия, чем красивые, но выдуманные.""",
"""📊 Storislarda biznesning yil yakunlari

Yil oxiri o'zingiz haqingizda gapirish uchun ajoyib vaqt. Odamlar raqam va hikoyalarni yaxshi ko'radi, sizga esa bu ishonch beradi.

Nimani ko'rsatish mumkin:
🔹 nechta mijozga xizmat ko'rsatdingiz
🔹 yilning eng mashhur mahsuloti yoki xizmati
🔹 nima yangilik paydo bo'ldi
🔹 kelgusi yil rejalari
🔹 mijozlarga rahmat

AI bilan bunday storislar uchun bir uslubdagi chiroyli fonlar, bayram muqovalari va har bir raqamga rasm qilish mumkin.

Maslahat: halol raqamlarni yozing. Hatto kamtar yakunlar ham chiroyli, lekin o'ylab topilganlaridan ko'ra ko'proq ishonch uyg'otadi.""")

EVENING[17] = T(
"""💡 AI не заменит вкус

Сейчас картинку может сгенерировать любой. Поэтому сама картинка больше ничего не стоит.

Ценится другое:
🎯 понять, что нужно клиенту
🎨 выбрать из 20 вариантов тот, который работает
✂️ заметить ошибку, которую другие не видят
🧩 собрать всё в один стиль

AI это кисть. Можно дать одинаковые кисти двум людям, и картины получатся совсем разные.

Поэтому учиться стоит не только кнопкам, но и вкусу: смотреть хорошую рекламу, фильмы, работы дизайнеров. Это то, чего AI за вас не сделает.""",
"""💡 AI didning o'rnini bosa olmaydi

Hozir rasmni har kim generatsiya qila oladi. Shuning uchun rasmning o'zi endi hech narsa turmaydi.

Boshqa narsa qadrlanadi:
🎯 mijozga nima kerakligini tushunish
🎨 20 ta variantdan ishlaydiganini tanlash
✂️ boshqalar ko'rmaydigan xatoni sezish
🧩 hammasini bitta uslubga yig'ish

AI bu mo'yqalam. Ikki odamga bir xil mo'yqalam berish mumkin, rasmlar esa butunlay boshqacha chiqadi.

Shuning uchun faqat tugmalarni emas, didni ham o'rganish kerak: yaxshi reklama, filmlar, dizaynerlar ishlarini ko'rish. Buni AI siz uchun qilmaydi.""")

# ===================== 18-DEKABR (Пт) =====================
MORNING[18] = T(
"""🧚 Поздравление от сказочного персонажа

Кроме Деда Мороза, поздравить можно от любого придуманного героя: снежной феи, доброго зимнего медвежонка, волшебника из сказки, которую вы сочините сами.

Как это работает:
✨ придумываем персонажа под ребёнка или под ваш бренд
✨ AI создаёт его образ и оживляет в видео
✨ персонаж называет имя и говорит тёплые слова

Для бизнеса это тоже работает: свой новогодний персонаж бренда, который поздравляет клиентов, запоминается лучше любой открытки.

Важно: персонаж должен быть вашим, а не героем известного мультфильма. Так нет проблем с авторскими правами.

""" + DM_RU,
"""🧚 Ertak qahramonidan tabrik

Qor bobodan tashqari, istalgan o'ylab topilgan qahramon nomidan tabriklash mumkin: qor parisi, mehribon qishki ayiqcha, o'zingiz to'qigan ertakdagi sehrgar.

Bu qanday ishlaydi:
✨ bolaga yoki brendingizga mos personaj o'ylab topamiz
✨ AI uning obrazini yaratadi va videoda jonlantiradi
✨ personaj ismni aytadi va iliq so'zlar aytadi

Biznes uchun ham ishlaydi: mijozlarni tabriklaydigan brendning o'z Yangi yil personaji har qanday otkritkadan yaxshiroq esda qoladi.

Muhim: personaj mashhur multfilm qahramoni emas, sizniki bo'lishi kerak. Shunda mualliflik huquqi bilan muammo bo'lmaydi.

""" + DM_UZ)

EVENING[18] = P(
"""✨ Промпт: новогоднее кафе

Уютная праздничная витрина кафе или кондитерской. Для меню, постов и рекламы.

Скопируйте промпт 👇""",
"""✨ Prompt: Yangi yil kafesi

Kafe yoki qandolatxonaning shinam bayramona vitrinasi. Menyu, postlar va reklama uchun.

Promptni nusxa oling 👇""",
"Cozy cafe interior decorated for New Year, glass display with festive cakes and pastries, warm string lights and pine garlands, a cup of cappuccino on the counter, soft evening light, snow visible through the window, warm inviting atmosphere, realistic interior food photography, shallow depth of field, vertical 4:5",
"💡 Замените cakes and pastries на свои десерты, например honey cake или napoleon.",
"💡 cakes and pastries o'rniga o'z shirinliklaringizni yozing, masalan honey cake yoki napoleon.")

# ===================== 19-DEKABR (Сб) =====================
MORNING[19] = T(
"""📱 Нейрофотосессия для блогеров на все праздники

Самое сложное для блогера в праздники не отдыхать, а продолжать публиковать. Все гуляют, а контент нужен каждый день.

Нейрофотосессия даёт запас:
✨ образы на Новый год, январские праздники и зиму
✨ разные локации: горы, зимний город, уютный дом
✨ фото под рекламу: можно встроить товар партнёра
✨ контент на 2-3 недели вперёд

Вы отдыхаете с семьёй, а профиль продолжает жить.

""" + DM_RU,
"""📱 Barcha bayramlar uchun blogerlarga neyrofotosessiya

Bayramlarda bloger uchun eng qiyini dam olish emas, joylashda davom etish. Hamma sayr qiladi, kontent esa har kuni kerak.

Neyrofotosessiya zaxira beradi:
✨ Yangi yil, yanvar bayramlari va qish uchun obrazlar
✨ turli joylar: tog'lar, qishki shahar, shinam uy
✨ reklama uchun rasmlar: hamkor mahsulotini qo'shish mumkin
✨ 2-3 hafta oldinga kontent

Siz oilangiz bilan dam olasiz, profil esa yashashda davom etadi.

""" + DM_UZ)

EVENING[19] = T(
"""🎬 Обложки для Reels с AI

Обложка решает, нажмут на ваше видео в профиле или пролистают. А в сетке профиля обложки создают общее впечатление.

Как сделать с AI:
🔹 выберите один стиль для всех обложек: цвет фона, свет, ракурс
🔹 генерируйте картинку со свободным местом для заголовка
🔹 заголовок пишите крупно, 3-5 слов
🔹 текст добавляйте в Canva или CapCut

Пример заголовков: «3 ошибки продавца», «Как я снимаю без камеры», «Подарок за 5 минут».

Красивые обложки делают профиль похожим на журнал, а не на случайный набор видео.""",
"""🎬 AI bilan Reels uchun muqovalar

Muqova profildagi videongizni bosishlarini yoki o'tkazib yuborishlarini hal qiladi. Profil to'rida esa muqovalar umumiy taassurot yaratadi.

AI bilan qanday qilish kerak:
🔹 barcha muqovalar uchun bitta uslub tanlang: fon rangi, yorug'lik, burchak
🔹 sarlavha uchun bo'sh joyi bor rasm generatsiya qiling
🔹 sarlavhani yirik, 3-5 so'z bilan yozing
🔹 matnni Canva yoki CapCut'da qo'shing

Sarlavha misollari: "Sotuvchining 3 xatosi", "Kamerasiz qanday suratga olaman", "5 daqiqada sovg'a".

Chiroyli muqovalar profilni tasodifiy videolar to'plamiga emas, jurnalga o'xshatadi.""")

# ===================== 20-DEKABR (Вс) =====================
MORNING[20] = POLL(
    "Как будете встречать Новый год?",
    ["Дома с семьёй", "В гостях", "В ресторане или кафе", "Ещё не решили"],
    "Yangi yilni qanday kutib olasiz?",
    ["Uyda oila bilan", "Mehmonda", "Restoran yoki kafeda", "Hali hal qilmadik"])

EVENING[20] = T(
"""🤔 Миф: чем длиннее промпт, тем лучше

Многие пишут огромные промпты на полстраницы, надеясь, что так AI лучше поймёт. Часто получается наоборот: AI путается и смешивает детали.

Хороший промпт отвечает на несколько вопросов:
🔹 что в кадре
🔹 где это происходит
🔹 какой свет и настроение
🔹 какой формат картинки

Лучше начать с короткого и понятного промпта, а потом добавлять по одной детали и смотреть, что меняется.

Длина промпта не главное. Главное, чтобы каждое слово в нём было нужно.""",
"""🤔 Afsona: prompt qanchalik uzun bo'lsa, shunchalik yaxshi

Ko'pchilik AI yaxshiroq tushunadi deb, yarim sahifalik ulkan promptlar yozadi. Ko'pincha aksincha bo'ladi: AI chalkashib, detallarni aralashtiradi.

Yaxshi prompt bir nechta savolga javob beradi:
🔹 kadrda nima bor
🔹 bu qayerda bo'lyapti
🔹 qanday yorug'lik va kayfiyat
🔹 rasm qanday formatda

Qisqa va tushunarli promptdan boshlab, keyin bittadan detal qo'shib, nima o'zgarishini kuzatgan ma'qul.

Promptning uzunligi asosiy emas. Asosiysi, undagi har bir so'z kerakli bo'lsin.""")

# ===================== 21-DEKABR (Пн) =====================
MORNING[21] = T(
"""📅 Итоги 2026 года в AI

Год получился насыщенным. Главное, что изменилось:

🔹 AI стал частью обычной работы. Им пользуются не только айтишники, но и продавцы, мамы в декрете, врачи, учителя
🔹 AI-агенты начали сами выполнять задачи. И сразу появились истории, когда они удаляли важные данные
🔹 даже большие сервисы могут закрыться: OpenAI закрыла своё видеоприложение Sora
🔹 соцсети начали маркировать AI-контент и наказывать за обман
🔹 качественные AI-инструменты стали дороже, а лимиты меньше
🔹 мошенники активно освоили копирование голосов

Главный вывод года: AI больше не игрушка. Это инструмент, который требует навыка, вкуса и осторожности.""",
"""📅 AI'da 2026-yil yakunlari

Yil boy bo'ldi. Nima asosan o'zgardi:

🔹 AI oddiy ishning bir qismiga aylandi. Undan nafaqat IT mutaxassislari, balki sotuvchilar, dekretdagi onalar, shifokorlar, o'qituvchilar ham foydalanadi
🔹 AI-agentlar vazifalarni o'zi bajara boshladi. Va darhol ular muhim ma'lumotlarni o'chirib yuborgan hikoyalar paydo bo'ldi
🔹 hatto katta xizmatlar ham yopilishi mumkin: OpenAI o'zining Sora video ilovasini yopdi
🔹 ijtimoiy tarmoqlar AI-kontentni belgilashni va aldov uchun jazolashni boshladi
🔹 sifatli AI-vositalar qimmatlashdi, limitlar esa kamaydi
🔹 firibgarlar ovozni nusxalashni faol o'zlashtirdi

Yilning asosiy xulosasi: AI endi o'yinchoq emas. Bu ko'nikma, did va ehtiyotkorlik talab qiladigan vosita.""")

EVENING[21] = P(
"""✨ Промпт: семейный портрет

Тёплое семейное фото у ёлки в одинаковых свитерах. Для поздравлений и семейного альбома.

Скопируйте промпт 👇""",
"""✨ Prompt: oilaviy portret

Archa yonida bir xil sviterlardagi iliq oilaviy rasm. Tabriklar va oilaviy albom uchun.

Promptni nusxa oling 👇""",
"Warm family portrait of parents and two young children sitting together on a cozy sofa next to a decorated Christmas tree, matching red knitted sweaters, genuine laughter, soft warm fairy lights in the background, golden evening light, realistic skin texture, natural candid moment, festive home atmosphere, shot on 35mm lens, horizontal 3:2",
"💡 Укажите, сколько человек в семье, например parents and three children, grandmother.",
"💡 Oilada necha kishi borligini yozing, masalan parents and three children, grandmother.")

# ===================== 22-DEKABR (Вт) =====================
MORNING[22] = T(
"""💼 Что итоги года значат для вашего бизнеса

Из всего, что произошло с AI за год, для предпринимателя важны три вещи:

1️⃣ Контент стал дешевле делать, но дороже выделяться. Красивая картинка теперь есть у всех, побеждает тот, у кого есть свой стиль и понятное предложение.

2️⃣ Честность стала правилом площадок. Обман с AI-фото и придуманными людьми режут охватами и бьют по репутации.

3️⃣ Нельзя всё отдавать AI. Доступы, оплаты и важные решения остаются за человеком.

Совет на 2027: составьте план контента на месяц, используйте AI для визуала, а время, которое освободилось, тратьте на клиентов.""",
"""💼 Yil yakunlari biznesingiz uchun nimani anglatadi

Bir yil ichida AI bilan sodir bo'lgan hamma narsadan tadbirkor uchun uchta narsa muhim:

1️⃣ Kontent qilish arzonlashdi, lekin ajralib turish qimmatlashdi. Chiroyli rasm endi hammada bor, o'z uslubi va tushunarli taklifi borlar yutadi.

2️⃣ Halollik maydonlar qoidasiga aylandi. AI-foto va o'ylab topilgan odamlar bilan aldov qamrovni kesadi va obro'ga zarba beradi.

3️⃣ Hamma narsani AI'ga topshirib bo'lmaydi. Kirish huquqlari, to'lovlar va muhim qarorlar odamda qoladi.

2027 uchun maslahat: bir oylik kontent rejasini tuzing, vizual uchun AI'dan foydalaning, bo'shagan vaqtni esa mijozlarga sarflang.""")

EVENING[22] = T(
"""🎁 Сертификат на нейрофотосессию как подарок

Не знаете, что подарить на Новый год? Подарите впечатление.

Сертификат на нейрофотосессию подойдёт:
💝 маме или сестре, которая давно не фотографировалась
💝 подруге-блогеру
💝 жене или девушке
💝 коллеге, у которой свой бизнес

Почему это хороший подарок:
✨ не нужно угадывать размер и вкус
✨ человек сам выбирает образы
✨ остаются фото, которые радуют годами

Хотите сертификат для близкого человека? Пишите мне в Direct Instagram 👇""",
"""🎁 Sovg'a sifatida neyrofotosessiya sertifikati

Yangi yilga nima sovg'a qilishni bilmayapsizmi? Taassurot sovg'a qiling.

Neyrofotosessiya sertifikati mos keladi:
💝 uzoq vaqtdan beri suratga tushmagan onaga yoki opa-singilga
💝 bloger dugonaga
💝 rafiqa yoki sevgan qizga
💝 o'z biznesi bor hamkasbga

Nega bu yaxshi sovg'a:
✨ o'lcham va didni taxmin qilish shart emas
✨ odam obrazlarni o'zi tanlaydi
✨ yillar davomida quvontiradigan rasmlar qoladi

Yaqin odamingiz uchun sertifikat xohlaysizmi? Instagram Direct'ga yozing 👇""")

# ===================== 23-DEKABR (Ср) =====================
MORNING[23] = T(
"""💍 Love story: идеи сюжетов

Love story не обязательно должен быть грустным и торжественным. Вот несколько идей:

🎞 «Мы росли рядом»: два детства идут параллельно и сходятся в одном кадре
🎞 «Встреча с собой»: взрослые жених и невеста обнимают себя маленьких
🎞 «Как всё начиналось»: место первой встречи, первый подарок, первое фото вместе
🎞 «Мультфильм о нас»: история пары в стиле доброго мультфильма
🎞 «Письмо в будущее»: пара через 30 лет вспоминает этот день

Каждый сюжет подбирается под пару: кто-то хочет до слёз, кто-то с юмором.

""" + DM_RU,
"""💍 Love story: syujet g'oyalari

Love story albatta g'amgin va tantanali bo'lishi shart emas. Mana bir nechta g'oya:

🎞 "Biz yonma-yon o'sdik": ikki bolalik parallel ketadi va bitta kadrda qo'shiladi
🎞 "O'zing bilan uchrashuv": katta bo'lgan kuyov va kelin kichkina o'zlarini quchoqlaydi
🎞 "Hammasi qanday boshlangan": birinchi uchrashuv joyi, birinchi sovg'a, birinchi birga tushgan rasm
🎞 "Biz haqimizda multfilm": juftlik hikoyasi mehribon multfilm uslubida
🎞 "Kelajakka maktub": juftlik 30 yildan keyin shu kunni eslaydi

Har bir syujet juftlikka moslab tanlanadi: kimdir ko'z yoshigacha, kimdir hazil bilan xohlaydi.

""" + DM_UZ)

EVENING[23] = P(
"""✨ Промпт: зимняя свадьба

Нежный кадр жениха и невесты среди снега и тёплых огоньков. Для вдохновения, пригласительных и Love story.

Скопируйте промпт 👇""",
"""✨ Prompt: qishki to'y

Qor va iliq chiroqlar orasidagi kuyov va kelinning nozik kadri. Ilhom, taklifnomalar va Love story uchun.

Promptni nusxa oling 👇""",
"Romantic winter wedding portrait of a bride and groom standing close under softly falling snow, elegant white long-sleeve wedding dress, groom in a dark navy suit, warm string lights glowing behind them, snowy evergreen trees, soft golden evening light, gentle smiles, cinematic dreamy atmosphere, realistic, shot on 85mm lens, vertical 4:5",
"💡 Загрузите фото пары как референс, если генератор это позволяет, и опишите своё платье.",
"💡 Generator imkon bersa, juftlik rasmini referens sifatida yuklang va ko'ylagingizni tasvirlang.")

# ===================== 24-DEKABR (Чт) =====================
MORNING[24] = T(
"""🔮 Чего ждать в 2027: цены

Это не точный прогноз, а то, куда всё движется уже сейчас.

🔹 Бесплатные версии останутся, но станут скромнее: меньше генераций, ниже качество
🔹 Новые функции сначала будут получать дорогие тарифы
🔹 Видео и сложные картинки будут стоить заметно дороже простых
🔹 Цены в сервисах могут меняться часто и без предупреждения

Что делать:
✅ не покупайте подписки «на всякий случай»
✅ платите за то, что приносит вам клиентов
✅ учитесь делать хороший результат с меньшим числом попыток

Умение экономить генерации в 2027 станет таким же навыком, как умение писать промпты.""",
"""🔮 2027-yilda nimani kutish kerak: narxlar

Bu aniq bashorat emas, balki hozirning o'zida hamma narsa qayerga ketayotgani.

🔹 Bepul versiyalar qoladi, lekin kamtarroq bo'ladi: generatsiyalar kamroq, sifat pastroq
🔹 Yangi funksiyalarni avval qimmat tariflar oladi
🔹 Video va murakkab rasmlar oddiylaridan sezilarli qimmat bo'ladi
🔹 Xizmatlardagi narxlar tez-tez va ogohlantirmasdan o'zgarishi mumkin

Nima qilish kerak:
✅ obunalarni "har ehtimolga qarshi" sotib olmang
✅ sizga mijoz olib keladigan narsaga pul to'lang
✅ kamroq urinish bilan yaxshi natija qilishni o'rganing

Generatsiyalarni tejay olish 2027-yilda prompt yoza olish kabi ko'nikmaga aylanadi.""")

EVENING[24] = T(
"""📖 Слово дня: липсинк

Липсинк (lip sync) это когда AI двигает губы человека или персонажа в видео точно под слова и голос.

Где это используют:
🎅 поздравление от Деда Мороза, который называет имя ребёнка
🧚 говорящий персонаж бренда
🎬 перевод видео на другой язык, когда губы двигаются под новую речь
📱 AI-блогеры и аватары

Хороший липсинк незаметен: кажется, что человек действительно говорит эти слова. Плохой сразу видно: губы опаздывают или двигаются странно.

И помните правило: оживлять с липсинком можно своих персонажей или людей, которые дали согласие.""",
"""📖 Kun so'zi: lipsink

Lipsink (lip sync) bu AI videodagi odam yoki personajning lablarini so'z va ovozga aniq moslab harakatlantirishi.

Qayerda ishlatiladi:
🎅 bolaning ismini aytadigan Qor bobodan tabrik
🧚 brendning gapiradigan personaji
🎬 videoni boshqa tilga tarjima qilish, lablar yangi nutqqa moslab harakatlanganda
📱 AI-blogerlar va avatarlar

Yaxshi lipsink sezilmaydi: odam haqiqatan shu so'zlarni aytayotgandek tuyuladi. Yomoni darrov bilinadi: lablar kechikadi yoki g'alati harakatlanadi.

Va qoidani eslang: lipsink bilan o'z personajlaringizni yoki rozilik bergan odamlarni jonlantirish mumkin.""")

# ===================== 25-DEKABR (Пт) =====================
MORNING[25] = T(
"""🔮 Чего ждать в 2027: контент и работа

Куда движется AI-контент:

🔹 нейрослопа станет ещё больше, и люди будут пролистывать его ещё быстрее
🔹 ценнее станут живые истории, свой стиль и честность
🔹 бизнесу всё чаще будут нужны люди, которые умеют работать с AI, а не просто «нажать кнопку»
🔹 видео будет вытеснять картинки, но хорошее фото всё равно останется основой
🔹 правила площадок про AI станут строже

Мой вывод: AI не заберёт работу у тех, кто умеет думать, выбирать и понимать клиента. Он заберёт работу у тех, кто делает однообразное и быстро.

Чему хотите научиться в новом году? Напишите в комментариях.""",
"""🔮 2027-yilda nimani kutish kerak: kontent va ish

AI-kontent qayerga ketyapti:

🔹 neyroslop yanada ko'payadi va odamlar uni yanada tezroq aylantirib o'tadi
🔹 jonli hikoyalar, o'z uslubi va halollik qimmatroq bo'ladi
🔹 biznesga tobora ko'proq shunchaki "tugmani bosadigan" emas, AI bilan ishlay oladigan odamlar kerak bo'ladi
🔹 video rasmlarni siqib chiqaradi, lekin yaxshi foto baribir asos bo'lib qoladi
🔹 maydonlarning AI haqidagi qoidalari qattiqroq bo'ladi

Mening xulosam: AI o'ylay oladigan, tanlay oladigan va mijozni tushunadigan odamlarning ishini olmaydi. U bir xil va tez ish qiladiganlarning ishini oladi.

Yangi yilda nimani o'rganmoqchisiz? Izohlarda yozing.""")

EVENING[25] = P(
"""✨ Промпт: бенгальские огни

Атмосферный праздничный кадр с бенгальскими огнями в тёплом вечернем свете. Для поздравлений и сторис.

Скопируйте промпт 👇""",
"""✨ Prompt: bengal olovi

Iliq kechki yorug'likda bengal olovli atmosferali bayram kadri. Tabriklar va storislar uchun.

Promptni nusxa oling 👇""",
"Festive close-up of a young woman holding a glowing sparkler on New Year's night, warm sparks lighting up her smiling face, soft snowfall, dark blue evening background with golden bokeh lights, cozy winter coat and knitted hat, magical joyful mood, realistic, cinematic lighting, vertical 9:16",
"💡 Формат 9:16 сразу подходит для сторис и Reels.",
"💡 9:16 formati storis va Reels uchun darrov mos keladi.")

# ===================== 26-DEKABR (Сб) =====================
MORNING[26] = T(
"""⏰ Последняя неделя для новогодней нейрофотосессии

До Нового года меньше недели. Если вы хотели праздничные фото, сейчас самое время.

Что ещё можно успеть:
✨ фото у ёлки для поздравительного поста
✨ новогодняя аватарка
✨ праздничные фото товара для последних продаж года
✨ поздравление от Деда Мороза для ребёнка
✨ сертификат на нейрофотосессию в подарок

После 31 декабря новогодние фото уже не так актуальны. Не откладывайте.

""" + DM_RU,
"""⏰ Yangi yil neyrofotosessiyasi uchun oxirgi hafta

Yangi yilgacha bir haftadan kam qoldi. Bayram rasmlarini xohlagan bo'lsangiz, hozir eng to'g'ri vaqt.

Yana nimaga ulgurish mumkin:
✨ tabrik posti uchun archa yonidagi rasm
✨ Yangi yil avatari
✨ yilning oxirgi sotuvlari uchun mahsulotning bayram rasmlari
✨ bola uchun Qor bobodan tabrik
✨ sovg'a sifatida neyrofotosessiya sertifikati

31-dekabrdan keyin Yangi yil rasmlari unchalik dolzarb emas. Kechiktirmang.

""" + DM_UZ)

EVENING[26] = T(
"""🗓 Что постить с 1 по 10 января

Праздники это время, когда людям скучно и они много сидят в телефоне. Хороший момент быть на виду.

Идеи постов:
🔸 1 января: короткое поздравление и спасибо подписчикам
🔸 2-3 января: итоги вашего года, честно и с цифрами
🔸 4-5 января: планы на год, что нового будет
🔸 6-7 января: полезный совет или подборка
🔸 8-10 января: предложение для тех, кто «начинает новую жизнь»

Фото для всех этих постов можно сделать с AI заранее и запланировать публикацию. А самим отдыхать.""",
"""🗓 1-10 yanvarda nima joylash kerak

Bayramlar odamlar zerikadigan va telefonda ko'p o'tiradigan vaqt. Ko'z oldida bo'lish uchun yaxshi payt.

Post g'oyalari:
🔸 1-yanvar: qisqa tabrik va obunachilarga rahmat
🔸 2-3-yanvar: yilingiz yakunlari, halol va raqamlar bilan
🔸 4-5-yanvar: yil rejalari, nima yangilik bo'ladi
🔸 6-7-yanvar: foydali maslahat yoki to'plam
🔸 8-10-yanvar: "yangi hayot boshlayotganlar" uchun taklif

Bu postlarning hammasi uchun rasmlarni AI bilan oldindan qilib, joylashni rejalashtirish mumkin. O'zingiz esa dam oling.""")

# ===================== 27-DEKABR (Вс) =====================
MORNING[27] = POLL(
    "Какие посты хотите видеть в январе?",
    ["Больше промптов", "Больше новостей", "Польза для бизнеса", "Нейрофото и видео"],
    "Yanvarda qanday postlarni ko'rmoqchisiz?",
    ["Ko'proq promptlar", "Ko'proq yangiliklar", "Biznes uchun foyda", "Neyrofoto va video"])

EVENING[27] = T(
"""🤔 Миф: AI всё сделает сам

Многие ждут, что достаточно написать «сделай красиво», и всё готово.

На деле AI делает быстро, но не думает за вас:
🔹 он не знает, что любят ваши клиенты
🔹 он может изменить товар, лицо или надпись
🔹 он выдаёт десятки вариантов, но выбирать всё равно вам
🔹 он ошибается и уверенно выдаёт ошибку за правду

AI убирает рутину, но результат всё равно зависит от человека: от идеи, выбора и проверки.

Поэтому люди, которые умеют работать с AI, ценятся больше, чем сам AI.""",
"""🤔 Afsona: AI hammasini o'zi qiladi

Ko'pchilik "chiroyli qil" deb yozish yetarli va hammasi tayyor bo'ladi deb kutadi.

Aslida AI tez ishlaydi, lekin siz uchun o'ylamaydi:
🔹 u mijozlaringiz nimani yoqtirishini bilmaydi
🔹 u mahsulotni, yuzni yoki yozuvni o'zgartirib yuborishi mumkin
🔹 u o'nlab variant beradi, lekin tanlash baribir sizda
🔹 u xato qiladi va xatoni ishonch bilan haqiqat deb ko'rsatadi

AI odatiy ishni olib tashlaydi, lekin natija baribir odamga bog'liq: g'oya, tanlov va tekshiruvga.

Shuning uchun AI bilan ishlay oladigan odamlar AI'ning o'zidan ko'ra qimmatroq qadrlanadi.""")

# ===================== 28-DEKABR (Пн) =====================
MORNING[28] = T(
"""🔐 Кодовое слово для семьи

Перед Новым годом много звонков и сообщений. Мошенники этим пользуются: копируют голос родственника с помощью AI и просят срочно перевести деньги.

Простая защита, которую советуют эксперты по безопасности:
✅ договоритесь в семье о кодовом слове
✅ это слово знают только свои, его нельзя найти в соцсетях
✅ если звонит «сын» или «мама» и просит деньги, спросите кодовое слово

Настоящий родственник ответит сразу. Мошенник начнёт уходить от вопроса и торопить.

Договоритесь сегодня за праздничным столом. Это займёт минуту, а защитит надолго.""",
"""🔐 Oila uchun kod so'z

Yangi yil oldidan qo'ng'iroq va xabarlar ko'p bo'ladi. Firibgarlar bundan foydalanadi: AI yordamida qarindoshning ovozini nusxalab, zudlik bilan pul o'tkazishni so'rashadi.

Xavfsizlik bo'yicha mutaxassislar maslahat beradigan oddiy himoya:
✅ oilada kod so'z haqida kelishib oling
✅ bu so'zni faqat o'zingiznikilar biladi, uni ijtimoiy tarmoqlardan topib bo'lmaydi
✅ agar "o'g'lingiz" yoki "onangiz" qo'ng'iroq qilib pul so'rasa, kod so'zni so'rang

Haqiqiy qarindosh darrov javob beradi. Firibgar esa savoldan qochib, shoshiltira boshlaydi.

Bugun bayram dasturxoni atrofida kelishib oling. Bir daqiqa vaqt oladi, lekin uzoq vaqt himoya qiladi.""")

EVENING[28] = P(
"""✨ Промпт: зимний город ночью

Красивый вид праздничного города ночью сверху. Для фона, обложек и новогодних постов.

Скопируйте промпт 👇""",
"""✨ Prompt: tunda qishki shahar

Tunda bayramona shaharning tepadan chiroyli ko'rinishi. Fon, muqova va Yangi yil postlari uchun.

Promptni nusxa oling 👇""",
"Aerial night view of a modern city covered in fresh snow on New Year's Eve, glowing festive street lights, illuminated tall buildings, colorful fireworks bursting in the dark sky, light snowfall, warm golden and deep blue tones, cinematic wide shot, realistic, high detail, horizontal 16:9",
"💡 Оставьте свободное небо сверху, туда удобно поставить текст поздравления.",
"💡 Tepada bo'sh osmon qoldiring, u yerga tabrik matnini qo'yish qulay.")

# ===================== 29-DEKABR (Вт) =====================
MORNING[29] = T(
"""📝 План контента на январь за час

Начать год с готовым планом гораздо легче, чем каждый день думать, что публиковать.

Как сделать за час:
1️⃣ Отметьте в календаре важные даты января: праздники, акции, запуски
2️⃣ Решите, сколько постов в неделю реально публиковать
3️⃣ Для каждого поста запишите одну строку: тема и цель (продажа, доверие, охват)
4️⃣ Попросите AI помочь придумать заголовки и идеи
5️⃣ Сделайте с AI картинки для первых двух недель

В январе вы будете не придумывать, а просто публиковать.""",
"""📝 Bir soatda yanvar uchun kontent rejasi

Yilni tayyor reja bilan boshlash har kuni nima joylashni o'ylashdan ancha oson.

Bir soatda qanday qilish kerak:
1️⃣ Taqvimda yanvarning muhim sanalarini belgilang: bayramlar, aksiyalar, ishga tushirishlar
2️⃣ Haftasiga haqiqatan nechta post joylay olishingizni hal qiling
3️⃣ Har bir post uchun bitta qator yozing: mavzu va maqsad (sotuv, ishonch, qamrov)
4️⃣ Sarlavha va g'oyalarni o'ylab topishda AI'dan yordam so'rang
5️⃣ Birinchi ikki hafta uchun AI bilan rasmlar qiling

Yanvarda siz o'ylab topmaysiz, shunchaki joylab borasiz.""")

EVENING[29] = T(
"""💭 Что я поняла за этот год про AI-контент

Несколько мыслей, к которым я пришла, работая с AI каждый день:

🔹 Красивая картинка ещё не результат. Результат, когда она приносит клиента.
🔹 Тренды дают просмотры, а свой стиль даёт узнаваемость.
🔹 Лучший промпт пишется после десятка неудачных.
🔹 Честность окупается. Клиенты возвращаются к тем, кто не обманывает.
🔹 AI ускоряет работу, но не заменяет вкус и внимание к деталям.

И самое главное: начинать не страшно. Страшно продолжать откладывать.

А что вы поняли за этот год? Поделитесь в комментариях.""",
"""💭 Bu yil AI-kontent haqida nimani tushundim

AI bilan har kuni ishlab, kelgan bir nechta fikrim:

🔹 Chiroyli rasm hali natija emas. Natija bu u mijoz olib kelganda.
🔹 Trendlar ko'rishlar beradi, o'z uslubingiz esa taniqlilik beradi.
🔹 Eng yaxshi prompt o'nta muvaffaqiyatsizidan keyin yoziladi.
🔹 Halollik o'zini oqlaydi. Mijozlar aldamaydiganlarga qaytib keladi.
🔹 AI ishni tezlashtiradi, lekin did va detallarga e'tiborning o'rnini bosmaydi.

Va eng asosiysi: boshlash qo'rqinchli emas. Kechiktirishda davom etish qo'rqinchli.

Siz bu yil nimani tushundingiz? Izohlarda bo'lishing.""")

# ===================== 30-DEKABR (Ср) =====================
MORNING[30] = T(
"""🎄 Спасибо за этот год

Спасибо, что вы здесь, читаете, сохраняете промпты, отвечаете на опросы и пишете в комментариях.

Этот канал начинался с нескольких подписчиков, а сейчас нас уже больше тысячи. Для меня это очень ценно.

В новом году будет ещё больше полезного: промпты, новости, идеи для бизнеса и нейрофотосессии.

Желаю вам смелости пробовать новое, клиентов, которые ценят ваш труд, и времени на близких.

С наступающим Новым годом! 🎉""",
"""🎄 Shu yil uchun rahmat

Shu yerda ekaningiz, o'qiyotganingiz, promptlarni saqlayotganingiz, so'rovnomalarga javob berayotganingiz va izoh yozayotganingiz uchun rahmat.

Bu kanal bir nechta obunachidan boshlangan edi, hozir esa bizlar mingdan ko'pmiz. Men uchun bu juda qadrli.

Yangi yilda yanada ko'proq foydali narsalar bo'ladi: promptlar, yangiliklar, biznes uchun g'oyalar va neyrofotosessiyalar.

Sizga yangilikni sinab ko'rishga jasorat, mehnatingizni qadrlaydigan mijozlar va yaqinlaringiz uchun vaqt tilayman.

Kirib kelayotgan Yangi yil bilan! 🎉""")

EVENING[30] = P(
"""✨ Промпт: новогодняя аватарка

Праздничный портрет для аватарки в соцсетях. Сделайте и поставьте до полуночи 31-го 🎉

Скопируйте промпт 👇""",
"""✨ Prompt: Yangi yil avatari

Ijtimoiy tarmoqlardagi avatar uchun bayramona portret. Qiling va 31-kuni yarim tungacha qo'ying 🎉

Promptni nusxa oling 👇""",
"Festive New Year headshot portrait of a smiling person, soft warm golden bokeh lights in the background, subtle falling snow, elegant dark green velvet outfit, gentle studio-quality lighting on the face, natural skin texture, centered composition for a profile picture, realistic, high detail, square 1:1",
"💡 Загрузите своё фото как референс и укажите цвет одежды, который вам идёт.",
"💡 O'z rasmingizni referens sifatida yuklang va sizga yarashadigan kiyim rangini yozing.")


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
    day = day_number()
    table = MORNING if slot == "morning" else EVENING
    post = table.get(day)
    if not post:
        log.info("Kun %d, %s: post yo'q, hech narsa chiqmaydi", day, slot)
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
    log.info("Bot ishga tushdi. Toshkent vaqti: %s, kun: %d", now.strftime("%Y-%m-%d %H:%M"), day_number())

    while True:
        await asyncio.sleep(3600)


if __name__ == "__main__":
    asyncio.run(main())
