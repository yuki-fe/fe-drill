---
name: whatif-video
description: 「もしも〜があったら」の短い縦長動画（約37秒・Frost Lowpoly の3D・同じ主人公・テロップと効果音のみ）を、Higgsfield の /content-factory（サンドボックスの Higgsedit）で作り、投稿文（YouTube のタイトル・説明文・固定コメント、インスタの投稿文）まで用意する。IT 用語を身近なたとえで見せるシリーズ。「もしも〇〇があったら — 用語A・用語B」「同じように作って」「もしも動画を作って」と頼まれたときに使う
---

# 「もしも〜」動画づくり（/whatif-video）

IT の用語を「もしも現実に〇〇があったら」のたとえで見せる、縦長の短い動画を作る。
絵はすべてコードで描く（Higgsfield のサンドボックスの Higgsedit。画像・動画の生成はしない＝クレジットは使わない）。
回答は日本語で、運営者は初心者なので、手順は画面のボタン名まで具体的に書く。

今までの作品（どれも Frost Lowpoly・同じ主人公）: Ctrl+Z（スマホ編）、PC のごみ箱（論理削除・物理削除）、セーブポイント（チェックポイント・ロールバック）、暗号化されたデータ（暗号化・復号・鍵）、IT の国家試験が戦ったら（4つのレベルの階段。主人公のほかにロボット4体）。
場所のセットは、家＝部屋（`room.glsl`／`room2.glsl`）、外＝公園の広場（`park.glsl`。2026-11-13 に運営者の頼みで外を新しくした。前の外は `street.glsl`・`path.glsl`）。運営者が「家は更新せず、外は更新」のように言ったら、その通りにセットを使い分ける。
作品ごとの細かい記録は、メモリの `higgsfield-content-factory-jp`。

## できあがるもの（`notes/もしも動画/<題名>/`、公開しないフォルダ）
- `<題名>.mp4` 1080×1920・30fps・約37秒・声なし（テロップと効果音・環境音のみ）・-14 LUFS 付近
- `リールの表紙.jpg`（2.6秒あたりのコマ）
- `YouTubeのタイトル.txt`・`YouTubeの説明文.txt`・`YouTubeの固定コメント.txt`・`インスタ_リール_投稿文.txt`
- Higgsfield の履歴に登録（`register_what_if_result`）。YouTube には上げない（頼まれたら `python upload_youtube.py --whatif <題名>` で非公開のショート）

## 決まりごと
- **だれが見ても分かる**: 1場面に1つのこと。身近な物（スマホ・テスト・ごみ箱）でたとえる。数字や専門の言葉は少なく
- **流れの型（8場面・約37秒）**: ①つかみ（0秒のコマから動きとテロップ）→ ②便利に見える → ③④現実の理屈で困ったことが起きる → ⑤オチ → ⑥用語のまとめカード（2つの用語を上下に）→ ⑦身近な例・図 → ⑧暖色のエンディング（ひとこと）
- **用語の意味は `data/terms.json` の説明に合わせる**。たとえで簡単にした所は、説明文に正確な意味と「たとえ話です」を書く。サイトにない用語は「FE用語ドリルで練習できる」と書かない
- 数字・法律・製品の動きは確かめたものだけ。機種や設定で変わる数字（保存の日数など）は書かない
- テロップは1〜2行・1行12文字くらいまで・大事な言葉1つだけオレンジ。位置は y=1330〜1530（リールでも隠れない）。上の HUD は y=110〜450
- 色は氷色の単色＋オレンジ1色。最後の場面だけ暖色（`warm` を 0→1）
- 声は入れない。「公式」「必ず合格」などの言葉は使わない。依頼の題名に試験の主催者の名前が入っていたら、画面・ファイル名・投稿文では言いかえる（例: 「IT の国家試験」）。試験の名前そのもの（ITパスポート・基本情報など）は使ってよい。言いかえたことは運営者に伝える
- 試験の制度（レベル・方式）を扱うときは、その年度の主催者のページで確かめ、説明文に「何年度までの話か」を書く投稿文・固定コメントは絵文字なし・箇条書きなしの普通の文（YouTube の説明文だけは「・」の要点を使ってよい）
- 作品ごとに別のフォルダ・別の slug。前の作品は上書きしない

