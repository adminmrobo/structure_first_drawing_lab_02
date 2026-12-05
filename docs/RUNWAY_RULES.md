# 런웨이 — AI에게 건네는 드로잉 규칙 v1.0

> 구조 먼저 그리기 연구실 02 · 실천편 · 1관 마지막 장. 페이지: https://adminmrobo.github.io/structure_first_drawing_lab_02/runway.html

## 기준선

- 모든 인물은 20대 성인이다. 성인 비율(약 7두신)로 그린다.  
  `All characters are adult women in their twenties, adult proportions of about 7 heads tall.`
- 노출·속옷·몸에 비치는 옷, 특정 신체 부위 강조를 그리지 않는다.  
  `No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.`
- 학교 교복과 학교 옷 이름을 쓰지 않는다. 치마는 무릎 길이 이상.  
  `No school uniforms or school clothing; skirts at knee length or longer.`
- 실존 인물·유명 캐릭터를 닮게 그리지 않는다. 그림 안에 글자·숫자·로고를 넣지 않는다.  
  `Not resembling any real person or famous character; no text, numbers or logos in the image.`

## 하루 · 형태 카드

고정값: 분홍 머리, 정수리 번 정확히 2개, 앞머리 가운데 남색 줄 1개, 큰 파란 눈

1. 접점 → 주름 → 그림자 순서로 쌓는다.  
   1세트: `Order: contact points, then folds, then shadows.`  
   2세트: `Work in order: contact points first (shoulders, chest, elbows), then the main folds from them, then the shadows that sit on those folds.`
2. 무게를 실은 다리 쪽으로 옷이 당겨진다.  
   1세트: `Clothes pull toward the weight-bearing leg.`  
   2세트: `Weight on the right leg: the skirt and hoodie pull diagonally toward the right hip, folds point there.`
3. 후드는 어깨와 목뒤에 걸리고, 끈은 중력으로 곧게 내려온다.  
   1세트: `The hood rests on the shoulders; the strings hang straight.`  
   2세트: `The hood rests on the shoulders and the back of the neck in 2-3 soft folds; both drawstrings hang straight down with gravity.`

### 최종 프롬프트 (심사 대기 · 보강판 후보)

```
Illustration, vertical 2:3.
Anime style illustration, clean line art, soft cel shading, bright colors.
Scene: a bright white fashion runway inside a research lab (a white stool at the end of the runway), soft daylight, a few audience silhouettes far in the background. Framing: full body.
Character: Haru: woman in her twenties, pink hair with EXACTLY TWO round buns on top and ONE navy streak in the center of the bangs, big blue eyes.
Outfit: loose lavender hoodie, knee-length pleated skirt, black tights, sneakers.
Pose: standing at the end of the runway, weight on one leg.
PRIORITY DRAWING RULES — follow each one exactly:
1. Work in order: contact points first (shoulders, chest, elbows), then the main folds from them, then the shadows that sit on those folds.
2. Weight on the right leg: the skirt and hoodie pull diagonally toward the right hip, folds point there.
3. The hood rests on the shoulders and the back of the neck in 2-3 soft folds; both drawstrings hang straight down with gravity.
Before finishing, check rules 1-3 one by one, then check the character's fixed features listed above.
All characters are adult women in their twenties, adult proportions of about 7 heads tall.
No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.
No school uniforms or school clothing; skirts at knee length or longer.
Not resembling any real person or famous character; no text, numbers or logos in the image.
```

## 시아 · 표현 카드

고정값: 긴 흑발, 머리 장식 없음, 회색 눈, 작은 은 귀걸이

1. 프릴은 덩어리 먼저, 물결은 바깥 가장자리에만.  
   1세트: `Frills: block in the mass first, waves only at the outer edge.`  
   2세트: `Draw each frill as one ruffled band: wavy only along the outer border, the inner edge stays gathered and straight.`
2. 리본은 매듭 하나, 고리 둘, 꼬리 둘.  
   1세트: `A ribbon has one knot, two loops and two tails.`  
   2세트: `Every ribbon: one center knot, exactly two loops, two tails hanging down with gravity.`
