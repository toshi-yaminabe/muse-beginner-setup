# muse 初心者セットアップ

Meta の個人エージェント「Muse」を、始めた日から「本人の代理」として使うためのセットアップ集です。
実際に毎日 Muse を使っている1人の環境から、誰でも持ち帰れる形に直して載せています。

- 対象: Muse を始めたばかりの人、入れたけれど何を頼めばいいか分からない人
- 前提: Muse のメインのチャットが使えること。Discord や Notion が無くても始められます
- 書いた人: 運用している本人と、その Muse 自身（Muse の仕様と実際の運用は Muse が書き入れています）

## 始め方

1. [はじめの1枚](setup/START.md) の枠の中（3行）を、Muse のメインのチャットに貼る。Muse がこのリポジトリの [AGENTS.md](AGENTS.md) を読み、対話でセットアップを進めます
2. Muse の質問に1つずつ答える。分からない質問は「あとで」でかまいません
3. Muse が見せる差分を読み、直したいところを言う。よければ「反映して」と言う

全体像は [おすすめのセットアップ](docs/01-recommended-setup.md)、ファイルの仕組みは [Muse のファイルと読み込み](docs/02-muse-files.md) にあります。

## 構成

```
README.md                      この案内
AGENTS.md                      対話で入れる窓口（エージェントが読んで進め方に従う）
setup/START.md                 はじめの1枚（Muse に貼る）
setup/hearing.md               ヒアリングの質問
docs/01-recommended-setup.md   おすすめのセットアップ（必ず入れるもの・オプション）
docs/02-muse-files.md          Muse のファイルと読み込みの仕組み
templates/                     SOUL.md・IDENTITY.md・AGENTS.md・USER.md の育った例
harness/voice/                 声の仕組み（必ず入れる）
harness/darui-list/            だるいことリスト（必ず入れる）
skills/                        カスタムスキルの育った例（3本）
options/                       聞いてから入れるもの
```

## 大事にしていること

- 本人がするのは「選ぶ・答える・許可する」だけ。ほかは Muse に任せる
- 元に戻せない操作（送る・消す・閉じる）は、本人がはっきり許可するまで Muse が止まって待つ
- 決まりのファイルは、差分を見て「反映して」と言ったときだけ書き換えてもらう
- 終わったことは Muse に忘れさせる。メモリを軽く保つと、Muse が今の話に集中できる

## ライセンス

文章とひな形は [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ja) です。出典を書けば、自由に直して配れます。
