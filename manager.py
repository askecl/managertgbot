from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters,
)
import os
TOKEN = os.getenv("8107257649:AAGvXt9uc_yJHsnCi5Fu7jbzGSsLO5g1E_U")
ADMIN_ID = int(os.getenv("ADMIN_ID", "7852645094"))


CONTENT = {
    "contacts": "*Контакты*\n\nTelegram: @h3xta77y\nTelegram #2: @whoaskecl\nTelegram #3: @fmiinap\nInstagram: https://www.instagram.com/whoaskecl\nSteam: https://steamcommunity.com/id/askecl",
    "about_main": "*Об askecl*\n\nхз",
    "about_skills": "*Навыки*\n\n• пока не имеются",
    "projects_main": "*Проекты*\n\nВыбери категорию ⬇️",
    "projects_bots": "*Боты*\n\n• Личный менеджер бот(Данный бот)",
}

WELCOME_TEXT = (
    "*Привет!*\n\n"
    "Я являюсь искусственным менеджером *askecl*.\n"
    "Следующая цель: *Искусственный Интелект*.\n"
    "Выбери раздел о том, что хочешь узнать ниже ⬇️"
)


def main_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Контакты", callback_data="contacts")],
        [InlineKeyboardButton("Обо мне", callback_data="about")],
        [InlineKeyboardButton("Проекты", callback_data="projects")],
    ])

def about_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Навыки", callback_data="about_skills")],
        [InlineKeyboardButton("⬅️ Назад", callback_data="back_main")],
    ])

def projects_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Боты", callback_data="projects_bots")],
        [InlineKeyboardButton("⬅️ Назад", callback_data="back_main")],
    ])

def back_about():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⬅️ Назад", callback_data="about")]
    ])

def back_projects():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⬅️ Назад", callback_data="projects")]
    ])

def admin_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Изменить текст", callback_data="admin_edit")],
        [InlineKeyboardButton("⬅️ Назад", callback_data="back_main")],
    ])


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        WELCOME_TEXT,
        reply_markup=main_menu(),
        parse_mode="Markdown"
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "about":
        await query.edit_message_text(
            CONTENT["about_main"],
            reply_markup=about_menu(),
            parse_mode="Markdown"
        )

    elif data == "about_skills":
        await query.edit_message_text(
            CONTENT["about_skills"],
            reply_markup=back_about(),
            parse_mode="Markdown"
        )

    elif data == "projects":
        await query.edit_message_text(
            CONTENT["projects_main"],
            reply_markup=projects_menu(),
            parse_mode="Markdown"
        )

    elif data == "projects_bots":
        await query.edit_message_text(
            CONTENT["projects_bots"],
            reply_markup=back_projects(),
            parse_mode="Markdown"
        )

    elif data == "contacts":
        await query.edit_message_text(
            CONTENT["contacts"],
            reply_markup=main_menu(),
            parse_mode="Markdown"
        )

    elif data == "admin_edit" and query.from_user.id == ADMIN_ID:
        context.user_data["edit_mode"] = True
        await query.edit_message_text(
            "*Редактирование*\n\n"
            "Формат:\n"
            "`ключ|новый текст`\n\n"
            "Пример:\n"
            "`about_main|Новый текст`",
            reply_markup=admin_menu(),
            parse_mode="Markdown"
        )

    elif data == "back_main":
        await query.edit_message_text(
            WELCOME_TEXT,
            reply_markup=main_menu(),
            parse_mode="Markdown"
        )


async def admin_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return

    if context.user_data.get("edit_mode"):
        try:
            key, value = update.message.text.split("|", 1)
            key = key.strip()
            CONTENT[key] = value.strip()
            context.user_data["edit_mode"] = False
            await update.message.reply_text("✅ Текст обновлён")
        except:
            await update.message.reply_text("❌ Ошибка формата")


async def admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id == ADMIN_ID:
        await update.message.reply_text(
            "*Админ-панель*",
            reply_markup=admin_menu(),
            parse_mode="Markdown"
        )


def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("admin", admin))
    app.add_handler(CallbackQueryHandler(buttons))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, admin_text))

    print("Бот запущен")
    app.run_polling()

if __name__ == "__main__":
    main()