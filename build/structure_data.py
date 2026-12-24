# -*- coding: utf-8 -*-
"""구조 분해 페이지의 자료. 좌표는 600×900 그림에서 눈으로 짚은 위치이고, 비율과 각도는 이 좌표로 계산한다."""
import math
def D(a, b): return math.hypot(a[0]-b[0], a[1]-b[1])
def tilt(a, b):
    t = math.degrees(math.atan2(b[1]-a[1], b[0]-a[0])); return "거의 수평" if abs(t) < 1.5 else f"{abs(t):.0f}°, 화면 {'오른쪽' if t > 0 else '왼쪽'}이 낮음"
HARU = "Haru, an adult woman in her twenties, long straight pink hair with navy streaks, one thick navy streak down the center of the bangs, two round hair buns, blue eyes"
SIA = "Sia, an adult woman in her twenties, long straight jet-black hair, gray eyes, small silver drop earrings"
MOA = "Moa, an adult woman in her twenties, long wavy ash-beige hair, white frilled headband, white ribbon over her LEFT ear (viewer's right), amber eyes"
DOC = "the Professor, an adult man in his thirties, spiky charcoal hair with a white streak at the front, very thick black eyebrows, teal rectangular glasses"
TEA = "the Art Teacher, an adult woman in her late thirties, chin-length dark navy bob, a small yellow pencil-shaped hairpin on the viewer's right, calm narrow eyes"
def P(c,*d,w=5): return [("path",q,c,w) for q in d]
def L(c,*p,w=3): return [("line",list(q),c,w) for q in p]
def dots(c,r,*p): return [("dot",q,c,r) for q in p]
def cir(cx,cy,r,c="T"): return P(c,f"M{cx-r},{cy} a{r},{r} 0 1,0 {2*r},0 a{r},{r} 0 1,0 {-2*r},0")
def ew(p): return max(x for x,_ in p)-min(x for x,_ in p)
def eh(p): return max(y for _,y in p)-min(y for _,y in p)
def face_o(cx,top,eye,hw,chin,cc=None):
    k=cx if cc is None else cc
    return P("out",f"M{cx},{top} C{cx-hw*.8:g},{top} {cx-hw-8},{eye-90} {cx-hw},{eye} C{cx-hw+3},{eye+(chin-eye)*.5:g} {k-hw*.6:g},{chin-28} {k},{chin} C{k+hw*.6:g},{chin-28} {cx+hw-3},{eye+(chin-eye)*.5:g} {cx+hw},{eye} C{cx+hw+8},{eye-90} {cx+hw*.8:g},{top} {cx},{top}Z",w=3)
FT="구조 분해 방식은 18편 포즈 구조도에서 이어졌습니다. 자리는 자동 추출이 아니라 그림을 보고 직접 짚었습니다."
APR=", wearing a black dress with a white frilled apron and a gray bow";HOOD=", wearing a lavender hoodie and a white lab coat";CARD=", wearing a camel cardigan over a white blouse with a plaid bow"
def wig(who,style,eyes): return who.split(", an adult")[0]+", an adult woman in her twenties; HAIRSTYLE CHANGE (a wig, ignore the hairstyle of the reference): "+style+"; "+eyes+" eyes"
def hx(*ps): return [("poly",p,"eye",.16) for p in ps]
def br(a,b): return f"{abs(math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))):.0f}°"
CLOSE="Framing: close-up portrait, the head fills most of the picture, cropped at the upper chest; not a full-body picture."
UP="Framing: upper body from the top of the head to the waist, the figure fills the picture; not a full-body picture."
FULL="Framing: full body, head to toe inside the frame, front view."
FACE_EN="It is a facial expression map: red lines = eyebrows, blue shapes = eyes with filled blue irises, orange shape = mouth, golden dots = sweat drops, golden lines = tears, magenta lines = symbols such as blush, gloom or trembling, golden arrow = gaze direction, green = glasses, yellow = the character's right arm and hand, red limb with dots = left arm and hand, teal = face center and eye level, gray = outlines."
META = dict(repo="structure_first_drawing_lab_02", series="구조 먼저 그리기 연구실 02 · 실천편", short="실천편", h1="구조 분해 — 완성 그림에서 주름과 그림자를 다시 꺼낸다",
 desc="완성 그림 6장에서 당기는 자리, 주름의 방향, 그림자의 모양을 꺼내고, 그 구조를 문장으로 옮겨 다시 만듭니다.",
 lead="선화에 접점, 주름, 그림자를 차례로 넣어 보았습니다. 이번에는 완성된 그림에서 그 세 층을 거꾸로 벗겨 냅니다.",
 how="그림마다 완성 그림, 구조만, 겹쳐 보기를 나란히 놓았습니다. 빨간 점은 당기거나 눌린 자리, 주황 선은 당겨진 주름, 파란 선은 모이거나 늘어진 주름, 회색 면은 그림자입니다.",
 note="앞서 만든 옷장 편에서 겉선이 많으면 AI가 옷의 경계를 잘못 읽는 일이 있었습니다. 그래서 이번 구조도에는 몸을 간단한 막대로만 그리고, 옷의 겉선을 거의 뺐습니다.",
 key=[("con","당기거나 눌린 자리"),("ten","당겨진 주름"),("fold","모이거나 늘어진 주름"),("add","새로 더할 주름"),("sh","그림자"),("sun","빛이나 무게의 방향"),("out","몸")],
 guide_en="It is a cloth map on a simple gray stick body (gray lines are only the body pose, not clothing edges): red dots = where the cloth is pulled or pressed, orange = tension folds, blue = gathered or hanging folds and wavy hems, magenta dashes = folds that must also be drawn, dark gray areas = shadows, golden arrow = light or weight direction.",foot=FT)
