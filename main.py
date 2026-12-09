import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# حط التوكن بتاعك جوه علامات التنصيص أو في Secrets
BOT_TOKEN = os.getenv("BOT_TOKEN", "9248560081:AAFydyZe53LSV2VtjsG-H6IaYi-bkuhSMWQ")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلاً بك! البوت شغال تمام.\n"
        "ابعت الأمر ده للتجربة:\n"
        "/hello اسمك"
    )

async def hello(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name = " ".join(context.args) if context.args else "صديقي"
    await update.message.reply_text(f"أهلاً {name}! وصلت رسالتك بنجاح.")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("hello", hello))
    print("البوت بدأ العمل...")
    app.run_polling()

if __name__ == "__main__":
    main()