## 部品（`notes/もしも動画/作業用/frost-lowpoly/`、公開しない）
| ファイル | 中身 |
|---|---|
| `fonts/line-seed-jp-800.woff2` | LINE Seed JP ExtraBold（中身は TTF。OFL）。テロップの書体 |
| `save-point/edit/` | いちばん新しい一式。`lib.glsl`（レイマーチ・影）・`hero.glsl`（主人公と表情・ポーズ）・`fx.jsx`（`Shader`・`Cap` テロップ・`proj` 3D→画面の座標・各セットの初期値）・`ui.jsx`（`Chip`・`OText`・`Pop`・`Counter`・`RewindFX` など）・`ui2.jsx`（`Cursor`・`Menu`・`Dialog`・`SumCard`・`PhonePanel`）・`ui3.jsx`（`GoodList`・`PillButton`・`SumCard2`・`Timeline`）・`path.glsl`（歩道の街・クリスタル・メダル・スマホ）・`project.json`（書体の登録）・`edit.jsx`（場面の表） |
| `trash-restore/edit/room.glsl` | 部屋（机・本棚・窓・ごみ箱）・答案用紙・半透明の紙・スマホ |
| `encrypted-human/edit/` | `park.glsl`（**外の新しい場所**: 噴水・ベンチ・丸い街灯・もみの木・生け垣・遠くのビルのある公園の広場。排水口つき）・`props.glsl`（`encAlb` ブロック模様の「読めない姿」・`keyD` 鍵・`personD` 横向きの通行人）・`room2.glsl`（部屋のセットはそのままで、歩き・ブロック模様・鍵を足したもの）・`ui4.jsx`（`Tag` 頭の上の名札・`Magnifier`・`SumCard3` 錠と鍵のまとめカード）。シェーダーは `lib + hero + props + セット` の順につなぐ |
| `exam-battle/edit/` | `fighters.glsl`（資格を表すロボット4体。盾・剣・ペンのやり・王冠と杖。胸の点の数がレベル。場所・高さ・腕のふりを数値で動かす。`stairsD` は階段）・`arena.glsl`（公園の広場にロボットと階段を足し、暖色にもできるようにしたもの）・`ui5.jsx`（`StairCard` 4段の階段のまとめカード）。シェーダーは `lib + hero + props + fighters + arena` の順 |
| `ctrl-z-frost/edit/` | `street.glsl`（横断歩道の街）・`molecules.glsl`・`town.glsl`（上から見た街）・`space.glsl`（地球と月） |
| `*/audio/synth.py` | 効果音の合成（numpy）。前半の部品（`add`・`crack`・`click`・`whoosh`・`chime`・`rewind`・`thump` など）と最後の仕上げは共通で、まん中の出来事の表だけ書きかえる |

## 手順
1. **筋を決める**（運営者に聞かずに進めてよい。題名と用語は依頼のまま）: 型の8場面に、場面ごとの秒・テロップ・画面を割りふる。`data/terms.json` で用語の説明を読む（Grep で用語名）。前の作品の小道具（スマホ・テスト・ごみ箱）を使い回すと、シリーズらしくなり、作るのも速い
2. **Higgsfield の指示を読む**: `get_preset_instructions` で `/content-factory`（初回だけ `…/references/higgsedit`・`…/references/glsl-3d` も）。スタイルは Frost Lowpoly（preset_id `2bd6b749-9e2a-40e5-983a-d1b0f94001bf`）
3. **サンドボックスに部品を置く**: `ls /home/user/what-if/` に前の作品が残っていれば（最後に使ってから24時間）そこからコピー。なければ手元から送る
   - `tar -czf $env:TEMP\kit.tar.gz -C "notes\もしも動画\作業用" frost-lowpoly` → `media_upload`（filename `kit.tar.gz`）→ `curl.exe -X PUT -H "Content-Type: application/octet-stream" -H "If-None-Match: *" --upload-file <tgz> '<upload_url>'`（200 を確かめる）→ `media_confirm`（type `file`）
   - サンドボックスで `curl -sSfL -o kit.tar.gz '<url>' && tar xzf kit.tar.gz`
   - 新しい作品のフォルダ `/home/user/what-if/<slug>/edit/` に、`save-point/edit/` の共通の部品（lib・hero・fx・ui・ui2・ui3・project.json）と `fonts/` をコピー。`prev.sh` は slug を書きかえる
