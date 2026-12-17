# Landing page for tg-shortlink-bot.
# Served at "/" for browsers; API clients still get the JSON status.

LANDING_HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>tg-shortlink-bot · Telegram 文件短链接机器人</title>
<meta name="description" content="把文件发给机器人，立即获得短链接，点开即可下载或在线播放。">
<style>
:root{--bg:#0b0f14;--soft:#121821;--card:#151c26;--card2:#1a2330;--border:#232f3e;--text:#e6edf5;--muted:#8b9bb0;--green:#2ee59d;--accent:#4b8dff}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"PingFang SC","Microsoft YaHei",sans-serif;background:radial-gradient(1000px 520px at 15% -10%,rgba(46,229,157,.10),transparent 60%),radial-gradient(800px 460px at 90% 0%,rgba(75,141,255,.12),transparent 60%),var(--bg);color:var(--text);line-height:1.6;padding:36px 18px 52px;min-height:100vh}
.wrap{max-width:920px;margin:0 auto}
header{text-align:center;padding-top:16px}
.badge{display:inline-flex;align-items:center;gap:8px;background:var(--soft);border:1px solid var(--border);border-radius:999px;padding:6px 14px;font-size:13px;color:var(--muted)}
.dot{width:9px;height:9px;border-radius:50%;background:var(--green);animation:pulse 2s infinite}
@keyframes pulse{0%{box-shadow:0 0 0 0 rgba(46,229,157,.55)}70%{box-shadow:0 0 0 10px rgba(46,229,157,0)}100%{box-shadow:0 0 0 0 rgba(46,229,157,0)}}
h1{font-size:clamp(26px,5vw,42px);margin:18px 0 10px;font-weight:800;letter-spacing:-.5px;background:linear-gradient(120deg,#fff 20%,#8bd6ff 60%,#2ee59d);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
.sub{color:var(--muted);max-width:620px;margin:0 auto;font-size:clamp(14px,2.4vw,16px)}
.demo{margin:26px auto 0;max-width:540px;background:var(--soft);border:1px solid var(--border);border-radius:16px;padding:16px 18px;text-align:left;font-size:14px}
.demo div{margin-bottom:10px;color:#c4d2e3}.demo div:last-child{margin-bottom:0}
.tag{color:var(--green);font-weight:600}
code{background:#0e141c;border:1px solid var(--border);padding:2px 8px;border-radius:6px;color:#8bd6ff;font-family:ui-monospace,Menlo,monospace;font-size:13px;word-break:break-all}
.btns{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin:26px 0 6px}
.btn{border:1px solid var(--border);background:var(--card2);color:var(--text);padding:11px 18px;border-radius:12px;font-size:14px;font-weight:600;text-decoration:none}
.btn.primary{background:linear-gradient(135deg,#1fb87d,#178a5d);border-color:transparent;color:#06120d}
.features{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px;margin:32px 0}
.card{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:18px}
.card h3{font-size:15px;margin-bottom:6px}.card p{font-size:13.5px;color:var(--muted)}
.icon{width:34px;height:34px;border-radius:10px;display:flex;align-items:center;justify-content:center;background:rgba(46,229,157,.10);margin-bottom:12px;font-size:16px}
.status{background:linear-gradient(180deg,var(--card),var(--soft));border:1px solid var(--border);border-radius:18px;padding:22px}
.shead{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:16px;flex-wrap:wrap}
.shead h2{font-size:16px}
.live{display:inline-flex;align-items:center;gap:7px;font-size:12px;color:var(--green);background:rgba(46,229,157,.08);border:1px solid rgba(46,229,157,.25);padding:4px 11px;border-radius:999px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}
.stat{background:var(--card2);border:1px solid var(--border);border-radius:12px;padding:13px 15px}
.k{font-size:12px;color:var(--muted);margin-bottom:4px}
.v{font-size:15px;font-weight:700;font-family:ui-monospace,Menlo,monospace;word-break:break-all}
.v.ok{color:var(--green)}
footer{text-align:center;color:#5f7087;font-size:12.5px;margin-top:36px;line-height:1.9}
footer a{color:#8b9bb0}
@media(max-width:480px){body{padding:22px 12px 40px}.status{padding:16px}}
</style>
</head>
<body>
<div class="wrap">
<header>
<div class="badge"><span class="dot"></span>服务运行中 · tg-shortlink-bot</div>
<h1>Telegram 文件短链接机器人</h1>
<p class="sub">把文件发给机器人，立即获得一条短链接。点开即可下载，视频和音频还能直接在线播放。</p>
<div class="demo">
<div><span class="tag">你：</span>发送任意文件</div>
<div><span class="tag">机器人：</span><code>https://你的域名/a1b2c3</code></div>
<div><span class="tag">效果：</span>点击短链 → 下载 / 在线播放，附快捷按钮</div>
</div>
<div class="btns">
<a class="btn primary" href="https://t.me/__BOT__">打开机器人 @__BOT__</a>
<a class="btn" href="#status">查看运行状态</a>
</div>
</header>

<section class="features">
<div class="card"><div class="icon">⚡</div><h3>短链优先</h3><p>回复以短链接为主，点击即可复制，长直链作为备选。</p></div>
<div class="card"><div class="icon">⌨️</div><h3>快捷按钮</h3><p>打开短链、打开直链、状态、帮助，一键操作。</p></div>
<div class="card"><div class="icon">▶️</div><h3>在线播放</h3><p>视频、音频在浏览器中直接播放，支持拖动进度。</p></div>
<div class="card"><div class="icon">📥</div><h3>直链下载</h3><p>原始文件直链，支持断点续传与多线程下载。</p></div>
</section>

<section class="status" id="status">
<div class="shead"><h2>运行状态</h2><span class="live"><span class="dot"></span>实时 · 每 10 秒刷新</span></div>
<div class="grid">
<div class="stat"><div class="k">服务状态</div><div class="v ok" id="st">运行中</div></div>
<div class="stat"><div class="k">运行时长</div><div class="v" id="up">__UPTIME__</div></div>
<div class="stat"><div class="k">机器人</div><div class="v" id="bot">@__BOT__</div></div>
<div class="stat"><div class="k">连接机器人</div><div class="v" id="conn">__CONNECTED__</div></div>
<div class="stat"><div class="k">版本</div><div class="v" id="ver">__VERSION__</div></div>
</div>
</section>

<footer>
tg-shortlink-bot · 开源项目<br>
<a href="https://github.com/suanx/tg-shortlink-bot">GitHub 仓库</a> · <a href="/?format=json">状态 JSON</a>
</footer>
</div>
<script>
async function refresh(){
  try{
    const r=await fetch('/?format=json',{cache:'no-store'});
    const d=await r.json();
    const ok=d.server_status==='running';
    const st=document.getElementById('st');
    st.textContent=ok?'运行中':d.server_status;
    st.className='v'+(ok?' ok':'');
    document.getElementById('up').textContent=d.uptime;
    document.getElementById('bot').textContent=d.telegram_bot;
    document.getElementById('conn').textContent=d.connected_bots;
    document.getElementById('ver').textContent=d.version;
  }catch(e){
    const st=document.getElementById('st');
    st.textContent='连接异常';st.className='v';
  }
}
refresh();setInterval(refresh,10000);
</script>
</body>
</html>
"""


def render_landing(uptime, bot_username, connected_bots, version):
    return (
        LANDING_HTML.replace("__UPTIME__", str(uptime))
        .replace("__BOT__", str(bot_username))
        .replace("__CONNECTED__", str(connected_bots))
        .replace("__VERSION__", str(version))
    )
