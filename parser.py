from telethon import TelegramClient
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes
import time
import asyncio

API_ID = 36999574
API_HASH = 'b8de90ec14ffe94002a7c36b21d0aac3'
PHONE = '+48452300760'
import os
BOT_TOKEN = os.environ.get('BOT_TOKEN')
CHANNEL = '@zone_62'
ADMIN_ID = 6507856104

tg_client = TelegramClient(PHONE, API_ID, API_HASH)

# Словарь для отмены парсинга
cancel_flags = {}

async def check_subscription(bot, user_id):
    try:
        member = await bot.get_chat_member(CHANNEL, user_id)
        return member.status in ['member', 'administrator', 'creator']
    except:
        return False

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🇷🇺 Русский", callback_data='lang_ru'),
         InlineKeyboardButton("🇬🇧 English", callback_data='lang_en')]
    ]
    await update.message.reply_text(
        '👾 *GrabberX — Telegram User Parser*\n\n'
        'Мощный инструмент для сбора активных пользователей из любого чата.\n'
        'Powerful tool for collecting active users from any chat.\n\n'
        '🌍 Выбери язык / Choose language:',
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown'
    )

async def lang_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    lang = query.data
    context.user_data['lang'] = lang

    subscribed = await check_subscription(context.bot, query.from_user.id)

    if subscribed:
        if lang == 'lang_ru':
            await query.edit_message_text(
                '✅ *Добро пожаловать в GrabberX!*\n\n'
                '🔍 *Что я умею:*\n'
                '• Парсю только АКТИВНЫХ пользователей\n'
                '• Собираю тех кто реально писал в чате\n'
                '• Работаю даже с теми кто уже ушёл из группы\n'
                '• Выдаю чистый список usernames файлом\n\n'
                '💡 *Результат может быть БОЛЬШЕ числа участников — это норма!*\n\n'
                '💎 Полностью БЕСПЛАТНО\n\n'
                '📩 Отправь мне username группы (без @):',
                parse_mode='Markdown'
            )
        else:
            await query.edit_message_text(
                '✅ *Welcome to GrabberX!*\n\n'
                '🔍 *What I can do:*\n'
                '• Parse only ACTIVE users\n'
                '• Collect everyone who ever wrote in the chat\n'
                '• Works even for users who already left\n'
                '• Delivers clean username list as a file\n\n'
                '💡 *Result can be MORE than member count — that\'s normal!*\n\n'
                '💎 Completely FREE\n\n'
                '📩 Send me username of the group (without @):',
                parse_mode='Markdown'
            )
    else:
        if lang == 'lang_ru':
            keyboard = [
                [InlineKeyboardButton("📢 Подписаться", url=f'https://t.me/{CHANNEL[1:]}')],
                [InlineKeyboardButton("✅ Я подписался", callback_data=f'check_{lang}')]
            ]
            await query.edit_message_text(
                '⚠️ *Одно условие:*\n\n'
                'Подпишись на канал и получи полный доступ!\n\n'
                '💎 Полностью бесплатно',
                reply_markup=InlineKeyboardMarkup(keyboard),
                parse_mode='Markdown'
            )
        else:
            keyboard = [
                [InlineKeyboardButton("📢 Subscribe", url=f'https://t.me/{CHANNEL[1:]}')],
                [InlineKeyboardButton("✅ I subscribed", callback_data=f'check_{lang}')]
            ]
            await query.edit_message_text(
                '⚠️ *One condition:*\n\n'
                'Subscribe to the channel and get full access!\n\n'
                '💎 Completely free',
                reply_markup=InlineKeyboardMarkup(keyboard),
                parse_mode='Markdown'
            )

async def check_sub_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    lang = query.data.replace('check_', '')
    context.user_data['lang'] = lang

    subscribed = await check_subscription(context.bot, query.from_user.id)

    if subscribed:
        error_msg_id = context.user_data.get('error_msg_id')
        if error_msg_id:
            try:
                await context.bot.delete_message(query.message.chat_id, error_msg_id)
            except:
                pass
            context.user_data['error_msg_id'] = None

        if lang == 'lang_ru':
            await query.edit_message_text(
                '✅ *Добро пожаловать в GrabberX!*\n\n'
                '🔍 *Что я умею:*\n'
                '• Парсю только АКТИВНЫХ пользователей\n'
                '• Собираю тех кто реально писал в чате\n'
                '• Работаю даже с теми кто уже ушёл из группы\n'
                '• Выдаю чистый список usernames файлом\n\n'
                '💡 *Результат может быть БОЛЬШЕ числа участников — это норма!*\n\n'
                '💎 Полностью БЕСПЛАТНО\n\n'
                '📩 Отправь мне username группы (без @):',
                parse_mode='Markdown'
            )
        else:
            await query.edit_message_text(
                '✅ *Welcome to GrabberX!*\n\n'
                '🔍 *What I can do:*\n'
                '• Parse only ACTIVE users\n'
                '• Collect everyone who ever wrote in the chat\n'
                '• Works even for users who already left\n'
                '• Delivers clean username list as a file\n\n'
                '💡 *Result can be MORE than member count — that\'s normal!*\n\n'
                '💎 Completely FREE\n\n'
                '📩 Send me username of the group (without @):',
                parse_mode='Markdown'
            )
    else:
        if lang == 'lang_ru':
            msg = await query.message.reply_text(
                '❌ *Ты ещё не подписался!*\n\n'
                'Подпишись на канал и нажми кнопку снова.',
                parse_mode='Markdown'
            )
        else:
            msg = await query.message.reply_text(
                '❌ *You are not subscribed yet!*\n\n'
                'Subscribe to the channel and press the button again.',
                parse_mode='Markdown'
            )
        context.user_data['error_msg_id'] = msg.message_id

