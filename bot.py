import asyncio
import logging
import json
import os
from datetime import datetime
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from aiogram.filters import Command
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
from aiohttp import web

# ========== КОНФИГУРАЦИЯ ==========
TOKEN = "8551601955:AAEpLBDfabhlxuqeKdstFulx9BkDgEoLJto"

# ДОМЕН ВЫДАСТ BOT-HOST.RU АВТОМАТИЧЕСКИ
# После загрузки файлов, замени на свой домен (например: https://bot1234.bothost.tech)
DOMAIN = "https://ТВОЙ_ДОМЕН.bothost.tech"  # ЗАМЕНИ ПОСЛЕ ПОЛУЧЕНИЯ
WEBHOOK_PATH = "/webhook"
WEBHOOK_URL = f"{DOMAIN}{WEBHOOK_PATH}"

logging.basicConfig(level=logging.INFO)

bot = Bot(token=TOKEN)
dp = Dispatcher()

HISTORY_FILE = "purchases.json"
PHOTO_PATH = "Start.jpg"

# ========== ФУНКЦИИ ==========
def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_history(history):
    with open(HISTORY_FILE, 'w', encoding='utf-8') as f:
        json.dump(history, f, ensure_ascii=False, indent=2)

def add_purchase(user_id, item):
    history = load_history()
    user_id_str = str(user_id)
    if user_id_str not in history:
        history[user_id_str] = []
    history[user_id_str].append({
        "item": item,
        "date": datetime.now().strftime("%d.%m.%Y %H:%M")
    })
    save_history(history)

# ========== КЛАВИАТУРЫ ==========
def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛍️ ТОВАРЫ", callback_data="shop")],
        [InlineKeyboardButton(text="🌐 MINI APP", web_app=WebAppInfo(url=f"{DOMAIN}/index.html"))],
        [InlineKeyboardButton(text="👤 КАБИНЕТ", callback_data="cabinet")],
        [InlineKeyboardButton(text="🛟 ПОДДЕРЖКА", callback_data="support")],
    ])

def shop_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🎮 PUBG", callback_data="pubg")],
        [InlineKeyboardButton(text="🔫 Roblox", callback_data="roblox")],
        [InlineKeyboardButton(text="💎 Brawl Stars", callback_data="brawl")],
        [InlineKeyboardButton(text="🔫 Standoff 2", callback_data="standoff")],
        [InlineKeyboardButton(text="🎵 My Singing Monsters", callback_data="msm")],
        [InlineKeyboardButton(text="⭐ Telegram Stars", callback_data="stars")],
        [InlineKeyboardButton(text="🤖 ChatGPT", callback_data="chatgpt")],
        [InlineKeyboardButton(text="◀️ ГЛАВНОЕ МЕНЮ", callback_data="back")],
    ])

def pubg_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="60 UC", callback_data="pubg_60")],
        [InlineKeyboardButton(text="6000 UC", callback_data="pubg_6000")],
        [InlineKeyboardButton(text="12000 UC", callback_data="pubg_12000")],
        [InlineKeyboardButton(text="18000 UC", callback_data="pubg_18000")],
        [InlineKeyboardButton(text="◀️ НАЗАД", callback_data="shop")],
    ])

def roblox_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="100 Robux", callback_data="roblox_100")],
        [InlineKeyboardButton(text="200 Robux", callback_data="roblox_200")],
        [InlineKeyboardButton(text="300 Robux", callback_data="roblox_300")],
        [InlineKeyboardButton(text="800 Robux", callback_data="roblox_800")],
        [InlineKeyboardButton(text="2000 Robux", callback_data="roblox_2000")],
        [InlineKeyboardButton(text="4500 Robux", callback_data="roblox_4500")],
        [InlineKeyboardButton(text="10000 Robux", callback_data="roblox_10000")],
        [InlineKeyboardButton(text="◀️ НАЗАД", callback_data="shop")],
    ])

def brawl_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🎫 Brawl Pass", callback_data="brawl_pass")],
        [InlineKeyboardButton(text="🎫 Brawl Pass Plus", callback_data="brawl_pass_plus")],
        [InlineKeyboardButton(text="30 Гемов", callback_data="brawl_30")],
        [InlineKeyboardButton(text="80 Гемов", callback_data="brawl_80")],
        [InlineKeyboardButton(text="170 Гемов", callback_data="brawl_170")],
        [InlineKeyboardButton(text="360 Гемов", callback_data="brawl_360")],
        [InlineKeyboardButton(text="950 Гемов", callback_data="brawl_950")],
        [InlineKeyboardButton(text="2000 Гемов", callback_data="brawl_2000")],
        [InlineKeyboardButton(text="◀️ НАЗАД", callback_data="shop")],
    ])

