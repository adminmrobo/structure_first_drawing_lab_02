**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 구조 먼저 그리기 연구실 02 · 실천편 — 주름과 그림자를 직접 넣어 보기

주름 없는 선화에 **접점 → 주름 → 그림자** 순서로 직접 넣어 보는 연구실 해설 시리즈입니다. 기초편([구조 먼저 보는 캐릭터 그리기 연구실](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/))의 원리를 실제 그림에 옮깁니다.

- 사이트: https://adminmrobo.github.io/structure_first_drawing_lab_02/ (GitHub Pages, main 루트)
- 글: 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 구성
| 부 | 파일 | 모델 | 내용 |
|---|---|---|---|
| 목차 | `index.html` | — | 읽는 순서, 큰 그림, 공통으로 흐르는 순서, 등장인물 |
| 1부 | `01_standing.html` | 하루(후드 집업) | 접점, 굽힌 관절(두께 × 각), 꼭대기 방향, 큰 형체 그림자, 단차 그림자(높이 ÷ tan) |
| 2부 | `02_frills.html` | 시아(메이드복) | 프릴(개더 비율), 조임, 큰 선 먼저, 짝 장식(거리 × tan), 섞인 그림자 |
| 3부 | `03_sitting.html` | 모아(블레이저) | 관절마다 남는 천, 단추 고정 주름, 빳빳한 천, 퍼진 주름치마(둘레 ÷ 개수), 겹침 순서·깊이 지도 |
| 4부 | `04_light_dir.html` | 셋 모두 | 광원 방향, 아래 빛, 옆 빛(거리 × tan), 위에서 본 각도((1 + cos φ) ÷ 2), 노멀 지도로 다시 조명 |
| 5부 | `practice/index.html` | — | 실전 연습장: 접점 탐정 · 프릴 공방 · 조명실 · 숙제 책상 |

역할: 모델 하루·시아·모아 / 화가 주판봇·초파리 / 평가단 X1~X3 / 해설 박사.

부마다 끝에 **프롬프트로 직접 만들어 보기** 절이 있습니다. 실습 2개씩(A: 이 페이지 그림을 만든 요청문 → B: 원리 하나만 바꾸는 문장, 예상 결과·확인할 것), 내 요청문 조립 상자, 비교 그림과 점검표. 실습 내용은 `build/make_lab.py`, B 결과 그림 요청은 `docs/image_requests_make/`(`build/make_requests_make.py`). 참고 그림은 `assets/refs/`.

## 만들기·점검
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
그림 26장(표지 6 픽셀아트 + 본문 20 애니풍, Genspark)은 `assets/img/{키}.webp`에 있습니다. 표지는 480×270 격자를 4배로 키운 무손실 WebP입니다. 요청문은 `docs/image_requests/`.

## 출처
연습 구성은 다테 나오토 『デジタルツールで描く！服のシワと影の描き方』(マイナビ) 3장 실천편과 출판사 특전 PDF를 참고했습니다. 숫자 식은 원리를 보이려고 덧붙인 것입니다. AI 연결의 출처(포즈 추정, ControlNet, IC-Light, DDPM)는 각 페이지 바닥글에 있습니다.

캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.

---

<a id="en"></a>

# Character Drawing Lab Where Structure Comes First 02 · Practical part — Adding wrinkles and shadows yourself

