# Render a Mermaid diagram as an image

使ったら、`~/workspace/custom-skills/usage.log` が無ければ作ってから、1行追記する。形は「日時 スキル名 何に使ったか」。

## When to use

- 流れ（順番、手順、やり取り）や関係（誰が誰に何をする、何が何に依存する）を説明するとき、文章だけで済ませず、図を画像で返す。
- 文で説明すると3行以上かかる流れや、登場するものが3つ以上ある関係は、図にする。
- 1つの事実を答えるだけのとき、数字の表で足りるときは、図にしない。

## How to use

1. 説明したい流れ・関係を、Mermaid で書く。種類は目的で選ぶ（流れ＝flowchart、やり取り＝sequenceDiagram、時間の並び＝timeline）。ラベルは短い言葉にし、1枚に詰め込まない。
2. 画像にする。プログラムは `~/workspace/tools/mermaid/` に置いてある。

   ```
   cd ~/workspace/tools/mermaid
   npx mmdc -p puppeteer-config.json -i <図の元>.mmd -o <図>.svg
   node shot.js <図>.svg <図>.png
   ```

   `shot.js` は SVG を高解像度の PNG にする。ブラウザの場所が自動で見つからないときは、環境変数 `PUPPETEER_EXECUTABLE_PATH` に実行ファイルのパスを入れる。
3. できた PNG を、チャットに添付して返す。一緒に、図が何を示すかを1〜2行の文で添える。
4. 画像を開いて、文字が欠けていないか、線が重なっていないかを見てから返す。崩れていたらラベルを短くして作り直す。

## Where the program lives and how to install it

プログラムはこのスキルの `tools/` にあります（`package.json`・`puppeteer-config.json`・`shot.js`）。入れるときは、Muse のメインのチャットで次のように頼みます。

> 「Node.js が使えるか確かめて。使えなければ入れ方を教えて。そのうえで、このスキルの tools/ を `~/workspace/tools/mermaid/` に置き、そこで `npm install` を実行して mermaid-cli と puppeteer を入れて。サンプルの Mermaid を1つ画像にして、動くか確かめて」

- VM の中で動かす場合、ブラウザを sandbox なしで起動する設定（`puppeteer-config.json` の `--no-sandbox`）が要ることがあります。同梱の設定には入れてあります。
- 入れ直しが要るのは、VM が入れ替わって `~/workspace/tools/mermaid/node_modules/` が消えたときです。同じ頼み方で戻せます。

## Alternatives for better results

- 図の元（`.mmd`）は、画像と一緒に残す。直すときに、元から作り直せる。
- 色を使うときは、白黒で印刷しても読めるように、色だけで区別しない（形や文字でも区別する）。