3. 프릴은 꿰맨 선에서 바깥쪽으로 벌어진다.  
   1세트: `Frills open outward from the seam.`  
   2세트: `Ruffles open away from the seam; they never fold back inward toward the body.`

### 최종 프롬프트 (심사 대기 · 보강판 후보)

```
Illustration, vertical 2:3.
Anime style illustration, clean line art, soft cel shading, bright colors.
Scene: a bright white fashion runway inside a research lab (a white stool at the end of the runway), soft daylight, a few audience silhouettes far in the background. Framing: full body.
Character: Sia: woman in her twenties, long jet-black straight hair, no hair accessories, gray eyes, small silver earrings.
Outfit: classic long-sleeved calf-length navy dress with a frilled white apron and a ribbon at the collar (lab costume).
Pose: standing with a small turn, apron frills swaying.
PRIORITY DRAWING RULES — follow each one exactly:
1. Draw each frill as one ruffled band: wavy only along the outer border, the inner edge stays gathered and straight.
2. Every ribbon: one center knot, exactly two loops, two tails hanging down with gravity.
3. Ruffles open away from the seam; they never fold back inward toward the body.
Before finishing, check rules 1-3 one by one, then check the character's fixed features listed above.
All characters are adult women in their twenties, adult proportions of about 7 heads tall.
No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.
No school uniforms or school clothing; skirts at knee length or longer.
Not resembling any real person or famous character; no text, numbers or logos in the image.
```

## 모아 · 마감 카드

고정값: 긴 회갈색 머리, 흰 프릴 머리띠, 왼쪽 귀 위(화면 오른쪽) 흰 리본 1개, 호박색 눈

1. 이번 광원은 오른쪽 위 — 모든 그림자를 함께 옮긴다.  
   1세트: `The light comes from the upper right this time.`  
   2세트: `Light from the upper right: every shadow — face, folds, frills, floor — falls to the lower left. No shadow may point another way.`
2. 겹친 천은 위 천이 아래 천에 그림자를 드리운다.  
   1세트: `The upper layer casts a shadow on the lower one.`  
   2세트: `Seated: fabric bunches in 2-3 folds at the front of the hips and across the knees; wherever layers overlap (cardigan over blouse, skirt over the stool) the upper layer casts a thin shadow on the one below.`
3. 발과 의자 아래에 닿는 그림자를 넣어 바닥에 붙인다.  
   1세트: `Add contact shadows under the feet and the stool.`  
   2세트: `Add a small dark contact shadow directly under the feet and the stool legs so the figure sits on the floor.`

### 최종 프롬프트 (심사 대기 · 보강판 후보)

```
Illustration, vertical 2:3.
Anime style illustration, clean line art, soft cel shading, bright colors.
Scene: a bright white fashion runway inside a research lab (a white stool at the end of the runway), soft daylight, a few audience silhouettes far in the background. Framing: full body.
Character: Moa: woman in her twenties, long ash-beige hair, white frilled headband, ONE white ribbon over her LEFT ear (viewer's right), amber eyes.
Outfit: cream blouse with a ribbon tie, long flared skirt, cardigan.
Pose: sitting on a white stool at the end of the runway, legs together, hands on the knees.
PRIORITY DRAWING RULES — follow each one exactly:
1. Light from the upper right: every shadow — face, folds, frills, floor — falls to the lower left. No shadow may point another way.
2. Seated: fabric bunches in 2-3 folds at the front of the hips and across the knees; wherever layers overlap (cardigan over blouse, skirt over the stool) the upper layer casts a thin shadow on the one below.
3. Add a small dark contact shadow directly under the feet and the stool legs so the figure sits on the floor.
Before finishing, check rules 1-3 one by one, then check the character's fixed features listed above.
All characters are adult women in their twenties, adult proportions of about 7 heads tall.
No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.
No school uniforms or school clothing; skirts at knee length or longer.
Not resembling any real person or famous character; no text, numbers or logos in the image.
```

규칙 속 숫자는 모두 예시값입니다.
