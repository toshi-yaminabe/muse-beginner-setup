# 声の仕組み

夕方から夜は、Muse に「短い文」と「声のメモ」のセットで返してもらいます。
画面を見ていない時間でも、聞くだけで Muse の話が分かるようにするためです。

## どう動くか

```
決めた時刻（例: 夕方）  声のエンジンを起動する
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
- `systemd/` — `install-timers.sh` が作る4つの unit ファイル（`voicevox-start.service`・`voicevox-start.timer`・`voicevox-stop.service`・`voicevox-stop.timer`）の見本。例の時刻は開始 18:00・停止 03:00（深夜3時）。`__VOICEVOX_RUN__` は ENGINE の起動ファイルのパスに置き換わる部分
- `synth.py` — 文を1つの MP3 にする。声の番号と速さは `VOICEVOX_SPEAKER`・`VOICEVOX_SPEED` で変えられる。使うには ffmpeg が要る

## 先に確かめること（Muse に聞く）

- 「VM で root のコマンドと systemd のタイマーが使えるか確かめて」— 使えなければ、タイマーの代わりに Muse の定期タスクで起動・停止してもらう
- 「VM の今の時刻とタイムゾーンを `date` で見せて」— タイマーは VM の時刻で動く。VM が UTC なら、日本の18時は UTC の9時
- 「VM に空き容量（2GB ほど）とネットへの出口があるか確かめて」

## 入れ方（Muse への頼み方）

Muse のメインのチャットで、上から順に頼みます。

1. 「VOICEVOX ENGINE の Linux CPU 版を公式の GitHub（VOICEVOX/voicevox_engine の Releases）から入れて、展開した中の `run` が `~/workspace/tools/voicevox/engine/linux-cpu-x64/run` になるように置いて。127.0.0.1:50021 で起動できるか確かめて」
   - あわせて「ffmpeg を入れて」（synth.py が MP3 を作るのに使う）
2. 「このリポジトリの harness/voice/ を `~/workspace/tools/voicevox/` に置いて、install-timers.sh でタイマーを入れて。始めるのは○時から、止めるのは深夜3時」
3. 声を選ぶ: 公式ページのキャラクター一覧（https://voicevox.hiroshiba.jp/#characters）でサンプルボイスを聞き、気に入った声を2〜3伝えて、自分の Muse で聞き比べて決める（[声の選び方](voices.md)）
4. 「声の設定（声の番号・速さ・時間帯）を TOOLS.md に書いて。差分を見せて、反映してと言ったら書いて」
5. 「声の時間のあいだは、短い要約の文と、synth.py で作った声のメモ（MP3 をチャットに添付）のセットで返して」
   - 入れる前に、`systemd/` の4つのファイルで、何が入るかを見られます。エンジンは声の時間だけ上げ下げする形（開始のタイマーで起動、停止のタイマーで停止）で、常駐させるサービスは入れません
6. できたかの確かめ: 声の時間に何か質問して、短い文と MP3 が1つ届けば完成

時刻・声の種類・速さは例です。自分の生活に合わせて変えてください。

## TOOLS.md に書く例

```
## Voice (VOICEVOX)
- Engine: VOICEVOX ENGINE (Linux CPU), 127.0.0.1:50021. Not kept running.
- Window: start at the chosen hour (e.g. 18:00), stop at 03:00 by timers. Outside the window, start only when the user asks for voice.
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

このキットを書いた人の Muse での形です（時刻はぼかしています）。

- 公式の機能ではありません。外部の VOICEVOX ENGINE と、自作の合成スクリプト（synth.py）とタイマーで動いています
- 起動・停止: エンジンは常駐させない。夕方の声の時間の始まりにタイマーで起動し、深夜にタイマーで止める。時間の外は「声で」と頼まれたときだけ起動する
- 返し方: 声の時間のあいだは「短い要約の文＋声のメモ」のセット。時間を過ぎたら文だけで返し、朝に読む。どのチャットでも同じ
- やってみて変えたこと: はじめは15分おきにエンジンを見回る仕組みを入れたが、止めた。声を使うのは決まった時間だけなので、常に動かしておく意味が無かった。エンジンを常駐させる案も使っていない

声のエンジンが入らない環境でも、まず「夕方からは短い要約で返して」だけ入れておき、声は後から足せます。
