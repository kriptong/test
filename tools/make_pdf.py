from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from pathlib import Path

OUT = Path('public/myai-interface.pdf')
OUT.parent.mkdir(parents=True, exist_ok=True)
W,H = 960,540
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
pdfmetrics.registerFont(TTFont('Sans',FONT)); pdfmetrics.registerFont(TTFont('Sans-Bold',BOLD))
C={
 'bg':'#101113','surface':'#17181B','surface2':'#1D1E21','panel':'#1A1B1E','line':'#2C2D31',
 'text':'#F2F0ED','muted':'#939198','dim':'#66666D','lilac':'#C9B9F5','mint':'#B9DEC3',
 'amber':'#E3BF91','warm':'#D4C6B7','greenbg':'#27332B','lilacbg':'#302B3B','amberbg':'#382F24'
}
def col(key): return HexColor(C.get(key,key))
def rect(c,x,y,w,h,fill,stroke=None,r=8,lw=1):
    c.setLineWidth(lw); c.setFillColor(col(fill)); c.setStrokeColor(col(stroke or fill)); c.roundRect(x,y,w,h,r,fill=1,stroke=1 if stroke else 0)
def line(c,x1,y1,x2,y2,color='line',lw=1):
    c.setStrokeColor(col(color)); c.setLineWidth(lw); c.line(x1,y1,x2,y2)
def txt(c,x,y,s,size=9,color='text',bold=False):
    c.setFillColor(col(color)); c.setFont('Sans-Bold' if bold else 'Sans',size); c.drawString(x,y,s)
def right(c,x,y,s,size=9,color='text',bold=False):
    c.setFillColor(col(color)); c.setFont('Sans-Bold' if bold else 'Sans',size); c.drawRightString(x,y,s)
def center(c,x,y,s,size=9,color='text',bold=False):
    c.setFillColor(col(color)); c.setFont('Sans-Bold' if bold else 'Sans',size); c.drawCentredString(x,y,s)
def pill(c,x,y,label,accent='lilac',bg='surface2',size=7,pad=8):
    w=pdfmetrics.stringWidth(label,'Sans-Bold',size)+pad*2
    rect(c,x,y,w,19,bg,r=8)
    txt(c,x+pad,y+6,label,size,accent,True)
    return w
def button(c,x,y,w,label,accent='lilac',size=8):
    rect(c,x,y,w,26,accent,r=6); center(c,x+w/2,y+9,label,size,'#211F25',True)
def label(c,x,y,s): txt(c,x,y,s.upper(),6.3,'muted',True)
def header(c,idx,title,subtitle,accent='lilac'):
    c.setFillColor(col('bg')); c.rect(0,0,W,H,fill=1,stroke=0)
    txt(c,40,508,'МОЙ ИИ   /   UX-КОНЦЕПЦИЯ',7,'muted',True)
    pill(c,808,496,f'{idx:02d} / 05',accent,'surface',7,9)
    txt(c,40,474,title,22,'text',True); txt(c,40,453,subtitle,9,'muted')
    line(c,40,40,920,40,'line')
    txt(c,40,24,'ПРОТОТИП СЕРВИСА С ТРЕМЯ ИИ-ПОМОЩНИКАМИ',6.5,'dim',True)
    right(c,920,24,'ДИЗАЙН-СИСТЕМА  ·  2026',6.5,'dim',True)