def standoff_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="50 Голды", callback_data="standoff_50")],
        [InlineKeyboardButton(text="100 Голды", callback_data="standoff_100")],
        [InlineKeyboardButton(text="200 Голды", callback_data="standoff_200")],
        [InlineKeyboardButton(text="300 Голды", callback_data="standoff_300")],
        [InlineKeyboardButton(text="400 Голды", callback_data="standoff_400")],
        [InlineKeyboardButton(text="500 Голды", callback_data="standoff_500")],
        [InlineKeyboardButton(text="600 Голды", callback_data="standoff_600")],
        [InlineKeyboardButton(text="700 Голды", callback_data="standoff_700")],
        [InlineKeyboardButton(text="800 Голды", callback_data="standoff_800")],
        [InlineKeyboardButton(text="900 Голды", callback_data="standoff_900")],
        [InlineKeyboardButton(text="1000 Голды", callback_data="standoff_1000")],
        [InlineKeyboardButton(text="1200 Голды", callback_data="standoff_1200")],
        [InlineKeyboardButton(text="1500 Голды", callback_data="standoff_1500")],
        [InlineKeyboardButton(text="2000 Голды", callback_data="standoff_2000")],
        [InlineKeyboardButton(text="2500 Голды", callback_data="standoff_2500")],
        [InlineKeyboardButton(text="3000 Голды", callback_data="standoff_3000")],
        [InlineKeyboardButton(text="5000 Голды", callback_data="standoff_5000")],
        [InlineKeyboardButton(text="10000 Голды", callback_data="standoff_10000")],
        [InlineKeyboardButton(text="◀️ НАЗАД", callback_data="shop")],
    ])

def msm_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="20 Бриллиантов", callback_data="msm_20")],
        [InlineKeyboardButton(text="40 Бриллиантов", callback_data="msm_40")],
        [InlineKeyboardButton(text="105 Бриллиантов", callback_data="msm_105")],
        [InlineKeyboardButton(text="220 Бриллиантов", callback_data="msm_220")],
        [InlineKeyboardButton(text="560 Бриллиантов", callback_data="msm_560")],
        [InlineKeyboardButton(text="1200 Бриллиантов", callback_data="msm_1200")],
        [InlineKeyboardButton(text="3000 Бриллиантов", callback_data="msm_3000")],
        [InlineKeyboardButton(text="◀️ НАЗАД", callback_data="shop")],
    ])

def stars_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="100 Stars", callback_data="stars_100")],
        [InlineKeyboardButton(text="250 Stars", callback_data="stars_250")],
        [InlineKeyboardButton(text="500 Stars", callback_data="stars_500")],
        [InlineKeyboardButton(text="1000 Stars", callback_data="stars_1000")],
        [InlineKeyboardButton(text="2500 Stars", callback_data="stars_2500")],
        [InlineKeyboardButton(text="◀️ НАЗАД", callback_data="shop")],
    ])

def chatgpt_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🤖 ChatGPT Plus (мес)", callback_data="chatgpt_plus")],
        [InlineKeyboardButton(text="🤖 ChatGPT Pro (мес)", callback_data="chatgpt_pro")],
        [InlineKeyboardButton(text="◀️ НАЗАД", callback_data="shop")],
    ])

def back_to_main():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="◀️ ГЛАВНОЕ МЕНЮ", callback_data="back")],
    ])

# ========== ОБРАБОТЧИКИ ==========

@dp.message(Command("start"))
async def start_command(message: types.Message):
    caption = """✨ <b>ДОБРО ПОЖАЛОВАТЬ В VOLNA SHOP</b> ✨

🌊 <b>Ваш надежный магазин доната</b>

🎮 <b>Доступные товары:</b>
• PUBG, Roblox, Brawl Stars
• Standoff 2, My Singing Monsters
• Telegram Stars, ChatGPT

⚡ <b>Преимущества:</b>
✅ Мгновенная выдача
✅ 24/7 поддержка
✅ Безопасные платежи

——————————🌊——————————

👇 <b>Нажми на кнопку ниже</b>"""
    
    if os.path.exists(PHOTO_PATH):
        photo = types.FSInputFile(PHOTO_PATH)
        await message.answer_photo(photo=photo, caption=caption, parse_mode="HTML", reply_markup=main_menu())
    else:
        await message.answer(text=caption, parse_mode="HTML", reply_markup=main_menu())

