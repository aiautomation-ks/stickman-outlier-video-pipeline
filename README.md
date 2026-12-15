# Stickman Outlier Video Pipeline

Muse 用のカスタムスキルです。小さいチャンネルで異常に伸びたショート動画を数字で見つけて型を抽出し、棒人間＋モーショングラフィックス＋「生きてる世界」（呼吸・まばたき・背景や小物の動き）でオリジナルの縦型動画を作り、投稿後の数字を次のリサーチに返すまでを1つの手順にまとめています。

A custom skill for Muse. It finds outlier short videos from small channels by the numbers, extracts the pattern, produces original vertical videos combining stickman acting, motion graphics and a living world layer, and feeds post results back into the next research run.

## 何が入っているか

- `skills/stickman_outlier_video_pipeline/SKILL.md` — 6工程の手順書
  1. ジャンル・対象者・お金の出口を固定する
  2. 外れ値リサーチ（登録者5,000人以下・5万回以上・登録者比3倍以上・普段比3倍以上・30日以内、数字の検算付き）
  3. 伸びた動画と伸びなかった動画の比較で型を抽出する
  4. 企画10案を採点して上位1〜2案を作る
  5. 棒人間＋モーショングラフィックス＋生きてる世界で制作する
  6. 投稿後の数字を記録して次に活かす
- `skills/stickman_outlier_video_pipeline/references/templates.md` — シリーズ概要、リサーチ記録表、型抽出シート、企画採点表、シーン表、結果記録表
- `skills/stickman_outlier_video_pipeline/scripts/render_sample.py` — コード描画のレンダリング出発点（Python + Pillow + ffmpeg）。歩く・指す・考える・手を振るポーズ、動く文字、伸びるグラフ、字幕、呼吸・まばたき・植物の揺れ・湯気を含む
- `examples/sample-12s.mp4` — 上記スクリプトで作った12秒サンプル（720x1280、ナレーションなし、BGMと効果音のみ）

## インストール

スキルフォルダを Muse のカスタムスキル置き場にコピーします。

```bash
cp -r skills/stickman_outlier_video_pipeline ~/workspace/custom-skills/
```

新しいチャットで「棒人間動画の企画リサーチをして」のように頼むと、このスキルが読み込まれます。

## サンプルを再生成する

必要なもの: Python 3、Pillow、numpy、ffmpeg、日本語フォント（Noto Sans CJK）。

```bash
python3 skills/stickman_outlier_video_pipeline/scripts/render_sample.py
```

出力は実行したフォルダの `sample-12s.mp4` です。環境変数 `OUT` で出力先を変更できます。フォントのパスは環境に合わせて変更してください。

## ルール

- 読めなかった数字は推測せず「不明」と記録する
- 該当なしの日は無理に候補を出さない
- 型は借りても、問い・展開・結末は毎回変える（量産型コンテンツ判定と著作権の回避）
- 音楽と効果音は CC0 か自作合成のみ

## License

MIT