def shell(c,y=72,h=362,active='home',accent='lilac'):
    x,w=40,880
    rect(c,x,y,w,h,'#141517','line',9)
    # left rail
    c.setFillColor(col('#121315')); c.roundRect(x,y,139,h,9,fill=1,stroke=0); c.rect(x+130,y,9,h,fill=1,stroke=0)
    line(c,x+139,y+1,x+139,y+h-1,'line')
    rect(c,x+14,y+h-37,22,22,'lilac',r=7); center(c,x+25,y+h-29,'✦',10,'#211C2D',True)
    txt(c,x+43,y+h-29,'мой.ии',12,'text',True)
    nav=[('⌂','Главная','home'),('✦','Стилист','stylist'),('↗','Маркетолог','marketer'),('◆','Репетитор','tutor')]
    for i,(ico,name,key) in enumerate(nav):
        yy=y+h-76-i*31
        if active==key: rect(c,x+9,yy-7,121,25,'#25232A',r=6)
        tone=accent if active==key else 'muted'
        txt(c,x+19,yy,ico,10,tone,True); txt(c,x+40,yy,name,8,'text' if active==key else 'muted')
    line(c,x+13,y+h-211,x+126,y+h-211,'line')
    txt(c,x+19,y+h-232,'ВАШИ РАБОТЫ',6,'dim',True)
    txt(c,x+19,y+h-252,'◷   История',7,'muted'); txt(c,x+19,y+h-271,'☆   Избранное',7,'muted')
    rect(c,x+12,y+46,114,52,'#1C1D20','line',7)
    txt(c,x+21,y+81,'◈  Баланс',7,'muted'); txt(c,x+21,y+62,'142',14,'text',True); txt(c,x+46,y+64,'кредита',7,'muted')
    c.setFillColor(col('#343438')); c.roundRect(x+21,y+53,96,2,1,fill=1,stroke=0)
    c.setFillColor(col(accent)); c.roundRect(x+21,y+53,65,2,1,fill=1,stroke=0)
    # top bar
    line(c,x+140,y+h-39,x+w-1,y+h-39,'line')
    txt(c,x+159,y+h-25,'Мастерская',7,'muted'); txt(c,x+w-144,y+h-25,'◉',9,'muted'); txt(c,x+w-125,y+h-25,'Родителям  ⌄',7,'muted')
    rect(c,x+w-45,y+h-32,19,19,'#594D41',r=10); center(c,x+w-35.5,y+h-25,'А',7,'#E6D0BD',True)
    return x+157,y+12,w-174,h-63

def dashboard(c):
    x,y,w,h=shell(c,72,362,'home','lilac')
    txt(c,x,y+h-4,'ПЯТНИЦА, 19 ДЕКАБРЯ',6.5,'muted',True)
    txt(c,x,y+h-31,'Хороший день,',19,'text',True); txt(c,x,y+h-54,'чтобы начать.',19,'#B7B1C0',True)
    txt(c,x,y+h-71,'Что создадим сегодня, Александра?',7.5,'muted')
    # sparkle ornament
    rect(c,x+w-75,y+h-61,34,34,'#C9B9F5',r=12); center(c,x+w-58,y+h-48,'✦',18,'#282333',True)
    # prompt
    py=y+h-139
    rect(c,x,py,w,53,'#1B1C1F','line',7)
    txt(c,x+12,py+38,'✦',11,'lilac',True); txt(c,x+30,py+37,'Опишите задачу — подберём помощника',7.5,'#C9C6CB')
    txt(c,x+12,py+17,'Например, придумать рекламу для нового продукта…',8,'#77777D')
    button(c,x+w-76,py+10,64,'Начать  →','lilac',7)
    txt(c,x+1,py-14,'ТРИ ПОМОЩНИКА  ·  ОДНА МАСТЕРСКАЯ',6,'muted',True)
    txt(c,x+1,py-32,'Выберите своего помощника',12,'text',True)
    cy=py-160; gap=9; cw=(w-gap*2)/3
    cards=[('✦','ВАШ СТИЛИСТ','Найти свой','новый образ.','Персональный стиль','Подобрать образ','lilac'),('↗','ВАШ МАРКЕТОЛОГ','Расти без','лишнего риска.','Идеи и реклама','Развить бизнес','amber'),('◆','ВАШ РЕПЕТИТОР','Разобраться.','И запомнить.','Учиться без списывания','Начать урок','mint')]
    for i,(ico,tag,t1,t2,desc,act,ac) in enumerate(cards):
        cx=x+i*(cw+gap); rect(c,cx,cy,cw,99,'#191A1D','line',7)
        txt(c,cx+10,cy+83,ico,9,ac,True); txt(c,cx+23,cy+83,tag,5.4,ac,True)
        txt(c,cx+10,cy+61,t1,11,'text',True); txt(c,cx+10,cy+46,t2,11,'text',True)
        txt(c,cx+10,cy+29,desc,6.2,'muted')
        line(c,cx+10,cy+20,cx+cw-10,cy+20,'line')
        txt(c,cx+10,cy+7,act,6.5,'#D4D0D5'); right(c,cx+cw-10,cy+7,'↗',9,ac,True)
    txt(c,x,cy-17,'НЕДАВНИЕ РАБОТЫ',6,'muted',True)
    txt(c,x,cy-31,'✦   Капсула «Мягкая осень»',7,'#D7D3D5'); txt(c,x+188,cy-31,'↗   NORD · черновик',7,'#A9A5AC'); txt(c,x+363,cy-31,'◆   Алгебра · +19%',7,'#A9A5AC')