@dp.callback_query(lambda c: c.data == "back")
async def back_to_main_menu(callback: types.CallbackQuery):
    caption = """✨ <b>ДОБРО ПОЖАЛОВАТЬ В VOLNA SHOP</b> ✨

🌊 <b>Ваш надежный магазин доната</b>

🎮 <b>Доступные товары:</b>
• PUBG, Roblox, Brawl Stars
• Standoff 2, My Singing Monsters
• Telegram Stars, ChatGPT

⚡ <b>Преимущества:</b>
✅ Мгновенная выдача
✅ 24/7 поддержка
✅ Безопасные платежи

——————————🌊——————————

👇 <b>Нажми на кнопку ниже</b>"""
    
    if os.path.exists(PHOTO_PATH):
        photo = types.FSInputFile(PHOTO_PATH)
        await callback.message.delete()
        await callback.message.answer_photo(photo=photo, caption=caption, parse_mode="HTML", reply_markup=main_menu())
    else:
        await callback.message.edit_text(text=caption, parse_mode="HTML", reply_markup=main_menu())
    await callback.answer()

@dp.callback_query(lambda c: c.data == "shop")
async def shop(callback: types.CallbackQuery):
    text = "🛍️ <b>ВЫБЕРИ ТОВАР</b>\n\n👇 Нажми на нужный товар:"
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=shop_menu())
    await callback.answer()

@dp.callback_query(lambda c: c.data == "cabinet")
async def cabinet(callback: types.CallbackQuery):
    text = f"""👤 <b>ЛИЧНЫЙ КАБИНЕТ</b>

🆔 <b>Ваш ID:</b> <code>{callback.from_user.id}</code>
👤 <b>Имя:</b> {callback.from_user.first_name}

🛒 Для заказа перейдите в ТОВАРЫ или MINI APP
💬 По вопросам обращайтесь в ПОДДЕРЖКУ"""
    
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=back_to_main())
    await callback.answer()

@dp.callback_query(lambda c: c.data == "support")
async def support(callback: types.CallbackQuery):
    text = """🛟 <b>ПОДДЕРЖКА VOLNA SHOP</b>

📩 <b>Связь с менеджером:</b>
Нажми на кнопку ниже, чтобы написать менеджеру

⏰ <b>Время работы:</b>
24/7

✨ <b>Мы всегда на связи!</b>"""
    
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📩 НАПИСАТЬ МЕНЕДЖЕРУ", url="https://t.me/SkweezyEr")],
        [InlineKeyboardButton(text="◀️ ГЛАВНОЕ МЕНЮ", callback_data="back")],
    ])
    
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=keyboard)
    await callback.answer()

# PUBG
@dp.callback_query(lambda c: c.data == "pubg")
async def pubg(callback: types.CallbackQuery):
    await callback.message.edit_text("🎮 <b>PUBG</b>\n\n👇 Выбери количество UC:", parse_mode="HTML", reply_markup=pubg_menu())
    await callback.answer()

@dp.callback_query(lambda c: c.data.startswith("pubg_"))
async def pubg_item(callback: types.CallbackQuery):
    data = callback.data.split("_")[1]
    items = {"60": "60 UC", "6000": "6000 UC", "12000": "12000 UC", "18000": "18000 UC"}
    item_name = items.get(data, f"{data} UC")
    add_purchase(callback.from_user.id, f"PUBG - {item_name}")
    
    text = f"🎮 <b>{item_name}</b>\n\n✅ Для заказа напиши менеджеру"
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📩 НАПИСАТЬ МЕНЕДЖЕРУ", url=f"https://t.me/SkweezyEr?text=Я+хочу+заказать+{item_name.replace(' ', '+')}+для+PUBG")],
        [InlineKeyboardButton(text="◀️ НАЗАД", callback_data="pubg")],
    ])
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=keyboard)
    await callback.answer()