def stick(hd,ps): return [("ell",*hd)]+P("out",*ps,w=5)
def cnt(s): return [("당기거나 눌린 자리",f"{sum(1 for x in s if x[0]=='dot')}곳",""),("당겨진 주름",f"{sum(1 for x in s if x[0]=='path' and x[2]=='ten')}줄",""),("모이거나 늘어진 주름",f"{sum(1 for x in s if x[0]=='path' and x[2]=='fold')}줄","고른 큰 흐름만 셌습니다.")]
hb=stick((293,90,43,62),["M230,195 L365,195 M297,155 L280,410 L245,410 M280,410 L310,410","M230,195 L172,268 L212,345","M365,195 L370,320 L370,460","M245,410 L270,600 L275,770 L250,830","M310,410 L355,600 L375,780 L370,850"])
sb=lambda x0,y0,x1,y1: stick((298,88,45,65),["M250,185 L355,185 M300,155 L305,300",f"M250,185 L235,290 L{x0},{y0}",f"M355,185 L380,290 L{x1},{y1}","M290,600 L272,770 L265,840","M335,600 L335,770 L345,840"])
c1=hb+P("ten","M175,265 L222,232","M176,282 L212,318","M272,425 L228,470","M288,428 L315,490","M350,600 L318,612")+P("fold","M182,262 L205,272","M228,392 Q240,375 250,392","M262,395 Q275,378 288,396","M258,735 Q275,748 295,735","M355,745 Q375,760 398,742")+dots("con",9,(170,268),(215,345),(280,418),(352,598))
c2=hb+[("poly",p,"sh",.45) for p in ([(212,195),(240,200),(236,350),(206,586),(180,570),(205,360),(166,275)],[(258,150),(292,150),(290,118),(262,95)],[(222,430),(252,430),(292,600),(288,725),(256,725),(248,590)],[(300,440),(325,470),(340,592),(385,735),(352,735),(318,600)],[(0,686),(60,702),(165,758),(340,832),(338,862),(200,835),(70,800),(0,782)])]+[("line",[(585,120),(450,210)],"sun",9,"",True)]
c3=sb(168,405,445,405)+P("ten","M178,415 Q300,505 438,412","M186,432 Q300,540 434,432","M168,415 L108,548","M175,425 L150,560","M448,415 L508,545","M440,425 L465,560")+P("fold","M285,305 L262,350","M302,305 L297,360","M322,305 L327,360","M342,305 L362,350","M100,568 Q115,600 135,580 Q155,612 180,592 Q210,622 240,602 Q280,628 315,606 Q360,626 400,602 Q430,616 455,594 Q485,604 508,566")+dots("con",9,(170,408),(446,406),(278,292),(357,292))
c4=sb(138,395,468,415)+P("ten","M140,402 L110,495","M146,405 L175,540","M466,425 L500,515","M460,428 L430,545")+P("fold","M95,508 Q105,522 118,520 Q130,535 145,532 Q160,548 178,545 Q200,562 222,558 Q250,574 280,570 Q310,578 340,572 Q370,574 398,562 Q425,560 445,546 Q470,542 485,528 Q500,526 510,518")+dots("con",9,(138,398),(466,418),(285,298),(365,298))
c4g=[x for x in c4 if not (x[0]=="path" and x[2]=="fold")]+P("add","M95,508 Q108,560 128,524 Q150,580 176,546 Q205,600 236,562 Q275,612 310,572 Q350,606 384,564 Q415,588 440,546 Q468,566 485,526 Q505,545 512,516",w=6)
c5=sb(142,403,470,408)+[("poly",p,"sh",.42) for p in ([(285,158),(330,158),(338,188),(280,188)],[(258,612),(355,612),(350,765),(262,765)],[(120,830),(200,806),(310,798),(420,808),(482,830),(400,856),(300,868),(190,856)])]+P("ten","M145,408 L112,500","M150,410 L172,545","M155,408 L235,430","M468,412 L500,520","M464,414 L440,545","M460,412 L395,430")+P("fold","M288,320 L275,430","M305,320 L308,440","M330,320 L350,430","M100,505 Q115,545 138,530 Q160,575 190,560 Q230,592 270,582 Q320,602 370,585 Q410,592 440,562 Q475,568 495,535 Q515,545 526,520")+[("line",[(120,20),(120,130)],"sun",9,"",True),("line",[(490,20),(490,130)],"sun",9,"",True)]+dots("con",9,(142,403),(470,408),(288,298),(355,298))
c6=stick((298,108,43,62),["M235,205 L365,205 M298,170 L310,420 L280,420 M310,420 L345,420","M235,205 L205,330 L272,250","M365,205 L385,330 L400,450","M280,420 L250,600 L235,770 L232,850","M345,420 L335,600 L335,750 L375,820"])+P("out","M262,215 L275,320 M255,215 L195,325 M195,325 L282,320 L262,455 L170,430 Z",w=3)+P("ten","M248,212 L222,245","M255,218 L240,262","M210,325 L250,292","M214,336 L258,325","M250,590 L275,600")+P("fold","M225,735 Q245,745 262,732","M312,722 Q330,732 350,720","M188,420 Q215,440 250,440")+[("line",[(215,470),(215,560)],"sun",8,"",True)]+dots("con",9,(255,205),(270,250),(206,330))
c6g=c6+[("path",q,"add",5,"12 9") for q in ("M262,205 L285,240","M266,200 L300,220","M245,205 L215,215")]
JK=", wearing a white lab coat over a lavender hoodie, blue jeans and lavender slip-on shoes";DR=", wearing a black short-sleeved dress with a white frilled apron, a petticoat frill under the hem, white stockings and black shoes"
ITEMS=[
dict(id="hip",key="sts2_hip",img="pr1_haru_guided",name="허리에 손을 얹은 하루 — 굽힌 팔꿈치에서 시작",lead="주름 없는 선화에서 완성한 그림입니다. 당긴 자리는 팔꿈치와 골반입니다.",**{"from":("01_standing.html","1부")},
 s=c1,n=cnt(c1),
 pr=[("걸린 자리","굽힌 오른팔 팔꿈치와 다리가 갈라지는 곳입니다.","Contact: the bent right elbow, the right hand on the hip, and the point where the legs meet."),("주름","두 곳에서 짧은 주름이 부챗살처럼 퍼집니다.","Folds: two or three short folds fan out from the elbow, and two folds spread down each thigh from the crotch."),("모임","바짓단과 후드티 밑단에 천이 모입니다.","Gathers: small stacked folds at the rolled cuffs and above the hoodie hem.")],
 fix=("흰 가운의 주름이 옅어 팔꿈치에서 당기는 힘이 약해 보입니다.","The folds at the elbow of the white coat are drawn with clear gray lines."),
 to="모아로 옮기기",who=MOA+JK.replace("lavender hoodie","camel sweater").replace("lavender slip-on","brown loafer"),ref="moa_anime_base.png",why="오른손이 허리에 놓이는지, 팔꿈치 주름이 함께 옮겨지는지 봅니다."),
dict(id="side",key="sts2_side",img="mk1_2_haru_light_right_retry",name="오른쪽 빛 — 몸의 반이 그늘에 든다",lead="빛이 한쪽에서 세게 오면 그림자가 면으로 뚝 끊깁니다.",**{"from":("01_standing.html","1부")},
 s=c2,n=[("그림자 덩어리",f"{sum(1 for x in c2 if x[0]=='poly')}개","얼굴, 소매와 자락, 두 다리, 바닥입니다."),("빛의 방향","화면 오른쪽 위",""),("바닥 그림자","화면 왼쪽으로 길게","빛의 반대쪽입니다.")],
 pr=[("빛","화면 오른쪽 위에서 강하게 옵니다.","Light: one strong hard light from the viewer's upper right."),("그림자","화면 왼쪽 소매와 자락이 통째로 어둡습니다.","Shadow: the sleeve and coat panel on the viewer's left are one flat dark shape with a crisp edge; each leg is dark on its left half."),("바닥","긴 그림자가 왼쪽으로 뻗습니다.","Floor: one long cast shadow stretches to the viewer's left.")],
 fix=("바닥 그림자의 모양이 몸의 모양과 잘 맞지 않습니다.","The cast shadow on the floor clearly repeats the silhouette of her body and coat."),
 to="시아로 옮기기",who=SIA+", wearing a white lab coat over a light gray sweater, blue jeans and white sneakers, right hand on the hip",ref="sia_anime_base.png",why="그림자를 면으로 준 구조도가 문장보다 얼마나 정확한지 봅니다."),
dict(id="cinch",key="sts2_cinch",img="mk2_2_sia_tight_waist_retry2",name="조인 허리 — 두 손과 허리가 천을 나눠 당긴다",lead="허리에서 모이고, 두 손에서 다시 당겨집니다.",**{"from":("02_frills.html","2부")},
 s=c3,n=cnt(c3),
 pr=[("걸린 자리","조인 허리와 치맛자락을 든 두 손입니다.","Contact: the tight waistband and both hands lifting the apron and skirt at the sides."),("당김","두 손 사이로 큰 U자 주름이 늘어집니다.","Tension: two large U-shaped folds hang across the apron between the two hands."),("모임","허리 바로 아래에 잔주름이 모입니다.","Gathers: four short vertical gathers directly below the waistband.")],
 fix=("허리 바로 아래의 잔주름이 짧고 옅습니다.","The gathers under the waistband are dense and about as long as a hand."),
 to="모아로 옮기기",who=MOA+DR,ref="moa_anime_base.png",why="허리의 잔주름과 손 사이의 U자 주름이 함께 나오는지 봅니다."),
dict(id="frill",key="sts2_frill",img="mk2_1_sia_shallow_frills_retry",name="얕은 프릴 — 물결의 높이가 풍성함을 정한다",lead="프릴이 얕으면 밑단이 띠처럼 납작해 보입니다.",**{"from":("02_frills.html","2부")},
 s=c4,g=c4g,n=[("프릴의 높이",f"치마 길이의 {15/290*100:.0f}%쯤","허리에서 밑단까지를 100%로 봅니다."),("뒤에 나올 위쪽 빛 그림의 프릴",f"{35/290*100:.0f}%쯤","같은 치마인데 두 배 넘게 깊습니다."),*cnt(c4)[:2]],
 pr=[("밑단","깊은 물결로 접힙니다.","Hem: a deep wavy frill, about eight large scallops around the hem."),("안쪽","물결의 안쪽 면이 보입니다.","Inside: the inner side of each wave is visible in light gray shadow."),("당김","두 손이 치마 양옆을 듭니다.","Tension: both hands lift the sides of the skirt, long folds run from each hand to the hem.")],
 fix=("물결이 너무 얕아 프릴이 아니라 흰 띠처럼 보입니다. 구조도에서 물결을 깊게 바꿨습니다.","The frill is thick and three-dimensional, never a flat white band."),
 to="프릴을 깊게 한 시아",who=SIA+DR,ref="sia_anime_base.png",why="물결 선의 깊이만 바꾼 구조도가 프릴의 풍성함을 바꾸는지 봅니다."),
dict(id="top",key="sts2_top",img="mk4_1_sia_top_light",name="위에서 오는 빛 — 튀어나온 것 아래가 어둡다",lead="빛이 바로 위에서 오면 턱 아래, 치마 아래, 발밑이 어두워집니다.",**{"from":("04_light_dir.html","4부")},
 s=c5,n=[("그림자 덩어리",f"{sum(1 for x in c5 if x[0]=='poly')}개","턱 아래, 치마 아래, 바닥입니다."),("바닥 그림자","발밑에 둥글게","빛이 바로 위에 있다는 뜻입니다."),*cnt(c5)[1:]],
 pr=[("빛","바로 위에서 비춥니다.","Light: a single overhead light directly above her head."),("그림자","튀어나온 것 아래에 떨어집니다.","Shadow: dark under the chin and on both legs just below the skirt."),("바닥","발밑에 타원으로 모입니다.","Floor: a round soft shadow centered under the feet.")],
 fix=("얼굴까지 고르게 밝아 위에서 오는 빛의 느낌이 약합니다.","The top of the hair is brightest, and the bangs cast a soft shadow over the eyes."),
 to="하루로 옮기기",who=HARU+DR,ref="haru_anime_base.png",why="그림자 세 덩어리가 구조도의 자리에 놓이는지 봅니다."),
dict(id="bag",key="sts2_bag",img="pr4_haru_guided",name="가방을 멘 하루 — 무게가 어깨로 모인다",lead="가방끈이 한쪽 어깨를 누르고, 그 둘레로 옷이 당겨집니다.",**{"from":("04_light_dir.html","4부")},
 s=c6,g=c6g,n=cnt(c6)+[("새로 더할 주름","3줄","끈이 누르는 어깨에 더합니다.")],
 pr=[("걸린 자리","화면 왼쪽 어깨의 끈과 끈을 쥔 오른손입니다.","Contact: the bag strap on her right shoulder (viewer's left) and her right hand holding the strap at chest height."),("주름","끈 둘레에서 짧게 퍼집니다.","Folds: short pulled folds radiate from the strap on the shoulder, two folds inside the bent right elbow."),("무게","가방이 아래로 처집니다.","Weight: the canvas tote bag hangs heavily, its bottom sagging, strap stretched straight.")],
 fix=("끈에 눌린 어깨에 주름이 거의 없어 가방이 가벼워 보입니다.","The coat is clearly dented under the strap, with folds pointing toward it."),
 to="시아로 옮기기",who=SIA+", wearing a white lab coat over a light gray sweater, blue jeans and white sneakers, carrying a beige canvas tote bag",ref="sia_anime_base.png",why="옷장 편의 가방끈처럼 좁은 자리의 주름에서 구조도가 도움이 되는지 다시 확인합니다."),
]
for _i in ITEMS: _i["fr"]=FULL

