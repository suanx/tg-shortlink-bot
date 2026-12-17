#!/bin/bash
# tg-shortlink-bot + Cloudflare Tunnel launcher (Altare)
cd /root/tgfile || exit 1
mkdir -p logs

# Bot (auto-restart)
(
  while true; do
    echo "[$(date '+%F %T')] starting bot" >> logs/bot.log
    .venv/bin/python -m WebStreamer >> logs/bot.log 2>&1
    echo "[$(date '+%F %T')] bot exited, restart in 5s" >> logs/bot.log
    sleep 5
  done
) &
echo $! > logs/bot-loop.pid

# Cloudflare Tunnel (auto-restart, waits for token file)
(
  while true; do
    if [ -s /root/.tunnel-token ]; then
      echo "[$(date '+%F %T')] starting cloudflared" >> logs/tunnel.log
      cloudflared tunnel --no-autoupdate run --token-file /root/.tunnel-token >> logs/tunnel.log 2>&1
      echo "[$(date '+%F %T')] cloudflared exited, restart in 5s" >> logs/tunnel.log
    else
      echo "[$(date '+%F %T')] waiting for /root/.tunnel-token" >> logs/tunnel.log
    fi
    sleep 5
  done
) &
echo $! > logs/tunnel-loop.pid

wait