# Roblox (аналогично)
@dp.callback_query(lambda c: c.data == "roblox")
async def roblox(callback: types.CallbackQuery):
    await callback.message.edit_text("🔫 <b>ROBLOX</b>\n\n👇 Выбери количество Robux:", parse_mode="HTML", reply_markup=roblox_menu())
    await callback.answer()

@dp.callback_query(lambda c: c.data.startswith("roblox_"))
async def roblox_item(callback: types.CallbackQuery):
    amount = callback.data.split("_")[1]
    add_purchase(callback.from_user.id, f"Roblox - {amount} Robux")
    text = f"🔫 <b>{amount} Robux</b>\n\n✅ Для заказа напиши менеджеру"
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📩 НАПИСАТЬ МЕНЕДЖЕРУ", url=f"https://t.me/SkweezyEr?text=Я+хочу+заказать+{amount}+Robux+для+Roblox")],
        [InlineKeyboardButton(text="◀️ НАЗАД", callback_data="roblox")],
    ])
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=keyboard)
    await callback.answer()

# Brawl Stars
@dp.callback_query(lambda c: c.data == "brawl")
async def brawl(callback: types.CallbackQuery):
    await callback.message.edit_text("💎 <b>BRAWL STARS</b>\n\n👇 Выбери товар:", parse_mode="HTML", reply_markup=brawl_menu())
    await callback.answer()

@dp.callback_query(lambda c: c.data.startswith("brawl_"))
async def brawl_item(callback: types.CallbackQuery):
    data = callback.data.split("_")[1]
    items = {
        "pass": ("Brawl Pass", "Brawl+Pass"), "pass_plus": ("Brawl Pass Plus", "Brawl+Pass+Plus"),
        "30": ("30 Гемов", "30+Гемов+для+Brawl+Stars"), "80": ("80 Гемов", "80+Гемов+для+Brawl+Stars"),
        "170": ("170 Гемов", "170+Гемов+для+Brawl+Stars"), "360": ("360 Гемов", "360+Гемов+для+Brawl+Stars"),
        "950": ("950 Гемов", "950+Гемов+для+Brawl+Stars"), "2000": ("2000 Гемов", "2000+Гемов+для+Brawl+Stars")
    }
    if data in items:
        item_name, url_text = items[data]
        add_purchase(callback.from_user.id, f"Brawl Stars - {item_name}")
        text = f"💎 <b>{item_name}</b>\n\n✅ Для заказа напиши менеджеру"
        keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="📩 НАПИСАТЬ МЕНЕДЖЕРУ", url=f"https://t.me/SkweezyEr?text=Я+хочу+заказать+{url_text}")],
            [InlineKeyboardButton(text="◀️ НАЗАД", callback_data="brawl")],
        ])
        await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=keyboard)
    await callback.answer()

# Standoff 2
@dp.callback_query(lambda c: c.data == "standoff")
async def standoff(callback: types.CallbackQuery):
    await callback.message.edit_text("🔫 <b>STANDOFF 2</b>\n\n👇 Выбери количество Голды:", parse_mode="HTML", reply_markup=standoff_menu())
    await callback.answer()

@dp.callback_query(lambda c: c.data.startswith("standoff_"))
async def standoff_item(callback: types.CallbackQuery):
    amount = callback.data.split("_")[1]
    add_purchase(callback.from_user.id, f"Standoff 2 - {amount} Голды")
    text = f"🔫 <b>{amount} Голды</b>\n\n✅ Для заказа напиши менеджеру"
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📩 НАПИСАТЬ МЕНЕДЖЕРУ", url=f"https://t.me/SkweezyEr?text=Я+хочу+заказать+{amount}+Голды+для+Standoff+2")],
        [InlineKeyboardButton(text="◀️ НАЗАД", callback_data="standoff")],
    ])
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=keyboard)
    await callback.answer()

# My Singing Monsters
@dp.callback_query(lambda c: c.data == "msm")
async def msm(callback: types.CallbackQuery):
    await callback.message.edit_text("🎵 <b>MY SINGING MONSTERS</b>\n\n👇 Выбери количество Бриллиантов:", parse_mode="HTML", reply_markup=msm_menu())
    await callback.answer()

