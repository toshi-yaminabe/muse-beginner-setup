#!/usr/bin/env bash
# VOICEVOX ENGINE を「声の時間」だけ動かすタイマーを入れる（Muse の VM の中で、root で実行）。
# VM が入れ替わって /etc のユニットが消えたら、もう一度これを実行すれば戻る。
#
# 設定（環境変数。無ければ既定値）:
#   VOICEVOX_RUN    ENGINE の起動ファイル。既定 $HOME/workspace/tools/voicevox/engine/linux-cpu-x64/run
#   VOICE_START     起動する時刻（systemd の OnCalendar 形式）。既定 *-*-* 18:00:00
#   VOICE_STOP      止める時刻。既定 *-*-* 03:00:00（深夜3時）
#
# 入る unit の中身は systemd/ に見本がある（ENGINE のパスは __VOICEVOX_RUN__ の置き換え）。この生成部分を変えたら、見本も同じに直す。
# 常駐（ずっと起動しておくサービス）や、こまめな見回りは作らない。使わない時間が長く、見回り自体が手間になるため。
set -euo pipefail

RUN="${VOICEVOX_RUN:-$HOME/workspace/tools/voicevox/engine/linux-cpu-x64/run}"
START="${VOICE_START:-*-*-* 18:00:00}"
STOP="${VOICE_STOP:-*-*-* 03:00:00}"
UNIT_DIR=/etc/systemd/system

[ -x "$RUN" ] || { echo "ENGINE の起動ファイルが見つからない: $RUN" >&2; exit 1; }

cat > "$UNIT_DIR/voicevox-start.service" <<UNIT
[Unit]
Description=Start VOICEVOX ENGINE for the voice window
[Service]
Type=simple
ExecStart=$RUN --host 127.0.0.1 --port 50021
UNIT

cat > "$UNIT_DIR/voicevox-start.timer" <<UNIT
[Unit]
Description=Start VOICEVOX ENGINE at the start of the voice window
[Timer]
OnCalendar=$START
Persistent=false
[Install]
WantedBy=timers.target
UNIT

cat > "$UNIT_DIR/voicevox-stop.service" <<UNIT
[Unit]
Description=Stop VOICEVOX ENGINE at the end of the voice window
[Service]
Type=oneshot
ExecStart=/bin/systemctl stop voicevox-start.service
UNIT

cat > "$UNIT_DIR/voicevox-stop.timer" <<UNIT
[Unit]
Description=Stop VOICEVOX ENGINE at the end of the voice window
[Timer]
OnCalendar=$STOP
Persistent=false
[Install]
WantedBy=timers.target
UNIT

systemctl daemon-reload
systemctl enable --now voicevox-start.timer voicevox-stop.timer
systemctl list-timers voicevox-start.timer voicevox-stop.timer --no-pager
echo "確かめ方: 声の時間に curl http://127.0.0.1:50021/version が版を返せば動いている"
