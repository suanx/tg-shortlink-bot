# This file is a part of TG-FileStreamBot
# Coding : Jyothis Jayanth [@EverythingSuckz]
# Customized: short link first, shortcut buttons

from pyrogram import filters, errors
from WebStreamer.vars import Var
from urllib.parse import quote_plus
from WebStreamer.bot import StreamBot, logger
from WebStreamer.utils import get_hash, get_name
from pyrogram.enums.parse_mode import ParseMode
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton


def shortcut_keyboard(short_link: str, stream_link: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("🔗 打开短链", url=short_link),
                InlineKeyboardButton("📄 打开直链", url=stream_link),
            ],
            [
                InlineKeyboardButton("📊 状态", callback_data="status"),
                InlineKeyboardButton("❓ 帮助", callback_data="help"),
            ],
        ]
    )


@StreamBot.on_message(
    filters.private
    & (
        filters.document
        | filters.video
        | filters.audio
        | filters.animation
        | filters.voice
        | filters.video_note
        | filters.photo
        | filters.sticker
    ),
    group=4,
)
async def media_receive_handler(_, m: Message):
    if Var.ALLOWED_USERS and not ((str(m.from_user.id) in Var.ALLOWED_USERS) or (m.from_user.username in Var.ALLOWED_USERS)):
        return await m.reply("你<b>没有权限</b>使用这个机器人。", quote=True)
    log_msg = await m.forward(chat_id=Var.BIN_CHANNEL)
    file_hash = get_hash(log_msg, Var.HASH_LENGTH)
    stream_link = f"{Var.URL}{log_msg.id}/{quote_plus(get_name(m))}?hash={file_hash}"
    short_link = f"{Var.URL}{file_hash}{log_msg.id}"
    logger.info(f"短链： {short_link} for {m.from_user.first_name}")
    try:
        await m.reply_text(
            text=(
                "🔗 <b>短链接</b>（点击即可复制）：\n"
                "<code>{}</code>\n\n"
                "📄 直链：<a href='{}'>{}</a>"
            ).format(short_link, stream_link, get_name(m)),
            quote=True,
            parse_mode=ParseMode.HTML,
            reply_markup=shortcut_keyboard(short_link, stream_link),
            disable_web_page_preview=True,
        )
    except errors.ButtonUrlInvalid:
        await m.reply_text(
            text="🔗 短链接：\n<code>{}</code>\n\n📄 直链：\n<code>{}</code>".format(
                short_link, stream_link
            ),
            quote=True,
            parse_mode=ParseMode.HTML,
            disable_web_page_preview=True,
        )