# 4차 결과
_R=dict(
hip=("B","두 그림 모두 오른손이 허리에 놓였습니다. B는 한쪽 다리가 비스듬히 나오고 골반에서 주름이 갈라져 구조도와 거의 겹칩니다. A는 두 다리를 나란히 세워 주름이 적습니다."),
side=("=","두 그림 모두 화면 왼쪽에 그림자가 모였고, 바닥 그림자도 사람 모양으로 나왔습니다. B의 소매와 옷자락 그림자는 구조도의 면과 잘 맞지만, 얼굴 그림자는 옅게만 옮겨졌습니다."),
cinch=("B","B는 두 손의 자리와 밑단의 높이가 구조도와 거의 겹치고, 손 사이에 U자 주름이 또렷합니다. 대신 앞치마가 넓어져 치마를 거의 덮었습니다. A는 치마를 더 높이 들어 길이가 짧아졌습니다."),
frill=("A","물결의 자리와 치마의 크기는 B가 구조도와 맞습니다. 프릴의 깊이와 풍성함은 A가 더 큽니다. 깊이를 키우는 일은 선보다 문장이 잘 전했습니다."),
top=("B","B는 치마를 잡은 자세와 목 아래, 다리, 바닥의 그림자를 모두 지켰습니다. A는 자세가 바뀌었고, 눈가에 검은 띠처럼 그림자가 생겼습니다."),
bag=("=","두 그림 모두 끈을 쥔 손, 아래로 처진 가방, 소매 주름이 비슷하게 나왔습니다. 어깨가 끈에 눌린 주름은 둘 다 약합니다."))
for _i in ITEMS:
    _i["res"]=_R[_i["id"]]; _i["frb"]="fr"
META["found"]=["여섯 장을 견주어 보니","자세와 옷의 크기는 구조도를 넣은 쪽이 안정적이었습니다. 문장만 넣으면 치마 길이나 팔의 자세가 바뀌는 그림이 있었습니다.","프릴의 풍성함처럼 정도를 키우는 일은 문장이 더 잘 통했습니다. 자리는 구조도로, 정도는 문장으로 나누어 맡기는 방법이 좋겠습니다.","끈에 눌린 어깨 주름은 두 방법 모두 약했습니다. 좁은 자리의 주름은 앞으로도 따로 크게 그려 보는 연습이 필요합니다.","한 문장에 한 번씩만 만들어 본 결과입니다. 다시 만들면 달라질 수 있습니다."]
