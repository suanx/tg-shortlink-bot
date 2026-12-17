# tg-shortlink-bot

一个 Telegram 文件短链接机器人：把文件发送或转发给机器人，它会返回一个可以直连下载/在线播放的**短链接**，无需等待文件下载完成。

短链接形如：

```
https://tg.example.com/a1b2c3123
```

## 特性

- **短链接为主**：回复中优先展示可点击复制的短链接，长直链作为次要链接附带
- **快捷按钮**：打开短链 / 打开直链 / 状态 / 帮助，一排内联按钮直接点
- **命令菜单**：`/start`、`/help`、`/status`，启动时自动注册到机器人菜单
- 支持文档、视频、音频、图片、动图、语音、视频消息、贴纸
- 视频/音频链接可在线播放，支持 Range 请求（拖动进度条）
- 可选用户白名单（`ALLOWED_USERS`），限制只有指定用户能用
- 兼容新版大频道 ID（修复 pyrogram 频道 ID 范围过旧导致的 `Peer id invalid`）

## 快速开始（Docker）

镜像由 GitHub Actions 自动构建并推送到 GHCR：

```
ghcr.io/suanx/tg-shortlink-bot:latest
```

```bash
git clone https://github.com/suanx/tg-shortlink-bot.git
cd tg-shortlink-bot
cp .env.example .env
# 编辑 .env，填入 API_ID / API_HASH / BOT_TOKEN / BIN_CHANNEL / FQDN
docker compose up -d
docker compose logs -f
```

完整部署教程（参数获取、Docker 部署、裸机部署、Cloudflare 隧道、常见问题）见 [docs/DEPLOY.md](docs/DEPLOY.md)。

## 使用

直接给机器人发送或转发文件，稍等片刻即可收到短链接。点击链接文字可复制，点「打开短链」按钮可直接打开。

## 环境变量

| 变量 | 必选 | 说明 |
| --- | --- | --- |
| `API_ID` | 是 | Telegram API ID，my.telegram.org 获取 |
| `API_HASH` | 是 | Telegram API Hash，my.telegram.org 获取 |
| `BOT_TOKEN` | 是 | 机器人令牌，@BotFather 获取 |
| `BIN_CHANNEL` | 是 | 日志频道 ID，机器人须在频道内且为管理员 |
| `PORT` | 否 | Web 服务端口，默认 8080，本项目示例用 9191 |
| `FQDN` | 否 | 对外域名（不带协议和端口），短链接域名 |
| `HAS_SSL` | 否 | 生成的链接是否用 HTTPS，默认 false |
| `NO_PORT` | 否 | 生成的链接是否隐藏端口，默认 false；走隧道/反代时设 true |
| `HASH_LENGTH` | 否 | 短链接哈希长度，默认 6（最小值，链接最短） |
| `USE_SESSION_FILE` | 否 | 是否把会话存文件，默认 false，建议 true |
| `WORKERS` | 否 | 并发处理数，默认 6 |
| `ALLOWED_USERS` | 否 | 用户白名单，逗号分隔的用户 ID 或用户名，留空所有人可用 |
| `MULTI_TOKEN1`… | 否 | 多机器人令牌，见部署教程 |

## 来源与协议

本项目源于 [EverythingSuckz/TG-FileStreamBot](https://github.com/EverythingSuckz/TG-FileStreamBot) 的 python 分支（经 [rong6/TG-FileStreamBot](https://github.com/rong6/TG-FileStreamBot) 整理），在此基础上改版：短链接优先展示、快捷按钮、命令菜单、新版频道 ID 兼容、依赖升级。

遵循 [GNU Affero General Public License v3.0](LICENSE)。