async def cancel_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    lang = context.user_data.get('lang', 'lang_ru')

    cancel_flags[user_id] = True

    if lang == 'lang_ru':
        await query.edit_message_text('❌ *Парсинг отменён.*', parse_mode='Markdown')
    else:
        await query.edit_message_text('❌ *Parsing cancelled.*', parse_mode='Markdown')

async def parse(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    lang = context.user_data.get('lang', 'lang_ru')

    subscribed = await check_subscription(context.bot, user_id)

    if not subscribed:
        if lang == 'lang_ru':
            keyboard = [[InlineKeyboardButton("📢 Подписаться", url=f'https://t.me/{CHANNEL[1:]}')]]
            await update.message.reply_text(
                '⚠️ *Сначала подпишись на канал!*',
                reply_markup=InlineKeyboardMarkup(keyboard),
                parse_mode='Markdown'
            )
        else:
            keyboard = [[InlineKeyboardButton("📢 Subscribe", url=f'https://t.me/{CHANNEL[1:]}')]]
            await update.message.reply_text(
                '⚠️ *Subscribe to the channel first!*',
                reply_markup=InlineKeyboardMarkup(keyboard),
                parse_mode='Markdown'
            )
        return

    chat_username = update.message.text.strip().replace('@', '')
    cancel_flags[user_id] = False

    if lang == 'lang_ru':
        cancel_keyboard = [[InlineKeyboardButton("❌ Отменить", callback_data='cancel')]]
        progress_msg = await update.message.reply_text(
            f'⚙️ *GrabberX запущен*\n\n'
            f'📡 Подключаюсь к: *{chat_username}*...\n\n'
            f'⏳ Пожалуйста подожди, это займёт несколько минут',
            reply_markup=InlineKeyboardMarkup(cancel_keyboard),
            parse_mode='Markdown'
        )
    else:
        cancel_keyboard = [[InlineKeyboardButton("❌ Cancel", callback_data='cancel')]]
        progress_msg = await update.message.reply_text(
            f'⚙️ *GrabberX started*\n\n'
            f'📡 Connecting to: *{chat_username}*...\n\n'
            f'⏳ Please wait a few minutes',
            reply_markup=InlineKeyboardMarkup(cancel_keyboard),
            parse_mode='Markdown'
        )

    users = {}
    count = 0
    start_time = time.time()

    async with tg_client:
        async for msg in tg_client.iter_messages(chat_username, limit=50000):
            if cancel_flags.get(user_id):
                return

            count += 1
            if count % 2000 == 0:
                elapsed = int(time.time() - start_time)
                speed = count / elapsed if elapsed > 0 else 0
                remaining = int((50000 - count) / speed) // 60 if speed > 0 else 0

                if lang == 'lang_ru':
                    await progress_msg.edit_text(
                        f'⚙️ *GrabberX работает...*\n\n'
                        f'🔍 Проверено: *{count:,}* из 50,000\n'
                        f'👤 Найдено: *{len(users):,}*\n\n'
                        f'⏱ Осталось: *~{remaining} мин*',
                        reply_markup=InlineKeyboardMarkup(cancel_keyboard),
                        parse_mode='Markdown'
                    )
                else:
                    await progress_msg.edit_text(
                        f'⚙️ *GrabberX working...*\n\n'
                        f'🔍 Checked: *{count:,}* of 50,000\n'
                        f'👤 Found: *{len(users):,}*\n\n'
                        f'⏱ Remaining: *~{remaining} min*',
                        reply_markup=InlineKeyboardMarkup(cancel_keyboard),
                        parse_mode='Markdown'
                    )

            if msg.sender and hasattr(msg.sender, 'first_name'):
                uid = msg.sender.id
                if uid not in users and msg.sender.username:
                    users[uid] = msg.sender.username

    if cancel_flags.get(user_id):
        return

    if not users:
        if lang == 'lang_ru':
            await progress_msg.edit_text('❌ Ничего не нашлось. Проверь username группы.')
        else:
            await progress_msg.edit_text('❌ Nothing found. Check the username.')
        return

    filename = f'{chat_username}_members.txt'
    with open(filename, 'w', encoding='utf-8') as f:
        for username in users.values():
            f.write(f'@{username}\n')

    if lang == 'lang_ru':
        await progress_msg.edit_text(
            f'✅ *Готово!*\n\n'
            f'📊 Проверено: *{count:,}*\n'
            f'👤 Найдено: *{len(users):,}*\n\n'
            f'📁 Отправляю файл...',
            parse_mode='Markdown'
        )
        await update.message.reply_document(
            document=open(filename, 'rb'),
            filename=filename,
            caption=f'✅ *GrabberX завершил работу*\n\n👤 Активных пользователей: *{len(users):,}*',
            parse_mode='Markdown'
        )
    else:
        await progress_msg.edit_text(
            f'✅ *Done!*\n\n'
            f'📊 Checked: *{count:,}*\n'
            f'👤 Found: *{len(users):,}*\n\n'
            f'📁 Sending file...',
            parse_mode='Markdown'
        )
        await update.message.reply_document(
            document=open(filename, 'rb'),
            filename=filename,
            caption=f'✅ *GrabberX finished*\n\n👤 Active users: *{len(users):,}*',
            parse_mode='Markdown'
        )

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler('start', start))
app.add_handler(CallbackQueryHandler(lang_handler, pattern='^lang_'))
app.add_handler(CallbackQueryHandler(check_sub_handler, pattern='^check_'))
app.add_handler(CallbackQueryHandler(cancel_handler, pattern='^cancel$'))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, parse))

print('Бот запущен!')
app.run_polling()
