import sqlite3			# 导入SQLite驱动
import pygame
import time


conn = sqlite3.connect('test2.db')
cursor = conn.cursor()
cursor.execute("drop table exam")

cursor.execute('CREATE TABLE [exam] ([question] VARCHAR(80)  NULL,[Answer_A] VARCHAR(50)  NULL,[Answer_B] VARCHAR(50)  NULL,[Answer_C] VARCHAR(50)  NULL,[Answer_D] VARCHAR(50)  NULL,[right_Answer] VARCHAR(1)  NULL)')
  
cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('哈雷慧星的平均周期为', '54年', '56年', '73年', '83年', 'C')")
cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('夜郎自大中“夜郎”指的是现在哪个地方？', '贵州', '云南', '广西', '福建', 'A')")
cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('在中国历史上是谁发明了麻药', '孙思邈', '华佗', '张仲景', '扁鹊', 'B')")
cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('京剧中花旦是指', '年轻男子', '年轻女子', '年长男子', '年长女子', 'B')")
cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('篮球比赛每队几人？', '4', '5', '6', '7', 'B')")
cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('在天愿作比翼鸟，在地愿为连理枝。讲述的是谁的爱情故事？', '焦钟卿和刘兰芝', '梁山伯与祝英台', '崔莺莺和张生', '杨贵妃和唐明皇', 'D')")

# 通过rowcount获得插入的行数:
print(cursor.rowcount)  #1
# 关闭Cursor:
cursor.close()
# 提交事务:
conn.commit()
# 关闭Connection:
conn.close()

conn = sqlite3.connect('test2.db')
cursor = conn.cursor()
# 执行查询语句:
cursor.execute('select * from exam')
# 获得查询结果集:
values = cursor.fetchall()
print('记录数:',len(values))
for k in range(len(values)):
    print(k,values[k][0])
print(values[0])
print(values)
cursor.close()
conn.close()


def right():
    pygame.init()

    w_w = 500
    w_h = 300
    white = (255,255,255)
    w_bg = white


    window = pygame.display.set_mode((w_w,w_h))
    pygame.display.set_caption('恭喜！')
    window.fill(w_bg)
    pygame.display.flip()

    font = pygame.font.Font("F:\py\image\GongFanBaDaoTi-2.ttf",30)
    text1 = font.render("恭",True,(255,0,0))
    text2 = font.render("喜",True,(255,0,0))
    text3 = font.render("你",True,(255,0,0))
    text4 = font.render("答",True,(255,0,0))
    text5 = font.render("对",True,(255,0,0))
    text6 = font.render("了",True,(255,0,0))
    # new = pygame.transform.rotate(text1,270)
    t_w , t_h = text1.get_size()
    print(t_w,t_h)

    image = pygame.image.load('F:\py\image\遗憾你错了\Right.png')
    image_rect = image.get_rect()
    image1 = pygame.transform.scale(image,(image_rect.w,w_h))

    clock = pygame.time.Clock()

    pygame.mixer.init()
    pygame.mixer.music.load('F:\py\image\音效\胜利2s.mp3')
    pygame.mixer.music.play()

    running = True
    move = True
    image_rect.x = t_w
    while running:
        
        

        window.fill(w_bg)
        window.blit(image1,(image_rect))
        window.blit(text1,(0,0))
        window.blit(text2,(0,t_h))
        window.blit(text3,(0,t_h*2))
        window.blit(text4,(0,t_h*3))
        window.blit(text5,(0,t_h*4))
        window.blit(text6,(0,t_h*5))

        if move == True:
            image_rect.x += 1
        if move == False:
            image_rect.x -= 1

        if image_rect.x == w_w - image_rect.w :
            move = False

        if image_rect.x == t_w:
            move = True

        clock.tick(80)
        
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    pygame.quit()


        

def rong():
    pygame.init()

    w_w = 500
    w_h = 300
    white = (255,255,255)
    w_bg = white


    window = pygame.display.set_mode((w_w,w_h))
    pygame.display.set_caption('遗憾！')
    window.fill(w_bg)
    pygame.display.flip()

    font = pygame.font.Font("F:\py\image\GongFanBaDaoTi-2.ttf",30)
    text1 = font.render("遗",True,(255,0,0))
    text2 = font.render("憾",True,(255,0,0))
    text3 = font.render("你",True,(255,0,0))
    text4 = font.render("答",True,(255,0,0))
    text5 = font.render("错",True,(255,0,0))
    text6 = font.render("了",True,(255,0,0))
    
    t_w , t_h = text1.get_size()
    print(t_w,t_h)

    image = pygame.image.load('F:\py\image\遗憾你错了\wrong1.jpg')
    image_rect = image.get_rect()
    image1 = pygame.transform.scale(image,(image_rect.w,w_h))
    
    clock = pygame.time.Clock()

    pygame.mixer.init()
    pygame.mixer.music.load('F:\py\image\音效\失败2s.mp3')
    pygame.mixer.music.play()

    running = True
    move = True
    image_rect.x = t_w
    while running:
        
        

        window.fill(w_bg)
        window.blit(image1,(image_rect))
        window.blit(text1,(0,0))
        window.blit(text2,(0,t_h))
        window.blit(text3,(0,t_h*2))
        window.blit(text4,(0,t_h*3))
        window.blit(text5,(0,t_h*4))
        window.blit(text6,(0,t_h*5))

        if move == True:
            image_rect.x += 1
        if move == False:
            image_rect.x -= 1

        if image_rect.x == w_w - image_rect.w :
            move = False

        if image_rect.x == t_w:
            move = True

        clock.tick(80)
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    pygame.quit()


    
    



import tkinter
from tkinter import *
from tkinter.messagebox import *


def callNext():
    global k
    print(type(k))
    global score
    useranswer=r.get()
    print (r.get())                     #获取被选中单选按钮变量值
    
    if useranswer==values[k][5]:
        right()
        score+=10
    else:
        rong()

    k=k+1
    if k>=len(values):

        showinfo("提示","题目做完了")
        return
    #显示下一题
    timu["text"]=values[k][0]
    radio1["text"]=values[k][1]
    radio2["text"]=values[k][2]
    radio3["text"]=values[k][3]
    radio4["text"]=values[k][4]
    r.set('E')
    
def callResult():
    showinfo("你的得分",str(score))


root=tkinter.Tk()
root.title('Python智力问答游戏')
root.geometry("500x300")
r=tkinter.StringVar()						#创建StringVar对象
r.set('E') 							#设置初始值为'E'，初始没选中
k=0
score=0
timu=tkinter.Label(root,text=values[k][0])                      #题目
timu.pack()
f1 = Frame(root)						#创建第1个Frame组件
f1.pack()
radio1=tkinter.Radiobutton(f1,variable=r,value='A',text=values[k][1])
radio1.pack()
radio2=tkinter.Radiobutton(f1,variable=r,value='B',text=values[k][2])
radio2.pack()
radio3=tkinter.Radiobutton(f1,variable=r,value='C',text=values[k][3])
radio3.pack()
radio4=tkinter.Radiobutton(f1,variable=r,value='D',text=values[k][4])
radio4.pack()
f2 = Frame(root)						#创建第2个Frame组件
f2.pack()
Button(f2,text = '下一题',command=callNext).pack(side = LEFT)
Button(f2,text = '结  果',command=callResult).pack(side = LEFT)

window = pygame.display.set_mode((300, 200))
pygame.display.set_caption('请登录')
# window.fill(w_bg)

if 1 == 1:


    root.mainloop()
