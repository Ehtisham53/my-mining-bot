import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

logging.basicConfig(level=logging.INFO)

# Token hum Render ki settings mein daalenge (Security ke liye)
TOKEN = os.getenv("BOT_TOKEN")

user_balances = {}

async def start(update, context):
    uid = update.effective_user.id
    if uid not in user_balances: user_balances[uid] = 0
    btns = [[InlineKeyboardButton("⛏ Start Mining", callback_data='mine')],
            [InlineKeyboardButton("💰 Balance", callback_data='balance')]]
    await update.message.reply_text(f"Minetix Cloud Live! 🚀", reply_markup=InlineKeyboardMarkup(btns))

async def handle(update, context):
    q = update.callback_query
    uid = q.from_user.id
    await q.answer()
    if uid not in user_balances: user_balances[uid] = 0
    if q.data == 'mine':
        user_balances[uid] += 10
        await q.edit_message_text(f"⛏ Mined! Total: {user_balances[uid]}", 
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⛏ Mine Again", callback_data='mine')]]))
    elif q.data == 'balance':
        await q.edit_message_text(f"Balance: {user_balances[uid]} MTX", 
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Back", callback_data='x')]]))
    elif q.data == 'x':
        btns = [[InlineKeyboardButton("⛏ Mine", callback_data='m')], [InlineKeyboardButton("💰 Balance", callback_data='b')]]
        await q.edit_message_text("Menu:", reply_markup=InlineKeyboardMarkup(btns))

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(handle))
    app.run_polling()

if __name__ == '__main__':
    main()