def stylist(c):
    x,y,w,h=shell(c,72,362,'stylist','lilac')
    txt(c,x,y+h-8,'ВАШ СТИЛИСТ  ·  РАБОЧЕЕ ПРОСТРАНСТВО',6,'muted',True)
    txt(c,x,y+h-29,'Стилист.',17,'text',True); txt(c,x+250,y+h-27,'Стиль, который похож на вас',7,'muted')
    # steps
    sy=y+h-60; labels=['Ваш запрос','Палитра и образы','Фото и ретушь','Сохранить']
    for i,s in enumerate(labels):
        xx=x+i*137
        rect(c,xx,sy-4,17,17,'lilac' if i==1 else ('#29332B' if i==0 else '#202124'),r=9)
        center(c,xx+8.5,sy+2,str(i+1),6,'#211F25' if i==1 else ('#B9DEC3' if i==0 else 'muted'),True)
        txt(c,xx+23,sy+2,s,6.2,'text' if i==1 else 'muted')
    leftx=x; colw=306; gap=12; rightx=x+colw+gap; rw=w-colw-gap
    # conversation
    rect(c,leftx,y+5,colw,h-80,'#17181A','line',7)
    txt(c,leftx+12,y+h-85,'✦   Ваша сессия',8,'text',True); txt(c,leftx+12,y+h-98,'      Сохранено автоматически',6,'muted'); line(c,leftx,y+h-108,leftx+colw,y+h-108,'line')
    pill(c,leftx+12,y+h-133,'СЕГОДНЯ, 10:42','muted','surface2',5,7)
    rect(c,leftx+76,y+h-188,214,43,'#28242E','line',7)
    txt(c,leftx+86,y+h-162,'Хочу образ на осень для офиса.',7,'#E2DEE6'); txt(c,leftx+86,y+h-176,'Бюджет — до 35 000 ₽.',7,'#E2DEE6')
    rect(c,leftx+12,y+h-245,20,20,'lilacbg',r=6); center(c,leftx+22,y+h-238,'✦',8,'lilac',True)
    txt(c,leftx+39,y+h-233,'СТИЛИСТ  ·  СЕЙЧАС',5.5,'muted',True)
    txt(c,leftx+39,y+h-249,'Подготовила мягкую осеннюю капсулу.',7,'#D2CFD3'); txt(c,leftx+39,y+h-261,'Любую вещь можно заменить.',7,'#D2CFD3')
    pill(c,leftx+39,y+h-287,'✓ Контекст учтён','mint','surface2',5,6); pill(c,leftx+128,y+h-287,'♧ Фото защищено','muted','surface2',5,6)
    rect(c,leftx+11,y+17,colw-22,39,'#1D1E20','line',6)
    txt(c,leftx+22,y+40,'Напишите уточнение…',7,'dim'); rect(c,leftx+colw-27,y+24,20,20,'lilac',r=5); center(c,leftx+colw-17,y+30,'↑',10,'#201E23',True)
    # result panel
    rect(c,rightx,y+5,rw,h-80,'#191A1C','line',7)
    txt(c,rightx+13,y+h-85,'РЕЗУЛЬТАТ  ·  ШАГ 02',6,'muted',True); txt(c,rightx+13,y+h-104,'Палитра и образы',10,'text',True)
    txt(c,rightx+13,y+h-126,'МЯГКАЯ ОСЕНЬ',5.5,'muted',True); txt(c,rightx+13,y+h-141,'Палитра для вас',8,'text',True)
    swatches=['#B79A83','#E3D8C8','#525154','#986B4D']; names=['ТАУП','АЙВОРИ','ГРАФИТ','КОНЬЯК']
    sw= (rw-36-12)/4
    for i,(color,name) in enumerate(zip(swatches,names)):
        xx=rightx+13+i*(sw+4); rect(c,xx,y+h-180,sw,26,color,r=4); txt(c,xx+4,y+h-174,name,4.4,'#FFFFFF',True)
    # portrait panel
    px=rightx+13; py=y+h-265; pw=rw-26; ph=82
    rect(c,px,py,pw,ph,'#423B38',r=6)
    c.setFillColor(col('#665950')); c.ellipse(px+pw*.36,py+15,px+pw*.69,py+ph+20,fill=1,stroke=0)
    c.setFillColor(col('#34261F')); c.ellipse(px+pw*.44,py+ph-66,px+pw*.60,py+ph-9,fill=1,stroke=0)
    c.setFillColor(col('#C49A7E')); c.ellipse(px+pw*.45,py+ph-62,px+pw*.58,py+ph-22,fill=1,stroke=0)
    c.setFillColor(col('#A78F7D')); path=c.beginPath();path.moveTo(px+pw*.27,py);path.lineTo(px+pw*.37,py+45);path.lineTo(px+pw*.45,py+58);path.lineTo(px+pw*.59,py+58);path.lineTo(px+pw*.68,py+45);path.lineTo(px+pw*.78,py);path.close();c.drawPath(path,fill=1,stroke=0)
    txt(c,px+9,py+9,'ВАШ ОБРАЗ',5,'#E9DFD7',True); txt(c,px+pw-49,py+9,'⟳  ЕЩЁ',5,'#E9DFD7',True)
    txt(c,rightx+13,y+27,'33 600 ₽   ·   5 вещей',6.5,'#DCC6A9',True)
    button(c,rightx+rw-124,y+6,111,'Продолжить  →','lilac',6.5)