4. **セットを書く**（`<名前>.glsl`）: いちばん近いセットをもとにする。主人公は `hero.glsl` のまま。新しい物は箱・円柱・球の組み合わせで、色は氷色の段階から選ぶ。`fx.jsx` に初期値（`XXX0`）を足す
5. **試しに2〜3コマ**（`test.jsx`）→ `higgsedit build` → `prev.sh 秒 秒 …` → `image_paths` で見る。主人公の向き（`yaw` は +x へ向けるとき負）・腕・カメラをここで合わせる
6. **全場面を組む**（`edit.jsx`）: 場面ごとに `Shader`（3D）＋ HUD ＋ `Cap`（テロップ）。数値はキーフレームの配列 `[[秒, 値, イージング], …]`。場面ごとに2〜4コマ見て直す
7. **効果音**（`audio/synth.py`）: 出来事の時刻は、場面の開始秒＋場面の中の秒。`python3 synth.py` → `volume=XdB` と `alimiter=limit=0.80`（192kHz で）で -14 LUFS・山は -1 dB より下に
8. **書き出し**: `size: "xl"`・`background: true` で `higgsedit render . --bitrate 8M --range a:b`。**1本12秒くらいずつ、1本ごとに別の background で**（上限15分。街のセットは1コマ約1.9秒、部屋は約1.1秒）。待ちは `sleep 45` くらいの短い呼び出しで。終わったら concat（`-c copy`）→ 音を AAC 192k で重ねる → ffprobe と通しのコマ（8×2 の一覧）で確かめる
9. **届ける**: `media_upload`（mp4 とコード一式の tar.gz）→ サンドボックスから `curl -X PUT … -H "If-None-Match: *"` → `media_confirm` → `register_what_if_result`（preset_id つき）→ `show_result`（action `content_factory_video`）
10. **手元に保存**: 動画をダウンロードして `notes/もしも動画/<題名>/` へ。表紙は `.venv` の imageio-ffmpeg で `-ss 2.6` のコマ。投稿文4点を書く（前の作品の文を型にする）
11. **部品を新しくする**: 新しいセットや HUD の部品を作ったら、コード一式を `notes/もしも動画/作業用/frost-lowpoly/<slug>/` に展開して残す（`project.json` は save-point のものだけでよい）。メモリ `higgsfield-content-factory-jp` に、筋・media_id・はまった所を足す

## はまりどころ
- **影の縞**: 囲みの形で計算を省くときは、囲みの距離に id 99 を付ける（`softShadow` が無視する）。しきい値は 0.22 より大きく
- **3D は 720×1280 で描いて 1.5 倍**（`Shader` がやる）。場面の長さ `dur` を必ず渡す
- **キーフレーム**: 時刻は必ず増える順。最後は場面の長さ以下。同じ時刻を2つ入れるとビルドが止まる（`pulse` のように終わりを重ねない）
- **テロップのふち**: 濃い色・太い stroke の行を下に、塗りだけの行を上に重ねる（`Cap`・`OText` がやる）。`<row>` に shadow は付けられず、row の中に frame は入れられない
- **3D の物の横に 2D を置く**: `fx.jsx` の `proj(ro, ta, lens, 点)` で画面の座標を出す。HUD を置く場面はカメラを止める
- **見えない・消えていない物**: map に入れず、板との交点を計算して最後に上から描く（奥の物に隠れない）
- **歩き**: `rootX*6.5` を位相にして足と腕を振る。後ろへ動かすだけで巻き戻しになる
- **path の大きさ**: `d` の数字は拡大されない。小さくしたいときは座標そのものを小さく書く
- **サンドボックスの呼び出し**は1回60秒ほどで切れることがある。ループで長く待たない。書き出しの間は、コマの切り出しなど重い確認をしない（時間切れになる。確認は書き出しのあとで）
- **人物が多いセットは重い**: 公園（主人公＋通行人4人）は1コマ約3秒（XL）。12秒の1本に6〜7分かかる
- **3D の物はテロップの帯（y=1330〜1530）に入れない**: 地面の手前に置くと隠れる。見せたい物は道の上か奥に置く
- アップロードの署名に if-none-match が入っているので、PUT には必ず `-H "If-None-Match: *"`

## 投稿文の型
- タイトル: `もしも〇〇に「△△」があったら？用語Aと用語B #Shorts`
- 説明文: 2行のつかみ → 「・」の要点（動画の流れ）→ ひとこと → 用語がサイトにあるかどうかに合わせた案内と https://fe.yogo-drill.com/ → 「用語の正確な意味」または「計算と考え方」→ ※たとえ話の断り → ハッシュタグ
- 固定コメント: ショートは URL が押せないので、サイト名で検索する案内
- インスタ: 普通の文で流れを書き、最後に問いかけ1つ → プロフィールのリンクの案内 → ハッシュタグ → 紹介コメント
