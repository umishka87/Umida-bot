# -*- coding: utf-8 -*-
"""
Umida AI Content bot — v6.0
30 kunlik sikl, kuniga 2 post (10:00 va 19:00 Toshkent = 05:00 va 14:00 UTC).
Ertalab: dars / yangilik / pul ishlash. Kechqurun: har kuni tayyor PROMPT (nusxa olinadigan blok).
Har bir post ostida CTA (Instagram) bor.
"""

import os
import logging
import asyncio
from datetime import datetime, date, timezone, timedelta

import requests
from telegram import Bot
from telegram.constants import ParseMode
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from apscheduler.triggers.interval import IntervalTrigger

# ============================================
# SOZLAMALAR
# ============================================
logging.basicConfig(
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.environ["BOT_TOKEN"]
UNSPLASH_ACCESS_KEY = os.environ.get("UNSPLASH_ACCESS_KEY", "")
CHANNEL_USERNAME = os.environ.get("CHANNEL_USERNAME", "@AiContentCreatorUZ")

CYCLE_DAYS = 30
EPOCH = date(2026, 1, 1)               # sikl shu sanadan hisoblanadi (fayl kerak emas)
TELEGRAM_CAPTION_LIMIT = 1024
PUBLISH_ON_STARTUP = False             # True qilsangiz, ishga tushganda darrov post qiladi

INSTAGRAM_URL = "https://www.instagram.com/umishka_abdukarimova?utm_source=qr"

HASHTAGS = ("#uzbekistan #tashkent #toshkent #uzb #uzbek #uzbekiston #tashkentcity "
            "#andijon #namangan #samarkand #buxoro #fargona "
            "#telegram_yulduzlari #zortv #yulduzlari "
            "#uzbekcha #uzbegim #uzbeks #uzbekistan_inst")

CTA_LINES = [
    "📲 Har kuni foydali AI darslar shu yerda. Instagram sahifamga ham qo'shiling:",
    "❓ Savolingiz bo'lsa Instagram'da yozing, javob beraman:",
    "🔥 Ko'proq namuna va ish natijalarim Instagram'da:",
    "💡 Yangi kontentdan xabardor bo'ling. Instagram:",
    "🙌 Yoqdimi? Instagram sahifamga obuna bo'ling:",
    "📸 Kundalik AI kontent Instagram'da ham bor:",
]

bot = Bot(token=BOT_TOKEN)


# ============================================
# SIKL KUNI
# ============================================
def cycle_day() -> int:
    """Bugungi sikl kuni: 1..30. Fiksirlangan sanadan hisoblanadi, redeploy'da nolga tushmaydi."""
    return (date.today() - EPOCH).days % CYCLE_DAYS + 1


def get_cta(day: int) -> str:
    line = CTA_LINES[(day - 1) % len(CTA_LINES)]
    return f"{line}\n{INSTAGRAM_URL}"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ============================================
# ERTALABKI POSTLAR (30 ta) — oddiy matn
# ============================================
MORNING_POSTS = [
    # ---- BLOK 1: ChatGPT (kun 1-5) ----
    {"img": "artificial intelligence technology", "text":
"""ChatGPT bilan rasm yaratish 🎨

Bugundan boshlab 25 kun davomida eng mashhur AI rasm vositalarini o'rganamiz. Birinchisi — ChatGPT.

ChatGPT ichida rasm yaratish modeli bor (gpt-image-2). U nima qila oladi:
• matndan chiroyli rasm yaratadi
• rasm ustiga o'qiladigan yozuv chiqaradi
• o'z rasmingizni tahrirlaydi (fon, ranglar)
• yuqori sifat (2K)

Nimalar mumkin emas:
• real mashhur odamlar yuzi (bloklaydi)
• deepfake, zo'ravonlik, erotika

Nima uchun ishlatamiz: mahsulot rasmi, post uchun rasm, video oblojkasi.

⚠️ Bepul limit bor, lekin u tez-tez o'zgaradi. Aniq holatni ilovada tekshiring.

Ertaga: ChatGPT'da to'g'ri prompt qanday yoziladi."""},

    {"img": "writing notes desk plan", "text":
"""ChatGPT uchun prompt qanday yoziladi ✍️

Yaxshi rasm = yaxshi tavsif. ChatGPT oddiy gapni ham tushunadi, lekin aniq yozsangiz natija zo'r bo'ladi.

Yaxshi promptda 4 narsa bo'lsin:
1. Nima (mahsulot yoki obyekt)
2. Qayerda (fon, joy)
3. Yorug'lik va uslub (soft light, studio, minimal)
4. Format (4:5, 1:1, 16:9)

Misol:
"Atir shishasi, oq marmar fonda, yumshoq tabiiy yorug'lik, minimal, studiya sifati, 4:5"

Maslahat: ingliz tilida yozsangiz natija ko'pincha aniqroq. Kerak bo'lsa ChatGPT'dan promptni ingliz tiliga o'girishni so'rang.

Bugun kechqurun tayyor prompt beraman, sinab ko'rasiz.

⚠️ Natija darrov ideal bo'lmasligi mumkin — 2-3 marta qayta urinib ko'ring."""},

    {"img": "social media phone creator", "text":
"""AI kichik kreatorlarni katta o'yinchi qildi 📈

So'nggi paytda ijtimoiy tarmoqlarda qiziq holat: endi katta byudjet shart emas. AI oddiy kreatorga ham professional ko'rinishdagi kontent yaratish imkonini berdi.

2026-da eng ko'p ko'rilayotgan kontent — jonli, tabiiy va tez tayyorlangan videolar. Sayqallangan, qimmat reklama emas, aynan "insoniy" kontent yutyapti.

Xulosa oddiy: g'oya va tezlik pul va uskunadan muhimroq. AI sizga tezlikni beradi, g'oyani esa siz qo'shasiz.

Siz ham bugun bitta rasm yoki video yaratib ko'ring. Boshlash — eng qiyin qadam.

⚠️ Trendlar tez o'zgaradi, lekin "tabiiylik yutadi" qoidasi qoladi."""},

    {"img": "online shopping marketplace", "text":
"""AI bilan pul ishlash: Marketplace infografikasi 🛒

Uzum, Wildberries, Ozon'da minglab sotuvchi bor. Hammasiga bitta narsa kerak: kartochka chiroyli ko'rinsin va sotilsin.

Infografika — bu mahsulot rasmi ustidagi qisqa ma'lumot: afzallik, o'lcham, tarkib. Aynan shu sotuvni oshiradi.

Kim sotib oladi: marketplace sotuvchilari, kichik do'konlar, dizayneri yo'q tadbirkorlar.

Qanday boshlash:
1. 2-3 ta namuna kartochka tayyorlang.
2. Portfolio qiling.
3. Sotuvchilarga yozib, namunani ko'rsating.

Muhim: pul kartochka uchun to'lanadi, tugma bosgani uchun emas. Siz xizmat va tezlik sotasiz. AI faqat ishni tezlashtiradi.

Eng oson kirish yo'li: buyurtma ko'p, boshlash arzon."""},

    {"img": "podcast microphone studio", "text":
"""TikTok jonli savdoda AI ovozlarini taqiqladi 🎙

Qiziq yangilik: TikTok jonli savdo (live shopping) efirlarida AI ovozlar va oldindan yozilgan audiodan foydalanishni taqiqladi. Endi efirda host real vaqtda, jonli gapirishi kerak.

Sababi oddiy: odamlar jonli, haqiqiy muloqotni xohlaydi. AI hamma joyda ham o'rinli emas.

Bu bizga nima o'rgatadi? AI — kuchli vosita, lekin uni qayerda ishlatishni bilish kerak. Rasm, montaj, matn uchun — zo'r. Jonli muloqot o'rniga — yo'q.

Aqlli kreator AI'ni to'g'ri joyda ishlatadi.

⚠️ Platforma qoidalari o'zgarib turadi, e'lonlarni kuzatib boring."""},

    # ---- BLOK 2: Nano Banana (kun 6-10) ----
    {"img": "google technology app", "text":
"""Nano Banana — Google'ning rasm vositasi 🍌

Ikkinchi vositamiz — Nano Banana. Bu Google Gemini ichidagi rasm yaratish va tahrirlash modeli.

Gemini ilovasida "Rasm yaratish" bo'limida uch rejim bor: Fast, Thinking va Pro. Ko'pchilik uchun Fast (Nano Banana 2) yetarli.

U nimada kuchli:
• tayyor rasmni tahrirlash (fon almashtirish, ortiqchani olib tashlash)
• eski suratlarni tiklash
• rasm ustiga aniq yozuv (hatto boshqa tillarda)
• yuqori sifat

Nima uchun ishlatamiz: mavjud fotoni tozalash, fon almashtirish, retush.

Muhim: har bir rasmda ko'rinmas SynthID belgisi bo'ladi (AI ekanini bildiradi).

Ertaga: Nano Banana uchun prompt qanday yoziladi."""},

    {"img": "photo editing software", "text":
"""Nano Banana uchun prompt ✍️

Nano Banana'ning kuchi — tahrirlash. Ya'ni siz rasm yuklab, "nima o'zgartirishni" aytasiz.

Tahrirlash uchun oddiy buyruq bering:
• "fonni oq studiya foniga almashtir"
• "orqadagi odamni olib tashla"
• "rasmni yorqinroq va tiniqroq qil"
• "bu eski suratni tikla va ranglarni tirilt"

Yangi rasm yaratish uchun esa oddiy ChatGPT qoidasi ishlaydi: nima, qayerda, yorug'lik, format.

Maslahat: bitta buyruqda bitta o'zgarish yozing. Natija aniqroq chiqadi.

Bugun kechqurun tayyor prompt beraman.

⚠️ Gemini bepul limit bilan ishlaydi, aniq holatni ilovada tekshiring."""},

    {"img": "privacy data security", "text":
"""Meta yangi AI vositasini bir necha kunda o'chirdi ⚠️

Qiziq voqea: Meta "Muse Image" degan AI rasm vositasini chiqardi. Unda bir funksiya bor edi — boshqa odamning ochiq Instagram rasmlaridan AI rasm yaratish mumkin edi.

Odamlar buni yoqtirmadi: bu shaxsiy rasmlarni ruxsatsiz ishlatish edi. Katta norozilikdan so'ng Meta bu funksiyani bir necha kunda olib tashladi va "xato qildik" dedi.

Bu bizga nimani o'rgatadi? AI kuchli, lekin shaxsiy chegara muhim. Boshqaning rasmini ruxsatsiz ishlatmang. O'zingiznikini himoya qiling.

Axloq — kreator obro'sining asosi."""},

    {"img": "marketing target advertising", "text":
"""AI bilan pul ishlash: Reklama kreativlari 🎯

Har qanday biznes reklama beradi. Reklama uchun doim yangi banner kerak, chunki eski reklama tez "charchaydi".

Kreativ — bu target reklama uchun rasm yoki banner. Unda jozibali sarlavha, mahsulot va harakatga chaqiruv bo'ladi.

Kim sotib oladi: SMM mutaxassislar, reklama beradigan kichik biznes, agentliklar.

Qanday boshlash:
1. 3-4 xil uslubda namuna kreativ tayyorlang.
2. SMM mutaxassislarga taklif qiling.
3. Bittalab emas, paket qilib soting (masalan oyiga 10 ta).

Muhim: bu yerda pul doimiylikdan chiqadi. Bir mijoz har oy kreativ oladi, ya'ni uzoq muddat pul keltiradi.

G'oya va did siznikida — aynan shuning uchun to'laydilar."""},

    {"img": "miniature toy figurine", "text":
"""Butun dunyo AI bilan "figurka" yasayapti 🧸

So'nggi oylarda internetda qiziq trend: odamlar o'z suratlarini AI orqali kichik kolleksion figurkaga yoki eski uslubdagi studiya portretiga aylantiryapti.

Google'ning Nano Banana modeli aynan shu bilan mashhur bo'ldi — bitta buyruq bilan suratingizni retro yoki figurka uslubiga o'giradi.

Nega bu muhim? Chunki bu oddiy, qiziqarli va tez tarqaladi. Ana shunday yengil kontent obunachi yig'ishda yaxshi ishlaydi.

Siz ham o'z suratingiz bilan sinab ko'ring va natijani do'stlaringizga ulashing.

⚠️ Shaxsiy suratlar bilan ishlaganda ehtiyot bo'ling, faqat o'zingiznikini ishlating."""},

    # ---- BLOK 3: Seedream (kun 11-15) ----
    {"img": "abstract technology waves", "text":
"""Seedream — ByteDance'ning rasm modeli 🌊

Uchinchi vositamiz — Seedream (TikTok'ni yaratgan ByteDance kompaniyasidan). So'nggi avlodlari (4.5 va 5.0) juda kuchli.

U nimada zo'r:
• juda tez ishlaydi (bir necha soniya)
• yuqori sifat, 4K gacha
• bir buyruqda bir nechta mos rasm yaratadi
• tahrirlash va matn chiqarish yaxshi

Nima uchun ishlatamiz: reklama vizuali, bir uslubdagi rasmlar to'plami, mahsulot rasmlari.

Seedream'ni turli AI platformalar orqali sinash mumkin, ba'zilarida bepul.

⚠️ Bepul imkoniyatlar saytdan saytga farq qiladi, aniq holatni tekshiring.

Ertaga: Seedream uchun prompt qanday yoziladi."""},

    {"img": "poster graphic design", "text":
"""Seedream uchun prompt ✍️

Seedream aniq va batafsil tavsifni yaxshi ko'radi. Ayniqsa reklama va matnli dizayn uchun kuchli.

Yaxshi promptda shularni ayting:
• mavzu (nima)
• joylashuv (grid, poster, triptix)
• matn joyi (sarlavha, kichik matn, CTA)
• uslub va ranglar

Matn kerak bo'lsa, uni qo'shtirnoq ichiga oling:
"... sarlavha: 'YOZGI CHEGIRMA' ..."

Misol:
"Poster, oq fon, yuqorida sarlavha: 'NEW COLLECTION', pastda mahsulot, minimal, zamonaviy, 4K"

Bugun kechqurun tayyor prompt beraman.

⚠️ Har doim natijadagi matnni tekshiring, AI ba'zan harf xato yozadi."""},

    {"img": "video camera production", "text":
"""AI endi rasmni videoga aylantiryapti 🎬

Qiziq yo'nalish: 2026-da ko'plab platformalar rasmni jonli videoga aylantirish imkonini qo'shdi. Masalan X (Twitter)'ning Grok vositasi bir nechta rasmdan 30 soniyagacha video yaratadi. Google Photos ichida ham qisqa videoni tahrirlash paydo bo'ldi.

Bu nima degani? Endi bitta chiroyli rasmdan qisqa Reels yoki reklama roliki yasash osonlashdi.

Bu ayniqsa video suratga olishga imkoni yo'qlar uchun katta yangilik.

Biz buni 14-kun (video bilan pul ishlash) mavzusida batafsil ko'ramiz.

⚠️ Bepul limitlar va sifat platformaga qarab farq qiladi."""},

    {"img": "video production filming", "text":
"""AI bilan pul ishlash: Video roliklar 🎬

Bugun video hammaga kerak: Reels, Shorts, reklama roliklari. Lekin suratga olish qimmat va uzoq. Aynan shu yerda imkoniyat bor.

AI bilan nima qilish mumkin:
• rasmni jonlantirish (rasmdan qisqa video)
• matndan video
• mahsulot uchun qisqa reklama roliki

Kim sotib oladi: bloggerlar, kichik biznes, SMM mutaxassislar, onlayn do'konlar.

Qanday boshlash:
1. 2-3 ta namuna rolik yarating.
2. Instagram yoki Telegram'da ko'rsating.
3. Kichik bizneslarga "video kerakmi?" deb taklif qiling.

Muhim: mijoz tayyor rolik uchun to'laydi. U dastur o'rganishni emas, natijani xohlaydi. Siz uning vaqtini tejaysiz.

⚠️ Bepul limitlar tez o'zgaradi, saytda tekshiring."""},

    {"img": "retro vintage aesthetic", "text":
"""Nostalgiya trendi: 2026 — yangi 2016 📼

Internetda katta trend: odamlar 10 yil oldingi uslubni qaytaryapti. Eski efirlar, retro montaj, 2016 yil estetikasi — bularning barchasi millionlab ko'rishlar yig'yapti.

Kreatorlar eski viral formatlarni oladi va zamonaviy ko'rinishda qayta ishlaydi. AI bunda yordam beradi: eski uslubdagi rasm va montajlarni tez yaratadi.

Dars: yangi g'oya har doim ham noldan boshlanmaydi. Ba'zan eski narsani yangi ko'rinishda berish yetarli.

Siz qaysi eski trendni qaytara olasiz? O'ylab ko'ring.

⚠️ Trend tez o'tadi — tez harakat qiling."""},

    # ---- BLOK 4: Ideogram (kun 16-20) ----
    {"img": "typography lettering design", "text":
"""Ideogram — matn uchun eng zo'ri 🔤

To'rtinchi vositamiz — Ideogram. Uning asosiy kuchi rasm ichida aniq, xatosiz yozuv chiqarish. Logo, poster, afisha, qadoq uchun eng yaxshisi.

U nimada kuchli:
• rasm ustiga to'g'ri yozilgan matn
• logo va brend grafikasi
• poster va afishalar
• turli uslublar (realistik, dizayn, 3D)

Bepul imkoniyat bor: kuniga ~10 ta generatsiya. Lekin bepul rejimda rasmlar ochiq galereyaga tushadi (hamma ko'radi) va sekinroq ishlaydi. Yopiq ish uchun pullik reja kerak.

Barcha rejimda tijorat uchun ishlatsa bo'ladi.

Ertaga: Ideogram uchun prompt qanday yoziladi."""},

    {"img": "typography poster print", "text":
"""Ideogram uchun prompt ✍️

Ideogram'da eng muhimi — kerakli matnni qo'shtirnoq ichiga olish.

Misol:
"Poster, tog' manzarasi, tepada yozuv: 'VISIT SAMARKAND', retro sayohat afishasi uslubida"

Yaxshi promptda bo'lsin:
1. Nima (logo, poster, afisha)
2. Matn (qo'shtirnoqda aniq yozing)
3. Uslub (minimal, retro, 3D, zamonaviy)
4. Ranglar

Maslahat: matn qisqa bo'lsin. Uzun jumlalarda AI harf xato qilishi mumkin.

Bugun kechqurun tayyor prompt beraman.

⚠️ Natijadagi yozuvni doim tekshiring, ayniqsa o'zbekcha matnni."""},

    {"img": "cyber security lock", "text":
"""Ehtiyot bo'ling: AI orqali akkaunt o'g'irlash 🔐

So'nggi paytda xavfsizlik bo'yicha muhim voqea bo'ldi: Instagram'ning AI yordam vositasida kamchilik topildi va bu orqali ko'plab akkauntlar xavf ostida qoldi.

Bu bizga nimani eslatadi? AI zamonida ham asosiy xavfsizlik qoidalari muhim:
• ikki bosqichli tekshiruvni (2FA) yoqing
• parolni hech kimga bermang
• shubhali havolalarga bosmang

Kreator uchun akkaunt — bu asosiy boylik. Uni himoya qiling.

Bugun 5 daqiqa vaqt ajrating va 2FA'ni yoqing.

⚠️ Bu maslahat hammaga tegishli, ayniqsa biznes akkauntlar uchun."""},

    {"img": "copywriting typewriter text", "text":
"""AI bilan pul ishlash: Kopirayting ✍️

Har bir biznesga matn kerak: post matni, mahsulot tavsifi, rolik ssenariysi, xabarnoma. Ko'pchilik buni yozolmaydi yoki vaqti yo'q. Siz shuni sotasiz.

AI bilan nima yozish mumkin:
• Instagram va Telegram postlari
• marketplace uchun mahsulot tavsifi
• video ssenariysi
• mijozlarga taklif matni

Kim sotib oladi: bloggerlar, kichik biznes, SMM mutaxassislar.

Qanday boshlash:
1. Bir nechta namuna matn yozing.
2. Xizmatingizni taklif qiling.
3. Boshqa xizmat bilan qo'shib soting (infografika + tavsif).

Muhim: AI matn beradi, lekin siz uni tekshirasiz va mijozga moslaysiz. Mijoz tayyor, xatosiz matnni oladi. Aynan shu xizmat."""},

    {"img": "youtube shorts phone", "text":
"""YouTube Shorts'da yangilik: layk endi yurakcha ❤️

Kichik lekin qiziq yangilik: YouTube Shorts'da "dislayk" tugmasini yurakcha shakldagi layk bilan almashtirdi. Salbiy fikr uchun esa "Qiziqmayman" tugmasi ishlatiladi.

Nega bu muhim? Platformalar ijobiy va yengil muhitni rag'batlantiryapti. Bu kreatorlar uchun yaxshi — kontent ko'proq layk oladi.

Umumiy dars: platformalar doim o'zgaradi. Kuzatib boring va yangi imkoniyatlarni birinchi bo'lib ishlating.

Siz Shorts yoki Reels qilyapsizmi? Bugun bittasini sinab ko'ring.

⚠️ Interfeys vaqt o'tishi bilan yana o'zgarishi mumkin."""},

    # ---- BLOK 5: Midjourney (kun 21-25) ----
    {"img": "luxury art gallery", "text":
"""Midjourney — eng chiroyli, lekin pullik 💎

Beshinchi vositamiz — Midjourney. U alohida narsa yaratadi: juda chiroyli, badiiy, o'ziga xos rasmlar. Sifati bo'yicha ko'plardan oldinda.

Lekin rostini aytaman:
• Midjourney'da bepul versiya yo'q. Faqat pullik (eng arzoni oyiga ~$10 dan boshlanadi).
• Natija zo'r bo'lishi uchun uni sozlash va vaqt sarflash kerak (personalizatsiya).

Agar to'lashga va sozlashga tayyor bo'lsangiz — natija ajoyib bo'ladi.

Agar to'lashni va kunlab sozlashni xohlamasangiz — hozircha boshqa bepul vositalarda ishlayvering, Midjourney shart emas.

Ertaga: Midjourney uchun asosiy prompt qoidalari."""},

    {"img": "midjourney digital art", "text":
"""Midjourney uchun prompt ✍️

Midjourney qisqa, aniq va badiiy tavsifni yaxshi ko'radi. Uzun gap emas, kalit so'zlar ishlaydi.

Yaxshi promptda:
1. Mavzu (nima)
2. Uslub (cinematic, oil painting, minimal)
3. Yorug'lik va kayfiyat (soft light, moody)
4. Texnik (--ar 16:9 format uchun)

Misol:
"elegant perfume bottle, cinematic lighting, luxury mood, soft shadows, minimal, --ar 4:5"

Maslahat: Midjourney ingliz tilida ishlaydi. Uslub so'zlarini qo'shsangiz natija boyroq bo'ladi.

Bugun kechqurun tayyor prompt beraman.

⚠️ Midjourney pullik — shuning uchun avval reja va byudjetni o'ylang."""},

    {"img": "design workspace creative", "text":
"""AI endi rasm emas, to'liq dizayn vositasi 🎨

Qiziq yo'nalish: yangi AI modellari endi shunchaki rasm yaratmaydi, balki kuchli tahrirlash vositasiga aylanyapti. Masalan Seedream'ning yangi avlodi rasmni qatlamlarga (layer) ajratadi, aniq nuqtani tahrirlashga imkon beradi va 10 dan ortiq tilda matn chiqaradi.

Bu nima degani? Kelajakda dizayn dasturlarini bilmasdan ham professional natija olish osonlashadi.

Siz uchun xulosa: AI vositalarini o'rganib boring. Ular juda tez rivojlanyapti, imkoniyatlar ko'payyapti.

⚠️ Ba'zi yangi imkoniyatlar avval faqat pullik yoki cheklangan bo'lishi mumkin."""},

    {"img": "social media management", "text":
"""AI bilan pul ishlash: Sahifani to'liq yuritish 📱

Bu eng barqaror daromad. Bir marta emas, har oy pul keltiradi.

Bu nima? Siz mijozning sahifasini to'liq yuritasiz:
• post uchun rasm va matn
• video oblojkalari
• profil dizayni va yagona uslub
• kontent-reja

Ya'ni tadbirkor sahifasi haqida o'ylamaydi, hammasini siz qilasiz.

Kim sotib oladi: kichik biznes egalari, vaqti yo'q tadbirkorlar, do'kon va xizmat ko'rsatuvchilar.

Qanday boshlash:
1. Bitta sahifani namuna qilib to'liq bezang.
2. "Sahifangizni to'liq yuritaman" deb oylik xizmat taklif qiling.
3. Narxni oylik belgilang.

Muhim: bu yerda siz tugma emas, xotirjamlik sotasiz. Mijoz "boshim og'rimasin" deb to'laydi. Shuning uchun eng barqaror xizmat."""},

    {"img": "consistency calendar routine", "text":
"""Sir: muntazamlik virallikdan kuchliroq 🔁

2026-da marketing tahlilchilari muhim narsani aytdi: bir marta viral bo'lgan post emas, balki muntazam, davomli kontent ko'proq ishonch qozonadi.

Ya'ni har kuni yoki har hafta chiqib turadigan, o'z hikoyasini davom ettiradigan kreator — bir martalik viral postdan qimmatliroq.

Biz aynan shuni qilyapmiz: har kuni foydali kontent. Bu uzoq muddatli ishonch demak.

Siz uchun dars: to'xtamang. Kichik boshlang, lekin muntazam boshlang.

⚠️ Natija darrov kelmaydi — sabr va davomiylik kerak."""},

    # ---- YAKUNIY 5 KUN: yangilik va hikoyalar (kun 26-30) ----
    {"img": "medical technology ai", "text":
"""AI hayot saqlayapti: soniyalarda tashxis 🏥

Yaxshi yangilik: shifokorlar AI endi ba'zi og'ir holatlarni — masalan miya qon quyilishini — skaner rasmida soniyalar ichida aniqlayotganini aytishdi, ba'zan inson ko'zi ilg'aguncha.

Bu shuni ko'rsatadiki, AI faqat rasm yoki kontent uchun emas. U tibbiyot, ta'lim, xavfsizlikda ham hayotni yaxshilayapti.

Biz AI'ni ijodda ishlatamiz, lekin uning kattaroq maqsadini ham bilib qo'ygan yaxshi.

Kelajak — AI'ni to'g'ri va foydali ishlatganlar qo'lida.

⚠️ AI tashxisi shifokor o'rnini bosmaydi, faqat yordam beradi."""},

    {"img": "compass direction choice", "text":
"""2026: eng kuchli emas, eng mos AI yutadi 🧭

Bu yilning asosiy trendi: endi "eng kuchli model" emas, "sizga eng mos model" muhim. Narx, tezlik va qulaylik — hammasi ahamiyatli.

Masalan: tez va arzon ish uchun bitta model, sifatli reklama uchun boshqasi, matnli dizayn uchun uchinchisi.

Shuning uchun biz bu oyda 5 xil vosita o'rgandik. Har biri o'z ishida kuchli.

Dars: bitta vositaga bog'lanib qolmang. Vazifaga qarab tanlang.

⚠️ Yangi modellar tez chiqadi, o'rganishda davom eting."""},

    {"img": "business office professional", "text":
"""AI sizni almashtirmaydi, lekin... 💼

Mashhur gap bor: "AI sizni almashtirmaydi. Lekin AI'dan foydalanadigan odam almashtirishi mumkin."

Bu qo'rqitish uchun emas, aksincha — imkoniyat. Kim AI'ni birinchi bo'lib o'rgansa, o'sha oldinda bo'ladi.

Siz allaqachon o'rganyapsiz — bu katta yutuq. Bu oyda 5 ta vosita, prompt yozish va pul ishlash yo'llarini ko'rdik.

Endi eng muhimi: bilimni amalda qo'llang. Bitta kichik loyiha boshlang.

Boshlagan yutadi.

⚠️ Bir kunda hammasini emas, har kuni bittadan qadamni maqsad qiling."""},

    {"img": "books learning education", "text":
"""Bir oy davomida biz nima o'rgandik 📚

Keling, sanaymiz. Bu oyda biz:
• 5 ta AI rasm vositasini o'rgandik (ChatGPT, Nano Banana, Seedream, Ideogram, Midjourney)
• har biri uchun prompt yozishni ko'rdik
• har kuni tayyor promptlar oldik
• AI bilan pul ishlashning 5 yo'lini bildik
• ko'plab qiziqarli AI yangiliklarni o'qidik

Agar shu darslarni amalda qo'llasangiz, allaqachon ko'pchilikdan oldinsiz.

Rahmat, siz bilan birga o'rganish yoqimli.

Eng yaxshisi hali oldinda. 🙌

⚠️ Saqlab qo'ying va kerak bo'lganda qayta ko'ring."""},

    {"img": "success motivation sunrise", "text":
"""Yakuniy so'z: endi navbat sizda 🚀

Bilim — bu faqat boshlanish. Asosiysi — amal.

Bugun bitta kichik qadam tashlang:
• bitta rasm yarating
• bitta promptni sinang
• yoki bitta xizmatni do'stlaringizga taklif qiling

Har kuni bittadan qadam — bir oyda katta natija beradi.

Men bu yerda sizga yordam berish uchun turibman. Savollaringizni Instagram'da yozing, birga o'rganamiz.

O'zingizga ishoning va boshlang. Siz uddalaysiz! 💪

⚠️ Muvaffaqiyat — muntazam kichik harakatlar natijasi."""},
]


# ============================================
# KECHKI POSTLAR (30 ta) — PROMPT (nusxa olinadigan blok)
# ============================================
EVENING_POSTS = [
    # ---- BLOK 1: ChatGPT ----
    {"img": "product photography studio", "title": "📸 PROMPT: Mahsulot fotosi (ChatGPT)",
     "prompt": "Professional product photo of a [mahsulot nomi] on a clean light background, soft natural lighting, studio quality, sharp focus, high detail, minimal, commercial e-commerce style, 4:5 aspect ratio",
     "note": "[mahsulot nomi] o'rniga o'z mahsulotingizni yozing (atir, telefon g'ilofi, krem). Marketplace va Instagram uchun tayyor."},

    {"img": "instagram social design", "title": "🖼 PROMPT: Instagram post rasmi (ChatGPT)",
     "prompt": "Modern Instagram post background about [mavzu], soft gradient colors, minimal shapes, clean layout with empty space for text, trendy aesthetic, 1:1 aspect ratio",
     "note": "[mavzu] o'rniga post mavzusini yozing (masalan: chegirma, motivatsiya, yangi mahsulot)."},

    {"img": "youtube thumbnail design", "title": "🎬 PROMPT: Video oblojkasi (ChatGPT)",
     "prompt": "Eye-catching video thumbnail background about [mavzu], bold colors, high contrast, dramatic lighting, empty space for a big title, professional, 16:9 aspect ratio",
     "note": "[mavzu] o'rniga video mavzusini yozing. Ustiga keyin sarlavha qo'shasiz."},

    {"img": "flat lay product", "title": "🛍 PROMPT: Mahsulot flat-lay (ChatGPT)",
     "prompt": "Top-down flat lay photo of [mahsulot] with soft shadows on a pastel background, neat composition, plenty of empty space for text, bright even lighting, 4:5 aspect ratio",
     "note": "[mahsulot] o'rniga mahsulotingizni yozing. Bo'sh joyga infografika matnini qo'shsangiz bo'ladi."},

    {"img": "professional headshot portrait", "title": "🧑 PROMPT: Professional avatar (ChatGPT)",
     "prompt": "Professional headshot portrait of a [erkak/ayol] in business casual clothing, soft studio lighting, neutral background, friendly expression, high detail, 1:1 aspect ratio",
     "note": "[erkak/ayol] tanlang. Profil rasmi yoki biznes avatar uchun."},

    # ---- BLOK 2: Nano Banana ----
    {"img": "white background product", "title": "🧹 PROMPT: Fonni tozalash (Nano Banana)",
     "prompt": "Replace the background with a clean pure white studio background, keep the product exactly the same, add a soft realistic shadow under it, professional e-commerce look",
     "note": "Avval mahsulot rasmini yuklang, keyin shu buyruqni bering. Fon oq va toza bo'ladi."},

    {"img": "photo retouch editing", "title": "✨ PROMPT: Foto retush (Nano Banana)",
     "prompt": "Retouch this photo: improve the lighting, make the colors brighter and cleaner, remove small blemishes, keep it natural and realistic, high quality",
     "note": "O'z suratingizni yuklang. Portret yoki mahsulot fotosini yaxshilash uchun."},

    {"img": "old photo restoration", "title": "🖼 PROMPT: Eski suratni tiklash (Nano Banana)",
     "prompt": "Restore this old photo: remove scratches and damage, sharpen the details, fix the faded colors, keep faces natural and realistic, high resolution",
     "note": "Eski oilaviy suratni yuklang. Bu xizmatni odamlarga sotish ham mumkin."},

    {"img": "miniature collectible figurine", "title": "🧸 PROMPT: Figurka uslubi (Nano Banana)",
     "prompt": "Turn this photo into a cute collectible miniature figurine style, soft studio lighting, detailed, placed on a small round base, keep the person recognizable",
     "note": "O'z suratingizni yuklang. Qiziqarli, tez tarqaladigan kontent uchun."},

    {"img": "fashion outfit style", "title": "👗 PROMPT: Kiyim yoki fon almashtirish (Nano Banana)",
     "prompt": "Change the outfit to [kiyim turi], keep the same person and pose, realistic fabric and lighting, natural result",
     "note": "[kiyim turi] o'rniga kerakli kiyimni yozing (masalan: elegant suit, summer dress)."},

    # ---- BLOK 3: Seedream ----
    {"img": "advertising creative banner", "title": "🎯 PROMPT: Reklama kreativi (Seedream)",
     "prompt": "Advertising creative for [mahsulot], bold modern layout, product in the center, empty headline space at the top, vibrant brand colors, high contrast, 4:5 aspect ratio",
     "note": "[mahsulot] o'rniga mahsulotni yozing. Target reklama uchun tayyor asos."},

    {"img": "promotional poster design", "title": "📢 PROMPT: Reklama posteri (Seedream)",
     "prompt": "Promotional poster, clean background, headline text at the top: '[SARLAVHA]', product photo below, modern minimal design, high legibility, 4:5 aspect ratio",
     "note": "[SARLAVHA] o'rniga o'z matningizni yozing (masalan: YOZGI CHEGIRMA)."},

    {"img": "luxury product hero", "title": "💎 PROMPT: Premium mahsulot rasmi (Seedream)",
     "prompt": "Premium hero shot of [mahsulot], dramatic studio lighting, elegant reflective surface, luxury mood, ultra detailed, 4K quality, 4:5 aspect ratio",
     "note": "[mahsulot] o'rniga mahsulotni yozing. Yuqori sifatli, qimmat ko'rinish uchun."},

    {"img": "lifestyle product cozy", "title": "🌿 PROMPT: Lifestyle sahna (Seedream)",
     "prompt": "Lifestyle scene with [mahsulot] in a cozy real setting, natural window light, warm tones, authentic mood, high detail, 4:5 aspect ratio",
     "note": "[mahsulot] o'rniga mahsulotni yozing. Tabiiy, jonli reklama uchun."},

    {"img": "branding style set", "title": "🎞 PROMPT: Bir uslubdagi to'plam (Seedream)",
     "prompt": "Create a set of matching images for [brend/mavzu], consistent color palette and style, minimal modern aesthetic, social media ready, 1:1 aspect ratio",
     "note": "[brend/mavzu] o'rniga brendingiz yoki mavzuni yozing. Yagona uslubli feed uchun."},

    # ---- BLOK 4: Ideogram ----
    {"img": "logo minimal design", "title": "🔤 PROMPT: Logo (Ideogram)",
     "prompt": "Minimal modern logo for [brend nomi], clean typography, simple icon, [rang] and white color scheme, vector style, flat design, on a white background",
     "note": "[brend nomi] va [rang] o'rniga o'zingiznikini yozing. Logo g'oyalari uchun."},

    {"img": "event poster typography", "title": "🖋 PROMPT: Matnli poster (Ideogram)",
     "prompt": "Event poster with bold readable text '[MATN]', modern design, balanced layout, attractive colors, clean typography, 4:5 aspect ratio",
     "note": "[MATN] o'rniga afisha matnini yozing (masalan: OCHILISH 5-SENTABR)."},

    {"img": "cafe menu design", "title": "☕ PROMPT: Kafe menyusi (Ideogram)",
     "prompt": "Elegant cafe menu design with readable text, sections for drinks and food, warm cozy colors, clean layout, decorative but legible typography, vertical format",
     "note": "Kafe va restoran uchun menyu asosi. Keyin o'z narx va nomlaringizni qo'shasiz."},

    {"img": "sale banner discount", "title": "🏷 PROMPT: Chegirma banneri (Ideogram)",
     "prompt": "Sale banner with large bold text '[CHEGIRMA MATNI]', energetic colors, modern design, clear call to action, high legibility, 1:1 aspect ratio",
     "note": "[CHEGIRMA MATNI] o'rniga yozing (masalan: -50% BUGUN)."},

    {"img": "business card design", "title": "💳 PROMPT: Vizitka (Ideogram)",
     "prompt": "Professional business card design for [kasb], name text '[ISM]', clean minimal layout, modern typography, elegant colors, horizontal format",
     "note": "[kasb] va [ISM] o'rniga o'zingiznikini yozing."},

    # ---- BLOK 5: Midjourney ----
    {"img": "artistic portrait fine art", "title": "🎨 PROMPT: Badiiy portret (Midjourney)",
     "prompt": "artistic portrait of a [erkak/ayol], cinematic lighting, dramatic mood, fine art photography, elegant, highly detailed, --ar 4:5",
     "note": "[erkak/ayol] tanlang. Eslatma: Midjourney pullik, avval byudjetni o'ylang."},

    {"img": "cinematic landscape golden", "title": "🎬 PROMPT: Kinematik sahna (Midjourney)",
     "prompt": "cinematic scene of [manzara], golden hour light, atmospheric, film photography style, rich colors, ultra detailed, --ar 16:9",
     "note": "[manzara] o'rniga manzarani yozing (masalan: mountain lake, old city street)."},

    {"img": "luxury brand visual", "title": "💼 PROMPT: Brend vizuali (Midjourney)",
     "prompt": "premium brand visual for [mahsulot], luxury aesthetic, soft studio lighting, elegant composition, minimal, high-end advertising style, --ar 4:5",
     "note": "[mahsulot] o'rniga mahsulotni yozing. Qimmat brendlar uslubi uchun."},

    {"img": "abstract wall art print", "title": "🖼 PROMPT: Print uchun art (Midjourney)",
     "prompt": "beautiful abstract art for a wall print, [rang] color palette, modern elegant style, balanced composition, high resolution, --ar 3:4",
     "note": "[rang] o'rniga rang yozing. Poster va futbolka printlari uchun."},

    {"img": "aesthetic moody photography", "title": "🌙 PROMPT: Estetik kayfiyat (Midjourney)",
     "prompt": "aesthetic moody photograph of [mavzu], soft muted tones, dreamy atmosphere, editorial style, artistic, highly detailed, --ar 4:5",
     "note": "[mavzu] o'rniga mavzuni yozing. Estetik feed va moodboard uchun."},

    # ---- YAKUNIY 5 KUN: universal promptlar ----
    {"img": "content calendar plan", "title": "🗓 PROMPT: Kontent-reja (universal)",
     "prompt": "Act as a social media expert. Create a 7-day content plan for my [soha] page. For each day give: a post idea, a short caption, and 5 relevant hashtags. Keep it simple and engaging.",
     "note": "[soha] o'rniga sohangizni yozing (masalan: beauty salon, onlayn do'kon). ChatGPT yoki Gemini'ga bering."},

    {"img": "writing laptop caption", "title": "✍️ PROMPT: Post uchun matn (universal)",
     "prompt": "Write 3 short engaging Instagram captions about [mavzu]. Friendly tone, include a question to boost comments, and add a clear call to action.",
     "note": "[mavzu] o'rniga mavzuni yozing. 3 xil variant olasiz."},

    {"img": "ecommerce product listing", "title": "🛒 PROMPT: Mahsulot tavsifi (universal)",
     "prompt": "Write a clear selling product description for [mahsulot]. Include the main benefits, who it is for, and why to buy it. Keep it short and persuasive.",
     "note": "[mahsulot] o'rniga mahsulotni yozing. Marketplace uchun tayyor tavsif."},

    {"img": "video filming reels", "title": "🎬 PROMPT: Reels ssenariysi (universal)",
     "prompt": "Write a 30-second Reels script about [mavzu]. Give a strong hook in the first line, 3 short main points, and a call to action at the end.",
     "note": "[mavzu] o'rniga mavzuni yozing. Qisqa video uchun ssenariy."},

    {"img": "ideas brainstorm creative", "title": "💡 PROMPT: G'oyalar generatori (universal)",
     "prompt": "Give me 10 fresh content ideas for [soha] that can go viral. For each idea, add one sentence explaining why it works.",
     "note": "[soha] o'rniga sohangizni yozing. Kontent g'oyalari tugaganda ishlating."},
]


# ============================================
# UNSPLASH RASM
# ============================================
def get_image_url(query: str):
    if not UNSPLASH_ACCESS_KEY:
        return None
    try:
        r = requests.get(
            "https://api.unsplash.com/photos/random",
            headers={"Authorization": f"Client-ID {UNSPLASH_ACCESS_KEY}"},
            params={"query": query, "orientation": "landscape"},
            timeout=10,
        )
        r.raise_for_status()
        return r.json()["urls"]["regular"]
    except Exception as e:
        logger.error("Rasm olishda xato (%s): %s", query, e)
        return None


# ============================================
# PUBLIKATSIYA
# ============================================
async def publish_morning():
    day = cycle_day()
    post = MORNING_POSTS[day - 1]
    logger.info("📰 Ertalab, sikl kuni %s", day)

    body = post["text"] + "\n\n" + get_cta(day) + "\n\n" + HASHTAGS
    img = get_image_url(post["img"])
    try:
        if img and len(body) <= TELEGRAM_CAPTION_LIMIT:
            await bot.send_photo(chat_id=CHANNEL_USERNAME, photo=img, caption=body)
            logger.info("Ertalab rasm bilan (%s belgi)", len(body))
        else:
            await bot.send_message(chat_id=CHANNEL_USERNAME, text=body,
                                   disable_web_page_preview=True)
            logger.info("Ertalab matn bilan (%s belgi)", len(body))
    except Exception as e:
        logger.error("Ertalab publikatsiya xatosi: %s", e)


async def publish_evening():
    day = cycle_day()
    post = EVENING_POSTS[day - 1]
    logger.info("🎨 Kechqurun, sikl kuni %s", day)

    caption = (
        esc(post["title"])
        + "\n\nPROMPT (nusxa oling):\n"
        + "<pre>" + esc(post["prompt"]) + "</pre>\n\n"
        + esc(post["note"]) + "\n\n"
        + esc(get_cta(day)) + "\n\n"
        + esc(HASHTAGS)
    )
    img = get_image_url(post["img"])
    try:
        if img and len(caption) <= TELEGRAM_CAPTION_LIMIT:
            await bot.send_photo(chat_id=CHANNEL_USERNAME, photo=img, caption=caption,
                                 parse_mode=ParseMode.HTML)
            logger.info("Kechqurun rasm bilan (%s belgi)", len(caption))
        else:
            await bot.send_message(chat_id=CHANNEL_USERNAME, text=caption,
                                   parse_mode=ParseMode.HTML, disable_web_page_preview=True)
            logger.info("Kechqurun matn bilan (%s belgi)", len(caption))
    except Exception as e:
        logger.error("Kechqurun publikatsiya xatosi: %s", e)


async def keep_alive_ping():
    tz = timezone(timedelta(hours=5))
    logger.info("💚 Keep-alive — Toshkent %s", datetime.now(tz).strftime("%H:%M"))


# ============================================
# MAIN
# ============================================
async def main():
    await bot.initialize()
    me = await bot.get_me()
    logger.info("Bot ulandi: @%s", me.username)
    logger.info("Bugun sikl kuni: %s / %s", cycle_day(), CYCLE_DAYS)

    if PUBLISH_ON_STARTUP:
        await publish_morning()

    scheduler = AsyncIOScheduler(
        timezone="UTC",
        job_defaults={"misfire_grace_time": 3600, "coalesce": True},
    )
    scheduler.add_job(publish_morning, CronTrigger(hour=5, minute=0, timezone="UTC"),
                      id="morning", replace_existing=True)
    scheduler.add_job(publish_evening, CronTrigger(hour=14, minute=0, timezone="UTC"),
                      id="evening", replace_existing=True)
    scheduler.add_job(keep_alive_ping, IntervalTrigger(minutes=10),
                      id="keep_alive", replace_existing=True)
    scheduler.start()

    logger.info("🚀 Bot v6.0 ishga tushdi. Ertalab 10:00, kechqurun 19:00 (Toshkent).")
    while True:
        await asyncio.sleep(3600)


if __name__ == "__main__":
    asyncio.run(main())
