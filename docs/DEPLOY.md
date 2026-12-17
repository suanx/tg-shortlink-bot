# tg-shortlink-bot 详细部署教程

本文档记录从零部署 tg-shortlink-bot 的完整过程，包括参数获取、三种部署方式（Docker / 裸机 / Altare 沙盒服务器实战）、Cloudflare 隧道配置和常见问题。

部署完成后的效果：给机器人发文件，机器人回复短链接 `https://你的域名/xxxxxx`，打开即可下载或在线播放。

---

## 一、准备工作：获取四个必选参数

### 1. API_ID 和 API_HASH

1. 打开 [my.telegram.org](https://my.telegram.org)，用你的 Telegram 账号登录（会收到一条验证码消息）。
2. 进入 **API development tools**。
3. 填写 App title 和 Short name（随便填），Platform 选任意，提交创建。
4. 页面会显示 **App api_id** 和 **App api_hash**，记下来。

> 注意：API_HASH 等同于账号凭据，不要发到公开场合，不要提交到 Git 仓库。

### 2. BOT_TOKEN

1. 在 Telegram 里打开 [@BotFather](https://t.me/BotFather)。
2. 发送 `/newbot`，按提示设置机器人名称和用户名（用户名必须以 `bot` 结尾）。
3. 创建成功后 BotFather 会给出 **HTTP API token**，形如 `123456789:AAE...`，记下来。

> BOT_TOKEN 泄露后任何人都能控制你的机器人。泄露了就去 BotFather 用 `/revoke` 换一个。

### 3. BIN_CHANNEL（日志频道 ID）

机器人收到文件后会先把文件转发到一个日志频道存起来，短链接实际指向频道里的那条消息，所以必须准备一个频道：

1. 新建一个 Telegram 频道（公开或私有都可以，建议私有）。
2. 把你的机器人添加进频道，并设为**管理员**（至少要有发消息权限）。
3. 获取频道 ID：往频道里发一条消息，把这条消息转发给 [@missrose_bot](https://t.me/missrose_bot)，然后回复转发的消息发送 `/id`，它会返回频道 ID，形如 `-1001234567890`。

> 频道 ID 是负数且以 `-100` 开头。复制时不要漏掉负号。

### 4. 一个域名（推荐）

短链接需要一个对外域名。没有域名也可以用 `IP:端口`，但链接长且没 HTTPS。推荐用 Cloudflare 隧道把域名指向本地端口（见第五节），免费且自带 HTTPS。

---

## 二、方式一：Docker 部署（推荐）

镜像已由 GitHub Actions 自动构建并推送到 GHCR：

```
ghcr.io/suanx/tg-shortlink-bot:latest
```

### 1. 拉取代码并配置

```bash
git clone https://github.com/suanx/tg-shortlink-bot.git
cd tg-shortlink-bot
cp .env.example .env
```

编辑 `.env`，填入第一节的四个参数，并改域名相关项：

```ini
API_ID=12345678
API_HASH=your_api_hash_here
BOT_TOKEN=123456789:your_bot_token_here
BIN_CHANNEL=-1001234567890

PORT=9191
WEB_SERVER_BIND_ADDRESS=0.0.0.0

# 对外域名：走 Cloudflare 隧道或反向代理时这样填
FQDN=tg.example.com
HAS_SSL=true
NO_PORT=true

HASH_LENGTH=6
USE_SESSION_FILE=true
WORKERS=6
```

### 2. 启动

```bash
docker compose up -d
docker compose logs -f
```

看到类似日志说明启动成功：

```
Initialized Telegram Bot
BIN_CHANNEL ok: 你的频道名 (-1001234567890)
Service Started
bot =>> 你的机器人名
URL =>> https://tg.example.com/
```

### 3. 验证

```bash
curl http://127.0.0.1:9191/
```

返回 `{"server_status": "running", ...}` 即 Web 服务正常。然后给机器人发一个文件测试短链接。

### 4. 更新

```bash
docker compose pull
docker compose up -d
```

### 自己构建镜像

不想用预构建镜像也可以本地构建：

```bash
docker build -t tg-shortlink-bot .
```

---

## 三、方式二：裸机部署（无 Docker）

适合没有 Docker 的服务器（如某些沙盒/PaaS 环境）。需要 Python 3.11。

### 1. 安装 Python 3.11（以 uv 为例）

系统自带 Python 版本不合适时，可以用 [uv](https://docs.astral.sh/uv/) 装一个独立的 3.11：

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
uv python install 3.11
```

### 2. 拉代码、装依赖

```bash
git clone https://github.com/suanx/tg-shortlink-bot.git
cd tg-shortlink-bot
uv venv --python 3.11 .venv
uv pip install --python .venv/bin/python -r requirements.txt
cp .env.example .env
# 编辑 .env 填参数
```

### 3. 运行

```bash
.venv/bin/python -m WebStreamer
```

### 4. 后台常驻 + 自动重启

仓库里的 `run.sh` 是实战用的启动脚本：同时拉起机器人和 cloudflared 隧道，进程退出自动重启，日志写到 `logs/` 目录。使用前按你的部署路径改脚本里的目录（默认 `/root/tgfile`），隧道 token 放在 `/root/.tunnel-token`。

```bash
mkdir -p logs
nohup ./run.sh >> logs/run.log 2>&1 &
tail -f logs/bot.log
```

有 systemd 的服务器也可以写一个 service 单元托管，这里不再展开。

---

## 四、环境变量说明

| 变量 | 必选 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `API_ID` | 是 | - | Telegram API ID |
| `API_HASH` | 是 | - | Telegram API Hash |
| `BOT_TOKEN` | 是 | - | 机器人令牌 |
| `BIN_CHANNEL` | 是 | - | 日志频道 ID，机器人须为频道管理员 |
| `PORT` | 否 | 8080 | Web 服务监听端口 |
| `WEB_SERVER_BIND_ADDRESS` | 否 | 0.0.0.0 | Web 服务绑定地址 |
| `FQDN` | 否 | 绑定地址 | 对外域名，生成链接时使用 |
| `HAS_SSL` | 否 | false | 链接是否用 HTTPS |
| `NO_PORT` | 否 | false | 链接是否隐藏端口；走隧道/反代且域名走 443 时设 true |
| `HASH_LENGTH` | 否 | 6 | 短链接哈希长度，范围 6~63，越小链接越短 |
| `USE_SESSION_FILE` | 否 | false | 会话存文件，建议 true 并持久化 sessions 目录 |
| `WORKERS` | 否 | 6 | 并发处理数 |
| `ALLOWED_USERS` | 否 | 空 | 白名单，逗号分隔用户 ID/用户名，留空所有人可用 |
| `SLEEP_THRESHOLD` | 否 | 60 | FloodWait 睡眠阈值（秒），一般不用改 |
| `KEEP_ALIVE` / `PING_INTERVAL` | 否 | false / 1200 | PaaS 防休眠自 ping，一般不用 |
| `MULTI_TOKEN1`…`MULTI_TOKENn` | 否 | - | 多机器人分流，见下 |

### 多机器人分流（可选）

流量大时可以加多个机器人分担下载请求：

```ini
MULTI_TOKEN1=第一个额外机器人的token
MULTI_TOKEN2=第二个额外机器人的token
```

注意：所有机器人都必须加入 `BIN_CHANNEL` 频道并设为管理员。

### 限制使用用户（推荐）

默认任何人都能用你的机器人，会消耗你的服务器带宽。建议设置白名单：

```ini
ALLOWED_USERS=你的用户ID
```

用户 ID 可以把消息转发给 @missrose_bot 用 `/id` 查询。

---

## 五、Cloudflare 隧道（域名 + HTTPS）

用 Cloudflare Tunnel 可以把域名指向服务器本地端口，不需要公网 IP、不需要开端口、自带 HTTPS。

### 1. 创建隧道

1. 登录 [Cloudflare 控制台](https://dash.cloudflare.com)，进入 **Zero Trust → Networks → Tunnels**。
2. 点击 **Create a tunnel**，类型选 **Cloudflared**，名称随便填（如 `tg-shortlink-bot`）。
3. 创建后页面会给出安装命令，里面包含 **tunnel token**（`eyJ` 开头的长串），复制保存。
4. 配置 **Public Hostname**：
   - Subdomain：`tg`（或你想要的子域名）
   - Domain：选你的域名
   - Service：`HTTP` → `localhost:9191`
5. 保存。Cloudflare 会自动创建指向隧道的 DNS 记录；如果该子域名已有旧记录冲突，先删掉旧记录再保存。

### 2. 在服务器上运行 cloudflared

```bash
# 下载 cloudflared（x86_64）
curl -LsSf -o /usr/local/bin/cloudflared \
  https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64
chmod +x /usr/local/bin/cloudflared

# 把 token 存文件（不要写进代码仓库）
echo "你的tunnel_token" > /root/.tunnel-token
chmod 600 /root/.tunnel-token

# 运行
cloudflared tunnel --no-autoupdate run --token-file /root/.tunnel-token
```

日志出现 `Registered tunnel connection` 即连接成功。用 `run.sh` 托管时隧道会自动拉起并在断开后重连。

### 3. 对应 .env 配置

```ini
FQDN=tg.example.com
HAS_SSL=true
NO_PORT=true
PORT=9191
```

重启机器人后，短链接就是 `https://tg.example.com/xxxxxx`。

---

## 六、Altare 沙盒服务器实战记录

本项目实际部署在一台 Altare（console.altare.gg）的 Debian 13 沙盒服务器上（Singapore，4 GiB 内存 / 125% CPU / 15 GiB 磁盘），要点如下：

- 系统是极简 Debian，没有 Python、curl、git、Docker。先 `apt-get install -y curl ca-certificates procps iproute2`，再用 uv 装 Python 3.11。
- 面板网页控制台命令无输出不可用；在面板 **设置 → SSH** 里添加公钥后，直接 SSH 登录部署（`ssh root@主机 -p 主端口`）。
- 机器人部署在 `/root/tgfile`，本地端口 9191；cloudflared 用 token 文件连接隧道，域名走 Cloudflare。
- `run.sh` 同时托管机器人和隧道，自动重启；日志在 `/root/tgfile/logs/`。
- 面板“启动命令”保存曾多次被站点拒绝，兜底把启动脚本写到 `/.sandbox/start.sh` 和 `/root/.sandbox/start.sh` 指向 `run.sh`，重启自启需实测确认。

---

## 七、常见问题

### 发文件机器人没反应，日志报 `Peer id invalid: -100xxxxxxxxxx`

新版频道的 ID 超出了 pyrogram 旧版的频道 ID 范围。本项目已在 `WebStreamer/bot/__init__.py` 放宽 `MIN_CHANNEL_ID` 并在启动时预热频道 peer 缓存，更新到最新代码即可。启动日志出现 `BIN_CHANNEL ok: 频道名` 说明频道识别正常。

### 日志报 BIN_CHANNEL 检查失败

机器人不在日志频道里，或不是管理员。把机器人加进频道并设为管理员后重启。

### 短链接打开 403 / InvalidHash

链接里的哈希和文件不匹配，常见于改过 `HASH_LENGTH` 后旧链接失效。`HASH_LENGTH` 定下来后不要再改。

### 短链接域名不对 / 带端口号

检查 `.env` 的 `FQDN`、`HAS_SSL`、`NO_PORT` 是否和实际访问方式一致，改完重启机器人。已经发出的旧链接不会自动更新。

### 机器人回复了链接但打不开

先在服务器上 `curl http://127.0.0.1:9191/` 看 Web 服务是否正常；正常再看隧道/反代是否连通（cloudflared 日志、域名 DNS 记录是否指向隧道）。

### 依赖安装失败（aiohttp 构建报错）

旧版 `aiohttp<=3.8.1` 在 Python 3.11 上没有现成轮子、源码构建需要编译器。本项目 `requirements.txt` 已升级为 `aiohttp>=3.9,<3.13` + `pyrogram==2.0.106`，直接用仓库里的依赖即可。

### 镜像拉取失败（GHCR 权限）

GHCR 镜像默认跟随仓库可见性。私有仓库的镜像需要登录后拉取：

```bash
echo $GITHUB_TOKEN | docker login ghcr.io -u 你的GitHub用户名 --password-stdin
```

---

## 八、安全提醒

- `.env`、tunnel token、BOT_TOKEN、API_HASH 都不要提交到 Git，不要发到公开聊天。
- 凭据一旦在聊天/截图里出现过，就当已泄露，部署后轮换：BOT_TOKEN 去 BotFather `/revoke`，tunnel token 在 Cloudflare 隧道配置里刷新。
- 建议设置 `ALLOWED_USERS` 白名单，避免机器人被陌生人滥用带宽。
- 日志频道建议设为私有。