def marketer(c):
    x,y,w,h=shell(c,72,362,'marketer','amber')
    txt(c,x,y+h-8,'ВАШ БИЗНЕС  ·  РАБОЧЕЕ ПРОСТРАНСТВО',6,'muted',True)
    txt(c,x,y+h-29,'Маркетолог.',17,'text',True); txt(c,x+250,y+h-27,'Идеи, которые работают',7,'muted')
    sy=y+h-60
    for i,s in enumerate(['О товаре','Сильные идеи','Объявления','Запуск']):
        xx=x+i*137; rect(c,xx,sy-4,17,17,'amber' if i==2 else ('#29332B' if i<2 else '#202124'),r=9); center(c,xx+8.5,sy+2,str(i+1),6,'#211F25' if i==2 else ('#B9DEC3' if i<2 else 'muted'),True); txt(c,xx+23,sy+2,s,6.2,'text' if i==2 else 'muted')
    leftx=x; colw=306; gap=12; rightx=x+colw+gap; rw=w-colw-gap
    rect(c,leftx,y+5,colw,h-80,'#17181A','line',7)
    txt(c,leftx+12,y+h-85,'↗   Ваша сессия',8,'text',True); txt(c,leftx+12,y+h-98,'      Черновик · без списаний',6,'muted'); line(c,leftx,y+h-108,leftx+colw,y+h-108)
    pill(c,leftx+12,y+h-132,'СЕГОДНЯ, 10:42','muted','surface2',5,7)
    rect(c,leftx+66,y+h-187,224,45,'#28242E','line',7); txt(c,leftx+76,y+h-162,'Термокружки NORD за 2 490 ₽.',7,'#E2DEE6'); txt(c,leftx+76,y+h-176,'Хочу рекламу и безопасный бюджет.',7,'#E2DEE6')
    rect(c,leftx+12,y+h-245,20,20,'amberbg',r=6); center(c,leftx+22,y+h-238,'↗',8,'amber',True)
    txt(c,leftx+39,y+h-233,'МАРКЕТОЛОГ  ·  СЕЙЧАС',5.5,'muted',True)
    txt(c,leftx+39,y+h-249,'У покупателей есть важный инсайт:',7,'#D2CFD3'); txt(c,leftx+39,y+h-262,'кружка не проливается в сумке.',7,'#D2CFD3')
    pill(c,leftx+39,y+h-287,'✓ Факт · 19 из 42 отзывов','mint','surface2',5,6)
    rect(c,leftx+11,y+17,colw-22,39,'#1D1E20','line',6); txt(c,leftx+22,y+40,'Уточните задачу…',7,'dim'); rect(c,leftx+colw-27,y+24,20,20,'amber',r=5); center(c,leftx+colw-17,y+30,'↑',10,'#201E23',True)
    rect(c,rightx,y+5,rw,h-80,'#191A1C','line',7)
    txt(c,rightx+13,y+h-85,'РЕЗУЛЬТАТ  ·  ШАГ 03',6,'muted',True); txt(c,rightx+13,y+h-104,'Выберите объявления',10,'text',True)
    # ad cards
    cards=[('ПРО БОЛЬ','Ноутбук сухой.','Кофе горячий.','Проверено','amber'),('ПРО ЦИФРУ','12 часов тепла','без розетки.','В тест','lilac'),('ИДЕЯ','Подарок, который','будет с вами.','Проверить','mint')]
    cw=(rw-38)/3
    for i,(tag,t1,t2,foot,ac) in enumerate(cards):
        xx=rightx+12+i*(cw+5); yy=y+h-229
        rect(c,xx,yy,cw,106,'#22211E' if i==0 else '#1D1E20','amber' if i==0 else 'line',6)
        txt(c,xx+8,yy+91,tag,5,ac,True); txt(c,xx+8,yy+67,t1,7,'text',True); txt(c,xx+8,yy+54,t2,7,'text',True)
        txt(c,xx+8,yy+34,'NORD · 2 490 ₽',5,'muted'); line(c,xx+7,yy+25,xx+cw-7,yy+25,'line'); txt(c,xx+8,yy+10,'✓ '+foot,5,'mint' if i==0 else 'muted')
    by=y+27; rect(c,rightx+12,by,rw-24,86,'#1E1F21','line',6)
    txt(c,rightx+22,by+70,'ПРОБНЫЙ БЮДЖЕТ',5.5,'muted',True); right(c,rightx+rw-22,by+70,'ПОД ВАШИМ КОНТРОЛЕМ  ◈',5,'mint',True)
    txt(c,rightx+22,by+45,'6 000 ₽',15,'text',True); txt(c,rightx+85,by+48,'максимум · 2 объявления',6,'muted')
    txt(c,rightx+22,by+27,'✓  Цена совпадает      ✓  Ссылки работают      ✓  Текст проверен',5.5,'#BCC2BC')
    button(c,rightx+rw-135,by+7,112,'Проверить запуск  →','amber',6)
    txt(c,rightx+15,y+13,'Деньги не спишутся без подтверждения',5.5,'muted')

