#!/usr/bin/env bash
# 安い確認の型: 正常なら silent（Muse は起きない）、異常のときだけ wake（Muse を起こす）。
# Muse のフックとして登録して使う。$HATCH_HOOK_RUNTIME は Muse のフックの仕組みが渡す。
set -euo pipefail
source "$HATCH_HOOK_RUNTIME"

# ここを確かめたいことに置き換える（例: 決まった URL が応答するか）
TARGET_URL="${CHECK_URL:-http://127.0.0.1:8080/health}"

if curl --fail --silent --max-time 5 "$TARGET_URL" >/dev/null 2>&1; then
  silent "ok: $TARGET_URL" '{}'
else
  log "check" "{\"target\":\"$TARGET_URL\",\"state\":\"down\"}"
  wake "$TARGET_URL が応答しない" '{}'
fi
