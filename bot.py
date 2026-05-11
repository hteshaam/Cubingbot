from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
import os

# توکن از متغیر محیطی میاد
TOKEN = os.environ.get("TOKEN")

# لینک سایت
WEBSITE_URL = "https://www.cubing.ir"
YOUTUBE_URL = "https://www.youtube.com/@YOUR_CHANNEL"
APARAT_URL = "https://www.aparat.com/@cubing"

# محصولات
products = {
    "🧊 مکعب روبیک ۳×۳": "https://www.cubing.ir/category/3x3",
    "🎲 مکعب روبیک ۲×۲": "https://www.cubing.ir/category/2x2",
    "🔷 مکعب روبیک ۴×۴": "https://www.cubing.ir/category/4x4",
    "💎 مکعب روبیک ۵×۵": "https://www.cubing.ir/category/5x5",
    "⚡ مکعب روبیک سرعتی": "https://www.cubing.ir/category/speed",
    "🌈 مکعب روبیک مگنتیک": "https://www.cubing.ir/category/magnetic",
    "🎨 کاستوم و لوازم جانبی": "https://www.cubing.ir/category/accessories",
}

# آموزش‌ها
tutorials = {
    "📚 آموزش مبتدی ۳×۳": "https://www.cubing.ir/tutorial/beginner-3x3",
    "🚀 آموزش سریع CFOP": "https://www.cubing.ir/tutorial/cfop",
    "🔄 آموزش ۴×۴": "https://www.cubing.ir/tutorial/4x4",
    "🎯 آموزش ۲×۲": "https://www.cubing.ir/tutorial/2x2",
    "📺 کانال یوتیوب": "https://www.youtube.com/@hteshaam",
    "🎬 کانال آپارات": "https://www.aparat.com/cubing",
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🛒 خرید مکعب روبیک", callback_data="products")],
        [InlineKeyboardButton("📖 آموزش‌های رایگان", callback_data="tutorials")],
        [InlineKeyboardButton("📞 تماس با ما", callback_data="contact")],
        [InlineKeyboardButton("ℹ️ درباره ما", callback_data="about")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "🎉 سلام! به کیوبینگ خوش اومدی!\n\n"
        "🧊 ما انواع مکعب روبیک رو با بهترین قیمت داریم\n"
        "📚 آموزش رایگان حل مکعب رو هم براتون قرار دادیم\n\n"
        "چه کاری میتونم برات انجام بدم؟",
        reply_markup=reply_markup
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == "products":
        keyboard = [[InlineKeyboardButton(name, url=url)] for name, url in products.items()]
        keyboard.append([InlineKeyboardButton("🔙 بازگشت", callback_data="back")])
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "🛒 محصولات ما:\nیکی رو انتخاب کن تا بری توی سایت:",
            reply_markup=reply_markup
        )
    
    elif query.data == "tutorials":
        keyboard = [[InlineKeyboardButton(name, url=url)] for name, url in tutorials.items()]
        keyboard.append([InlineKeyboardButton("🔙 بازگشت", callback_data="back")])
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "📖 آموزش‌های رایگان:\nیکی رو انتخاب کن و یاد بگیر:",
            reply_markup=reply_markup
        )
    
    elif query.data == "contact":
        keyboard = [
            [InlineKeyboardButton("💬 تلگرام", url="https://t.me/cubing")],
            [InlineKeyboardButton("📱 اینستاگرام", url="https://instagram.com/cubing.ir")],
            [InlineKeyboardButton("🌐 سایت", url=WEBSITE_URL)],
            [InlineKeyboardButton("🔙 بازگشت", callback_data="back")],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "📞 با ما در تماس باش:",
            reply_markup=reply_markup
        )
    
    elif query.data == …