def tutor(c):
    x,y,w,h=shell(c,72,362,'tutor','mint')
    txt(c,x,y+h-8,'ДЛЯ УЧЁБЫ  ·  РАБОЧЕЕ ПРОСТРАНСТВО',6,'muted',True)
    txt(c,x,y+h-29,'Репетитор.',17,'text',True); txt(c,x+250,y+h-27,'Понять, а не списать',7,'muted')
    sy=y+h-60
    for i,s in enumerate(['Задача','Разбор вместе','Проверка','Итог урока']):
        xx=x+i*137; rect(c,xx,sy-4,17,17,'mint' if i==1 else ('#29332B' if i==0 else '#202124'),r=9); center(c,xx+8.5,sy+2,str(i+1),6,'#202421' if i==1 else ('#B9DEC3' if i==0 else 'muted'),True); txt(c,xx+23,sy+2,s,6.2,'text' if i==1 else 'muted')
    leftx=x; colw=306; gap=12; rightx=x+colw+gap; rw=w-colw-gap
    rect(c,leftx,y+5,colw,h-80,'#17181A','line',7)
    txt(c,leftx+12,y+h-85,'◆   Артём · 7 класс',8,'text',True); txt(c,leftx+12,y+h-98,'      Алгебра · 22 минуты на урок',6,'muted'); line(c,leftx,y+h-108,leftx+colw,y+h-108)
    pill(c,leftx+12,y+h-132,'СЕГОДНЯ, 10:42','muted','surface2',5,7)
    rect(c,leftx+68,y+h-187,222,45,'#28242E','line',7); txt(c,leftx+78,y+h-162,'Помоги решить: 2(x − 3) = 10.',7,'#E2DEE6'); txt(c,leftx+78,y+h-176,'Не говори ответ сразу, пожалуйста.',7,'#E2DEE6')
    rect(c,leftx+12,y+h-245,20,20,'#26362C',r=6); center(c,leftx+22,y+h-238,'◆',8,'mint',True)
    txt(c,leftx+39,y+h-233,'РЕПЕТИТОР  ·  СЕЙЧАС',5.5,'muted',True)
    txt(c,leftx+39,y+h-249,'На что нужно умножить двойку',7,'#D2CFD3'); txt(c,leftx+39,y+h-262,'в скобках? Посмотри внимательно.',7,'#D2CFD3')
    rect(c,leftx+39,y+h-289,243,24,'#222922','mint',5); txt(c,leftx+47,y+h-280,'✦  Маленькая подсказка доступна',5.5,'#BDD6BF')
    rect(c,leftx+11,y+17,colw-22,39,'#1D1E20','line',6); txt(c,leftx+22,y+40,'Напиши, что непонятно…',7,'dim'); rect(c,leftx+colw-27,y+24,20,20,'mint',r=5); center(c,leftx+colw-17,y+30,'↑',10,'#202421',True)
    rect(c,rightx,y+5,rw,h-80,'#191A1C','line',7)
    txt(c,rightx+13,y+h-85,'РЕЗУЛЬТАТ  ·  ШАГ 02',6,'muted',True); txt(c,rightx+13,y+h-104,'Решение на доске',10,'text',True)
    # lesson card
    lx=rightx+13; ly=y+h-255; lw=rw-26; lh=137
    rect(c,lx,ly,lw,lh,'#1D241F','mint',7)
    txt(c,lx+11,ly+120,'АЛГЕБРА  ·  7 КЛАСС',5.5,'#AFC9B1',True); right(c,lx+lw-10,ly+120,'1 ИЗ 3 ШАГОВ',5,'muted',True)
    txt(c,lx+11,ly+96,'2(x − 3) = 10',16,'text',True)
    line(c,lx+10,ly+83,lx+lw-10,ly+83,'#354037')
    rect(c,lx+10,ly+58,16,16,'#354638',r=5); center(c,lx+18,ly+63,'✓',7,'mint',True); txt(c,lx+34,ly+64,'Раскрываем скобки',6.5,'#B8C2B9'); right(c,lx+lw-12,ly+64,'2x − 6 = 10',7,'#DDE4DC',True)
    rect(c,lx+10,ly+34,16,16,'#3A4C3B',r=5); center(c,lx+18,ly+39,'2',7,'mint',True); txt(c,lx+34,ly+40,'Переносим −6',6.5,'#D8E0D6'); right(c,lx+lw-12,ly+40,'2x = 10 + ?',8,'#CFE0CC',True)
    line(c,lx+10,ly+22,lx+lw-10,ly+22,'#333B35'); txt(c,lx+11,ly+8,'ТВОЙ ХОД  ·  ПРОГРЕСС УРОКА',5,'#91B598',True); right(c,lx+lw-11,ly+8,'38%',5,'mint',True)
    # choices and note
    txt(c,rightx+13,y+38,'Какое число прибавить к обеим частям?',6.3,'#D5D4D0')
    for i,num in enumerate(['6','−6','2']):
        xx=rightx+13+i*54; rect(c,xx,y+8,47,20,'#252B26','line',5); center(c,xx+23.5,y+14,num,7,'#DDE3DD',True)
    button(c,rightx+rw-118,y+5,105,'Проверить  →','mint',6)

