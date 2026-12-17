# Landing page for tg-shortlink-bot.
# Served at "/" for browsers; API clients still get the JSON status.

LANDING_HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Suen · 个人主页</title>
<meta name="description" content="一个安静的小站，记录日常与折腾。">
<style>
:root{--bg:#0b0f14;--soft:#121821;--card:#151c26;--card2:#1a2330;--border:#232f3e;--text:#e6edf5;--muted:#8b9bb0;--green:#2ee59d}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"PingFang SC","Microsoft YaHei",sans-serif;background:radial-gradient(1000px 520px at 15% -10%,rgba(46,229,157,.10),transparent 60%),radial-gradient(800px 460px at 90% 0%,rgba(75,141,255,.12),transparent 60%),var(--bg);color:var(--text);line-height:1.6;padding:36px 18px 52px;min-height:100vh}
.wrap{max-width:820px;margin:0 auto}
header{text-align:center;padding-top:16px}
.badge{display:inline-flex;align-items:center;gap:8px;background:var(--soft);border:1px solid var(--border);border-radius:999px;padding:6px 14px;font-size:13px;color:var(--muted)}
.dot{width:9px;height:9px;border-radius:50%;background:var(--green);animation:pulse 2s infinite}
@keyframes pulse{0%{box-shadow:0 0 0 0 rgba(46,229,157,.55)}70%{box-shadow:0 0 0 10px rgba(46,229,157,0)}100%{box-shadow:0 0 0 0 rgba(46,229,157,0)}}
h1{font-size:clamp(26px,5vw,42px);margin:18px 0 10px;font-weight:800;background:linear-gradient(120deg,#fff 20%,#8bd6ff 60%,#2ee59d);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
.sub{color:var(--muted);max-width:560px;margin:0 auto;font-size:15px}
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
<div class="badge"><span class="dot"></span>在线 · tg.suen.us.ci</div>
<h1>Suen</h1>
<p class="sub">一个安静的小站，记录日常与折腾。页面托管在新加坡的服务器上。</p>
</header>
<section class="features">
<div class="card"><div class="icon">📝</div><h3>日常记录</h3><p>随手记下的想法、见闻和折腾过程。</p></div>
<div class="card"><div class="icon">🛠️</div><h3>小工具</h3><p>自己用的一些小服务，稳定运行中。</p></div>
<div class="card"><div class="icon">🌏</div><h3>新加坡</h3><p>服务器位于新加坡，访问速度不错。</p></div>
<div class="card"><div class="icon">☕</div><h3>慢慢更新</h3><p>不定期更新，想到什么写什么。</p></div>
</section>
<section class="status" id="status">
<div class="shead"><h2>运行状态</h2><span class="live"><span class="dot"></span>实时 · 每 10 秒刷新</span></div>
<div class="grid">
<div class="stat"><div class="k">站点状态</div><div class="v ok" id="st">在线</div></div>
<div class="stat"><div class="k">运行时长</div><div class="v" id="up">__UPTIME__</div></div>
<div class="stat"><div class="k">服务</div><div class="v">Web</div></div>
<div class="stat"><div class="k">服务器位置</div><div class="v">Singapore</div></div>
<div class="stat"><div class="k">版本</div><div class="v" id="ver">__VERSION__</div></div>
</div>
</section>
<footer>© Suen · tg.suen.us.ci<br><a href="/?format=json">状态</a></footer>
</div>
<script>
async function refresh(){
  try{
    const r=await fetch('/?format=json',{cache:'no-store'});
    const d=await r.json();
    const ok=d.server_status==='running';
    const st=document.getElementById('st');
    st.textContent=ok?'在线':'离线';
    st.className='v'+(ok?' ok':'');
    document.getElementById('up').textContent=d.uptime;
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
