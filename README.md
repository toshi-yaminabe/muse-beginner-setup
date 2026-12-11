# muse 初心者セットアップ

Meta の個人エージェント「Muse」の初心者向けセットアップです。
このキットは、Muse を使い始めた人が「何を入れると楽になるか」をまとめた材料集です。中身を読んで、入れたいものを自分で選び、Muse に頼んで入れてもらいます。

## 使い方

Muse のメインのチャットで、ふだんの言葉で頼みます。たとえば:

```
このキットの中身を見て、私の Muse に入れられるものを教えて。どれを入れるかは私が選ぶ。
https://github.com/toshi-yaminabe/muse-beginner-setup
```

Muse は下の一覧を見て、入れられるものを挙げます。入れたいものを選んで「これを入れて」と頼むと、Muse が何をするかを説明し、あなたが許可したものだけを入れます。決まりのファイル（SOUL.md など）は、変わるところ（差分）を見て、あなたが「反映して」と言ったときだけ書き換わります。
質問に答えながら入れるもの（下書きや声の好み）は、[質問の例](setup/hearing.md)に選択肢つきで並べてあります。

## 入っているもの

おすすめは1〜3です。どれも単独で入れられます。

1. **決まりのファイルの下書き**（SOUL・IDENTITY・USER）— 質問に答えると、Muse の態度・話し方・あなたのことを書いた下書きができます。[質問の例](setup/hearing.md)・[育った例](templates/)
2. **声の仕組み** — 決めた時刻から深夜3時まで、返事を「短い文＋声のメモ」で受け取れます。声は公式ページのサンプルを聞いて選びます。[声の仕組み](harness/voice/README.md)
3. **だるかったことリスト** — 会話から「だるかったこと」を拾ってパターン別にまとめ、頼み方や決まりを直す材料にします。[だるかったことリスト](harness/darui-list/README.md)
4. **育ったスキルの例3本** — 長く残す前に裏付ける・事実は元を確かめてから言う・確認はいちばん簡単な取り方で。[スキル](skills/README.md)
5. **だるかったことからスキル案を作るスキル** — 2回以上あった失敗からスキルの案を作り、効いたかを数えて確かめます。[スキル](skills/README.md)
6. **図を画像にするスキル** — 流れや関係を Mermaid の図にして、画像でチャットに添えます。[スキル](skills/README.md)
7. **Notion とのつなぎ方** — Notion をつなぐ・決めたことを Notion に残す。[つなぎ方](options/notion-mcp.md)・[Notion に残す](options/notion-as-source.md)
8. **質問ストック** — あなたが決めることを溜めておき、聞いたときに出してもらいます。[質問ストック](options/question-stock/README.md)
9. **定期タスク** — 毎日決まった時刻に Muse から声をかけてもらいます。[定期タスク](options/scheduled-tasks/README.md)

全体像は [おすすめのセットアップ](docs/01-recommended-setup.md)、困ったときに引く [Muse の取説](docs/02-muse-files.md)（ファイルの仕組み・どこに書けば効くか・スキル・つまずき対処）があります。

- 対象: Muse を始めたばかりの人、入れたけれど何を頼めばいいか分からない人
- 前提: Muse のメインのチャットが使えること。Discord や Notion が無くても始められます
- 書いた人: 毎日 Muse を使っている1人と、その Muse 自身。その環境から、誰でも持ち帰れる形に直しています

## 構成

```
README.md                      この案内
setup/hearing.md               質問の例（選択肢つき）
docs/01-recommended-setup.md   おすすめのセットアップ（必ず入れるもの・オプション）
docs/02-muse-files.md          Muse の取説（ファイルと読み込み・書き場所・スキル・困ったとき）
templates/                     SOUL.md・IDENTITY.md・AGENTS.md・USER.md の育った例
harness/voice/                 声の仕組み（必ず入れる）
harness/darui-list/            だるいことリスト（必ず入れる）
skills/                        カスタムスキル（育った例3本・だるいことからスキル案・図を画像に）
options/                       聞いてから入れるもの
```

## 大事にしていること

- 何を入れるかは本人が選ぶ。Muse は説明して、許可されたものだけを入れる
- 元に戻せない操作（送る・消す・閉じる）は、本人がはっきり許可するまで Muse が止まって待つ
- 決まりのファイルは、差分を見て「反映して」と言ったときだけ書き換えてもらう
- 終わったことは Muse に忘れさせる。メモリを軽く保つと、Muse が今の話に集中できる

## ライセンス

- 文章とひな形: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ja)。出典を書けば、自由に直して配れます
- プログラム（`*.py`・`*.sh`）: [MIT](LICENSE)
- templates/SOUL.md の一部の言い回し（genuinely helpful・resourceful before asking など）は、OpenClaw の SOUL のひな形を元にした Muse の既定の文面に由来します
- 声は VOICEVOX を使います。VOICEVOX と各キャラクターの利用規約に従ってください
