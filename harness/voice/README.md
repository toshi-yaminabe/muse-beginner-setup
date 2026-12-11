# 声の仕組み

夕方から夜は、Muse に「短い文」と「声のメモ」のセットで返してもらいます。
画面を見ていない時間でも、聞くだけで Muse の話が分かるようにするためです。

## どう動くか

```
決めた時刻（例: 17:00） 声のエンジンを起動する
        ↓
声の時間のあいだ     返事 = 短い要約の文 ＋ 長めの声のメモ
        ↓
決めた時刻（例: 深夜）  声のエンジンを止める
        ↓
声の時間の外         ふつうの文だけで返す（朝に読む）
```

- 声のエンジンは [VOICEVOX](https://voicevox.hiroshiba.jp/) の ENGINE（無料・日本語の読み上げ）を、Muse の VM の中で動かします
- エンジンは常に起動しておかず、声の時間だけ起動します。常に起動しておいても使わない時間が長く、意味がありません
- 「しばらく声で喋って」と頼んだときは、時間の外でも起動し、ほかのチャットにも伝えて全体を声にしてもらいます

## このフォルダのプログラム

- `install-timers.sh` — 声の時間の起動・停止のタイマーを入れる（VM の中で root で実行）。時刻は `VOICE_START`・`VOICE_STOP` で変えられる
- `synth.py` — 文を1つの MP3 にする。声の番号と速さは `VOICEVOX_SPEAKER`・`VOICEVOX_SPEED` で変えられる。使うには ffmpeg が要る

## 入れ方（Muse への頼み方）

Muse のメインのチャットで、上から順に頼みます。

1. 「VM に VOICEVOX ENGINE の Linux CPU 版を `~/workspace/tools/voicevox/engine/` に入れて、127.0.0.1:50021 で起動できるか確かめて」
2. 「このリポジトリの harness/voice/ を `~/workspace/tools/voicevox/` に置いて、install-timers.sh でタイマーを入れて。時刻は ○時から○時」
3. 「声の設定（声の番号・速さ・時間帯）を TOOLS.md に書いて。差分を見せて、反映してと言ったら書いて」
4. 「声の時間のあいだは、短い要約の文と、synth.py で作った声のメモのセットで返して」

時刻・声の種類・速さは例です。自分の生活に合わせて変えてください。

## TOOLS.md に書く例

```
## Voice (VOICEVOX)
- Engine: VOICEVOX ENGINE (Linux CPU), 127.0.0.1:50021. Not kept running.
- Window: start at 17:00, stop at 02:45 by timers. Outside the window, start only when the user asks for voice.
- Voice: speaker <ID>, speed 1.1x. Read English words in katakana.
- In the window, reply with a short summary text and a longer voice memo as a set.
- Do not add a service that keeps the engine running, and do not add a watchdog.
```

- `speaker <ID>` には、好きな声の番号を入れます。番号は `http://127.0.0.1:50021/speakers` で一覧が見られます
- 英単語をカタカナで読ませると、読み間違いが減ります

## 気をつけること

- VOICEVOX は声（キャラクター）ごとに利用規約があります。声のメモを人に聞かせる・公開するときは、使う声の規約を確かめ、「VOICEVOX:キャラクター名」のクレジットを付けてください
- 起動・停止が止まったときに備えた見回りは足さないでください。見回りそのものが Muse の手間（トークン）を使います。止まったら、次に声を頼んだときに起動してもらえば足ります

## 実際の運用

（Muse が記入: 今の起動・停止の仕組み、声の時間の返し方、やってみて変えたこと。公式の機能か、自分で入れたものか）