@dp.callback_query(lambda c: c.data.startswith("msm_"))
async def msm_item(callback: types.CallbackQuery):
    amount = callback.data.split("_")[1]
    items = {"20": "20 Бриллиантов", "40": "40 Бриллиантов", "105": "105 Бриллиантов",
             "220": "220 Бриллиантов", "560": "560 Бриллиантов", "1200": "1200 Бриллиантов", "3000": "3000 Бриллиантов"}
    item_name = items.get(amount, f"{amount} Бриллиантов")
    add_purchase(callback.from_user.id, f"My Singing Monsters - {item_name}")
    text = f"🎵 <b>{item_name}</b>\n\n✅ Для заказа напиши менеджеру"
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📩 НАПИСАТЬ МЕНЕДЖЕРУ", url=f"https://t.me/SkweezyEr?text=Я+хочу+заказать+{item_name.replace(' ', '+')}+для+My+Singing+Monsters")],
        [InlineKeyboardButton(text="◀️ НАЗАД", callback_data="msm")],
    ])
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=keyboard)
    await callback.answer()

# Telegram Stars
@dp.callback_query(lambda c: c.data == "stars")
async def stars(callback: types.CallbackQuery):
    await callback.message.edit_text("⭐ <b>TELEGRAM STARS</b>\n\n👇 Выбери количество Stars:", parse_mode="HTML", reply_markup=stars_menu())
    await callback.answer()

@dp.callback_query(lambda c: c.data.startswith("stars_"))
async def stars_item(callback: types.CallbackQuery):
    amount = callback.data.split("_")[1]
    add_purchase(callback.from_user.id, f"Telegram Stars - {amount}")
    text = f"⭐ <b>{amount} Stars</b>\n\n✅ Для заказа напиши менеджеру"
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📩 НАПИСАТЬ МЕНЕДЖЕРУ", url=f"https://t.me/SkweezyEr?text=Я+хочу+заказать+{amount}+Stars")],
        [InlineKeyboardButton(text="◀️ НАЗАД", callback_data="stars")],
    ])
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=keyboard)
    await callback.answer()

# ChatGPT
@dp.callback_query(lambda c: c.data == "chatgpt")
async def chatgpt(callback: types.CallbackQuery):
    await callback.message.edit_text("🤖 <b>CHATGPT</b>\n\n👇 Выбери подписку:", parse_mode="HTML", reply_markup=chatgpt_menu())
    await callback.answer()

@dp.callback_query(lambda c: c.data == "chatgpt_plus")
async def chatgpt_plus(callback: types.CallbackQuery):
    add_purchase(callback.from_user.id, "ChatGPT Plus (мес)")
    text = "🤖 <b>ChatGPT Plus (мес)</b>\n\n✅ Для оформления подписки напиши менеджеру"
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📩 НАПИСАТЬ МЕНЕДЖЕРУ", url="https://t.me/SkweezyEr?text=Я+хочу+оформить+ChatGPT+Plus+подписку")],
        [InlineKeyboardButton(text="◀️ НАЗАД", callback_data="chatgpt")],
    ])
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=keyboard)
    await callback.answer()

@dp.callback_query(lambda c: c.data == "chatgpt_pro")
async def chatgpt_pro(callback: types.CallbackQuery):
    add_purchase(callback.from_user.id, "ChatGPT Pro (мес)")
    text = "🤖 <b>ChatGPT Pro (мес)</b>\n\n✅ Для оформления подписки напиши менеджеру"
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📩 НАПИСАТЬ МЕНЕДЖЕРУ", url="https://t.me/SkweezyEr?text=Я+хочу+оформить+ChatGPT+Pro+подписку")],
        [InlineKeyboardButton(text="◀️ НАЗАД", callback_data="chatgpt")],
    ])
    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=keyboard)
    await callback.answer()

# ========== WEBHOOK ЗАПУСК ==========
async def on_startup():
    await bot.set_webhook(WEBHOOK_URL)
    print(f"✅ Webhook установлен: {WEBHOOK_URL}")

async def main():
    app = web.Application()
    webhook_requests_handler = SimpleRequestHandler(dispatcher=dp, bot=bot)
    webhook_requests_handler.register(app, path=WEBHOOK_PATH)
    setup_application(app, dp, bot=bot)
    
    await on_startup()
    
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, host="0.0.0.0", port=8080)
    await site.start()
    
    print(f"🤖 Бот запущен на {DOMAIN}")
    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())