def cover(c):
    c.setFillColor(col('bg')); c.rect(0,0,W,H,fill=1,stroke=0)
    # quiet orbital illustration
    c.setStrokeColor(col('#29272F')); c.setLineWidth(1); c.ellipse(574,72,934,430,fill=0,stroke=1); c.ellipse(635,95,905,405,fill=0,stroke=1)
    rect(c,40,485,26,26,'lilac',r=8); center(c,53,493,'✦',13,'#221E2A',True); txt(c,77,495,'МОЙ.ИИ',9,'text',True); right(c,920,496,'ПРОДУКТОВАЯ UX-КОНЦЕПЦИЯ  /  2026',7,'muted',True)
    pill(c,45,428,'ЕДИНАЯ МАСТЕРСКАЯ  ·  ТРИ ИИ-ПОМОЩНИКА','lilac','surface',7,10)
    txt(c,45,375,'Хороший день,',34,'text',True); txt(c,45,332,'чтобы начать.',34,'#BFB6CE',True)
    txt(c,47,293,'Тёмный минималистичный интерфейс,',11,'#B7B4BA'); txt(c,47,275,'в котором сложные задачи становятся',11,'#B7B4BA'); txt(c,47,257,'простыми и понятными.',11,'#B7B4BA')
    # Three agent signals
    pills=[('✦','СТИЛИСТ','lilac'),('↗','МАРКЕТОЛОГ','amber'),('◆','РЕПЕТИТОР','mint')]
    xx=47
    for icon,name,ac in pills:
        w=pill(c,xx,217,f'{icon}   {name}',ac,'surface',7,10); xx+=w+8
    line(c,47,193,449,193,'line')
    txt(c,47,171,'КЛЮЧЕВОЙ ПРИНЦИП',6.5,'muted',True)
    txt(c,47,147,'Результат всегда под рукой.',14,'text',True)
    txt(c,47,128,'Один каркас. Три очень разных сценария.',8,'muted')
    # mini floating application card
    x,y,w,h=526,91,371,326
    rect(c,x,y,w,h,'#17181B','line',12)
    c.setFillColor(col('#121315')); c.roundRect(x,y,91,h,12,fill=1,stroke=0); c.rect(x+80,y,11,h,fill=1,stroke=0); line(c,x+91,y+1,x+91,y+h-1)
    rect(c,x+15,y+h-34,20,20,'lilac',r=6); center(c,x+25,y+h-27,'✦',9,'#211C2D',True); txt(c,x+42,y+h-27,'мой.ии',9,'text',True)
    txt(c,x+17,y+h-66,'⌂  Главная',7,'lilac',True); txt(c,x+17,y+h-92,'✦  Стилист',7,'muted'); txt(c,x+17,y+h-116,'↗  Маркетолог',7,'muted'); txt(c,x+17,y+h-140,'◆  Репетитор',7,'muted')
    txt(c,x+108,y+h-28,'Мастерская',6,'muted'); txt(c,x+108,y+h-63,'Хороший день,',15,'text',True); txt(c,x+108,y+h-82,'чтобы начать.',15,'#BEB5CB',True)
    rect(c,x+108,y+h-143,239,44,'#1C1D20','line',6); txt(c,x+119,y+h-118,'Опишите задачу — подберём помощника',6.5,'#C9C5CC'); txt(c,x+119,y+h-132,'Например, придумать рекламу…',6,'dim')
    rect(c,x+108,y+69,72,84,'#1E1D22','line',7); rect(c,x+190,y+69,72,84,'#211F1C','line',7); rect(c,x+272,y+69,75,84,'#1D211E','line',7)
    for i,(ic,ac,title) in enumerate([('✦','lilac','Найти свой'),('↗','amber','Расти без'),('◆','mint','Разобраться.')]):
        xx=x+108+i*82; txt(c,xx+9,y+137,ic,8,ac,True); txt(c,xx+8,y+111,title,7,'text',True); txt(c,xx+8,y+96,['новый образ.','лишнего риска.','и запомнить.'][i],6.5,'text',True); line(c,xx+8,y+86,xx+64,y+86,'line'); txt(c,xx+8,y+75,'Открыть  →',5.5,ac)
    pill(c,632,64,'5 ЭКРАНОВ  ·  PDF','muted','surface',6,10)
    line(c,40,42,920,42,'line'); txt(c,40,26,'UX/UI ПРОТОТИП  ·  ДЕСКТОП И МОБИЛЬНЫЙ',6.5,'dim',True); right(c,920,26,'ТЁМНАЯ ТЕМА  ·  МИНИМАЛИЗМ',6.5,'dim',True)

c=canvas.Canvas(str(OUT),pagesize=(W,H),pageCompression=1)
c.setTitle('Мой ИИ — дизайн-концепция интерфейса')
c.setAuthor('Мой ИИ · UX/UI концепция')
cover(c); c.showPage()
header(c,2,'Вход в мастерскую','Главный экран снимает страх пустого чата: помогает выбрать задачу, начать с примера и быстро вернуться к работе.','lilac'); dashboard(c); c.showPage()
header(c,3,'Стилист · личный вкус, без сложной анкеты','Спокойная палитра и собранный образ объясняются наглядно. Любую вещь можно заменить; фотографии остаются под контролем.','lilac'); stylist(c); c.showPage()
header(c,4,'Маркетолог · прозрачность до каждого рубля','Три подхода к рекламе, проверка текста и видимый лимит. Ничего не запускается и не оплачивается без явного действия пользователя.','amber'); marketer(c); c.showPage()
header(c,5,'Репетитор · учиться думать, а не списывать','Решение разложено на короткие шаги. Подсказка поддерживает, но не забирает у школьника возможность самому найти ответ.','mint'); tutor(c); c.showPage()
c.save()
print(f'Created {OUT} ({OUT.stat().st_size:,} bytes)')