This is a commentary series in which you add **contact points → wrinkles → shadows** yourself to unwrinkled line art. It carries the principles of the Basics ([Character Drawing Lab Where Structure Comes First](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) into real drawings.

- Site: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html (GitHub Pages, main root)
- Author: Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Language

This series is available in the original Korean and six translated editions.

- To choose: use the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in the browser.
- Automatic switching: on your first visit to a Korean page, if your browser language is a supported one, you are moved to that language edition. If you open a translated address, it opens as is.
- Add `?lang=en` (and so on) to the end of the address to open directly in that language.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Structure
| Part | Files | Model | Content |
|---|---|---|---|
| Contents | `index.html` | — | Reading order, the big picture, the common flow of steps, characters |
| Part 1 | `01_standing.html` | Haru (hooded jacket) | Contact points, bent joints (thickness × angle), top direction, large-form shadow, step shadow (height ÷ tan) |
| Part 2 | `02_frills.html` | Sia (maid outfit) | Frills (gather ratio), tightening, big lines first, paired decorations (distance × tan), mixed shadows |
| Part 3 | `03_sitting.html` | Moa (blazer) | Fabric left at each joint, button-fixed wrinkles, stiff fabric, flared skirt wrinkles (circumference ÷ count), overlap order and depth map |
| Part 4 | `04_light_dir.html` | All three models | Light direction, bottom light, side light (distance × tan), viewing angle from above ((1 + cos φ) ÷ 2), relighting with normal maps |
| Part 5 | `practice/index.html` | — | Practice Studio: Contact Detective · Frill Workshop · Light Room · Homework Desk |

Roles: models Haru, Sia, and Moa / painters AbaBot and the Fruit Fly Researcher / evaluators X1–X3 / commentary by the Doctor.

Each part ends with a section called **Make it yourself with prompts**: two exercises (A: the prompt that produced the picture on this page → B: a prompt that changes just one principle, with the expected result and what to check), a box for assembling your own prompt, comparison pictures, and a checklist. The exercise content lives in `build/make_lab.py`; the image requests for the B results are in `docs/image_requests_make/` (`build/make_requests_make.py`). Reference pictures are in `assets/refs/`.

## Making and checking
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
The 26 pictures (6 pixel-art cover images + 20 anime-style body images, made with Genspark) are in `assets/img/{key}.webp`. The cover images are lossless WebP enlarged 4× from a 480×270 grid. The requests are in `docs/image_requests/`.

## Sources
The structure of the exercises draws on Naoto Date's guide『デジタルツールで描く！服のシワと影の描き方』(Mynavi), Chapter 3 (practical part) and the publisher's bonus PDF. The numerical formulas were added to show the principles. The sources for the AI connections (pose estimation, ControlNet, IC-Light, DDPM) are in the footer of each page.

The character names, settings, and pictures may not be used without the permission of the copyright holder, Ahn Sangsun.

---

<a id="zh"></a>

# 结构先行 研究室 02 · 实践篇——亲手加入褶皱与阴影

这是一个研究室解说系列，在无褶皱的线稿中按**接点 → 褶皱 → 阴影**的顺序亲自加入。将基础篇（[先看结构的角色绘画研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)）的原理应用到实际画作中。

- 网站：https://adminmrobo.github.io/structure_first_drawing_lab_02/（GitHub Pages，main 根目录）
- 作者：安相善（(株)M-Robo 社长） · [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，会切换到该语言版本。直接打开翻译版地址时则原样打开。
- 在网址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 构成
| 部 | 文件 | 模特 | 内容 |
|---|---|---|---|
| 目录 | `index.html` | — | 阅读顺序、整体概览、共同流程、登场人物 |
| 第 1 部 | `01_standing.html` | 小哈鲁（连帽外套） | 接点、弯曲的关节（厚度 × 角度）、顶端方向、大形体阴影、层差阴影（高度 ÷ tan） |
| 第 2 部 | `02_frills.html` | 西娅（女仆装） | 荷叶边（收褶比例）、收紧、先画大线条、成对装饰（距离 × tan）、混合阴影 |
| 第 3 部 | `03_sitting.html` | 茉雅（西装外套） | 每个关节处残留的布料、纽扣固定的褶皱、挺括的布料、散开的褶裙（周长 ÷ 个数）、重叠顺序和深度图 |
| 第 4 部 | `04_light_dir.html` | 三位模特全部 | 光源方向、下方光、侧光（距离 × tan）、从上方看的角度（(1 + cos φ) ÷ 2）、用法线贴图重新打光 |
| 第 5 部 | `practice/index.html` | — | 实战练习室：接点侦探 · 荷叶边工坊 · 灯光室 · 作业桌 |

角色：模特小哈鲁·西娅·茉雅 / 画家算盘宝·果蝇研究员 / 评审团 X1~X3 / 讲解博士。

每部末尾都有**用提示词亲自制作**一节。包含 2 个练习（A：制作本页图片所用的提示词 → B：只改变一个原理的句子，附预期结果与检查要点）、组装自己提示词的方框、对比图与检查表。练习内容见 `build/make_lab.py`，B 结果图请求见 `docs/image_requests_make/`（`build/make_requests_make.py`）。参考图在 `assets/refs/`。

## 制作与检查
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
图片共 26 张（封面 6 张像素画 + 正文 20 张动画风，Genspark）位于 `assets/img/{键}.webp`。封面是将 480×270 网格放大 4 倍的无损 WebP。提示词在 `docs/image_requests/`。

## 出处
练习构成参考了 Date Naoto『デジタルツールで描く！服のシワと影の描き方』（Mynavi）第 3 章实践篇及出版社特典 PDF。数字算式是为展示原理而补充的。AI 联系的出处（姿态估计、ControlNet、IC-Light、DDPM）见各页脚注。

角色名称、设定与图片的著作权归作者安相善所有，未经许可不得使用。

---

<a id="ja"></a>

# 構造から描く研究室 02 · 実践編 — しわと影を直接入れてみる

しわのない線画に**接点 → しわ → 影**の順で直接入れていく研究室の解説シリーズです。基礎編（[構造から見るキャラクター描き方研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)）の原理を実際の絵に移します。

- サイト：https://adminmrobo.github.io/structure_first_drawing_lab_02/（GitHub Pages、main のルート）
- 文：アン・サンソン（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 言語

このシリーズは韓国語の原本と外国語版6つで読めます。

- 選び方：画面最上部のメニューにある🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であればその言語版に移動します。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 構成
| 部 | ファイル | モデル | 内容 |
|---|---|---|---|
| 目次 | `index.html` | — | 読む順序、全体像、共通して流れる順序、登場人物 |
| 1部 | `01_standing.html` | ハル（フーディー） | 接点、曲がった関節（厚さ × 角度）、頂点の向き、大きな形の影、段差の影（高さ ÷ tan） |
| 2部 | `02_frills.html` | シア（メイド服） | フリル（ギャザー比率）、締め付け、大きな線を先に、対の飾り（距離 × tan）、混ざった影 |
| 3部 | `03_sitting.html` | モア（ブレザー） | 関節ごとに残る布、ボタン留めのしわ、張りのある布、広がったしわのスカート（周囲 ÷ 本数）、重なりの順序・深さの地図 |
| 4部 | `04_light_dir.html` | 三人とも | 光の方向、下からの光、横からの光（距離 × tan）、上から見た角度((1 + cos φ) ÷ 2)、法線マップでの再照明 |
| 5部 | `practice/index.html` | — | 実践練習場：接点探偵 · フリル工房 · 照明室 · 宿題机 |

役割：モデル ハル・シア・モア / 画家 アバボット・ショウジョウバエ / 評価団 X1〜X3 / 解説 博士。

各部の末尾には**プロンプトで自分で作ってみる**の節があります。実習は2つずつ（A：このページの絵を作った依頼文 → B：原理を1つだけ変える文、予想される結果と確認すること）、自分の依頼文を組み立てる箱、比較の絵とチェックリストです。実習の内容は `build/make_lab.py`、B の結果画像の依頼は `docs/image_requests_make/`（`build/make_requests_make.py`）。参考画像は `assets/refs/`。

## 作成・点検
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
絵26枚（表紙6枚のピクセルアート＋本文20枚のアニメ風、Genspark）は `assets/img/{キー}.webp` にあります。表紙は480×270の格子を4倍に拡大した可逆WebPです。依頼文は `docs/image_requests/`。

## 出典
練習の構成はダテ・ナオト『デジタルツールで描く！服のシワと影の描き方』（マイナビ）第3章の実践編と出版社の特典PDFを参考にしました。数式は原理を示すために付け加えたものです。AIとのつながりの出典（ポーズ推定、ControlNet、IC-Light、DDPM）は各ページのフッターにあります。

キャラクターの名前・設定・絵は、著作権者アン・サンソンの許可なく使用することはできません。

---

<a id="uz"></a>

# Tuzilmani avval chizish studiyasi 02 · amaliy qism — burmalar va soyalarni oʻzingiz qoʻshib koʻring

Bu — tutashuv nuqtasiz chiziqqa **tutashuv → burma → soya** tartibida oʻzingiz qoʻyib koʻradigan laboratoriya tahlillar seriyasi. Asosiy kurs ([Tuzilma avval koʻrib chizish laboratoriyasi](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/))dagi tamoyillar haqiqiy rasmga koʻchiriladi.

- Sayt: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html (GitHub Pages, main ildizi)
- Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjimada koʻrilishi mumkin.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlash kvadrati yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi tarjimaga oʻtiladi. Tarjima manzili orqali kirsangiz, u oʻz holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tarjima fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Tarkib
| Boʻlim | Fayllar | Model | Mazmun |
|---|---|---|---|
| Mundarija | `index.html` | — | Oʻqish tartibi, umumiy manzara, barcha boʻlimlarda takrorlanadigan tartib, personajlar |
| 1-boʻlim | `01_standing.html` | Haru (kapyushonli kurtka) | Tutashuv nuqtalari, bukilgan boʻgʻim (qalinlik × burchak), yuqori yoʻnalish, katta shakl soyasi, pogʻonali soya (balandlik ÷ tan) |
| 2-boʻlim | `02_frills.html` | Sia (xizmatchi koʻylak) | Fril (yigʻma nisbati), tortilish, avval katta chiziqlar, juft bezak (masofa × tan), aralash soyalar |
| 3-boʻlim | `03_sitting.html` | Moa (blazer) | Har bir boʻgʻimda qolgan mato, tugma bilan mahkamlangan burmalar, qattiq mato, yoyilgan yubka burmalari (aylana ÷ soni), qatlam tartibi va chuqurlik xaritasi |
| 4-boʻlim | `04_light_dir.html` | Uch model birga | Yorugʻlik yoʻnalishi, pastki yorugʻlik, yon yorugʻlik (masofa × tan), yuqoridan koʻrinish burchagi ((1 + cos φ) ÷ 2), normal xarita bilan qayta yoritish |
| 5-boʻlim | `practice/index.html` | — | Amaliy mashq maydoni: tutashuv tergovchisi · fril ustaxonasi · yorugʻlik xonasi · uy vazifa stoli |

Rollar: modellar Haru, Sia, Moa / rassomlar AbaBot, Meva pashshasi tadqiqotchisi / baholovchilar X1–X3 / izohlovchi Doktor.

Har bir boʻlim oxirida **prompt bilan oʻzingiz yaratib koʻring** boʻlimi bor: ikkitadan amaliy mashq (A: bu sahifadagi rasmni yaratgan soʻrov → B: bitta tamoyilni oʻzgartiruvchi jumla, kutilayotgan natija va tekshiriladigan narsalar), oʻz soʻrovingizni yigʻish qutisi, taqqoslash rasmlari va tekshiruv varaqasi. Mashq mazmuni `build/make_lab.py`da, B natijasi uchun rasm soʻrovlari `docs/image_requests_make/`da (`build/make_requests_make.py`). Havolali rasmlar `assets/refs/`da.

## Yaratish va tekshirish
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 ta rasm (6 ta muqova piksel san’ati + 20 ta asosiy matn anime uslubida, Genspark) `assets/img/{kalit}.webp`da. Muqova 480×270 panjarasi 4 barobar kattalashtirilib yoʻqotishsiz WebP qilingan. Soʻrovlar `docs/image_requests/`da.

## Manba
Mashq tuzilishi Tate Naoto’ning «デジタルツールで描く！服のシワと影の描き方» (Mynavi) qoʻllanmasining 3-bobi amaliy qismi va nashriyot maxsus PDF’iga asoslangan. Son formulalari tamoyilni koʻrsatish uchun qoʻshilgan. AI bilan bogʻlanish manbalari (poza bahosi, ControlNet, IC-Light, DDPM) har bir sahifa pastki qismida.

Personajlar nomi, sozlamasi va rasmlari muallif Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Студия «Сначала структура» 02 · практическая часть — складки и тени своими руками

Это серия-разбор лаборатории: на чистом контуре вы сами вносите **точки контакта → складки → тени**. Принципы базовой части ([Лаборатория «Рисование персонажа: сначала структура»](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) переносятся здесь на реальный рисунок.

- Сайт: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html (GitHub Pages, корень ветки main)
- Автор: Ан Сансон (генеральный директор M-Robo) · [О авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Язык

Эта серия доступна на корейском языке (оригинал) и ещё на шести языках.

- Выбор: кнопка 🌐 в верхнем меню или 🌐-баннер в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на этом языке. Адреса переводов открываются сразу.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Состав
| Часть | Файлы | Модель | Содержание |
|---|---|---|---|
| Оглавление | `index.html` | — | Порядок чтения, общая картина, общий ход, действующие лица |
| Часть 1 | `01_standing.html` | Хару (куртка с капюшоном) | Точки контакта, согнутые суставы (толщина × угол), направление макушки, тень крупной формы, тень от перепада (высота ÷ tan) |
| Часть 2 | `02_frills.html` | Сия (платье горничной) | Рюши (коэффициент сборки), стяжка, крупная линия первой, парные украшения (расстояние × tan), смешанные тени |
| Часть 3 | `03_sitting.html` | Моа (блейзер) | Лишняя ткань в каждом суставе, складки у пуговиц, жёсткая ткань, расклешённая юбка (окружность ÷ количество), порядок наложения и карта глубины |
| Часть 4 | `04_light_dir.html` | Все три модели | Направление света, свет снизу, свет сбоку (расстояние × tan), угол сверху ((1 + cos φ) ÷ 2), пересветка по карте нормалей |
| Часть 5 | `practice/index.html` | — | Практический полигон: детектив точек · мастерская рюш · световая комната · домашний стол |

Роли: модели Хару, Сия, Моа / художники АбаБот, Исследователь-дрозофила / жюри X1–X3 / комментарии Доктор.

В конце каждой части есть раздел **«Создать по промпту»**. Два практических задания (A: промпт, которым создана картинка этой страницы → B: фраза, меняющая один принцип, с ожидаемым результатом и тем, что проверить), коробка для сборки своего промпта, сравнительные картинки и контрольный список. Содержание заданий — в `build/make_lab.py`, запросы на картинки B — в `docs/image_requests_make/` (`build/make_requests_make.py`). Референсы — в `assets/refs/`.

## Создание и проверка
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 картинок (6 пиксель-арт для обложки + 20 в аниме-стиле для текста, Genspark) лежат в `assets/img/{ключ}.webp`. Обложка — сетка 480×270, увеличенная в 4 раза, в формате WebP без потерь. Запросы — в `docs/image_requests/`.

## Источник
Структура упражнений основана на 3-й главе практического пособия Дате Наото «デジタルツールで描く！服のシワと影の描き方» (Mynavi) и приложении-PDF от издательства. Числовые формулы добавлены для наглядности принципа. Источники по связи с ИИ (оценка позы, ControlNet, IC-Light, DDPM) — в подвале каждой страницы.

Имена персонажей, сеттинг и иллюстрации принадлежат автору Ан Сансону; без его разрешения использовать нельзя.

---

<a id="vi"></a>

# Vẽ cấu trúc trước · Phòng thí nghiệm 02 · Phần thực hành — Thử tự thêm nếp gấp và bóng

Đây là loạt bài giải thích từ phòng nghiên cứu, hướng dẫn đưa **điểm tiếp xúc → nếp → bóng** vào tranh phác thảo không nếp. Nó áp dụng nguyên lý của phần cơ bản ([Phòng nghiên cứu vẽ nhân vật nhìn cấu trúc trước](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) vào tranh thực tế.

- Trang: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html (GitHub Pages, thư mục gốc main)
- Tác giả: Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc
| Phần | Tệp | Mô hình | Nội dung |
|---|---|---|---|
| Nội dung | `index.html` | — | Thứ tự đọc, bức tranh tổng thể, thứ tự chung, nhân vật |
| Phần 1 | `01_standing.html` | Haru (áo khoác có mũ) | Điểm tiếp xúc, khớp gấp (độ dày × góc), hướng đỉnh, bóng hình khối lớn, bóng bậc thang (chiều cao ÷ tan) |
| Phần 2 | `02_frills.html` | Sia (váy hầu gái) | Diềm xếp (tỷ lệ gấp nếp), thắt, nét lớn trước, trang trí đối xứng (khoảng cách × tan), bóng lẫn lộn |
| Phần 3 | `03_sitting.html` | Moa (blazer) | Vải thừa ở mỗi khớp, nếp cố định ở cúc, vải cứng, váy xếp li tỏa ra (chu vi ÷ số lượng), thứ tự chồng lớp và bản đồ độ sâu |
| Phần 4 | `04_light_dir.html` | Cả ba người mẫu | Hướng ánh sáng, ánh sáng từ dưới, ánh sáng bên (khoảng cách × tan), góc nhìn từ trên xuống ((1 + cos φ) ÷ 2), chiếu lại bằng bản đồ pháp tuyến |
| Phần 5 | `practice/index.html` | — | Phòng thực hành: Thám tử điểm tiếp xúc · Xưởng diềm xếp · Phòng ánh sáng · Bàn bài tập |

Vai trò: người mẫu Haru, Sia, Moa / họa sĩ AbaBot, Ruồi giấm / hội đồng X1–X3 / giải thích Tiến sĩ.

Mỗi phần kết thúc bằng mục **Tự tạo bằng prompt**: hai bài thực hành (A: yêu cầu đã tạo tranh trên trang này → B: câu chỉ đổi một nguyên lý, kết quả dự kiến và điều cần kiểm tra), hộp ghép yêu cầu của riêng bạn, tranh so sánh và bảng kiểm tra. Nội dung thực hành nằm trong `build/make_lab.py`, yêu cầu vẽ tranh kết quả B nằm trong `docs/image_requests_make/` (`build/make_requests_make.py`). Tranh tham khảo nằm trong `assets/refs/`.

## Tạo và kiểm tra
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 tranh (6 pixel art bìa + 20 tranh anime trong bài, Genspark) nằm trong `assets/img/{khóa}.webp`. Tranh bìa là WebP không mất dữ liệu, phóng to lưới 480×270 gấp 4 lần. Yêu cầu tạo tranh nằm trong `docs/image_requests/`.

## Nguồn
Cấu trúc bài tập tham khảo chương 3 (phần thực hành) của sách hướng dẫn của Tate Naoto『デジタルツールで描く！服のシワと影の描き方』(Mynavi) và PDF đặc biệt của nhà xuất bản. Các công thức số được thêm vào để minh họa nguyên lý. Nguồn của phần liên hệ AI (ước lượng tư thế, ControlNet, IC-Light, DDPM) nằm ở chân trang của mỗi trang.

Tên, thiết lập và tranh của nhân vật thuộc quyền của tác giả Ahn Sangsun; không được sử dụng khi chưa có sự cho phép.

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Character Drawing Lab Where Structure Comes First 02 · Practical part — Adding wrinkles and shadows yourself

This is a commentary series in which you add **contact points → wrinkles → shadows** yourself to unwrinkled line art. It carries the principles of the Basics ([Character Drawing Lab Where Structure Comes First](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) into real drawings.

- Site: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html (GitHub Pages, main root)
- Author: Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Language

This series is available in the original Korean and six translated editions.

- To choose: use the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in the browser.
- Automatic switching: on your first visit to a Korean page, if your browser language is a supported one, you are moved to that language edition. If you open a translated address, it opens as is.
- Add `?lang=en` (and so on) to the end of the address to open directly in that language.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Structure
| Part | Files | Model | Content |
|---|---|---|---|
| Contents | `index.html` | — | Reading order, the big picture, the common flow of steps, characters |
| Part 1 | `01_standing.html` | Haru (hooded jacket) | Contact points, bent joints (thickness × angle), top direction, large-form shadow, step shadow (height ÷ tan) |
| Part 2 | `02_frills.html` | Sia (maid outfit) | Frills (gather ratio), tightening, big lines first, paired decorations (distance × tan), mixed shadows |
| Part 3 | `03_sitting.html` | Moa (blazer) | Fabric left at each joint, button-fixed wrinkles, stiff fabric, flared skirt wrinkles (circumference ÷ count), overlap order and depth map |
| Part 4 | `04_light_dir.html` | All three models | Light direction, bottom light, side light (distance × tan), viewing angle from above ((1 + cos φ) ÷ 2), relighting with normal maps |
| Part 5 | `practice/index.html` | — | Practice Studio: Contact Detective · Frill Workshop · Light Room · Homework Desk |

Roles: models Haru, Sia, and Moa / painters AbaBot and the Fruit Fly Researcher / evaluators X1–X3 / commentary by the Doctor.

Each part ends with a section called **Make it yourself with prompts**: two exercises (A: the prompt that produced the picture on this page → B: a prompt that changes just one principle, with the expected result and what to check), a box for assembling your own prompt, comparison pictures, and a checklist. The exercise content lives in `build/make_lab.py`; the image requests for the B results are in `docs/image_requests_make/` (`build/make_requests_make.py`). Reference pictures are in `assets/refs/`.

## Making and checking
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
The 26 pictures (6 pixel-art cover images + 20 anime-style body images, made with Genspark) are in `assets/img/{key}.webp`. The cover images are lossless WebP enlarged 4× from a 480×270 grid. The requests are in `docs/image_requests/`.

## Sources
The structure of the exercises draws on Naoto Date's guide『デジタルツールで描く！服のシワと影の描き方』(Mynavi), Chapter 3 (practical part) and the publisher's bonus PDF. The numerical formulas were added to show the principles. The sources for the AI connections (pose estimation, ControlNet, IC-Light, DDPM) are in the footer of each page.

The character names, settings, and pictures may not be used without the permission of the copyright holder, Ahn Sangsun.

---

<a id="en"></a>

# Character Drawing Lab Where Structure Comes First 02 · Practical part — Adding wrinkles and shadows yourself

This is a commentary series in which you add **contact points → wrinkles → shadows** yourself to unwrinkled line art. It carries the principles of the Basics ([Character Drawing Lab Where Structure Comes First](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) into real drawings.

- Site: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html (GitHub Pages, main root)
- Author: Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Language

This series is available in the original Korean and six translated editions.

- To choose: use the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in the browser.
- Automatic switching: on your first visit to a Korean page, if your browser language is a supported one, you are moved to that language edition. If you open a translated address, it opens as is.
- Add `?lang=en` (and so on) to the end of the address to open directly in that language.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Structure
| Part | Files | Model | Content |
|---|---|---|---|
| Contents | `index.html` | — | Reading order, the big picture, the common flow of steps, characters |
| Part 1 | `01_standing.html` | Haru (hooded jacket) | Contact points, bent joints (thickness × angle), top direction, large-form shadow, step shadow (height ÷ tan) |
| Part 2 | `02_frills.html` | Sia (maid outfit) | Frills (gather ratio), tightening, big lines first, paired decorations (distance × tan), mixed shadows |
| Part 3 | `03_sitting.html` | Moa (blazer) | Fabric left at each joint, button-fixed wrinkles, stiff fabric, flared skirt wrinkles (circumference ÷ count), overlap order and depth map |
| Part 4 | `04_light_dir.html` | All three models | Light direction, bottom light, side light (distance × tan), viewing angle from above ((1 + cos φ) ÷ 2), relighting with normal maps |
| Part 5 | `practice/index.html` | — | Practice Studio: Contact Detective · Frill Workshop · Light Room · Homework Desk |

Roles: models Haru, Sia, and Moa / painters AbaBot and the Fruit Fly Researcher / evaluators X1–X3 / commentary by the Doctor.

Each part ends with a section called **Make it yourself with prompts**: two exercises (A: the prompt that produced the picture on this page → B: a prompt that changes just one principle, with the expected result and what to check), a box for assembling your own prompt, comparison pictures, and a checklist. The exercise content lives in `build/make_lab.py`; the image requests for the B results are in `docs/image_requests_make/` (`build/make_requests_make.py`). Reference pictures are in `assets/refs/`.

## Making and checking
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
The 26 pictures (6 pixel-art cover images + 20 anime-style body images, made with Genspark) are in `assets/img/{key}.webp`. The cover images are lossless WebP enlarged 4× from a 480×270 grid. The requests are in `docs/image_requests/`.

## Sources
The structure of the exercises draws on Naoto Date's guide『デジタルツールで描く！服のシワと影の描き方』(Mynavi), Chapter 3 (practical part) and the publisher's bonus PDF. The numerical formulas were added to show the principles. The sources for the AI connections (pose estimation, ControlNet, IC-Light, DDPM) are in the footer of each page.

The character names, settings, and pictures may not be used without the permission of the copyright holder, Ahn Sangsun.

---

<a id="zh"></a>

# 结构先行 研究室 02 · 实践篇——亲手加入褶皱与阴影

这是一个研究室解说系列，在无褶皱的线稿中按**接点 → 褶皱 → 阴影**的顺序亲自加入。将基础篇（[先看结构的角色绘画研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)）的原理应用到实际画作中。

- 网站：https://adminmrobo.github.io/structure_first_drawing_lab_02/（GitHub Pages，main 根目录）
- 作者：安相善（(株)M-Robo 社长） · [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，会切换到该语言版本。直接打开翻译版地址时则原样打开。
- 在网址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 构成
| 部 | 文件 | 模特 | 内容 |
|---|---|---|---|
| 目录 | `index.html` | — | 阅读顺序、整体概览、共同流程、登场人物 |
| 第 1 部 | `01_standing.html` | 小哈鲁（连帽外套） | 接点、弯曲的关节（厚度 × 角度）、顶端方向、大形体阴影、层差阴影（高度 ÷ tan） |
| 第 2 部 | `02_frills.html` | 西娅（女仆装） | 荷叶边（收褶比例）、收紧、先画大线条、成对装饰（距离 × tan）、混合阴影 |
| 第 3 部 | `03_sitting.html` | 茉雅（西装外套） | 每个关节处残留的布料、纽扣固定的褶皱、挺括的布料、散开的褶裙（周长 ÷ 个数）、重叠顺序和深度图 |
| 第 4 部 | `04_light_dir.html` | 三位模特全部 | 光源方向、下方光、侧光（距离 × tan）、从上方看的角度（(1 + cos φ) ÷ 2）、用法线贴图重新打光 |
| 第 5 部 | `practice/index.html` | — | 实战练习室：接点侦探 · 荷叶边工坊 · 灯光室 · 作业桌 |

角色：模特小哈鲁·西娅·茉雅 / 画家算盘宝·果蝇研究员 / 评审团 X1~X3 / 讲解博士。

每部末尾都有**用提示词亲自制作**一节。包含 2 个练习（A：制作本页图片所用的提示词 → B：只改变一个原理的句子，附预期结果与检查要点）、组装自己提示词的方框、对比图与检查表。练习内容见 `build/make_lab.py`，B 结果图请求见 `docs/image_requests_make/`（`build/make_requests_make.py`）。参考图在 `assets/refs/`。

## 制作与检查
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
图片共 26 张（封面 6 张像素画 + 正文 20 张动画风，Genspark）位于 `assets/img/{键}.webp`。封面是将 480×270 网格放大 4 倍的无损 WebP。提示词在 `docs/image_requests/`。

## 出处
练习构成参考了 Date Naoto『デジタルツールで描く！服のシワと影の描き方』（Mynavi）第 3 章实践篇及出版社特典 PDF。数字算式是为展示原理而补充的。AI 联系的出处（姿态估计、ControlNet、IC-Light、DDPM）见各页脚注。

角色名称、设定与图片的著作权归作者安相善所有，未经许可不得使用。

---

<a id="ja"></a>

# 構造から描く研究室 02 · 実践編 — しわと影を直接入れてみる

しわのない線画に**接点 → しわ → 影**の順で直接入れていく研究室の解説シリーズです。基礎編（[構造から見るキャラクター描き方研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)）の原理を実際の絵に移します。

- サイト：https://adminmrobo.github.io/structure_first_drawing_lab_02/（GitHub Pages、main のルート）
- 文：アン・サンソン（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 言語

このシリーズは韓国語の原本と外国語版6つで読めます。

- 選び方：画面最上部のメニューにある🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であればその言語版に移動します。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 構成
| 部 | ファイル | モデル | 内容 |
|---|---|---|---|
| 目次 | `index.html` | — | 読む順序、全体像、共通して流れる順序、登場人物 |
| 1部 | `01_standing.html` | ハル（フーディー） | 接点、曲がった関節（厚さ × 角度）、頂点の向き、大きな形の影、段差の影（高さ ÷ tan） |
| 2部 | `02_frills.html` | シア（メイド服） | フリル（ギャザー比率）、締め付け、大きな線を先に、対の飾り（距離 × tan）、混ざった影 |
| 3部 | `03_sitting.html` | モア（ブレザー） | 関節ごとに残る布、ボタン留めのしわ、張りのある布、広がったしわのスカート（周囲 ÷ 本数）、重なりの順序・深さの地図 |
| 4部 | `04_light_dir.html` | 三人とも | 光の方向、下からの光、横からの光（距離 × tan）、上から見た角度((1 + cos φ) ÷ 2)、法線マップでの再照明 |
| 5部 | `practice/index.html` | — | 実践練習場：接点探偵 · フリル工房 · 照明室 · 宿題机 |

役割：モデル ハル・シア・モア / 画家 アバボット・ショウジョウバエ / 評価団 X1〜X3 / 解説 博士。

各部の末尾には**プロンプトで自分で作ってみる**の節があります。実習は2つずつ（A：このページの絵を作った依頼文 → B：原理を1つだけ変える文、予想される結果と確認すること）、自分の依頼文を組み立てる箱、比較の絵とチェックリストです。実習の内容は `build/make_lab.py`、B の結果画像の依頼は `docs/image_requests_make/`（`build/make_requests_make.py`）。参考画像は `assets/refs/`。

## 作成・点検
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
絵26枚（表紙6枚のピクセルアート＋本文20枚のアニメ風、Genspark）は `assets/img/{キー}.webp` にあります。表紙は480×270の格子を4倍に拡大した可逆WebPです。依頼文は `docs/image_requests/`。

## 出典
練習の構成はダテ・ナオト『デジタルツールで描く！服のシワと影の描き方』（マイナビ）第3章の実践編と出版社の特典PDFを参考にしました。数式は原理を示すために付け加えたものです。AIとのつながりの出典（ポーズ推定、ControlNet、IC-Light、DDPM）は各ページのフッターにあります。

キャラクターの名前・設定・絵は、著作権者アン・サンソンの許可なく使用することはできません。

---

<a id="uz"></a>

# Tuzilmani avval chizish studiyasi 02 · amaliy qism — burmalar va soyalarni oʻzingiz qoʻshib koʻring

Bu — tutashuv nuqtasiz chiziqqa **tutashuv → burma → soya** tartibida oʻzingiz qoʻyib koʻradigan laboratoriya tahlillar seriyasi. Asosiy kurs ([Tuzilma avval koʻrib chizish laboratoriyasi](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/))dagi tamoyillar haqiqiy rasmga koʻchiriladi.

- Sayt: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html (GitHub Pages, main ildizi)
- Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjimada koʻrilishi mumkin.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlash kvadrati yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi tarjimaga oʻtiladi. Tarjima manzili orqali kirsangiz, u oʻz holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tarjima fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Tarkib
| Boʻlim | Fayllar | Model | Mazmun |
|---|---|---|---|
| Mundarija | `index.html` | — | Oʻqish tartibi, umumiy manzara, barcha boʻlimlarda takrorlanadigan tartib, personajlar |
| 1-boʻlim | `01_standing.html` | Haru (kapyushonli kurtka) | Tutashuv nuqtalari, bukilgan boʻgʻim (qalinlik × burchak), yuqori yoʻnalish, katta shakl soyasi, pogʻonali soya (balandlik ÷ tan) |
| 2-boʻlim | `02_frills.html` | Sia (xizmatchi koʻylak) | Fril (yigʻma nisbati), tortilish, avval katta chiziqlar, juft bezak (masofa × tan), aralash soyalar |
| 3-boʻlim | `03_sitting.html` | Moa (blazer) | Har bir boʻgʻimda qolgan mato, tugma bilan mahkamlangan burmalar, qattiq mato, yoyilgan yubka burmalari (aylana ÷ soni), qatlam tartibi va chuqurlik xaritasi |
| 4-boʻlim | `04_light_dir.html` | Uch model birga | Yorugʻlik yoʻnalishi, pastki yorugʻlik, yon yorugʻlik (masofa × tan), yuqoridan koʻrinish burchagi ((1 + cos φ) ÷ 2), normal xarita bilan qayta yoritish |
| 5-boʻlim | `practice/index.html` | — | Amaliy mashq maydoni: tutashuv tergovchisi · fril ustaxonasi · yorugʻlik xonasi · uy vazifa stoli |

Rollar: modellar Haru, Sia, Moa / rassomlar AbaBot, Meva pashshasi tadqiqotchisi / baholovchilar X1–X3 / izohlovchi Doktor.

Har bir boʻlim oxirida **prompt bilan oʻzingiz yaratib koʻring** boʻlimi bor: ikkitadan amaliy mashq (A: bu sahifadagi rasmni yaratgan soʻrov → B: bitta tamoyilni oʻzgartiruvchi jumla, kutilayotgan natija va tekshiriladigan narsalar), oʻz soʻrovingizni yigʻish qutisi, taqqoslash rasmlari va tekshiruv varaqasi. Mashq mazmuni `build/make_lab.py`da, B natijasi uchun rasm soʻrovlari `docs/image_requests_make/`da (`build/make_requests_make.py`). Havolali rasmlar `assets/refs/`da.

## Yaratish va tekshirish
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 ta rasm (6 ta muqova piksel san’ati + 20 ta asosiy matn anime uslubida, Genspark) `assets/img/{kalit}.webp`da. Muqova 480×270 panjarasi 4 barobar kattalashtirilib yoʻqotishsiz WebP qilingan. Soʻrovlar `docs/image_requests/`da.

## Manba
Mashq tuzilishi Tate Naoto’ning «デジタルツールで描く！服のシワと影の描き方» (Mynavi) qoʻllanmasining 3-bobi amaliy qismi va nashriyot maxsus PDF’iga asoslangan. Son formulalari tamoyilni koʻrsatish uchun qoʻshilgan. AI bilan bogʻlanish manbalari (poza bahosi, ControlNet, IC-Light, DDPM) har bir sahifa pastki qismida.

Personajlar nomi, sozlamasi va rasmlari muallif Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Студия «Сначала структура» 02 · практическая часть — складки и тени своими руками

Это серия-разбор лаборатории: на чистом контуре вы сами вносите **точки контакта → складки → тени**. Принципы базовой части ([Лаборатория «Рисование персонажа: сначала структура»](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) переносятся здесь на реальный рисунок.

- Сайт: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html (GitHub Pages, корень ветки main)
- Автор: Ан Сансон (генеральный директор M-Robo) · [О авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Язык

Эта серия доступна на корейском языке (оригинал) и ещё на шести языках.

- Выбор: кнопка 🌐 в верхнем меню или 🌐-баннер в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на этом языке. Адреса переводов открываются сразу.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Состав
| Часть | Файлы | Модель | Содержание |
|---|---|---|---|
| Оглавление | `index.html` | — | Порядок чтения, общая картина, общий ход, действующие лица |
| Часть 1 | `01_standing.html` | Хару (куртка с капюшоном) | Точки контакта, согнутые суставы (толщина × угол), направление макушки, тень крупной формы, тень от перепада (высота ÷ tan) |
| Часть 2 | `02_frills.html` | Сия (платье горничной) | Рюши (коэффициент сборки), стяжка, крупная линия первой, парные украшения (расстояние × tan), смешанные тени |
| Часть 3 | `03_sitting.html` | Моа (блейзер) | Лишняя ткань в каждом суставе, складки у пуговиц, жёсткая ткань, расклешённая юбка (окружность ÷ количество), порядок наложения и карта глубины |
| Часть 4 | `04_light_dir.html` | Все три модели | Направление света, свет снизу, свет сбоку (расстояние × tan), угол сверху ((1 + cos φ) ÷ 2), пересветка по карте нормалей |
| Часть 5 | `practice/index.html` | — | Практический полигон: детектив точек · мастерская рюш · световая комната · домашний стол |

Роли: модели Хару, Сия, Моа / художники АбаБот, Исследователь-дрозофила / жюри X1–X3 / комментарии Доктор.

В конце каждой части есть раздел **«Создать по промпту»**. Два практических задания (A: промпт, которым создана картинка этой страницы → B: фраза, меняющая один принцип, с ожидаемым результатом и тем, что проверить), коробка для сборки своего промпта, сравнительные картинки и контрольный список. Содержание заданий — в `build/make_lab.py`, запросы на картинки B — в `docs/image_requests_make/` (`build/make_requests_make.py`). Референсы — в `assets/refs/`.

## Создание и проверка
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 картинок (6 пиксель-арт для обложки + 20 в аниме-стиле для текста, Genspark) лежат в `assets/img/{ключ}.webp`. Обложка — сетка 480×270, увеличенная в 4 раза, в формате WebP без потерь. Запросы — в `docs/image_requests/`.

## Источник
Структура упражнений основана на 3-й главе практического пособия Дате Наото «デジタルツールで描く！服のシワと影の描き方» (Mynavi) и приложении-PDF от издательства. Числовые формулы добавлены для наглядности принципа. Источники по связи с ИИ (оценка позы, ControlNet, IC-Light, DDPM) — в подвале каждой страницы.

Имена персонажей, сеттинг и иллюстрации принадлежат автору Ан Сансону; без его разрешения использовать нельзя.

---

<a id="vi"></a>

# Vẽ cấu trúc trước · Phòng thí nghiệm 02 · Phần thực hành — Thử tự thêm nếp gấp và bóng

Đây là loạt bài giải thích từ phòng nghiên cứu, hướng dẫn đưa **điểm tiếp xúc → nếp → bóng** vào tranh phác thảo không nếp. Nó áp dụng nguyên lý của phần cơ bản ([Phòng nghiên cứu vẽ nhân vật nhìn cấu trúc trước](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) vào tranh thực tế.

- Trang: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html (GitHub Pages, thư mục gốc main)
- Tác giả: Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc
| Phần | Tệp | Mô hình | Nội dung |
|---|---|---|---|
| Nội dung | `index.html` | — | Thứ tự đọc, bức tranh tổng thể, thứ tự chung, nhân vật |
| Phần 1 | `01_standing.html` | Haru (áo khoác có mũ) | Điểm tiếp xúc, khớp gấp (độ dày × góc), hướng đỉnh, bóng hình khối lớn, bóng bậc thang (chiều cao ÷ tan) |
| Phần 2 | `02_frills.html` | Sia (váy hầu gái) | Diềm xếp (tỷ lệ gấp nếp), thắt, nét lớn trước, trang trí đối xứng (khoảng cách × tan), bóng lẫn lộn |
| Phần 3 | `03_sitting.html` | Moa (blazer) | Vải thừa ở mỗi khớp, nếp cố định ở cúc, vải cứng, váy xếp li tỏa ra (chu vi ÷ số lượng), thứ tự chồng lớp và bản đồ độ sâu |
| Phần 4 | `04_light_dir.html` | Cả ba người mẫu | Hướng ánh sáng, ánh sáng từ dưới, ánh sáng bên (khoảng cách × tan), góc nhìn từ trên xuống ((1 + cos φ) ÷ 2), chiếu lại bằng bản đồ pháp tuyến |
| Phần 5 | `practice/index.html` | — | Phòng thực hành: Thám tử điểm tiếp xúc · Xưởng diềm xếp · Phòng ánh sáng · Bàn bài tập |

Vai trò: người mẫu Haru, Sia, Moa / họa sĩ AbaBot, Ruồi giấm / hội đồng X1–X3 / giải thích Tiến sĩ.

Mỗi phần kết thúc bằng mục **Tự tạo bằng prompt**: hai bài thực hành (A: yêu cầu đã tạo tranh trên trang này → B: câu chỉ đổi một nguyên lý, kết quả dự kiến và điều cần kiểm tra), hộp ghép yêu cầu của riêng bạn, tranh so sánh và bảng kiểm tra. Nội dung thực hành nằm trong `build/make_lab.py`, yêu cầu vẽ tranh kết quả B nằm trong `docs/image_requests_make/` (`build/make_requests_make.py`). Tranh tham khảo nằm trong `assets/refs/`.

## Tạo và kiểm tra
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 tranh (6 pixel art bìa + 20 tranh anime trong bài, Genspark) nằm trong `assets/img/{khóa}.webp`. Tranh bìa là WebP không mất dữ liệu, phóng to lưới 480×270 gấp 4 lần. Yêu cầu tạo tranh nằm trong `docs/image_requests/`.

## Nguồn
Cấu trúc bài tập tham khảo chương 3 (phần thực hành) của sách hướng dẫn của Tate Naoto『デジタルツールで描く！服のシワと影の描き方』(Mynavi) và PDF đặc biệt của nhà xuất bản. Các công thức số được thêm vào để minh họa nguyên lý. Nguồn của phần liên hệ AI (ước lượng tư thế, ControlNet, IC-Light, DDPM) nằm ở chân trang của mỗi trang.

Tên, thiết lập và tranh của nhân vật thuộc quyền của tác giả Ahn Sangsun; không được sử dụng khi chưa có sự cho phép.

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 结构先行 研究室 02 · 实践篇——亲手加入褶皱与阴影

这是一个研究室解说系列，在无褶皱的线稿中按**接点 → 褶皱 → 阴影**的顺序亲自加入。将基础篇（[先看结构的角色绘画研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)）的原理应用到实际画作中。

- 网站：https://adminmrobo.github.io/structure_first_drawing_lab_02/（GitHub Pages，main 根目录）
- 作者：安相善（(株)M-Robo 社长） · [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，会切换到该语言版本。直接打开翻译版地址时则原样打开。
- 在网址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 构成
| 部 | 文件 | 模特 | 内容 |
|---|---|---|---|
| 目录 | `index.html` | — | 阅读顺序、整体概览、共同流程、登场人物 |
| 第 1 部 | `01_standing.html` | 小哈鲁（连帽外套） | 接点、弯曲的关节（厚度 × 角度）、顶端方向、大形体阴影、层差阴影（高度 ÷ tan） |
| 第 2 部 | `02_frills.html` | 西娅（女仆装） | 荷叶边（收褶比例）、收紧、先画大线条、成对装饰（距离 × tan）、混合阴影 |
| 第 3 部 | `03_sitting.html` | 茉雅（西装外套） | 每个关节处残留的布料、纽扣固定的褶皱、挺括的布料、散开的褶裙（周长 ÷ 个数）、重叠顺序和深度图 |
| 第 4 部 | `04_light_dir.html` | 三位模特全部 | 光源方向、下方光、侧光（距离 × tan）、从上方看的角度（(1 + cos φ) ÷ 2）、用法线贴图重新打光 |
| 第 5 部 | `practice/index.html` | — | 实战练习室：接点侦探 · 荷叶边工坊 · 灯光室 · 作业桌 |

角色：模特小哈鲁·西娅·茉雅 / 画家算盘宝·果蝇研究员 / 评审团 X1~X3 / 讲解博士。

每部末尾都有**用提示词亲自制作**一节。包含 2 个练习（A：制作本页图片所用的提示词 → B：只改变一个原理的句子，附预期结果与检查要点）、组装自己提示词的方框、对比图与检查表。练习内容见 `build/make_lab.py`，B 结果图请求见 `docs/image_requests_make/`（`build/make_requests_make.py`）。参考图在 `assets/refs/`。

## 制作与检查
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
图片共 26 张（封面 6 张像素画 + 正文 20 张动画风，Genspark）位于 `assets/img/{键}.webp`。封面是将 480×270 网格放大 4 倍的无损 WebP。提示词在 `docs/image_requests/`。

## 出处
练习构成参考了 Date Naoto『デジタルツールで描く！服のシワと影の描き方』（Mynavi）第 3 章实践篇及出版社特典 PDF。数字算式是为展示原理而补充的。AI 联系的出处（姿态估计、ControlNet、IC-Light、DDPM）见各页脚注。

角色名称、设定与图片的著作权归作者安相善所有，未经许可不得使用。

---

<a id="en"></a>

# Character Drawing Lab Where Structure Comes First 02 · Practical part — Adding wrinkles and shadows yourself

This is a commentary series in which you add **contact points → wrinkles → shadows** yourself to unwrinkled line art. It carries the principles of the Basics ([Character Drawing Lab Where Structure Comes First](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) into real drawings.

- Site: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html (GitHub Pages, main root)
- Author: Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Language

This series is available in the original Korean and six translated editions.

- To choose: use the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in the browser.
- Automatic switching: on your first visit to a Korean page, if your browser language is a supported one, you are moved to that language edition. If you open a translated address, it opens as is.
- Add `?lang=en` (and so on) to the end of the address to open directly in that language.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Structure
| Part | Files | Model | Content |
|---|---|---|---|
| Contents | `index.html` | — | Reading order, the big picture, the common flow of steps, characters |
| Part 1 | `01_standing.html` | Haru (hooded jacket) | Contact points, bent joints (thickness × angle), top direction, large-form shadow, step shadow (height ÷ tan) |
| Part 2 | `02_frills.html` | Sia (maid outfit) | Frills (gather ratio), tightening, big lines first, paired decorations (distance × tan), mixed shadows |
| Part 3 | `03_sitting.html` | Moa (blazer) | Fabric left at each joint, button-fixed wrinkles, stiff fabric, flared skirt wrinkles (circumference ÷ count), overlap order and depth map |
| Part 4 | `04_light_dir.html` | All three models | Light direction, bottom light, side light (distance × tan), viewing angle from above ((1 + cos φ) ÷ 2), relighting with normal maps |
| Part 5 | `practice/index.html` | — | Practice Studio: Contact Detective · Frill Workshop · Light Room · Homework Desk |

Roles: models Haru, Sia, and Moa / painters AbaBot and the Fruit Fly Researcher / evaluators X1–X3 / commentary by the Doctor.

Each part ends with a section called **Make it yourself with prompts**: two exercises (A: the prompt that produced the picture on this page → B: a prompt that changes just one principle, with the expected result and what to check), a box for assembling your own prompt, comparison pictures, and a checklist. The exercise content lives in `build/make_lab.py`; the image requests for the B results are in `docs/image_requests_make/` (`build/make_requests_make.py`). Reference pictures are in `assets/refs/`.

## Making and checking
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
The 26 pictures (6 pixel-art cover images + 20 anime-style body images, made with Genspark) are in `assets/img/{key}.webp`. The cover images are lossless WebP enlarged 4× from a 480×270 grid. The requests are in `docs/image_requests/`.

## Sources
The structure of the exercises draws on Naoto Date's guide『デジタルツールで描く！服のシワと影の描き方』(Mynavi), Chapter 3 (practical part) and the publisher's bonus PDF. The numerical formulas were added to show the principles. The sources for the AI connections (pose estimation, ControlNet, IC-Light, DDPM) are in the footer of each page.

The character names, settings, and pictures may not be used without the permission of the copyright holder, Ahn Sangsun.

---

<a id="zh"></a>

# 结构先行 研究室 02 · 实践篇——亲手加入褶皱与阴影

这是一个研究室解说系列，在无褶皱的线稿中按**接点 → 褶皱 → 阴影**的顺序亲自加入。将基础篇（[先看结构的角色绘画研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)）的原理应用到实际画作中。

- 网站：https://adminmrobo.github.io/structure_first_drawing_lab_02/（GitHub Pages，main 根目录）
- 作者：安相善（(株)M-Robo 社长） · [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，会切换到该语言版本。直接打开翻译版地址时则原样打开。
- 在网址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 构成
| 部 | 文件 | 模特 | 内容 |
|---|---|---|---|
| 目录 | `index.html` | — | 阅读顺序、整体概览、共同流程、登场人物 |
| 第 1 部 | `01_standing.html` | 小哈鲁（连帽外套） | 接点、弯曲的关节（厚度 × 角度）、顶端方向、大形体阴影、层差阴影（高度 ÷ tan） |
| 第 2 部 | `02_frills.html` | 西娅（女仆装） | 荷叶边（收褶比例）、收紧、先画大线条、成对装饰（距离 × tan）、混合阴影 |
| 第 3 部 | `03_sitting.html` | 茉雅（西装外套） | 每个关节处残留的布料、纽扣固定的褶皱、挺括的布料、散开的褶裙（周长 ÷ 个数）、重叠顺序和深度图 |
| 第 4 部 | `04_light_dir.html` | 三位模特全部 | 光源方向、下方光、侧光（距离 × tan）、从上方看的角度（(1 + cos φ) ÷ 2）、用法线贴图重新打光 |
| 第 5 部 | `practice/index.html` | — | 实战练习室：接点侦探 · 荷叶边工坊 · 灯光室 · 作业桌 |

角色：模特小哈鲁·西娅·茉雅 / 画家算盘宝·果蝇研究员 / 评审团 X1~X3 / 讲解博士。

每部末尾都有**用提示词亲自制作**一节。包含 2 个练习（A：制作本页图片所用的提示词 → B：只改变一个原理的句子，附预期结果与检查要点）、组装自己提示词的方框、对比图与检查表。练习内容见 `build/make_lab.py`，B 结果图请求见 `docs/image_requests_make/`（`build/make_requests_make.py`）。参考图在 `assets/refs/`。

## 制作与检查
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
图片共 26 张（封面 6 张像素画 + 正文 20 张动画风，Genspark）位于 `assets/img/{键}.webp`。封面是将 480×270 网格放大 4 倍的无损 WebP。提示词在 `docs/image_requests/`。

## 出处
练习构成参考了 Date Naoto『デジタルツールで描く！服のシワと影の描き方』（Mynavi）第 3 章实践篇及出版社特典 PDF。数字算式是为展示原理而补充的。AI 联系的出处（姿态估计、ControlNet、IC-Light、DDPM）见各页脚注。

角色名称、设定与图片的著作权归作者安相善所有，未经许可不得使用。

---

<a id="ja"></a>

# 構造から描く研究室 02 · 実践編 — しわと影を直接入れてみる

しわのない線画に**接点 → しわ → 影**の順で直接入れていく研究室の解説シリーズです。基礎編（[構造から見るキャラクター描き方研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)）の原理を実際の絵に移します。

- サイト：https://adminmrobo.github.io/structure_first_drawing_lab_02/（GitHub Pages、main のルート）
- 文：アン・サンソン（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 言語

このシリーズは韓国語の原本と外国語版6つで読めます。

- 選び方：画面最上部のメニューにある🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であればその言語版に移動します。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 構成
| 部 | ファイル | モデル | 内容 |
|---|---|---|---|
| 目次 | `index.html` | — | 読む順序、全体像、共通して流れる順序、登場人物 |
| 1部 | `01_standing.html` | ハル（フーディー） | 接点、曲がった関節（厚さ × 角度）、頂点の向き、大きな形の影、段差の影（高さ ÷ tan） |
| 2部 | `02_frills.html` | シア（メイド服） | フリル（ギャザー比率）、締め付け、大きな線を先に、対の飾り（距離 × tan）、混ざった影 |
| 3部 | `03_sitting.html` | モア（ブレザー） | 関節ごとに残る布、ボタン留めのしわ、張りのある布、広がったしわのスカート（周囲 ÷ 本数）、重なりの順序・深さの地図 |
| 4部 | `04_light_dir.html` | 三人とも | 光の方向、下からの光、横からの光（距離 × tan）、上から見た角度((1 + cos φ) ÷ 2)、法線マップでの再照明 |
| 5部 | `practice/index.html` | — | 実践練習場：接点探偵 · フリル工房 · 照明室 · 宿題机 |

役割：モデル ハル・シア・モア / 画家 アバボット・ショウジョウバエ / 評価団 X1〜X3 / 解説 博士。

各部の末尾には**プロンプトで自分で作ってみる**の節があります。実習は2つずつ（A：このページの絵を作った依頼文 → B：原理を1つだけ変える文、予想される結果と確認すること）、自分の依頼文を組み立てる箱、比較の絵とチェックリストです。実習の内容は `build/make_lab.py`、B の結果画像の依頼は `docs/image_requests_make/`（`build/make_requests_make.py`）。参考画像は `assets/refs/`。

## 作成・点検
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
絵26枚（表紙6枚のピクセルアート＋本文20枚のアニメ風、Genspark）は `assets/img/{キー}.webp` にあります。表紙は480×270の格子を4倍に拡大した可逆WebPです。依頼文は `docs/image_requests/`。

## 出典
練習の構成はダテ・ナオト『デジタルツールで描く！服のシワと影の描き方』（マイナビ）第3章の実践編と出版社の特典PDFを参考にしました。数式は原理を示すために付け加えたものです。AIとのつながりの出典（ポーズ推定、ControlNet、IC-Light、DDPM）は各ページのフッターにあります。

キャラクターの名前・設定・絵は、著作権者アン・サンソンの許可なく使用することはできません。

---

<a id="uz"></a>

# Tuzilmani avval chizish studiyasi 02 · amaliy qism — burmalar va soyalarni oʻzingiz qoʻshib koʻring

Bu — tutashuv nuqtasiz chiziqqa **tutashuv → burma → soya** tartibida oʻzingiz qoʻyib koʻradigan laboratoriya tahlillar seriyasi. Asosiy kurs ([Tuzilma avval koʻrib chizish laboratoriyasi](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/))dagi tamoyillar haqiqiy rasmga koʻchiriladi.

- Sayt: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html (GitHub Pages, main ildizi)
- Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjimada koʻrilishi mumkin.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlash kvadrati yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi tarjimaga oʻtiladi. Tarjima manzili orqali kirsangiz, u oʻz holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tarjima fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Tarkib
| Boʻlim | Fayllar | Model | Mazmun |
|---|---|---|---|
| Mundarija | `index.html` | — | Oʻqish tartibi, umumiy manzara, barcha boʻlimlarda takrorlanadigan tartib, personajlar |
| 1-boʻlim | `01_standing.html` | Haru (kapyushonli kurtka) | Tutashuv nuqtalari, bukilgan boʻgʻim (qalinlik × burchak), yuqori yoʻnalish, katta shakl soyasi, pogʻonali soya (balandlik ÷ tan) |
| 2-boʻlim | `02_frills.html` | Sia (xizmatchi koʻylak) | Fril (yigʻma nisbati), tortilish, avval katta chiziqlar, juft bezak (masofa × tan), aralash soyalar |
| 3-boʻlim | `03_sitting.html` | Moa (blazer) | Har bir boʻgʻimda qolgan mato, tugma bilan mahkamlangan burmalar, qattiq mato, yoyilgan yubka burmalari (aylana ÷ soni), qatlam tartibi va chuqurlik xaritasi |
| 4-boʻlim | `04_light_dir.html` | Uch model birga | Yorugʻlik yoʻnalishi, pastki yorugʻlik, yon yorugʻlik (masofa × tan), yuqoridan koʻrinish burchagi ((1 + cos φ) ÷ 2), normal xarita bilan qayta yoritish |
| 5-boʻlim | `practice/index.html` | — | Amaliy mashq maydoni: tutashuv tergovchisi · fril ustaxonasi · yorugʻlik xonasi · uy vazifa stoli |

Rollar: modellar Haru, Sia, Moa / rassomlar AbaBot, Meva pashshasi tadqiqotchisi / baholovchilar X1–X3 / izohlovchi Doktor.

Har bir boʻlim oxirida **prompt bilan oʻzingiz yaratib koʻring** boʻlimi bor: ikkitadan amaliy mashq (A: bu sahifadagi rasmni yaratgan soʻrov → B: bitta tamoyilni oʻzgartiruvchi jumla, kutilayotgan natija va tekshiriladigan narsalar), oʻz soʻrovingizni yigʻish qutisi, taqqoslash rasmlari va tekshiruv varaqasi. Mashq mazmuni `build/make_lab.py`da, B natijasi uchun rasm soʻrovlari `docs/image_requests_make/`da (`build/make_requests_make.py`). Havolali rasmlar `assets/refs/`da.

## Yaratish va tekshirish
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 ta rasm (6 ta muqova piksel san’ati + 20 ta asosiy matn anime uslubida, Genspark) `assets/img/{kalit}.webp`da. Muqova 480×270 panjarasi 4 barobar kattalashtirilib yoʻqotishsiz WebP qilingan. Soʻrovlar `docs/image_requests/`da.

## Manba
Mashq tuzilishi Tate Naoto’ning «デジタルツールで描く！服のシワと影の描き方» (Mynavi) qoʻllanmasining 3-bobi amaliy qismi va nashriyot maxsus PDF’iga asoslangan. Son formulalari tamoyilni koʻrsatish uchun qoʻshilgan. AI bilan bogʻlanish manbalari (poza bahosi, ControlNet, IC-Light, DDPM) har bir sahifa pastki qismida.

Personajlar nomi, sozlamasi va rasmlari muallif Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Студия «Сначала структура» 02 · практическая часть — складки и тени своими руками

Это серия-разбор лаборатории: на чистом контуре вы сами вносите **точки контакта → складки → тени**. Принципы базовой части ([Лаборатория «Рисование персонажа: сначала структура»](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) переносятся здесь на реальный рисунок.

- Сайт: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html (GitHub Pages, корень ветки main)
- Автор: Ан Сансон (генеральный директор M-Robo) · [О авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Язык

Эта серия доступна на корейском языке (оригинал) и ещё на шести языках.

- Выбор: кнопка 🌐 в верхнем меню или 🌐-баннер в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на этом языке. Адреса переводов открываются сразу.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Состав
| Часть | Файлы | Модель | Содержание |
|---|---|---|---|
| Оглавление | `index.html` | — | Порядок чтения, общая картина, общий ход, действующие лица |
| Часть 1 | `01_standing.html` | Хару (куртка с капюшоном) | Точки контакта, согнутые суставы (толщина × угол), направление макушки, тень крупной формы, тень от перепада (высота ÷ tan) |
| Часть 2 | `02_frills.html` | Сия (платье горничной) | Рюши (коэффициент сборки), стяжка, крупная линия первой, парные украшения (расстояние × tan), смешанные тени |
| Часть 3 | `03_sitting.html` | Моа (блейзер) | Лишняя ткань в каждом суставе, складки у пуговиц, жёсткая ткань, расклешённая юбка (окружность ÷ количество), порядок наложения и карта глубины |
| Часть 4 | `04_light_dir.html` | Все три модели | Направление света, свет снизу, свет сбоку (расстояние × tan), угол сверху ((1 + cos φ) ÷ 2), пересветка по карте нормалей |
| Часть 5 | `practice/index.html` | — | Практический полигон: детектив точек · мастерская рюш · световая комната · домашний стол |

Роли: модели Хару, Сия, Моа / художники АбаБот, Исследователь-дрозофила / жюри X1–X3 / комментарии Доктор.

В конце каждой части есть раздел **«Создать по промпту»**. Два практических задания (A: промпт, которым создана картинка этой страницы → B: фраза, меняющая один принцип, с ожидаемым результатом и тем, что проверить), коробка для сборки своего промпта, сравнительные картинки и контрольный список. Содержание заданий — в `build/make_lab.py`, запросы на картинки B — в `docs/image_requests_make/` (`build/make_requests_make.py`). Референсы — в `assets/refs/`.

## Создание и проверка
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 картинок (6 пиксель-арт для обложки + 20 в аниме-стиле для текста, Genspark) лежат в `assets/img/{ключ}.webp`. Обложка — сетка 480×270, увеличенная в 4 раза, в формате WebP без потерь. Запросы — в `docs/image_requests/`.

## Источник
Структура упражнений основана на 3-й главе практического пособия Дате Наото «デジタルツールで描く！服のシワと影の描き方» (Mynavi) и приложении-PDF от издательства. Числовые формулы добавлены для наглядности принципа. Источники по связи с ИИ (оценка позы, ControlNet, IC-Light, DDPM) — в подвале каждой страницы.

Имена персонажей, сеттинг и иллюстрации принадлежат автору Ан Сансону; без его разрешения использовать нельзя.

---

<a id="vi"></a>

# Vẽ cấu trúc trước · Phòng thí nghiệm 02 · Phần thực hành — Thử tự thêm nếp gấp và bóng

Đây là loạt bài giải thích từ phòng nghiên cứu, hướng dẫn đưa **điểm tiếp xúc → nếp → bóng** vào tranh phác thảo không nếp. Nó áp dụng nguyên lý của phần cơ bản ([Phòng nghiên cứu vẽ nhân vật nhìn cấu trúc trước](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) vào tranh thực tế.

- Trang: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html (GitHub Pages, thư mục gốc main)
- Tác giả: Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc
| Phần | Tệp | Mô hình | Nội dung |
|---|---|---|---|
| Nội dung | `index.html` | — | Thứ tự đọc, bức tranh tổng thể, thứ tự chung, nhân vật |
| Phần 1 | `01_standing.html` | Haru (áo khoác có mũ) | Điểm tiếp xúc, khớp gấp (độ dày × góc), hướng đỉnh, bóng hình khối lớn, bóng bậc thang (chiều cao ÷ tan) |
| Phần 2 | `02_frills.html` | Sia (váy hầu gái) | Diềm xếp (tỷ lệ gấp nếp), thắt, nét lớn trước, trang trí đối xứng (khoảng cách × tan), bóng lẫn lộn |
| Phần 3 | `03_sitting.html` | Moa (blazer) | Vải thừa ở mỗi khớp, nếp cố định ở cúc, vải cứng, váy xếp li tỏa ra (chu vi ÷ số lượng), thứ tự chồng lớp và bản đồ độ sâu |
| Phần 4 | `04_light_dir.html` | Cả ba người mẫu | Hướng ánh sáng, ánh sáng từ dưới, ánh sáng bên (khoảng cách × tan), góc nhìn từ trên xuống ((1 + cos φ) ÷ 2), chiếu lại bằng bản đồ pháp tuyến |
| Phần 5 | `practice/index.html` | — | Phòng thực hành: Thám tử điểm tiếp xúc · Xưởng diềm xếp · Phòng ánh sáng · Bàn bài tập |

Vai trò: người mẫu Haru, Sia, Moa / họa sĩ AbaBot, Ruồi giấm / hội đồng X1–X3 / giải thích Tiến sĩ.

Mỗi phần kết thúc bằng mục **Tự tạo bằng prompt**: hai bài thực hành (A: yêu cầu đã tạo tranh trên trang này → B: câu chỉ đổi một nguyên lý, kết quả dự kiến và điều cần kiểm tra), hộp ghép yêu cầu của riêng bạn, tranh so sánh và bảng kiểm tra. Nội dung thực hành nằm trong `build/make_lab.py`, yêu cầu vẽ tranh kết quả B nằm trong `docs/image_requests_make/` (`build/make_requests_make.py`). Tranh tham khảo nằm trong `assets/refs/`.

## Tạo và kiểm tra
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 tranh (6 pixel art bìa + 20 tranh anime trong bài, Genspark) nằm trong `assets/img/{khóa}.webp`. Tranh bìa là WebP không mất dữ liệu, phóng to lưới 480×270 gấp 4 lần. Yêu cầu tạo tranh nằm trong `docs/image_requests/`.

## Nguồn
Cấu trúc bài tập tham khảo chương 3 (phần thực hành) của sách hướng dẫn của Tate Naoto『デジタルツールで描く！服のシワと影の描き方』(Mynavi) và PDF đặc biệt của nhà xuất bản. Các công thức số được thêm vào để minh họa nguyên lý. Nguồn của phần liên hệ AI (ước lượng tư thế, ControlNet, IC-Light, DDPM) nằm ở chân trang của mỗi trang.

Tên, thiết lập và tranh của nhân vật thuộc quyền của tác giả Ahn Sangsun; không được sử dụng khi chưa có sự cho phép.

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 構造から描く研究室 02 · 実践編 — しわと影を直接入れてみる

しわのない線画に**接点 → しわ → 影**の順で直接入れていく研究室の解説シリーズです。基礎編（[構造から見るキャラクター描き方研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)）の原理を実際の絵に移します。

- サイト：https://adminmrobo.github.io/structure_first_drawing_lab_02/（GitHub Pages、main のルート）
- 文：アン・サンソン（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 言語

このシリーズは韓国語の原本と外国語版6つで読めます。

- 選び方：画面最上部のメニューにある🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であればその言語版に移動します。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 構成
| 部 | ファイル | モデル | 内容 |
|---|---|---|---|
| 目次 | `index.html` | — | 読む順序、全体像、共通して流れる順序、登場人物 |
| 1部 | `01_standing.html` | ハル（フーディー） | 接点、曲がった関節（厚さ × 角度）、頂点の向き、大きな形の影、段差の影（高さ ÷ tan） |
| 2部 | `02_frills.html` | シア（メイド服） | フリル（ギャザー比率）、締め付け、大きな線を先に、対の飾り（距離 × tan）、混ざった影 |
| 3部 | `03_sitting.html` | モア（ブレザー） | 関節ごとに残る布、ボタン留めのしわ、張りのある布、広がったしわのスカート（周囲 ÷ 本数）、重なりの順序・深さの地図 |
| 4部 | `04_light_dir.html` | 三人とも | 光の方向、下からの光、横からの光（距離 × tan）、上から見た角度((1 + cos φ) ÷ 2)、法線マップでの再照明 |
| 5部 | `practice/index.html` | — | 実践練習場：接点探偵 · フリル工房 · 照明室 · 宿題机 |

役割：モデル ハル・シア・モア / 画家 アバボット・ショウジョウバエ / 評価団 X1〜X3 / 解説 博士。

各部の末尾には**プロンプトで自分で作ってみる**の節があります。実習は2つずつ（A：このページの絵を作った依頼文 → B：原理を1つだけ変える文、予想される結果と確認すること）、自分の依頼文を組み立てる箱、比較の絵とチェックリストです。実習の内容は `build/make_lab.py`、B の結果画像の依頼は `docs/image_requests_make/`（`build/make_requests_make.py`）。参考画像は `assets/refs/`。

## 作成・点検
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
絵26枚（表紙6枚のピクセルアート＋本文20枚のアニメ風、Genspark）は `assets/img/{キー}.webp` にあります。表紙は480×270の格子を4倍に拡大した可逆WebPです。依頼文は `docs/image_requests/`。

## 出典
練習の構成はダテ・ナオト『デジタルツールで描く！服のシワと影の描き方』（マイナビ）第3章の実践編と出版社の特典PDFを参考にしました。数式は原理を示すために付け加えたものです。AIとのつながりの出典（ポーズ推定、ControlNet、IC-Light、DDPM）は各ページのフッターにあります。

キャラクターの名前・設定・絵は、著作権者アン・サンソンの許可なく使用することはできません。

---

<a id="en"></a>

# Character Drawing Lab Where Structure Comes First 02 · Practical part — Adding wrinkles and shadows yourself

This is a commentary series in which you add **contact points → wrinkles → shadows** yourself to unwrinkled line art. It carries the principles of the Basics ([Character Drawing Lab Where Structure Comes First](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) into real drawings.

- Site: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html (GitHub Pages, main root)
- Author: Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Language

This series is available in the original Korean and six translated editions.

- To choose: use the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in the browser.
- Automatic switching: on your first visit to a Korean page, if your browser language is a supported one, you are moved to that language edition. If you open a translated address, it opens as is.
- Add `?lang=en` (and so on) to the end of the address to open directly in that language.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Structure
| Part | Files | Model | Content |
|---|---|---|---|
| Contents | `index.html` | — | Reading order, the big picture, the common flow of steps, characters |
| Part 1 | `01_standing.html` | Haru (hooded jacket) | Contact points, bent joints (thickness × angle), top direction, large-form shadow, step shadow (height ÷ tan) |
| Part 2 | `02_frills.html` | Sia (maid outfit) | Frills (gather ratio), tightening, big lines first, paired decorations (distance × tan), mixed shadows |
| Part 3 | `03_sitting.html` | Moa (blazer) | Fabric left at each joint, button-fixed wrinkles, stiff fabric, flared skirt wrinkles (circumference ÷ count), overlap order and depth map |
| Part 4 | `04_light_dir.html` | All three models | Light direction, bottom light, side light (distance × tan), viewing angle from above ((1 + cos φ) ÷ 2), relighting with normal maps |
| Part 5 | `practice/index.html` | — | Practice Studio: Contact Detective · Frill Workshop · Light Room · Homework Desk |

Roles: models Haru, Sia, and Moa / painters AbaBot and the Fruit Fly Researcher / evaluators X1–X3 / commentary by the Doctor.

Each part ends with a section called **Make it yourself with prompts**: two exercises (A: the prompt that produced the picture on this page → B: a prompt that changes just one principle, with the expected result and what to check), a box for assembling your own prompt, comparison pictures, and a checklist. The exercise content lives in `build/make_lab.py`; the image requests for the B results are in `docs/image_requests_make/` (`build/make_requests_make.py`). Reference pictures are in `assets/refs/`.

## Making and checking
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
The 26 pictures (6 pixel-art cover images + 20 anime-style body images, made with Genspark) are in `assets/img/{key}.webp`. The cover images are lossless WebP enlarged 4× from a 480×270 grid. The requests are in `docs/image_requests/`.

## Sources
The structure of the exercises draws on Naoto Date's guide『デジタルツールで描く！服のシワと影の描き方』(Mynavi), Chapter 3 (practical part) and the publisher's bonus PDF. The numerical formulas were added to show the principles. The sources for the AI connections (pose estimation, ControlNet, IC-Light, DDPM) are in the footer of each page.

The character names, settings, and pictures may not be used without the permission of the copyright holder, Ahn Sangsun.

---

<a id="zh"></a>

# 结构先行 研究室 02 · 实践篇——亲手加入褶皱与阴影

这是一个研究室解说系列，在无褶皱的线稿中按**接点 → 褶皱 → 阴影**的顺序亲自加入。将基础篇（[先看结构的角色绘画研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)）的原理应用到实际画作中。

- 网站：https://adminmrobo.github.io/structure_first_drawing_lab_02/（GitHub Pages，main 根目录）
- 作者：安相善（(株)M-Robo 社长） · [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，会切换到该语言版本。直接打开翻译版地址时则原样打开。
- 在网址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 构成
| 部 | 文件 | 模特 | 内容 |
|---|---|---|---|
| 目录 | `index.html` | — | 阅读顺序、整体概览、共同流程、登场人物 |
| 第 1 部 | `01_standing.html` | 小哈鲁（连帽外套） | 接点、弯曲的关节（厚度 × 角度）、顶端方向、大形体阴影、层差阴影（高度 ÷ tan） |
| 第 2 部 | `02_frills.html` | 西娅（女仆装） | 荷叶边（收褶比例）、收紧、先画大线条、成对装饰（距离 × tan）、混合阴影 |
| 第 3 部 | `03_sitting.html` | 茉雅（西装外套） | 每个关节处残留的布料、纽扣固定的褶皱、挺括的布料、散开的褶裙（周长 ÷ 个数）、重叠顺序和深度图 |
| 第 4 部 | `04_light_dir.html` | 三位模特全部 | 光源方向、下方光、侧光（距离 × tan）、从上方看的角度（(1 + cos φ) ÷ 2）、用法线贴图重新打光 |
| 第 5 部 | `practice/index.html` | — | 实战练习室：接点侦探 · 荷叶边工坊 · 灯光室 · 作业桌 |

角色：模特小哈鲁·西娅·茉雅 / 画家算盘宝·果蝇研究员 / 评审团 X1~X3 / 讲解博士。

每部末尾都有**用提示词亲自制作**一节。包含 2 个练习（A：制作本页图片所用的提示词 → B：只改变一个原理的句子，附预期结果与检查要点）、组装自己提示词的方框、对比图与检查表。练习内容见 `build/make_lab.py`，B 结果图请求见 `docs/image_requests_make/`（`build/make_requests_make.py`）。参考图在 `assets/refs/`。

## 制作与检查
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
图片共 26 张（封面 6 张像素画 + 正文 20 张动画风，Genspark）位于 `assets/img/{键}.webp`。封面是将 480×270 网格放大 4 倍的无损 WebP。提示词在 `docs/image_requests/`。

## 出处
练习构成参考了 Date Naoto『デジタルツールで描く！服のシワと影の描き方』（Mynavi）第 3 章实践篇及出版社特典 PDF。数字算式是为展示原理而补充的。AI 联系的出处（姿态估计、ControlNet、IC-Light、DDPM）见各页脚注。

角色名称、设定与图片的著作权归作者安相善所有，未经许可不得使用。

---

<a id="ja"></a>

# 構造から描く研究室 02 · 実践編 — しわと影を直接入れてみる

しわのない線画に**接点 → しわ → 影**の順で直接入れていく研究室の解説シリーズです。基礎編（[構造から見るキャラクター描き方研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)）の原理を実際の絵に移します。

- サイト：https://adminmrobo.github.io/structure_first_drawing_lab_02/（GitHub Pages、main のルート）
- 文：アン・サンソン（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 言語

このシリーズは韓国語の原本と外国語版6つで読めます。

- 選び方：画面最上部のメニューにある🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であればその言語版に移動します。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 構成
| 部 | ファイル | モデル | 内容 |
|---|---|---|---|
| 目次 | `index.html` | — | 読む順序、全体像、共通して流れる順序、登場人物 |
| 1部 | `01_standing.html` | ハル（フーディー） | 接点、曲がった関節（厚さ × 角度）、頂点の向き、大きな形の影、段差の影（高さ ÷ tan） |
| 2部 | `02_frills.html` | シア（メイド服） | フリル（ギャザー比率）、締め付け、大きな線を先に、対の飾り（距離 × tan）、混ざった影 |
| 3部 | `03_sitting.html` | モア（ブレザー） | 関節ごとに残る布、ボタン留めのしわ、張りのある布、広がったしわのスカート（周囲 ÷ 本数）、重なりの順序・深さの地図 |
| 4部 | `04_light_dir.html` | 三人とも | 光の方向、下からの光、横からの光（距離 × tan）、上から見た角度((1 + cos φ) ÷ 2)、法線マップでの再照明 |
| 5部 | `practice/index.html` | — | 実践練習場：接点探偵 · フリル工房 · 照明室 · 宿題机 |

役割：モデル ハル・シア・モア / 画家 アバボット・ショウジョウバエ / 評価団 X1〜X3 / 解説 博士。

各部の末尾には**プロンプトで自分で作ってみる**の節があります。実習は2つずつ（A：このページの絵を作った依頼文 → B：原理を1つだけ変える文、予想される結果と確認すること）、自分の依頼文を組み立てる箱、比較の絵とチェックリストです。実習の内容は `build/make_lab.py`、B の結果画像の依頼は `docs/image_requests_make/`（`build/make_requests_make.py`）。参考画像は `assets/refs/`。

## 作成・点検
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
絵26枚（表紙6枚のピクセルアート＋本文20枚のアニメ風、Genspark）は `assets/img/{キー}.webp` にあります。表紙は480×270の格子を4倍に拡大した可逆WebPです。依頼文は `docs/image_requests/`。

## 出典
練習の構成はダテ・ナオト『デジタルツールで描く！服のシワと影の描き方』（マイナビ）第3章の実践編と出版社の特典PDFを参考にしました。数式は原理を示すために付け加えたものです。AIとのつながりの出典（ポーズ推定、ControlNet、IC-Light、DDPM）は各ページのフッターにあります。

キャラクターの名前・設定・絵は、著作権者アン・サンソンの許可なく使用することはできません。

---

<a id="uz"></a>

# Tuzilmani avval chizish studiyasi 02 · amaliy qism — burmalar va soyalarni oʻzingiz qoʻshib koʻring

Bu — tutashuv nuqtasiz chiziqqa **tutashuv → burma → soya** tartibida oʻzingiz qoʻyib koʻradigan laboratoriya tahlillar seriyasi. Asosiy kurs ([Tuzilma avval koʻrib chizish laboratoriyasi](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/))dagi tamoyillar haqiqiy rasmga koʻchiriladi.

- Sayt: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html (GitHub Pages, main ildizi)
- Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjimada koʻrilishi mumkin.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlash kvadrati yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi tarjimaga oʻtiladi. Tarjima manzili orqali kirsangiz, u oʻz holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tarjima fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Tarkib
| Boʻlim | Fayllar | Model | Mazmun |
|---|---|---|---|
| Mundarija | `index.html` | — | Oʻqish tartibi, umumiy manzara, barcha boʻlimlarda takrorlanadigan tartib, personajlar |
| 1-boʻlim | `01_standing.html` | Haru (kapyushonli kurtka) | Tutashuv nuqtalari, bukilgan boʻgʻim (qalinlik × burchak), yuqori yoʻnalish, katta shakl soyasi, pogʻonali soya (balandlik ÷ tan) |
| 2-boʻlim | `02_frills.html` | Sia (xizmatchi koʻylak) | Fril (yigʻma nisbati), tortilish, avval katta chiziqlar, juft bezak (masofa × tan), aralash soyalar |
| 3-boʻlim | `03_sitting.html` | Moa (blazer) | Har bir boʻgʻimda qolgan mato, tugma bilan mahkamlangan burmalar, qattiq mato, yoyilgan yubka burmalari (aylana ÷ soni), qatlam tartibi va chuqurlik xaritasi |
| 4-boʻlim | `04_light_dir.html` | Uch model birga | Yorugʻlik yoʻnalishi, pastki yorugʻlik, yon yorugʻlik (masofa × tan), yuqoridan koʻrinish burchagi ((1 + cos φ) ÷ 2), normal xarita bilan qayta yoritish |
| 5-boʻlim | `practice/index.html` | — | Amaliy mashq maydoni: tutashuv tergovchisi · fril ustaxonasi · yorugʻlik xonasi · uy vazifa stoli |

Rollar: modellar Haru, Sia, Moa / rassomlar AbaBot, Meva pashshasi tadqiqotchisi / baholovchilar X1–X3 / izohlovchi Doktor.

Har bir boʻlim oxirida **prompt bilan oʻzingiz yaratib koʻring** boʻlimi bor: ikkitadan amaliy mashq (A: bu sahifadagi rasmni yaratgan soʻrov → B: bitta tamoyilni oʻzgartiruvchi jumla, kutilayotgan natija va tekshiriladigan narsalar), oʻz soʻrovingizni yigʻish qutisi, taqqoslash rasmlari va tekshiruv varaqasi. Mashq mazmuni `build/make_lab.py`da, B natijasi uchun rasm soʻrovlari `docs/image_requests_make/`da (`build/make_requests_make.py`). Havolali rasmlar `assets/refs/`da.

## Yaratish va tekshirish
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 ta rasm (6 ta muqova piksel san’ati + 20 ta asosiy matn anime uslubida, Genspark) `assets/img/{kalit}.webp`da. Muqova 480×270 panjarasi 4 barobar kattalashtirilib yoʻqotishsiz WebP qilingan. Soʻrovlar `docs/image_requests/`da.

## Manba
Mashq tuzilishi Tate Naoto’ning «デジタルツールで描く！服のシワと影の描き方» (Mynavi) qoʻllanmasining 3-bobi amaliy qismi va nashriyot maxsus PDF’iga asoslangan. Son formulalari tamoyilni koʻrsatish uchun qoʻshilgan. AI bilan bogʻlanish manbalari (poza bahosi, ControlNet, IC-Light, DDPM) har bir sahifa pastki qismida.

Personajlar nomi, sozlamasi va rasmlari muallif Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Студия «Сначала структура» 02 · практическая часть — складки и тени своими руками

Это серия-разбор лаборатории: на чистом контуре вы сами вносите **точки контакта → складки → тени**. Принципы базовой части ([Лаборатория «Рисование персонажа: сначала структура»](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) переносятся здесь на реальный рисунок.

- Сайт: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html (GitHub Pages, корень ветки main)
- Автор: Ан Сансон (генеральный директор M-Robo) · [О авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Язык

Эта серия доступна на корейском языке (оригинал) и ещё на шести языках.

- Выбор: кнопка 🌐 в верхнем меню или 🌐-баннер в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на этом языке. Адреса переводов открываются сразу.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Состав
| Часть | Файлы | Модель | Содержание |
|---|---|---|---|
| Оглавление | `index.html` | — | Порядок чтения, общая картина, общий ход, действующие лица |
| Часть 1 | `01_standing.html` | Хару (куртка с капюшоном) | Точки контакта, согнутые суставы (толщина × угол), направление макушки, тень крупной формы, тень от перепада (высота ÷ tan) |
| Часть 2 | `02_frills.html` | Сия (платье горничной) | Рюши (коэффициент сборки), стяжка, крупная линия первой, парные украшения (расстояние × tan), смешанные тени |
| Часть 3 | `03_sitting.html` | Моа (блейзер) | Лишняя ткань в каждом суставе, складки у пуговиц, жёсткая ткань, расклешённая юбка (окружность ÷ количество), порядок наложения и карта глубины |
| Часть 4 | `04_light_dir.html` | Все три модели | Направление света, свет снизу, свет сбоку (расстояние × tan), угол сверху ((1 + cos φ) ÷ 2), пересветка по карте нормалей |
| Часть 5 | `practice/index.html` | — | Практический полигон: детектив точек · мастерская рюш · световая комната · домашний стол |

Роли: модели Хару, Сия, Моа / художники АбаБот, Исследователь-дрозофила / жюри X1–X3 / комментарии Доктор.

В конце каждой части есть раздел **«Создать по промпту»**. Два практических задания (A: промпт, которым создана картинка этой страницы → B: фраза, меняющая один принцип, с ожидаемым результатом и тем, что проверить), коробка для сборки своего промпта, сравнительные картинки и контрольный список. Содержание заданий — в `build/make_lab.py`, запросы на картинки B — в `docs/image_requests_make/` (`build/make_requests_make.py`). Референсы — в `assets/refs/`.

## Создание и проверка
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 картинок (6 пиксель-арт для обложки + 20 в аниме-стиле для текста, Genspark) лежат в `assets/img/{ключ}.webp`. Обложка — сетка 480×270, увеличенная в 4 раза, в формате WebP без потерь. Запросы — в `docs/image_requests/`.

## Источник
Структура упражнений основана на 3-й главе практического пособия Дате Наото «デジタルツールで描く！服のシワと影の描き方» (Mynavi) и приложении-PDF от издательства. Числовые формулы добавлены для наглядности принципа. Источники по связи с ИИ (оценка позы, ControlNet, IC-Light, DDPM) — в подвале каждой страницы.

Имена персонажей, сеттинг и иллюстрации принадлежат автору Ан Сансону; без его разрешения использовать нельзя.

---

<a id="vi"></a>

# Vẽ cấu trúc trước · Phòng thí nghiệm 02 · Phần thực hành — Thử tự thêm nếp gấp và bóng

Đây là loạt bài giải thích từ phòng nghiên cứu, hướng dẫn đưa **điểm tiếp xúc → nếp → bóng** vào tranh phác thảo không nếp. Nó áp dụng nguyên lý của phần cơ bản ([Phòng nghiên cứu vẽ nhân vật nhìn cấu trúc trước](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) vào tranh thực tế.

- Trang: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html (GitHub Pages, thư mục gốc main)
- Tác giả: Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc
| Phần | Tệp | Mô hình | Nội dung |
|---|---|---|---|
| Nội dung | `index.html` | — | Thứ tự đọc, bức tranh tổng thể, thứ tự chung, nhân vật |
| Phần 1 | `01_standing.html` | Haru (áo khoác có mũ) | Điểm tiếp xúc, khớp gấp (độ dày × góc), hướng đỉnh, bóng hình khối lớn, bóng bậc thang (chiều cao ÷ tan) |
| Phần 2 | `02_frills.html` | Sia (váy hầu gái) | Diềm xếp (tỷ lệ gấp nếp), thắt, nét lớn trước, trang trí đối xứng (khoảng cách × tan), bóng lẫn lộn |
| Phần 3 | `03_sitting.html` | Moa (blazer) | Vải thừa ở mỗi khớp, nếp cố định ở cúc, vải cứng, váy xếp li tỏa ra (chu vi ÷ số lượng), thứ tự chồng lớp và bản đồ độ sâu |
| Phần 4 | `04_light_dir.html` | Cả ba người mẫu | Hướng ánh sáng, ánh sáng từ dưới, ánh sáng bên (khoảng cách × tan), góc nhìn từ trên xuống ((1 + cos φ) ÷ 2), chiếu lại bằng bản đồ pháp tuyến |
| Phần 5 | `practice/index.html` | — | Phòng thực hành: Thám tử điểm tiếp xúc · Xưởng diềm xếp · Phòng ánh sáng · Bàn bài tập |

Vai trò: người mẫu Haru, Sia, Moa / họa sĩ AbaBot, Ruồi giấm / hội đồng X1–X3 / giải thích Tiến sĩ.

Mỗi phần kết thúc bằng mục **Tự tạo bằng prompt**: hai bài thực hành (A: yêu cầu đã tạo tranh trên trang này → B: câu chỉ đổi một nguyên lý, kết quả dự kiến và điều cần kiểm tra), hộp ghép yêu cầu của riêng bạn, tranh so sánh và bảng kiểm tra. Nội dung thực hành nằm trong `build/make_lab.py`, yêu cầu vẽ tranh kết quả B nằm trong `docs/image_requests_make/` (`build/make_requests_make.py`). Tranh tham khảo nằm trong `assets/refs/`.

## Tạo và kiểm tra
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 tranh (6 pixel art bìa + 20 tranh anime trong bài, Genspark) nằm trong `assets/img/{khóa}.webp`. Tranh bìa là WebP không mất dữ liệu, phóng to lưới 480×270 gấp 4 lần. Yêu cầu tạo tranh nằm trong `docs/image_requests/`.

## Nguồn
Cấu trúc bài tập tham khảo chương 3 (phần thực hành) của sách hướng dẫn của Tate Naoto『デジタルツールで描く！服のシワと影の描き方』(Mynavi) và PDF đặc biệt của nhà xuất bản. Các công thức số được thêm vào để minh họa nguyên lý. Nguồn của phần liên hệ AI (ước lượng tư thế, ControlNet, IC-Light, DDPM) nằm ở chân trang của mỗi trang.

Tên, thiết lập và tranh của nhân vật thuộc quyền của tác giả Ahn Sangsun; không được sử dụng khi chưa có sự cho phép.

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Tuzilmani avval chizish studiyasi 02 · amaliy qism — burmalar va soyalarni oʻzingiz qoʻshib koʻring

Bu — tutashuv nuqtasiz chiziqqa **tutashuv → burma → soya** tartibida oʻzingiz qoʻyib koʻradigan laboratoriya tahlillar seriyasi. Asosiy kurs ([Tuzilma avval koʻrib chizish laboratoriyasi](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/))dagi tamoyillar haqiqiy rasmga koʻchiriladi.

- Sayt: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html (GitHub Pages, main ildizi)
- Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjimada koʻrilishi mumkin.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlash kvadrati yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi tarjimaga oʻtiladi. Tarjima manzili orqali kirsangiz, u oʻz holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tarjima fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Tarkib
| Boʻlim | Fayllar | Model | Mazmun |
|---|---|---|---|
| Mundarija | `index.html` | — | Oʻqish tartibi, umumiy manzara, barcha boʻlimlarda takrorlanadigan tartib, personajlar |
| 1-boʻlim | `01_standing.html` | Haru (kapyushonli kurtka) | Tutashuv nuqtalari, bukilgan boʻgʻim (qalinlik × burchak), yuqori yoʻnalish, katta shakl soyasi, pogʻonali soya (balandlik ÷ tan) |
| 2-boʻlim | `02_frills.html` | Sia (xizmatchi koʻylak) | Fril (yigʻma nisbati), tortilish, avval katta chiziqlar, juft bezak (masofa × tan), aralash soyalar |
| 3-boʻlim | `03_sitting.html` | Moa (blazer) | Har bir boʻgʻimda qolgan mato, tugma bilan mahkamlangan burmalar, qattiq mato, yoyilgan yubka burmalari (aylana ÷ soni), qatlam tartibi va chuqurlik xaritasi |
| 4-boʻlim | `04_light_dir.html` | Uch model birga | Yorugʻlik yoʻnalishi, pastki yorugʻlik, yon yorugʻlik (masofa × tan), yuqoridan koʻrinish burchagi ((1 + cos φ) ÷ 2), normal xarita bilan qayta yoritish |
| 5-boʻlim | `practice/index.html` | — | Amaliy mashq maydoni: tutashuv tergovchisi · fril ustaxonasi · yorugʻlik xonasi · uy vazifa stoli |

Rollar: modellar Haru, Sia, Moa / rassomlar AbaBot, Meva pashshasi tadqiqotchisi / baholovchilar X1–X3 / izohlovchi Doktor.

Har bir boʻlim oxirida **prompt bilan oʻzingiz yaratib koʻring** boʻlimi bor: ikkitadan amaliy mashq (A: bu sahifadagi rasmni yaratgan soʻrov → B: bitta tamoyilni oʻzgartiruvchi jumla, kutilayotgan natija va tekshiriladigan narsalar), oʻz soʻrovingizni yigʻish qutisi, taqqoslash rasmlari va tekshiruv varaqasi. Mashq mazmuni `build/make_lab.py`da, B natijasi uchun rasm soʻrovlari `docs/image_requests_make/`da (`build/make_requests_make.py`). Havolali rasmlar `assets/refs/`da.

## Yaratish va tekshirish
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 ta rasm (6 ta muqova piksel san’ati + 20 ta asosiy matn anime uslubida, Genspark) `assets/img/{kalit}.webp`da. Muqova 480×270 panjarasi 4 barobar kattalashtirilib yoʻqotishsiz WebP qilingan. Soʻrovlar `docs/image_requests/`da.

## Manba
Mashq tuzilishi Tate Naoto’ning «デジタルツールで描く！服のシワと影の描き方» (Mynavi) qoʻllanmasining 3-bobi amaliy qismi va nashriyot maxsus PDF’iga asoslangan. Son formulalari tamoyilni koʻrsatish uchun qoʻshilgan. AI bilan bogʻlanish manbalari (poza bahosi, ControlNet, IC-Light, DDPM) har bir sahifa pastki qismida.

Personajlar nomi, sozlamasi va rasmlari muallif Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas.

---

<a id="en"></a>

# Character Drawing Lab Where Structure Comes First 02 · Practical part — Adding wrinkles and shadows yourself

This is a commentary series in which you add **contact points → wrinkles → shadows** yourself to unwrinkled line art. It carries the principles of the Basics ([Character Drawing Lab Where Structure Comes First](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) into real drawings.

- Site: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html (GitHub Pages, main root)
- Author: Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Language

This series is available in the original Korean and six translated editions.

- To choose: use the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in the browser.
- Automatic switching: on your first visit to a Korean page, if your browser language is a supported one, you are moved to that language edition. If you open a translated address, it opens as is.
- Add `?lang=en` (and so on) to the end of the address to open directly in that language.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Structure
| Part | Files | Model | Content |
|---|---|---|---|
| Contents | `index.html` | — | Reading order, the big picture, the common flow of steps, characters |
| Part 1 | `01_standing.html` | Haru (hooded jacket) | Contact points, bent joints (thickness × angle), top direction, large-form shadow, step shadow (height ÷ tan) |
| Part 2 | `02_frills.html` | Sia (maid outfit) | Frills (gather ratio), tightening, big lines first, paired decorations (distance × tan), mixed shadows |
| Part 3 | `03_sitting.html` | Moa (blazer) | Fabric left at each joint, button-fixed wrinkles, stiff fabric, flared skirt wrinkles (circumference ÷ count), overlap order and depth map |
| Part 4 | `04_light_dir.html` | All three models | Light direction, bottom light, side light (distance × tan), viewing angle from above ((1 + cos φ) ÷ 2), relighting with normal maps |
| Part 5 | `practice/index.html` | — | Practice Studio: Contact Detective · Frill Workshop · Light Room · Homework Desk |

Roles: models Haru, Sia, and Moa / painters AbaBot and the Fruit Fly Researcher / evaluators X1–X3 / commentary by the Doctor.

Each part ends with a section called **Make it yourself with prompts**: two exercises (A: the prompt that produced the picture on this page → B: a prompt that changes just one principle, with the expected result and what to check), a box for assembling your own prompt, comparison pictures, and a checklist. The exercise content lives in `build/make_lab.py`; the image requests for the B results are in `docs/image_requests_make/` (`build/make_requests_make.py`). Reference pictures are in `assets/refs/`.

## Making and checking
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
The 26 pictures (6 pixel-art cover images + 20 anime-style body images, made with Genspark) are in `assets/img/{key}.webp`. The cover images are lossless WebP enlarged 4× from a 480×270 grid. The requests are in `docs/image_requests/`.

## Sources
The structure of the exercises draws on Naoto Date's guide『デジタルツールで描く！服のシワと影の描き方』(Mynavi), Chapter 3 (practical part) and the publisher's bonus PDF. The numerical formulas were added to show the principles. The sources for the AI connections (pose estimation, ControlNet, IC-Light, DDPM) are in the footer of each page.

The character names, settings, and pictures may not be used without the permission of the copyright holder, Ahn Sangsun.

---

<a id="zh"></a>

# 结构先行 研究室 02 · 实践篇——亲手加入褶皱与阴影

这是一个研究室解说系列，在无褶皱的线稿中按**接点 → 褶皱 → 阴影**的顺序亲自加入。将基础篇（[先看结构的角色绘画研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)）的原理应用到实际画作中。

- 网站：https://adminmrobo.github.io/structure_first_drawing_lab_02/（GitHub Pages，main 根目录）
- 作者：安相善（(株)M-Robo 社长） · [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，会切换到该语言版本。直接打开翻译版地址时则原样打开。
- 在网址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 构成
| 部 | 文件 | 模特 | 内容 |
|---|---|---|---|
| 目录 | `index.html` | — | 阅读顺序、整体概览、共同流程、登场人物 |
| 第 1 部 | `01_standing.html` | 小哈鲁（连帽外套） | 接点、弯曲的关节（厚度 × 角度）、顶端方向、大形体阴影、层差阴影（高度 ÷ tan） |
| 第 2 部 | `02_frills.html` | 西娅（女仆装） | 荷叶边（收褶比例）、收紧、先画大线条、成对装饰（距离 × tan）、混合阴影 |
| 第 3 部 | `03_sitting.html` | 茉雅（西装外套） | 每个关节处残留的布料、纽扣固定的褶皱、挺括的布料、散开的褶裙（周长 ÷ 个数）、重叠顺序和深度图 |
| 第 4 部 | `04_light_dir.html` | 三位模特全部 | 光源方向、下方光、侧光（距离 × tan）、从上方看的角度（(1 + cos φ) ÷ 2）、用法线贴图重新打光 |
| 第 5 部 | `practice/index.html` | — | 实战练习室：接点侦探 · 荷叶边工坊 · 灯光室 · 作业桌 |

角色：模特小哈鲁·西娅·茉雅 / 画家算盘宝·果蝇研究员 / 评审团 X1~X3 / 讲解博士。

每部末尾都有**用提示词亲自制作**一节。包含 2 个练习（A：制作本页图片所用的提示词 → B：只改变一个原理的句子，附预期结果与检查要点）、组装自己提示词的方框、对比图与检查表。练习内容见 `build/make_lab.py`，B 结果图请求见 `docs/image_requests_make/`（`build/make_requests_make.py`）。参考图在 `assets/refs/`。

## 制作与检查
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
图片共 26 张（封面 6 张像素画 + 正文 20 张动画风，Genspark）位于 `assets/img/{键}.webp`。封面是将 480×270 网格放大 4 倍的无损 WebP。提示词在 `docs/image_requests/`。

## 出处
练习构成参考了 Date Naoto『デジタルツールで描く！服のシワと影の描き方』（Mynavi）第 3 章实践篇及出版社特典 PDF。数字算式是为展示原理而补充的。AI 联系的出处（姿态估计、ControlNet、IC-Light、DDPM）见各页脚注。

角色名称、设定与图片的著作权归作者安相善所有，未经许可不得使用。

---

<a id="ja"></a>

# 構造から描く研究室 02 · 実践編 — しわと影を直接入れてみる

しわのない線画に**接点 → しわ → 影**の順で直接入れていく研究室の解説シリーズです。基礎編（[構造から見るキャラクター描き方研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)）の原理を実際の絵に移します。

- サイト：https://adminmrobo.github.io/structure_first_drawing_lab_02/（GitHub Pages、main のルート）
- 文：アン・サンソン（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 言語

このシリーズは韓国語の原本と外国語版6つで読めます。

- 選び方：画面最上部のメニューにある🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であればその言語版に移動します。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 構成
| 部 | ファイル | モデル | 内容 |
|---|---|---|---|
| 目次 | `index.html` | — | 読む順序、全体像、共通して流れる順序、登場人物 |
| 1部 | `01_standing.html` | ハル（フーディー） | 接点、曲がった関節（厚さ × 角度）、頂点の向き、大きな形の影、段差の影（高さ ÷ tan） |
| 2部 | `02_frills.html` | シア（メイド服） | フリル（ギャザー比率）、締め付け、大きな線を先に、対の飾り（距離 × tan）、混ざった影 |
| 3部 | `03_sitting.html` | モア（ブレザー） | 関節ごとに残る布、ボタン留めのしわ、張りのある布、広がったしわのスカート（周囲 ÷ 本数）、重なりの順序・深さの地図 |
| 4部 | `04_light_dir.html` | 三人とも | 光の方向、下からの光、横からの光（距離 × tan）、上から見た角度((1 + cos φ) ÷ 2)、法線マップでの再照明 |
| 5部 | `practice/index.html` | — | 実践練習場：接点探偵 · フリル工房 · 照明室 · 宿題机 |

役割：モデル ハル・シア・モア / 画家 アバボット・ショウジョウバエ / 評価団 X1〜X3 / 解説 博士。

各部の末尾には**プロンプトで自分で作ってみる**の節があります。実習は2つずつ（A：このページの絵を作った依頼文 → B：原理を1つだけ変える文、予想される結果と確認すること）、自分の依頼文を組み立てる箱、比較の絵とチェックリストです。実習の内容は `build/make_lab.py`、B の結果画像の依頼は `docs/image_requests_make/`（`build/make_requests_make.py`）。参考画像は `assets/refs/`。

## 作成・点検
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
絵26枚（表紙6枚のピクセルアート＋本文20枚のアニメ風、Genspark）は `assets/img/{キー}.webp` にあります。表紙は480×270の格子を4倍に拡大した可逆WebPです。依頼文は `docs/image_requests/`。

## 出典
練習の構成はダテ・ナオト『デジタルツールで描く！服のシワと影の描き方』（マイナビ）第3章の実践編と出版社の特典PDFを参考にしました。数式は原理を示すために付け加えたものです。AIとのつながりの出典（ポーズ推定、ControlNet、IC-Light、DDPM）は各ページのフッターにあります。

キャラクターの名前・設定・絵は、著作権者アン・サンソンの許可なく使用することはできません。

---

<a id="uz"></a>

# Tuzilmani avval chizish studiyasi 02 · amaliy qism — burmalar va soyalarni oʻzingiz qoʻshib koʻring

Bu — tutashuv nuqtasiz chiziqqa **tutashuv → burma → soya** tartibida oʻzingiz qoʻyib koʻradigan laboratoriya tahlillar seriyasi. Asosiy kurs ([Tuzilma avval koʻrib chizish laboratoriyasi](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/))dagi tamoyillar haqiqiy rasmga koʻchiriladi.

- Sayt: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html (GitHub Pages, main ildizi)
- Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjimada koʻrilishi mumkin.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlash kvadrati yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi tarjimaga oʻtiladi. Tarjima manzili orqali kirsangiz, u oʻz holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tarjima fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Tarkib
| Boʻlim | Fayllar | Model | Mazmun |
|---|---|---|---|
| Mundarija | `index.html` | — | Oʻqish tartibi, umumiy manzara, barcha boʻlimlarda takrorlanadigan tartib, personajlar |
| 1-boʻlim | `01_standing.html` | Haru (kapyushonli kurtka) | Tutashuv nuqtalari, bukilgan boʻgʻim (qalinlik × burchak), yuqori yoʻnalish, katta shakl soyasi, pogʻonali soya (balandlik ÷ tan) |
| 2-boʻlim | `02_frills.html` | Sia (xizmatchi koʻylak) | Fril (yigʻma nisbati), tortilish, avval katta chiziqlar, juft bezak (masofa × tan), aralash soyalar |
| 3-boʻlim | `03_sitting.html` | Moa (blazer) | Har bir boʻgʻimda qolgan mato, tugma bilan mahkamlangan burmalar, qattiq mato, yoyilgan yubka burmalari (aylana ÷ soni), qatlam tartibi va chuqurlik xaritasi |
| 4-boʻlim | `04_light_dir.html` | Uch model birga | Yorugʻlik yoʻnalishi, pastki yorugʻlik, yon yorugʻlik (masofa × tan), yuqoridan koʻrinish burchagi ((1 + cos φ) ÷ 2), normal xarita bilan qayta yoritish |
| 5-boʻlim | `practice/index.html` | — | Amaliy mashq maydoni: tutashuv tergovchisi · fril ustaxonasi · yorugʻlik xonasi · uy vazifa stoli |

Rollar: modellar Haru, Sia, Moa / rassomlar AbaBot, Meva pashshasi tadqiqotchisi / baholovchilar X1–X3 / izohlovchi Doktor.

Har bir boʻlim oxirida **prompt bilan oʻzingiz yaratib koʻring** boʻlimi bor: ikkitadan amaliy mashq (A: bu sahifadagi rasmni yaratgan soʻrov → B: bitta tamoyilni oʻzgartiruvchi jumla, kutilayotgan natija va tekshiriladigan narsalar), oʻz soʻrovingizni yigʻish qutisi, taqqoslash rasmlari va tekshiruv varaqasi. Mashq mazmuni `build/make_lab.py`da, B natijasi uchun rasm soʻrovlari `docs/image_requests_make/`da (`build/make_requests_make.py`). Havolali rasmlar `assets/refs/`da.

## Yaratish va tekshirish
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 ta rasm (6 ta muqova piksel san’ati + 20 ta asosiy matn anime uslubida, Genspark) `assets/img/{kalit}.webp`da. Muqova 480×270 panjarasi 4 barobar kattalashtirilib yoʻqotishsiz WebP qilingan. Soʻrovlar `docs/image_requests/`da.

## Manba
Mashq tuzilishi Tate Naoto’ning «デジタルツールで描く！服のシワと影の描き方» (Mynavi) qoʻllanmasining 3-bobi amaliy qismi va nashriyot maxsus PDF’iga asoslangan. Son formulalari tamoyilni koʻrsatish uchun qoʻshilgan. AI bilan bogʻlanish manbalari (poza bahosi, ControlNet, IC-Light, DDPM) har bir sahifa pastki qismida.

Personajlar nomi, sozlamasi va rasmlari muallif Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Студия «Сначала структура» 02 · практическая часть — складки и тени своими руками

Это серия-разбор лаборатории: на чистом контуре вы сами вносите **точки контакта → складки → тени**. Принципы базовой части ([Лаборатория «Рисование персонажа: сначала структура»](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) переносятся здесь на реальный рисунок.

- Сайт: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html (GitHub Pages, корень ветки main)
- Автор: Ан Сансон (генеральный директор M-Robo) · [О авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Язык

Эта серия доступна на корейском языке (оригинал) и ещё на шести языках.

- Выбор: кнопка 🌐 в верхнем меню или 🌐-баннер в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на этом языке. Адреса переводов открываются сразу.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Состав
| Часть | Файлы | Модель | Содержание |
|---|---|---|---|
| Оглавление | `index.html` | — | Порядок чтения, общая картина, общий ход, действующие лица |
| Часть 1 | `01_standing.html` | Хару (куртка с капюшоном) | Точки контакта, согнутые суставы (толщина × угол), направление макушки, тень крупной формы, тень от перепада (высота ÷ tan) |
| Часть 2 | `02_frills.html` | Сия (платье горничной) | Рюши (коэффициент сборки), стяжка, крупная линия первой, парные украшения (расстояние × tan), смешанные тени |
| Часть 3 | `03_sitting.html` | Моа (блейзер) | Лишняя ткань в каждом суставе, складки у пуговиц, жёсткая ткань, расклешённая юбка (окружность ÷ количество), порядок наложения и карта глубины |
| Часть 4 | `04_light_dir.html` | Все три модели | Направление света, свет снизу, свет сбоку (расстояние × tan), угол сверху ((1 + cos φ) ÷ 2), пересветка по карте нормалей |
| Часть 5 | `practice/index.html` | — | Практический полигон: детектив точек · мастерская рюш · световая комната · домашний стол |

Роли: модели Хару, Сия, Моа / художники АбаБот, Исследователь-дрозофила / жюри X1–X3 / комментарии Доктор.

В конце каждой части есть раздел **«Создать по промпту»**. Два практических задания (A: промпт, которым создана картинка этой страницы → B: фраза, меняющая один принцип, с ожидаемым результатом и тем, что проверить), коробка для сборки своего промпта, сравнительные картинки и контрольный список. Содержание заданий — в `build/make_lab.py`, запросы на картинки B — в `docs/image_requests_make/` (`build/make_requests_make.py`). Референсы — в `assets/refs/`.

## Создание и проверка
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 картинок (6 пиксель-арт для обложки + 20 в аниме-стиле для текста, Genspark) лежат в `assets/img/{ключ}.webp`. Обложка — сетка 480×270, увеличенная в 4 раза, в формате WebP без потерь. Запросы — в `docs/image_requests/`.

## Источник
Структура упражнений основана на 3-й главе практического пособия Дате Наото «デジタルツールで描く！服のシワと影の描き方» (Mynavi) и приложении-PDF от издательства. Числовые формулы добавлены для наглядности принципа. Источники по связи с ИИ (оценка позы, ControlNet, IC-Light, DDPM) — в подвале каждой страницы.

Имена персонажей, сеттинг и иллюстрации принадлежат автору Ан Сансону; без его разрешения использовать нельзя.

---

<a id="vi"></a>

# Vẽ cấu trúc trước · Phòng thí nghiệm 02 · Phần thực hành — Thử tự thêm nếp gấp và bóng

Đây là loạt bài giải thích từ phòng nghiên cứu, hướng dẫn đưa **điểm tiếp xúc → nếp → bóng** vào tranh phác thảo không nếp. Nó áp dụng nguyên lý của phần cơ bản ([Phòng nghiên cứu vẽ nhân vật nhìn cấu trúc trước](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) vào tranh thực tế.

- Trang: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html (GitHub Pages, thư mục gốc main)
- Tác giả: Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc
| Phần | Tệp | Mô hình | Nội dung |
|---|---|---|---|
| Nội dung | `index.html` | — | Thứ tự đọc, bức tranh tổng thể, thứ tự chung, nhân vật |
| Phần 1 | `01_standing.html` | Haru (áo khoác có mũ) | Điểm tiếp xúc, khớp gấp (độ dày × góc), hướng đỉnh, bóng hình khối lớn, bóng bậc thang (chiều cao ÷ tan) |
| Phần 2 | `02_frills.html` | Sia (váy hầu gái) | Diềm xếp (tỷ lệ gấp nếp), thắt, nét lớn trước, trang trí đối xứng (khoảng cách × tan), bóng lẫn lộn |
| Phần 3 | `03_sitting.html` | Moa (blazer) | Vải thừa ở mỗi khớp, nếp cố định ở cúc, vải cứng, váy xếp li tỏa ra (chu vi ÷ số lượng), thứ tự chồng lớp và bản đồ độ sâu |
| Phần 4 | `04_light_dir.html` | Cả ba người mẫu | Hướng ánh sáng, ánh sáng từ dưới, ánh sáng bên (khoảng cách × tan), góc nhìn từ trên xuống ((1 + cos φ) ÷ 2), chiếu lại bằng bản đồ pháp tuyến |
| Phần 5 | `practice/index.html` | — | Phòng thực hành: Thám tử điểm tiếp xúc · Xưởng diềm xếp · Phòng ánh sáng · Bàn bài tập |

Vai trò: người mẫu Haru, Sia, Moa / họa sĩ AbaBot, Ruồi giấm / hội đồng X1–X3 / giải thích Tiến sĩ.

Mỗi phần kết thúc bằng mục **Tự tạo bằng prompt**: hai bài thực hành (A: yêu cầu đã tạo tranh trên trang này → B: câu chỉ đổi một nguyên lý, kết quả dự kiến và điều cần kiểm tra), hộp ghép yêu cầu của riêng bạn, tranh so sánh và bảng kiểm tra. Nội dung thực hành nằm trong `build/make_lab.py`, yêu cầu vẽ tranh kết quả B nằm trong `docs/image_requests_make/` (`build/make_requests_make.py`). Tranh tham khảo nằm trong `assets/refs/`.

## Tạo và kiểm tra
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 tranh (6 pixel art bìa + 20 tranh anime trong bài, Genspark) nằm trong `assets/img/{khóa}.webp`. Tranh bìa là WebP không mất dữ liệu, phóng to lưới 480×270 gấp 4 lần. Yêu cầu tạo tranh nằm trong `docs/image_requests/`.

## Nguồn
Cấu trúc bài tập tham khảo chương 3 (phần thực hành) của sách hướng dẫn của Tate Naoto『デジタルツールで描く！服のシワと影の描き方』(Mynavi) và PDF đặc biệt của nhà xuất bản. Các công thức số được thêm vào để minh họa nguyên lý. Nguồn của phần liên hệ AI (ước lượng tư thế, ControlNet, IC-Light, DDPM) nằm ở chân trang của mỗi trang.

Tên, thiết lập và tranh của nhân vật thuộc quyền của tác giả Ahn Sangsun; không được sử dụng khi chưa có sự cho phép.

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Студия «Сначала структура» 02 · практическая часть — складки и тени своими руками

Это серия-разбор лаборатории: на чистом контуре вы сами вносите **точки контакта → складки → тени**. Принципы базовой части ([Лаборатория «Рисование персонажа: сначала структура»](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) переносятся здесь на реальный рисунок.

- Сайт: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html (GitHub Pages, корень ветки main)
- Автор: Ан Сансон (генеральный директор M-Robo) · [О авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Язык

Эта серия доступна на корейском языке (оригинал) и ещё на шести языках.

- Выбор: кнопка 🌐 в верхнем меню или 🌐-баннер в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на этом языке. Адреса переводов открываются сразу.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Состав
| Часть | Файлы | Модель | Содержание |
|---|---|---|---|
| Оглавление | `index.html` | — | Порядок чтения, общая картина, общий ход, действующие лица |
| Часть 1 | `01_standing.html` | Хару (куртка с капюшоном) | Точки контакта, согнутые суставы (толщина × угол), направление макушки, тень крупной формы, тень от перепада (высота ÷ tan) |
| Часть 2 | `02_frills.html` | Сия (платье горничной) | Рюши (коэффициент сборки), стяжка, крупная линия первой, парные украшения (расстояние × tan), смешанные тени |
| Часть 3 | `03_sitting.html` | Моа (блейзер) | Лишняя ткань в каждом суставе, складки у пуговиц, жёсткая ткань, расклешённая юбка (окружность ÷ количество), порядок наложения и карта глубины |
| Часть 4 | `04_light_dir.html` | Все три модели | Направление света, свет снизу, свет сбоку (расстояние × tan), угол сверху ((1 + cos φ) ÷ 2), пересветка по карте нормалей |
| Часть 5 | `practice/index.html` | — | Практический полигон: детектив точек · мастерская рюш · световая комната · домашний стол |

Роли: модели Хару, Сия, Моа / художники АбаБот, Исследователь-дрозофила / жюри X1–X3 / комментарии Доктор.

В конце каждой части есть раздел **«Создать по промпту»**. Два практических задания (A: промпт, которым создана картинка этой страницы → B: фраза, меняющая один принцип, с ожидаемым результатом и тем, что проверить), коробка для сборки своего промпта, сравнительные картинки и контрольный список. Содержание заданий — в `build/make_lab.py`, запросы на картинки B — в `docs/image_requests_make/` (`build/make_requests_make.py`). Референсы — в `assets/refs/`.

## Создание и проверка
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 картинок (6 пиксель-арт для обложки + 20 в аниме-стиле для текста, Genspark) лежат в `assets/img/{ключ}.webp`. Обложка — сетка 480×270, увеличенная в 4 раза, в формате WebP без потерь. Запросы — в `docs/image_requests/`.

## Источник
Структура упражнений основана на 3-й главе практического пособия Дате Наото «デジタルツールで描く！服のシワと影の描き方» (Mynavi) и приложении-PDF от издательства. Числовые формулы добавлены для наглядности принципа. Источники по связи с ИИ (оценка позы, ControlNet, IC-Light, DDPM) — в подвале каждой страницы.

Имена персонажей, сеттинг и иллюстрации принадлежат автору Ан Сансону; без его разрешения использовать нельзя.

---

<a id="en"></a>

# Character Drawing Lab Where Structure Comes First 02 · Practical part — Adding wrinkles and shadows yourself

This is a commentary series in which you add **contact points → wrinkles → shadows** yourself to unwrinkled line art. It carries the principles of the Basics ([Character Drawing Lab Where Structure Comes First](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) into real drawings.

- Site: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html (GitHub Pages, main root)
- Author: Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Language

This series is available in the original Korean and six translated editions.

- To choose: use the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in the browser.
- Automatic switching: on your first visit to a Korean page, if your browser language is a supported one, you are moved to that language edition. If you open a translated address, it opens as is.
- Add `?lang=en` (and so on) to the end of the address to open directly in that language.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Structure
| Part | Files | Model | Content |
|---|---|---|---|
| Contents | `index.html` | — | Reading order, the big picture, the common flow of steps, characters |
| Part 1 | `01_standing.html` | Haru (hooded jacket) | Contact points, bent joints (thickness × angle), top direction, large-form shadow, step shadow (height ÷ tan) |
| Part 2 | `02_frills.html` | Sia (maid outfit) | Frills (gather ratio), tightening, big lines first, paired decorations (distance × tan), mixed shadows |
| Part 3 | `03_sitting.html` | Moa (blazer) | Fabric left at each joint, button-fixed wrinkles, stiff fabric, flared skirt wrinkles (circumference ÷ count), overlap order and depth map |
| Part 4 | `04_light_dir.html` | All three models | Light direction, bottom light, side light (distance × tan), viewing angle from above ((1 + cos φ) ÷ 2), relighting with normal maps |
| Part 5 | `practice/index.html` | — | Practice Studio: Contact Detective · Frill Workshop · Light Room · Homework Desk |

Roles: models Haru, Sia, and Moa / painters AbaBot and the Fruit Fly Researcher / evaluators X1–X3 / commentary by the Doctor.

Each part ends with a section called **Make it yourself with prompts**: two exercises (A: the prompt that produced the picture on this page → B: a prompt that changes just one principle, with the expected result and what to check), a box for assembling your own prompt, comparison pictures, and a checklist. The exercise content lives in `build/make_lab.py`; the image requests for the B results are in `docs/image_requests_make/` (`build/make_requests_make.py`). Reference pictures are in `assets/refs/`.

## Making and checking
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
The 26 pictures (6 pixel-art cover images + 20 anime-style body images, made with Genspark) are in `assets/img/{key}.webp`. The cover images are lossless WebP enlarged 4× from a 480×270 grid. The requests are in `docs/image_requests/`.

## Sources
The structure of the exercises draws on Naoto Date's guide『デジタルツールで描く！服のシワと影の描き方』(Mynavi), Chapter 3 (practical part) and the publisher's bonus PDF. The numerical formulas were added to show the principles. The sources for the AI connections (pose estimation, ControlNet, IC-Light, DDPM) are in the footer of each page.

The character names, settings, and pictures may not be used without the permission of the copyright holder, Ahn Sangsun.

---

<a id="zh"></a>

# 结构先行 研究室 02 · 实践篇——亲手加入褶皱与阴影

这是一个研究室解说系列，在无褶皱的线稿中按**接点 → 褶皱 → 阴影**的顺序亲自加入。将基础篇（[先看结构的角色绘画研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)）的原理应用到实际画作中。

- 网站：https://adminmrobo.github.io/structure_first_drawing_lab_02/（GitHub Pages，main 根目录）
- 作者：安相善（(株)M-Robo 社长） · [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，会切换到该语言版本。直接打开翻译版地址时则原样打开。
- 在网址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 构成
| 部 | 文件 | 模特 | 内容 |
|---|---|---|---|
| 目录 | `index.html` | — | 阅读顺序、整体概览、共同流程、登场人物 |
| 第 1 部 | `01_standing.html` | 小哈鲁（连帽外套） | 接点、弯曲的关节（厚度 × 角度）、顶端方向、大形体阴影、层差阴影（高度 ÷ tan） |
| 第 2 部 | `02_frills.html` | 西娅（女仆装） | 荷叶边（收褶比例）、收紧、先画大线条、成对装饰（距离 × tan）、混合阴影 |
| 第 3 部 | `03_sitting.html` | 茉雅（西装外套） | 每个关节处残留的布料、纽扣固定的褶皱、挺括的布料、散开的褶裙（周长 ÷ 个数）、重叠顺序和深度图 |
| 第 4 部 | `04_light_dir.html` | 三位模特全部 | 光源方向、下方光、侧光（距离 × tan）、从上方看的角度（(1 + cos φ) ÷ 2）、用法线贴图重新打光 |
| 第 5 部 | `practice/index.html` | — | 实战练习室：接点侦探 · 荷叶边工坊 · 灯光室 · 作业桌 |

角色：模特小哈鲁·西娅·茉雅 / 画家算盘宝·果蝇研究员 / 评审团 X1~X3 / 讲解博士。

每部末尾都有**用提示词亲自制作**一节。包含 2 个练习（A：制作本页图片所用的提示词 → B：只改变一个原理的句子，附预期结果与检查要点）、组装自己提示词的方框、对比图与检查表。练习内容见 `build/make_lab.py`，B 结果图请求见 `docs/image_requests_make/`（`build/make_requests_make.py`）。参考图在 `assets/refs/`。

## 制作与检查
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
图片共 26 张（封面 6 张像素画 + 正文 20 张动画风，Genspark）位于 `assets/img/{键}.webp`。封面是将 480×270 网格放大 4 倍的无损 WebP。提示词在 `docs/image_requests/`。

## 出处
练习构成参考了 Date Naoto『デジタルツールで描く！服のシワと影の描き方』（Mynavi）第 3 章实践篇及出版社特典 PDF。数字算式是为展示原理而补充的。AI 联系的出处（姿态估计、ControlNet、IC-Light、DDPM）见各页脚注。

角色名称、设定与图片的著作权归作者安相善所有，未经许可不得使用。

---

<a id="ja"></a>

# 構造から描く研究室 02 · 実践編 — しわと影を直接入れてみる

しわのない線画に**接点 → しわ → 影**の順で直接入れていく研究室の解説シリーズです。基礎編（[構造から見るキャラクター描き方研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)）の原理を実際の絵に移します。

- サイト：https://adminmrobo.github.io/structure_first_drawing_lab_02/（GitHub Pages、main のルート）
- 文：アン・サンソン（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 言語

このシリーズは韓国語の原本と外国語版6つで読めます。

- 選び方：画面最上部のメニューにある🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であればその言語版に移動します。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 構成
| 部 | ファイル | モデル | 内容 |
|---|---|---|---|
| 目次 | `index.html` | — | 読む順序、全体像、共通して流れる順序、登場人物 |
| 1部 | `01_standing.html` | ハル（フーディー） | 接点、曲がった関節（厚さ × 角度）、頂点の向き、大きな形の影、段差の影（高さ ÷ tan） |
| 2部 | `02_frills.html` | シア（メイド服） | フリル（ギャザー比率）、締め付け、大きな線を先に、対の飾り（距離 × tan）、混ざった影 |
| 3部 | `03_sitting.html` | モア（ブレザー） | 関節ごとに残る布、ボタン留めのしわ、張りのある布、広がったしわのスカート（周囲 ÷ 本数）、重なりの順序・深さの地図 |
| 4部 | `04_light_dir.html` | 三人とも | 光の方向、下からの光、横からの光（距離 × tan）、上から見た角度((1 + cos φ) ÷ 2)、法線マップでの再照明 |
| 5部 | `practice/index.html` | — | 実践練習場：接点探偵 · フリル工房 · 照明室 · 宿題机 |

役割：モデル ハル・シア・モア / 画家 アバボット・ショウジョウバエ / 評価団 X1〜X3 / 解説 博士。

各部の末尾には**プロンプトで自分で作ってみる**の節があります。実習は2つずつ（A：このページの絵を作った依頼文 → B：原理を1つだけ変える文、予想される結果と確認すること）、自分の依頼文を組み立てる箱、比較の絵とチェックリストです。実習の内容は `build/make_lab.py`、B の結果画像の依頼は `docs/image_requests_make/`（`build/make_requests_make.py`）。参考画像は `assets/refs/`。

## 作成・点検
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
絵26枚（表紙6枚のピクセルアート＋本文20枚のアニメ風、Genspark）は `assets/img/{キー}.webp` にあります。表紙は480×270の格子を4倍に拡大した可逆WebPです。依頼文は `docs/image_requests/`。

## 出典
練習の構成はダテ・ナオト『デジタルツールで描く！服のシワと影の描き方』（マイナビ）第3章の実践編と出版社の特典PDFを参考にしました。数式は原理を示すために付け加えたものです。AIとのつながりの出典（ポーズ推定、ControlNet、IC-Light、DDPM）は各ページのフッターにあります。

キャラクターの名前・設定・絵は、著作権者アン・サンソンの許可なく使用することはできません。

---

<a id="uz"></a>

# Tuzilmani avval chizish studiyasi 02 · amaliy qism — burmalar va soyalarni oʻzingiz qoʻshib koʻring

Bu — tutashuv nuqtasiz chiziqqa **tutashuv → burma → soya** tartibida oʻzingiz qoʻyib koʻradigan laboratoriya tahlillar seriyasi. Asosiy kurs ([Tuzilma avval koʻrib chizish laboratoriyasi](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/))dagi tamoyillar haqiqiy rasmga koʻchiriladi.

- Sayt: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html (GitHub Pages, main ildizi)
- Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjimada koʻrilishi mumkin.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlash kvadrati yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi tarjimaga oʻtiladi. Tarjima manzili orqali kirsangiz, u oʻz holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tarjima fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Tarkib
| Boʻlim | Fayllar | Model | Mazmun |
|---|---|---|---|
| Mundarija | `index.html` | — | Oʻqish tartibi, umumiy manzara, barcha boʻlimlarda takrorlanadigan tartib, personajlar |
| 1-boʻlim | `01_standing.html` | Haru (kapyushonli kurtka) | Tutashuv nuqtalari, bukilgan boʻgʻim (qalinlik × burchak), yuqori yoʻnalish, katta shakl soyasi, pogʻonali soya (balandlik ÷ tan) |
| 2-boʻlim | `02_frills.html` | Sia (xizmatchi koʻylak) | Fril (yigʻma nisbati), tortilish, avval katta chiziqlar, juft bezak (masofa × tan), aralash soyalar |
| 3-boʻlim | `03_sitting.html` | Moa (blazer) | Har bir boʻgʻimda qolgan mato, tugma bilan mahkamlangan burmalar, qattiq mato, yoyilgan yubka burmalari (aylana ÷ soni), qatlam tartibi va chuqurlik xaritasi |
| 4-boʻlim | `04_light_dir.html` | Uch model birga | Yorugʻlik yoʻnalishi, pastki yorugʻlik, yon yorugʻlik (masofa × tan), yuqoridan koʻrinish burchagi ((1 + cos φ) ÷ 2), normal xarita bilan qayta yoritish |
| 5-boʻlim | `practice/index.html` | — | Amaliy mashq maydoni: tutashuv tergovchisi · fril ustaxonasi · yorugʻlik xonasi · uy vazifa stoli |

Rollar: modellar Haru, Sia, Moa / rassomlar AbaBot, Meva pashshasi tadqiqotchisi / baholovchilar X1–X3 / izohlovchi Doktor.

Har bir boʻlim oxirida **prompt bilan oʻzingiz yaratib koʻring** boʻlimi bor: ikkitadan amaliy mashq (A: bu sahifadagi rasmni yaratgan soʻrov → B: bitta tamoyilni oʻzgartiruvchi jumla, kutilayotgan natija va tekshiriladigan narsalar), oʻz soʻrovingizni yigʻish qutisi, taqqoslash rasmlari va tekshiruv varaqasi. Mashq mazmuni `build/make_lab.py`da, B natijasi uchun rasm soʻrovlari `docs/image_requests_make/`da (`build/make_requests_make.py`). Havolali rasmlar `assets/refs/`da.

## Yaratish va tekshirish
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 ta rasm (6 ta muqova piksel san’ati + 20 ta asosiy matn anime uslubida, Genspark) `assets/img/{kalit}.webp`da. Muqova 480×270 panjarasi 4 barobar kattalashtirilib yoʻqotishsiz WebP qilingan. Soʻrovlar `docs/image_requests/`da.

## Manba
Mashq tuzilishi Tate Naoto’ning «デジタルツールで描く！服のシワと影の描き方» (Mynavi) qoʻllanmasining 3-bobi amaliy qismi va nashriyot maxsus PDF’iga asoslangan. Son formulalari tamoyilni koʻrsatish uchun qoʻshilgan. AI bilan bogʻlanish manbalari (poza bahosi, ControlNet, IC-Light, DDPM) har bir sahifa pastki qismida.

Personajlar nomi, sozlamasi va rasmlari muallif Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Студия «Сначала структура» 02 · практическая часть — складки и тени своими руками

Это серия-разбор лаборатории: на чистом контуре вы сами вносите **точки контакта → складки → тени**. Принципы базовой части ([Лаборатория «Рисование персонажа: сначала структура»](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) переносятся здесь на реальный рисунок.

- Сайт: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html (GitHub Pages, корень ветки main)
- Автор: Ан Сансон (генеральный директор M-Robo) · [О авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Язык

Эта серия доступна на корейском языке (оригинал) и ещё на шести языках.

- Выбор: кнопка 🌐 в верхнем меню или 🌐-баннер в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на этом языке. Адреса переводов открываются сразу.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Состав
| Часть | Файлы | Модель | Содержание |
|---|---|---|---|
| Оглавление | `index.html` | — | Порядок чтения, общая картина, общий ход, действующие лица |
| Часть 1 | `01_standing.html` | Хару (куртка с капюшоном) | Точки контакта, согнутые суставы (толщина × угол), направление макушки, тень крупной формы, тень от перепада (высота ÷ tan) |
| Часть 2 | `02_frills.html` | Сия (платье горничной) | Рюши (коэффициент сборки), стяжка, крупная линия первой, парные украшения (расстояние × tan), смешанные тени |
| Часть 3 | `03_sitting.html` | Моа (блейзер) | Лишняя ткань в каждом суставе, складки у пуговиц, жёсткая ткань, расклешённая юбка (окружность ÷ количество), порядок наложения и карта глубины |
| Часть 4 | `04_light_dir.html` | Все три модели | Направление света, свет снизу, свет сбоку (расстояние × tan), угол сверху ((1 + cos φ) ÷ 2), пересветка по карте нормалей |
| Часть 5 | `practice/index.html` | — | Практический полигон: детектив точек · мастерская рюш · световая комната · домашний стол |

Роли: модели Хару, Сия, Моа / художники АбаБот, Исследователь-дрозофила / жюри X1–X3 / комментарии Доктор.

В конце каждой части есть раздел **«Создать по промпту»**. Два практических задания (A: промпт, которым создана картинка этой страницы → B: фраза, меняющая один принцип, с ожидаемым результатом и тем, что проверить), коробка для сборки своего промпта, сравнительные картинки и контрольный список. Содержание заданий — в `build/make_lab.py`, запросы на картинки B — в `docs/image_requests_make/` (`build/make_requests_make.py`). Референсы — в `assets/refs/`.

## Создание и проверка
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 картинок (6 пиксель-арт для обложки + 20 в аниме-стиле для текста, Genspark) лежат в `assets/img/{ключ}.webp`. Обложка — сетка 480×270, увеличенная в 4 раза, в формате WebP без потерь. Запросы — в `docs/image_requests/`.

## Источник
Структура упражнений основана на 3-й главе практического пособия Дате Наото «デジタルツールで描く！服のシワと影の描き方» (Mynavi) и приложении-PDF от издательства. Числовые формулы добавлены для наглядности принципа. Источники по связи с ИИ (оценка позы, ControlNet, IC-Light, DDPM) — в подвале каждой страницы.

Имена персонажей, сеттинг и иллюстрации принадлежат автору Ан Сансону; без его разрешения использовать нельзя.

---

<a id="vi"></a>

# Vẽ cấu trúc trước · Phòng thí nghiệm 02 · Phần thực hành — Thử tự thêm nếp gấp và bóng

Đây là loạt bài giải thích từ phòng nghiên cứu, hướng dẫn đưa **điểm tiếp xúc → nếp → bóng** vào tranh phác thảo không nếp. Nó áp dụng nguyên lý của phần cơ bản ([Phòng nghiên cứu vẽ nhân vật nhìn cấu trúc trước](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) vào tranh thực tế.

- Trang: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html (GitHub Pages, thư mục gốc main)
- Tác giả: Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc
| Phần | Tệp | Mô hình | Nội dung |
|---|---|---|---|
| Nội dung | `index.html` | — | Thứ tự đọc, bức tranh tổng thể, thứ tự chung, nhân vật |
| Phần 1 | `01_standing.html` | Haru (áo khoác có mũ) | Điểm tiếp xúc, khớp gấp (độ dày × góc), hướng đỉnh, bóng hình khối lớn, bóng bậc thang (chiều cao ÷ tan) |
| Phần 2 | `02_frills.html` | Sia (váy hầu gái) | Diềm xếp (tỷ lệ gấp nếp), thắt, nét lớn trước, trang trí đối xứng (khoảng cách × tan), bóng lẫn lộn |
| Phần 3 | `03_sitting.html` | Moa (blazer) | Vải thừa ở mỗi khớp, nếp cố định ở cúc, vải cứng, váy xếp li tỏa ra (chu vi ÷ số lượng), thứ tự chồng lớp và bản đồ độ sâu |
| Phần 4 | `04_light_dir.html` | Cả ba người mẫu | Hướng ánh sáng, ánh sáng từ dưới, ánh sáng bên (khoảng cách × tan), góc nhìn từ trên xuống ((1 + cos φ) ÷ 2), chiếu lại bằng bản đồ pháp tuyến |
| Phần 5 | `practice/index.html` | — | Phòng thực hành: Thám tử điểm tiếp xúc · Xưởng diềm xếp · Phòng ánh sáng · Bàn bài tập |

Vai trò: người mẫu Haru, Sia, Moa / họa sĩ AbaBot, Ruồi giấm / hội đồng X1–X3 / giải thích Tiến sĩ.

Mỗi phần kết thúc bằng mục **Tự tạo bằng prompt**: hai bài thực hành (A: yêu cầu đã tạo tranh trên trang này → B: câu chỉ đổi một nguyên lý, kết quả dự kiến và điều cần kiểm tra), hộp ghép yêu cầu của riêng bạn, tranh so sánh và bảng kiểm tra. Nội dung thực hành nằm trong `build/make_lab.py`, yêu cầu vẽ tranh kết quả B nằm trong `docs/image_requests_make/` (`build/make_requests_make.py`). Tranh tham khảo nằm trong `assets/refs/`.

## Tạo và kiểm tra
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 tranh (6 pixel art bìa + 20 tranh anime trong bài, Genspark) nằm trong `assets/img/{khóa}.webp`. Tranh bìa là WebP không mất dữ liệu, phóng to lưới 480×270 gấp 4 lần. Yêu cầu tạo tranh nằm trong `docs/image_requests/`.

## Nguồn
Cấu trúc bài tập tham khảo chương 3 (phần thực hành) của sách hướng dẫn của Tate Naoto『デジタルツールで描く！服のシワと影の描き方』(Mynavi) và PDF đặc biệt của nhà xuất bản. Các công thức số được thêm vào để minh họa nguyên lý. Nguồn của phần liên hệ AI (ước lượng tư thế, ControlNet, IC-Light, DDPM) nằm ở chân trang của mỗi trang.

Tên, thiết lập và tranh của nhân vật thuộc quyền của tác giả Ahn Sangsun; không được sử dụng khi chưa có sự cho phép.

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Vẽ cấu trúc trước · Phòng thí nghiệm 02 · Phần thực hành — Thử tự thêm nếp gấp và bóng

Đây là loạt bài giải thích từ phòng nghiên cứu, hướng dẫn đưa **điểm tiếp xúc → nếp → bóng** vào tranh phác thảo không nếp. Nó áp dụng nguyên lý của phần cơ bản ([Phòng nghiên cứu vẽ nhân vật nhìn cấu trúc trước](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) vào tranh thực tế.

- Trang: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html (GitHub Pages, thư mục gốc main)
- Tác giả: Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc
| Phần | Tệp | Mô hình | Nội dung |
|---|---|---|---|
| Nội dung | `index.html` | — | Thứ tự đọc, bức tranh tổng thể, thứ tự chung, nhân vật |
| Phần 1 | `01_standing.html` | Haru (áo khoác có mũ) | Điểm tiếp xúc, khớp gấp (độ dày × góc), hướng đỉnh, bóng hình khối lớn, bóng bậc thang (chiều cao ÷ tan) |
| Phần 2 | `02_frills.html` | Sia (váy hầu gái) | Diềm xếp (tỷ lệ gấp nếp), thắt, nét lớn trước, trang trí đối xứng (khoảng cách × tan), bóng lẫn lộn |
| Phần 3 | `03_sitting.html` | Moa (blazer) | Vải thừa ở mỗi khớp, nếp cố định ở cúc, vải cứng, váy xếp li tỏa ra (chu vi ÷ số lượng), thứ tự chồng lớp và bản đồ độ sâu |
| Phần 4 | `04_light_dir.html` | Cả ba người mẫu | Hướng ánh sáng, ánh sáng từ dưới, ánh sáng bên (khoảng cách × tan), góc nhìn từ trên xuống ((1 + cos φ) ÷ 2), chiếu lại bằng bản đồ pháp tuyến |
| Phần 5 | `practice/index.html` | — | Phòng thực hành: Thám tử điểm tiếp xúc · Xưởng diềm xếp · Phòng ánh sáng · Bàn bài tập |

Vai trò: người mẫu Haru, Sia, Moa / họa sĩ AbaBot, Ruồi giấm / hội đồng X1–X3 / giải thích Tiến sĩ.

Mỗi phần kết thúc bằng mục **Tự tạo bằng prompt**: hai bài thực hành (A: yêu cầu đã tạo tranh trên trang này → B: câu chỉ đổi một nguyên lý, kết quả dự kiến và điều cần kiểm tra), hộp ghép yêu cầu của riêng bạn, tranh so sánh và bảng kiểm tra. Nội dung thực hành nằm trong `build/make_lab.py`, yêu cầu vẽ tranh kết quả B nằm trong `docs/image_requests_make/` (`build/make_requests_make.py`). Tranh tham khảo nằm trong `assets/refs/`.

## Tạo và kiểm tra
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 tranh (6 pixel art bìa + 20 tranh anime trong bài, Genspark) nằm trong `assets/img/{khóa}.webp`. Tranh bìa là WebP không mất dữ liệu, phóng to lưới 480×270 gấp 4 lần. Yêu cầu tạo tranh nằm trong `docs/image_requests/`.

## Nguồn
Cấu trúc bài tập tham khảo chương 3 (phần thực hành) của sách hướng dẫn của Tate Naoto『デジタルツールで描く！服のシワと影の描き方』(Mynavi) và PDF đặc biệt của nhà xuất bản. Các công thức số được thêm vào để minh họa nguyên lý. Nguồn của phần liên hệ AI (ước lượng tư thế, ControlNet, IC-Light, DDPM) nằm ở chân trang của mỗi trang.

Tên, thiết lập và tranh của nhân vật thuộc quyền của tác giả Ahn Sangsun; không được sử dụng khi chưa có sự cho phép.

---

<a id="en"></a>

# Character Drawing Lab Where Structure Comes First 02 · Practical part — Adding wrinkles and shadows yourself

This is a commentary series in which you add **contact points → wrinkles → shadows** yourself to unwrinkled line art. It carries the principles of the Basics ([Character Drawing Lab Where Structure Comes First](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) into real drawings.

- Site: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html (GitHub Pages, main root)
- Author: Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Language

This series is available in the original Korean and six translated editions.

- To choose: use the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in the browser.
- Automatic switching: on your first visit to a Korean page, if your browser language is a supported one, you are moved to that language edition. If you open a translated address, it opens as is.
- Add `?lang=en` (and so on) to the end of the address to open directly in that language.
- Translated files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Structure
| Part | Files | Model | Content |
|---|---|---|---|
| Contents | `index.html` | — | Reading order, the big picture, the common flow of steps, characters |
| Part 1 | `01_standing.html` | Haru (hooded jacket) | Contact points, bent joints (thickness × angle), top direction, large-form shadow, step shadow (height ÷ tan) |
| Part 2 | `02_frills.html` | Sia (maid outfit) | Frills (gather ratio), tightening, big lines first, paired decorations (distance × tan), mixed shadows |
| Part 3 | `03_sitting.html` | Moa (blazer) | Fabric left at each joint, button-fixed wrinkles, stiff fabric, flared skirt wrinkles (circumference ÷ count), overlap order and depth map |
| Part 4 | `04_light_dir.html` | All three models | Light direction, bottom light, side light (distance × tan), viewing angle from above ((1 + cos φ) ÷ 2), relighting with normal maps |
| Part 5 | `practice/index.html` | — | Practice Studio: Contact Detective · Frill Workshop · Light Room · Homework Desk |

Roles: models Haru, Sia, and Moa / painters AbaBot and the Fruit Fly Researcher / evaluators X1–X3 / commentary by the Doctor.

Each part ends with a section called **Make it yourself with prompts**: two exercises (A: the prompt that produced the picture on this page → B: a prompt that changes just one principle, with the expected result and what to check), a box for assembling your own prompt, comparison pictures, and a checklist. The exercise content lives in `build/make_lab.py`; the image requests for the B results are in `docs/image_requests_make/` (`build/make_requests_make.py`). Reference pictures are in `assets/refs/`.

## Making and checking
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
The 26 pictures (6 pixel-art cover images + 20 anime-style body images, made with Genspark) are in `assets/img/{key}.webp`. The cover images are lossless WebP enlarged 4× from a 480×270 grid. The requests are in `docs/image_requests/`.

## Sources
The structure of the exercises draws on Naoto Date's guide『デジタルツールで描く！服のシワと影の描き方』(Mynavi), Chapter 3 (practical part) and the publisher's bonus PDF. The numerical formulas were added to show the principles. The sources for the AI connections (pose estimation, ControlNet, IC-Light, DDPM) are in the footer of each page.

The character names, settings, and pictures may not be used without the permission of the copyright holder, Ahn Sangsun.

---

<a id="zh"></a>

# 结构先行 研究室 02 · 实践篇——亲手加入褶皱与阴影

这是一个研究室解说系列，在无褶皱的线稿中按**接点 → 褶皱 → 阴影**的顺序亲自加入。将基础篇（[先看结构的角色绘画研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)）的原理应用到实际画作中。

- 网站：https://adminmrobo.github.io/structure_first_drawing_lab_02/（GitHub Pages，main 根目录）
- 作者：安相善（(株)M-Robo 社长） · [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 语言

本系列可以用韩语原版和 6 种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，会切换到该语言版本。直接打开翻译版地址时则原样打开。
- 在网址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 构成
| 部 | 文件 | 模特 | 内容 |
|---|---|---|---|
| 目录 | `index.html` | — | 阅读顺序、整体概览、共同流程、登场人物 |
| 第 1 部 | `01_standing.html` | 小哈鲁（连帽外套） | 接点、弯曲的关节（厚度 × 角度）、顶端方向、大形体阴影、层差阴影（高度 ÷ tan） |
| 第 2 部 | `02_frills.html` | 西娅（女仆装） | 荷叶边（收褶比例）、收紧、先画大线条、成对装饰（距离 × tan）、混合阴影 |
| 第 3 部 | `03_sitting.html` | 茉雅（西装外套） | 每个关节处残留的布料、纽扣固定的褶皱、挺括的布料、散开的褶裙（周长 ÷ 个数）、重叠顺序和深度图 |
| 第 4 部 | `04_light_dir.html` | 三位模特全部 | 光源方向、下方光、侧光（距离 × tan）、从上方看的角度（(1 + cos φ) ÷ 2）、用法线贴图重新打光 |
| 第 5 部 | `practice/index.html` | — | 实战练习室：接点侦探 · 荷叶边工坊 · 灯光室 · 作业桌 |

角色：模特小哈鲁·西娅·茉雅 / 画家算盘宝·果蝇研究员 / 评审团 X1~X3 / 讲解博士。

每部末尾都有**用提示词亲自制作**一节。包含 2 个练习（A：制作本页图片所用的提示词 → B：只改变一个原理的句子，附预期结果与检查要点）、组装自己提示词的方框、对比图与检查表。练习内容见 `build/make_lab.py`，B 结果图请求见 `docs/image_requests_make/`（`build/make_requests_make.py`）。参考图在 `assets/refs/`。

## 制作与检查
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
图片共 26 张（封面 6 张像素画 + 正文 20 张动画风，Genspark）位于 `assets/img/{键}.webp`。封面是将 480×270 网格放大 4 倍的无损 WebP。提示词在 `docs/image_requests/`。

## 出处
练习构成参考了 Date Naoto『デジタルツールで描く！服のシワと影の描き方』（Mynavi）第 3 章实践篇及出版社特典 PDF。数字算式是为展示原理而补充的。AI 联系的出处（姿态估计、ControlNet、IC-Light、DDPM）见各页脚注。

角色名称、设定与图片的著作权归作者安相善所有，未经许可不得使用。

---

<a id="ja"></a>

# 構造から描く研究室 02 · 実践編 — しわと影を直接入れてみる

しわのない線画に**接点 → しわ → 影**の順で直接入れていく研究室の解説シリーズです。基礎編（[構造から見るキャラクター描き方研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)）の原理を実際の絵に移します。

- サイト：https://adminmrobo.github.io/structure_first_drawing_lab_02/（GitHub Pages、main のルート）
- 文：アン・サンソン（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 言語

このシリーズは韓国語の原本と外国語版6つで読めます。

- 選び方：画面最上部のメニューにある🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であればその言語版に移動します。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 構成
| 部 | ファイル | モデル | 内容 |
|---|---|---|---|
| 目次 | `index.html` | — | 読む順序、全体像、共通して流れる順序、登場人物 |
| 1部 | `01_standing.html` | ハル（フーディー） | 接点、曲がった関節（厚さ × 角度）、頂点の向き、大きな形の影、段差の影（高さ ÷ tan） |
| 2部 | `02_frills.html` | シア（メイド服） | フリル（ギャザー比率）、締め付け、大きな線を先に、対の飾り（距離 × tan）、混ざった影 |
| 3部 | `03_sitting.html` | モア（ブレザー） | 関節ごとに残る布、ボタン留めのしわ、張りのある布、広がったしわのスカート（周囲 ÷ 本数）、重なりの順序・深さの地図 |
| 4部 | `04_light_dir.html` | 三人とも | 光の方向、下からの光、横からの光（距離 × tan）、上から見た角度((1 + cos φ) ÷ 2)、法線マップでの再照明 |
| 5部 | `practice/index.html` | — | 実践練習場：接点探偵 · フリル工房 · 照明室 · 宿題机 |

役割：モデル ハル・シア・モア / 画家 アバボット・ショウジョウバエ / 評価団 X1〜X3 / 解説 博士。

各部の末尾には**プロンプトで自分で作ってみる**の節があります。実習は2つずつ（A：このページの絵を作った依頼文 → B：原理を1つだけ変える文、予想される結果と確認すること）、自分の依頼文を組み立てる箱、比較の絵とチェックリストです。実習の内容は `build/make_lab.py`、B の結果画像の依頼は `docs/image_requests_make/`（`build/make_requests_make.py`）。参考画像は `assets/refs/`。

## 作成・点検
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
絵26枚（表紙6枚のピクセルアート＋本文20枚のアニメ風、Genspark）は `assets/img/{キー}.webp` にあります。表紙は480×270の格子を4倍に拡大した可逆WebPです。依頼文は `docs/image_requests/`。

## 出典
練習の構成はダテ・ナオト『デジタルツールで描く！服のシワと影の描き方』（マイナビ）第3章の実践編と出版社の特典PDFを参考にしました。数式は原理を示すために付け加えたものです。AIとのつながりの出典（ポーズ推定、ControlNet、IC-Light、DDPM）は各ページのフッターにあります。

キャラクターの名前・設定・絵は、著作権者アン・サンソンの許可なく使用することはできません。

---

<a id="uz"></a>

# Tuzilmani avval chizish studiyasi 02 · amaliy qism — burmalar va soyalarni oʻzingiz qoʻshib koʻring

Bu — tutashuv nuqtasiz chiziqqa **tutashuv → burma → soya** tartibida oʻzingiz qoʻyib koʻradigan laboratoriya tahlillar seriyasi. Asosiy kurs ([Tuzilma avval koʻrib chizish laboratoriyasi](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/))dagi tamoyillar haqiqiy rasmga koʻchiriladi.

- Sayt: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html (GitHub Pages, main ildizi)
- Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjimada koʻrilishi mumkin.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlash kvadrati yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi tarjimaga oʻtiladi. Tarjima manzili orqali kirsangiz, u oʻz holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Tarjima fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Koʻrish |
|---|---|---|
| 한국어 | `index.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Koʻrish](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Tarkib
| Boʻlim | Fayllar | Model | Mazmun |
|---|---|---|---|
| Mundarija | `index.html` | — | Oʻqish tartibi, umumiy manzara, barcha boʻlimlarda takrorlanadigan tartib, personajlar |
| 1-boʻlim | `01_standing.html` | Haru (kapyushonli kurtka) | Tutashuv nuqtalari, bukilgan boʻgʻim (qalinlik × burchak), yuqori yoʻnalish, katta shakl soyasi, pogʻonali soya (balandlik ÷ tan) |
| 2-boʻlim | `02_frills.html` | Sia (xizmatchi koʻylak) | Fril (yigʻma nisbati), tortilish, avval katta chiziqlar, juft bezak (masofa × tan), aralash soyalar |
| 3-boʻlim | `03_sitting.html` | Moa (blazer) | Har bir boʻgʻimda qolgan mato, tugma bilan mahkamlangan burmalar, qattiq mato, yoyilgan yubka burmalari (aylana ÷ soni), qatlam tartibi va chuqurlik xaritasi |
| 4-boʻlim | `04_light_dir.html` | Uch model birga | Yorugʻlik yoʻnalishi, pastki yorugʻlik, yon yorugʻlik (masofa × tan), yuqoridan koʻrinish burchagi ((1 + cos φ) ÷ 2), normal xarita bilan qayta yoritish |
| 5-boʻlim | `practice/index.html` | — | Amaliy mashq maydoni: tutashuv tergovchisi · fril ustaxonasi · yorugʻlik xonasi · uy vazifa stoli |

Rollar: modellar Haru, Sia, Moa / rassomlar AbaBot, Meva pashshasi tadqiqotchisi / baholovchilar X1–X3 / izohlovchi Doktor.

Har bir boʻlim oxirida **prompt bilan oʻzingiz yaratib koʻring** boʻlimi bor: ikkitadan amaliy mashq (A: bu sahifadagi rasmni yaratgan soʻrov → B: bitta tamoyilni oʻzgartiruvchi jumla, kutilayotgan natija va tekshiriladigan narsalar), oʻz soʻrovingizni yigʻish qutisi, taqqoslash rasmlari va tekshiruv varaqasi. Mashq mazmuni `build/make_lab.py`da, B natijasi uchun rasm soʻrovlari `docs/image_requests_make/`da (`build/make_requests_make.py`). Havolali rasmlar `assets/refs/`da.

## Yaratish va tekshirish
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 ta rasm (6 ta muqova piksel san’ati + 20 ta asosiy matn anime uslubida, Genspark) `assets/img/{kalit}.webp`da. Muqova 480×270 panjarasi 4 barobar kattalashtirilib yoʻqotishsiz WebP qilingan. Soʻrovlar `docs/image_requests/`da.

## Manba
Mashq tuzilishi Tate Naoto’ning «デジタルツールで描く！服のシワと影の描き方» (Mynavi) qoʻllanmasining 3-bobi amaliy qismi va nashriyot maxsus PDF’iga asoslangan. Son formulalari tamoyilni koʻrsatish uchun qoʻshilgan. AI bilan bogʻlanish manbalari (poza bahosi, ControlNet, IC-Light, DDPM) har bir sahifa pastki qismida.

Personajlar nomi, sozlamasi va rasmlari muallif Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Студия «Сначала структура» 02 · практическая часть — складки и тени своими руками

Это серия-разбор лаборатории: на чистом контуре вы сами вносите **точки контакта → складки → тени**. Принципы базовой части ([Лаборатория «Рисование персонажа: сначала структура»](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) переносятся здесь на реальный рисунок.

- Сайт: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html (GitHub Pages, корень ветки main)
- Автор: Ан Сансон (генеральный директор M-Robo) · [О авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Язык

Эта серия доступна на корейском языке (оригинал) и ещё на шести языках.

- Выбор: кнопка 🌐 в верхнем меню или 🌐-баннер в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на этом языке. Адреса переводов открываются сразу.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть нужный язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Состав
| Часть | Файлы | Модель | Содержание |
|---|---|---|---|
| Оглавление | `index.html` | — | Порядок чтения, общая картина, общий ход, действующие лица |
| Часть 1 | `01_standing.html` | Хару (куртка с капюшоном) | Точки контакта, согнутые суставы (толщина × угол), направление макушки, тень крупной формы, тень от перепада (высота ÷ tan) |
| Часть 2 | `02_frills.html` | Сия (платье горничной) | Рюши (коэффициент сборки), стяжка, крупная линия первой, парные украшения (расстояние × tan), смешанные тени |
| Часть 3 | `03_sitting.html` | Моа (блейзер) | Лишняя ткань в каждом суставе, складки у пуговиц, жёсткая ткань, расклешённая юбка (окружность ÷ количество), порядок наложения и карта глубины |
| Часть 4 | `04_light_dir.html` | Все три модели | Направление света, свет снизу, свет сбоку (расстояние × tan), угол сверху ((1 + cos φ) ÷ 2), пересветка по карте нормалей |
| Часть 5 | `practice/index.html` | — | Практический полигон: детектив точек · мастерская рюш · световая комната · домашний стол |

Роли: модели Хару, Сия, Моа / художники АбаБот, Исследователь-дрозофила / жюри X1–X3 / комментарии Доктор.

В конце каждой части есть раздел **«Создать по промпту»**. Два практических задания (A: промпт, которым создана картинка этой страницы → B: фраза, меняющая один принцип, с ожидаемым результатом и тем, что проверить), коробка для сборки своего промпта, сравнительные картинки и контрольный список. Содержание заданий — в `build/make_lab.py`, запросы на картинки B — в `docs/image_requests_make/` (`build/make_requests_make.py`). Референсы — в `assets/refs/`.

## Создание и проверка
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 картинок (6 пиксель-арт для обложки + 20 в аниме-стиле для текста, Genspark) лежат в `assets/img/{ключ}.webp`. Обложка — сетка 480×270, увеличенная в 4 раза, в формате WebP без потерь. Запросы — в `docs/image_requests/`.

## Источник
Структура упражнений основана на 3-й главе практического пособия Дате Наото «デジタルツールで描く！服のシワと影の描き方» (Mynavi) и приложении-PDF от издательства. Числовые формулы добавлены для наглядности принципа. Источники по связи с ИИ (оценка позы, ControlNet, IC-Light, DDPM) — в подвале каждой страницы.

Имена персонажей, сеттинг и иллюстрации принадлежат автору Ан Сансону; без его разрешения использовать нельзя.

---

<a id="vi"></a>

# Vẽ cấu trúc trước · Phòng thí nghiệm 02 · Phần thực hành — Thử tự thêm nếp gấp và bóng

Đây là loạt bài giải thích từ phòng nghiên cứu, hướng dẫn đưa **điểm tiếp xúc → nếp → bóng** vào tranh phác thảo không nếp. Nó áp dụng nguyên lý của phần cơ bản ([Phòng nghiên cứu vẽ nhân vật nhìn cấu trúc trước](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/)) vào tranh thực tế.

- Trang: https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html (GitHub Pages, thư mục gốc main)
- Tác giả: Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/structure_first_drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc
| Phần | Tệp | Mô hình | Nội dung |
|---|---|---|---|
| Nội dung | `index.html` | — | Thứ tự đọc, bức tranh tổng thể, thứ tự chung, nhân vật |
| Phần 1 | `01_standing.html` | Haru (áo khoác có mũ) | Điểm tiếp xúc, khớp gấp (độ dày × góc), hướng đỉnh, bóng hình khối lớn, bóng bậc thang (chiều cao ÷ tan) |
| Phần 2 | `02_frills.html` | Sia (váy hầu gái) | Diềm xếp (tỷ lệ gấp nếp), thắt, nét lớn trước, trang trí đối xứng (khoảng cách × tan), bóng lẫn lộn |
| Phần 3 | `03_sitting.html` | Moa (blazer) | Vải thừa ở mỗi khớp, nếp cố định ở cúc, vải cứng, váy xếp li tỏa ra (chu vi ÷ số lượng), thứ tự chồng lớp và bản đồ độ sâu |
| Phần 4 | `04_light_dir.html` | Cả ba người mẫu | Hướng ánh sáng, ánh sáng từ dưới, ánh sáng bên (khoảng cách × tan), góc nhìn từ trên xuống ((1 + cos φ) ÷ 2), chiếu lại bằng bản đồ pháp tuyến |
| Phần 5 | `practice/index.html` | — | Phòng thực hành: Thám tử điểm tiếp xúc · Xưởng diềm xếp · Phòng ánh sáng · Bàn bài tập |

Vai trò: người mẫu Haru, Sia, Moa / họa sĩ AbaBot, Ruồi giấm / hội đồng X1–X3 / giải thích Tiến sĩ.

Mỗi phần kết thúc bằng mục **Tự tạo bằng prompt**: hai bài thực hành (A: yêu cầu đã tạo tranh trên trang này → B: câu chỉ đổi một nguyên lý, kết quả dự kiến và điều cần kiểm tra), hộp ghép yêu cầu của riêng bạn, tranh so sánh và bảng kiểm tra. Nội dung thực hành nằm trong `build/make_lab.py`, yêu cầu vẽ tranh kết quả B nằm trong `docs/image_requests_make/` (`build/make_requests_make.py`). Tranh tham khảo nằm trong `assets/refs/`.

## Tạo và kiểm tra
```bash
python3 build/build.py          # 페이지 다시 만들기
python3 build/check_numbers.py  # 숫자 검산
python3 build/make_og.py        # 공유 미리보기
python3 -m http.server 8765 &   # 아래 두 점검은 로컬 서버 필요
python3 build/check_pages.py    # 콘솔 오류·패널·390/1280px 넘침
python3 build/check_missions.py # 연습장 미션 판정
python3 build/make_requests.py  # 그림 요청 꾸러미(docs/image_requests)
```
26 tranh (6 pixel art bìa + 20 tranh anime trong bài, Genspark) nằm trong `assets/img/{khóa}.webp`. Tranh bìa là WebP không mất dữ liệu, phóng to lưới 480×270 gấp 4 lần. Yêu cầu tạo tranh nằm trong `docs/image_requests/`.

## Nguồn
Cấu trúc bài tập tham khảo chương 3 (phần thực hành) của sách hướng dẫn của Tate Naoto『デジタルツールで描く！服のシワと影の描き方』(Mynavi) và PDF đặc biệt của nhà xuất bản. Các công thức số được thêm vào để minh họa nguyên lý. Nguồn của phần liên hệ AI (ước lượng tư thế, ControlNet, IC-Light, DDPM) nằm ở chân trang của mỗi trang.

Tên, thiết lập và tranh của nhân vật thuộc quyền của tác giả Ahn Sangsun; không được sử dụng khi chưa có sự cho phép.
