#!/usr/bin/env python3
"""VOICEVOX で日本語の文を1つの MP3 にする。

使い方: python3 synth.py <文のファイル(UTF-8)> <出力.mp3>
設定（環境変数。無ければ既定値）:
  VOICEVOX_URL      既定 http://127.0.0.1:50021
  VOICEVOX_SPEAKER  声の番号。既定 3（ずんだもん・ノーマル）。一覧は <VOICEVOX_URL>/speakers
  VOICEVOX_SPEED    速さ。既定 1.1
長い文は「。」で区切って180文字ほどのかたまりに分けて合成し、つないでから ffmpeg で MP3 にする。
"""
import io
import json
import os
import subprocess
import sys
import urllib.parse
import urllib.request
import wave

ENGINE = os.environ.get("VOICEVOX_URL", "http://127.0.0.1:50021")
SPEAKER = int(os.environ.get("VOICEVOX_SPEAKER", "3"))
SPEED = float(os.environ.get("VOICEVOX_SPEED", "1.1"))
CHUNK_CHARS = 180


def post_json(url, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method="POST",
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def synth_chunk(text):
    q = urllib.parse.urlencode({"text": text, "speaker": SPEAKER})
    query = json.loads(post_json(f"{ENGINE}/audio_query?{q}"))
    query["speedScale"] = SPEED
    return post_json(f"{ENGINE}/synthesis?speaker={SPEAKER}", query)


def split_chunks(text):
    parts, cur = [], ""
    for seg in text.replace("\n", "").split("。"):
        seg = seg.strip()
        if not seg:
            continue
        seg += "。"
        if len(cur) + len(seg) > CHUNK_CHARS and cur:
            parts.append(cur)
            cur = seg
        else:
            cur += seg
    if cur:
        parts.append(cur)
    return parts


def main(text_path, out_mp3):
    text = open(text_path, encoding="utf-8").read()
    chunks = split_chunks(text)
    print(f"chunks: {len(chunks)}", file=sys.stderr)
    frames, params = b"", None
    for i, c in enumerate(chunks):
        w = synth_chunk(c)
        print(f"chunk {i+1}/{len(chunks)}: {len(w)} bytes", file=sys.stderr)
        with wave.open(io.BytesIO(w), "rb") as wf:
            if params is None:
                params = wf.getparams()
            frames += wf.readframes(wf.getnframes())
    tmp_wav = out_mp3 + ".tmp.wav"
    with wave.open(tmp_wav, "wb") as wf:
        wf.setparams(params)
        wf.writeframes(frames)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp_wav, "-codec:a", "libmp3lame",
                    "-q:a", "4", out_mp3], check=True)
    os.remove(tmp_wav)
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", out_mp3], capture_output=True, text=True, check=True)
    print(json.dumps({"path": out_mp3, "bytes": os.path.getsize(out_mp3),
                      "duration_sec": float(dur.stdout.strip())}))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
