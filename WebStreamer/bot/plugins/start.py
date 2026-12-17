# This file is a part of TG-FileStreamBot
# Coding : Jyothis Jayanth [@EverythingSuckz]
# Customized: shortcut buttons, /status command, callback handlers

import time

from pyrogram import filters
from pyrogram.enums.parse_mode import ParseMode
from pyrogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)

from WebStreamer.vars import Var
from WebStreamer.bot import StreamBot

HELP_TEXT = (
    "📁 直接发送或转发文件给我，我会返回短链接和直链。\n\n"
    "快捷键：\n"
    "/start - 开始使用\n"
    "/help - 查看帮助\n"
    "/status - 查看运行状态\n\n"
    "支持文档、视频、音频、图片、动图、语音、贴纸等文件。"
)


def main_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("📊 状态", callback_data="status"),
                InlineKeyboardButton("❓ 帮助", callback_data="help"),
            ]
        ]
    )


def is_allowed(user) -> bool:
    if not Var.ALLOWED_USERS:
        return True
    return str(user.id) in Var.ALLOWED_USERS or user.username in Var.ALLOWED_USERS


def status_text() -> str:
    from WebStreamer import StartTime
    from WebStreamer.utils import get_readable_time

    uptime = get_readable_time(time.time() - StartTime)
    return (
        "📊 <b>运行状态</b>\n"
        f"状态：运行中\n"
        f"运行时长：{uptime}\n"
        f"短链域名：{Var.URL}"
    )


@StreamBot.on_message(filters.command(["start", "help"]) & filters.private)
async def start(_, m: Message):
    if not is_allowed(m.from_user):
        return await m.reply(
            "你不在可以使用我的用户的列表中。",
            disable_web_page_preview=True,
            quote=True,
        )
    await m.reply(
        f"Hi {m.from_user.mention(style='md')}，直接发送/转发文件，稍等片刻，机器人将会返回短链接。\n\n{HELP_TEXT}",
        reply_markup=main_keyboard(),
        disable_web_page_preview=True,
    )


@StreamBot.on_message(filters.command(["status"]) & filters.private)
async def status(_, m: Message):
    if not is_allowed(m.from_user):
        return await m.reply("你不在可以使用我的用户的列表中。", quote=True)
    await m.reply(status_text(), reply_markup=main_keyboard(), parse_mode=ParseMode.HTML)


@StreamBot.on_callback_query(filters.regex(r"^(status|help)$"))
async def shortcut_callback(_, q: CallbackQuery):
    if not is_allowed(q.from_user):
        return await q.answer("你没有权限使用这个机器人。", show_alert=True)
    await q.answer()
    if q.data == "status":
        await q.message.reply(status_text(), reply_markup=main_keyboard(), parse_mode=ParseMode.HTML)
    else:
        await q.message.reply(HELP_TEXT, reply_markup=main_keyboard())
