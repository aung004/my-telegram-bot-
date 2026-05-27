import os
import google.generativeai as genai
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

# Gemini AI ကို ချိတ်ဆက်ခြင်း
genai.configure(api_key=os.environ.get("API_KEY"))
model = genai.GenerativeModel('gemini-pro')

async def chat_with_gemini(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    # AI ရဲ့ အမူအရာကို ပြင်လိုလျှင် ဒီနေရာမှာ ပြင်နိုင်ပါတယ်
    try:
        response = model.generate_content(f"မင်းက အခင်ဆုံးသူငယ်ချင်းပါ။ ဖော်ရွေစွာပြန်ဖြေပါ - {user_text}")
        await update.message.reply_text(response.text)
    except Exception as e:
        await update.message.reply_text("တောင်းပန်ပါတယ်၊ AI နဲ့ ချိတ်ဆက်မှု အခက်အခဲဖြစ်နေပါတယ်။")

if __name__ == '__main__':
    # Telegram Bot ကို စတင်ခြင်း
    token = os.environ.get("TOKEN")
    app = ApplicationBuilder().token(token).build()
    
    # စာသားများကို ဖတ်ရှုပြီး ပြန်ဖြေပေးမည့် Handler
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), chat_with_gemini))
    
    print("Bot စတင်အလုပ်လုပ်နေပါပြီ...")
    app.run_polling()
