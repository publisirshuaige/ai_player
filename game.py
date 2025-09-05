import sqlite3			# 导入SQLite驱动
import sys
from tkinter import messagebox

import pygame
import time



from testlogin import login_window

# 调用登录窗口函数
username = login_window()

# username =  "123123"

if username:
    # 登录成功后执行的代码
    print("Login successful!")

    print(username)
    print(1111111111111111111111111)
    pygame.quit()
#
#
#
#     # sys.exit()


conn = sqlite3.connect('test2.db')
cursor = conn.cursor()
cursor.execute("drop table exam")

cursor.execute('CREATE TABLE [exam] ([question] VARCHAR(80)  NULL,[Answer_A] VARCHAR(50)  NULL,[Answer_B] VARCHAR(50)  NULL,[Answer_C] VARCHAR(50)  NULL,[Answer_D] VARCHAR(50)  NULL,[right_Answer] VARCHAR(1)  NULL)')



# 执行查询语句:
cursor.execute('select * from question')
# 获得查询结果集:
values = cursor.fetchall()
print(values)
print(values[0])

# print(values[7][1] == None)

cursor.close()
# 提交事务:
conn.commit()
# 关闭Connection:
conn.close()

for i in range(len(values)):
    try:
        if ",," in values[i][1] and values[i][1] != None:

            conn = sqlite3.connect('test2.db')
            cursor = conn.cursor()
            quesliset = values[i][1].split(',,')
            print(quesliset)
            cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('"+ values[i][0]+"','"+ quesliset[0]+"' , '"+ quesliset[1]+"', '"+ quesliset[2]+"', '"+ quesliset[3]+"','"+ str(values[i][2])+"')")
            cursor.close()
            # 提交事务:
            conn.commit()
            # 关闭Connection:
            conn.close()
    except:
        pass
    try:
        if "||" in values[i][1]:
            conn = sqlite3.connect('test2.db')
            cursor = conn.cursor()
            quesliset = values[i][1]
            print(quesliset)
            cursor.execute("insert into exam (question, Answer_A,right_Answer) values ('"+ values[i][0]+"','"+ quesliset+"' ,'"+ str(values[i][2])+"')")
            cursor.close()
            # 提交事务:
            conn.commit()
            # 关闭Connection:
            conn.close()
    except:
        pass

    try:
        if values[i][1] == None or values[i][1] == "":
            conn = sqlite3.connect('test2.db')
            cursor = conn.cursor()
            # quesliset = values[i][1]
            # print(quesliset)
            cursor.execute("insert into exam (question, right_Answer) values ('"+ values[i][0]+"' ,'"+ str(values[i][2])+"')")
            cursor.close()
            # 提交事务:
            conn.commit()
            # 关闭Connection:
            conn.close()
    except:
        pass


# cursor.execute('CREATE TABLE [exam] ([question] VARCHAR(80)  NULL,[Answer_A] VARCHAR(50)  NULL,[Answer_B] VARCHAR(50)  NULL,[Answer_C] VARCHAR(50)  NULL,[Answer_D] VARCHAR(50)  NULL,[right_Answer] VARCHAR(1)  NULL)')
#
# cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('哈雷慧星的平均周期为', '54年', '56年', '73年', '83年', 'C')")
# cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('夜郎自大中“夜郎”指的是现在哪个地方？', '贵州', '云南', '广西', '福建', 'A')")
# cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('在中国历史上是谁发明了麻药', '孙思邈', '华佗', '张仲景', '扁鹊', 'B')")
# cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('京剧中花旦是指', '年轻男子', '年轻女子', '年长男子', '年长女子', 'B')")
# cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('篮球比赛每队几人？', '4', '5', '6', '7', 'B')")
# cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('在天愿作比翼鸟，在地愿为连理枝。讲述的是谁的爱情故事？', '焦钟卿和刘兰芝', '梁山伯与祝英台', '崔莺莺和张生', '杨贵妃和唐明皇', 'D')")
# cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('题目：1 + （ ） = 2 ？', '', '', '', '', '1')")
# cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('题目：1 + （ ） = 2 ？', '', '', '', '', '1')")
# cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('题目：1 + （ ） = 2 ？', '', '', '', '', '1')")
# cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('题目：1 + （ ） = 3 ？', '', '', '', '', '2')")
# cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('题目：哪些是大写字母 ？', 'Q|W|E|t|y|u', '', '', '', 'Q,W,E')")
# cursor.execute("insert into exam (question, Answer_A,Answer_B,Answer_C,Answer_D,right_Answer) values ('题目：哪些是小写字母 ？', 'Q|W|E|t|y|u', '', '', '', 't,y,u')")





conn = sqlite3.connect('test2.db')
cursor = conn.cursor()
# 执行查询语句:
cursor.execute('select * from exam')



# 获得查询结果集:
values = cursor.fetchall()
# values.append("danxuan")
values = sorted(values, key=lambda q: q[0][:3])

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


aasd = ""

def show_message():
    messagebox.showinfo("感谢参与！")

def show_ranking():
    ranking_window = tkinter.Toplevel(root)
    ranking_window.title("排名")
    # ranking_window.geometry("600X800")
    conn = sqlite3.connect('test2.db')
    cursor = conn.cursor()
    # 执行查询语句:
    cursor.execute('select * from score ORDER BY score DESC;')

    # 获得查询结果集:
    score_values = cursor.fetchall()

    # ranking_data = [
    #     "1. Player A - 1000 points",
    #     "2. Player B - 800 points",
    #     "3. Player C - 600 points",
    #     "4. Player D - 400 points",
    #     "5. Player E - 200 points",
    # ]

    user_and_sour = ""
    ranking_data = []
    for i,user_sore in enumerate(score_values,1):
        user_and_sour = str(i) + ". " + str(user_sore[0]) + " - " + str(user_sore[1]) + " 分"
        ranking_data.append(user_and_sour)
    # 示例排行榜数据


    ranking_label = tkinter.Label(ranking_window, text="\n".join(ranking_data), justify=tkinter.LEFT)
    ranking_label.pack(padx=20, pady=20)

    close_button = tkinter.Button(ranking_window, text="关闭", command=ranking_window.destroy)
    close_button.pack(pady=(0, 20))

def max_score():
    # messagebox.showinfo("恭喜打破历史记录:"+str(score)+"分")
    import tkinter as tk
    root = tk.Tk()
    root.withdraw()  # 隐藏主窗口
    messagebox.showinfo("新增历史记录", "恭喜打破历史记录:"+str(score)+"分")
    root.destroy()  # 关闭主窗口


def callNext(**kwargs):
    # global vars_list
    global k
    print(type(k))

      # 更新 r 变量
    global score

    right_donghua = False
    try:
        if len(kwargs["leixing"])!="tiankong" and kwargs["num"] == kwargs["daan"] :
            score += 10
            print(kwargs)
            right()
            right_donghua = True
    except:
        pass
    try:
        if len(kwargs["leixing"])!="duoxuan":
            daan = kwargs['myanser']
            daan = daan.replace(",","")
            # daan2 = ""
            daan3 = kwargs['num']
            daan3 = daan3.replace(",","")
            # for xuanxiang in kwargs['num']:
            #     daan2 = daan2+xuanxiang
            if daan3 == daan:
                score += 10
                print(kwargs)
                right()

                right_donghua = True

    except:
        pass
    # if
    #     update_r()


    useranswer=r.get()
    print (r.get())                     #获取被选中单选按钮变量值

    if useranswer==values[k][5] and right_donghua == False:
        right()
        score+=10
    elif right_donghua == False and useranswer != values[k][5]:
        rong()

    right_donghua = False

    if len(useranswer) == 1:
        pass
    # elif:

    conn = sqlite3.connect('test2.db')
    cursor = conn.cursor()
    # 执行查询语句:
    cursor.execute(
        'SELECT * FROM exam WHERE (Answer_A IS NOT NULL AND Answer_A <> "") AND (Answer_B IS not NULL OR Answer_B <> "");')
    # 获得查询结果集:
    danxuantishu = cursor.fetchall()
    danxuantishu = len(danxuantishu)
    print(danxuantishu)
    cursor.execute(
        'SELECT * FROM exam WHERE (Answer_A IS not NULL OR Answer_A <> "") AND (Answer_B IS NULL OR Answer_B = "");')
    duoxuantishu = cursor.fetchall()
    duoxuantishu = len(duoxuantishu)
    print(duoxuantishu)

    cursor.execute('SELECT * FROM exam WHERE (Answer_A IS NULL or Answer_A = "");')
    tiankongtishu = cursor.fetchall()
    tiankongtishu = len(tiankongtishu)
    danxuantishu = danxuantishu
    duoxuantishu = duoxuantishu
    tiankongtishu = tiankongtishu



    k=k+1
    if k>=len(values) or k>= danxuantishu+duoxuantishu+tiankongtishu:
        # showinfo("提示","题目做完了")

        conn = sqlite3.connect('test2.db')
        cursor = conn.cursor()
        # 执行查询语句:
        cursor.execute(
            'SELECT MAX(score) FROM score;')

        maxscore = cursor.fetchall()

        maxscore = maxscore[0][0]
        maxscore = int(maxscore)
        if maxscore !=None:
            if maxscore<score:
                max_score()

        root2 = tkinter.Tk()
        root2.title("题目做完了")
        # 设置弹窗大小
        root2.geometry("400x100")  # 宽度为 300 像素，高度为 200 像素

        # 添加按钮




        button1 = tkinter.Button(root2, text="确定", command=show_message)
        button1.pack(side=tkinter.LEFT, padx=(50, 5), pady=10)

        button2 = tkinter.Button(root2, text="查看排名", command=show_ranking)
        button2.pack(side=tkinter.RIGHT, padx=(5, 45), pady=10)

        conn = sqlite3.connect('test2.db')
        cursor = conn.cursor()
        score2 = score
        cursor.execute(
            "insert into score (user,score) values ('" + username + "', "+str(score2)+")")



        # 关闭Cursor:
        cursor.close()
        # 提交事务:
        conn.commit()
        # 关闭Connection:
        conn.close()

        return
    #显示下一题
    # if values[-1] == "danxuan22":
    print(k%2)
    if k<danxuantishu:

        # 单选题
        clear_window(root)

        conn = sqlite3.connect('test2.db')
        cursor = conn.cursor()
        # 执行查询语句:
        cursor.execute(
            'SELECT * FROM exam WHERE (Answer_A IS NOT NULL AND Answer_A <> "") AND (Answer_B IS not NULL OR Answer_B <> "");')
        # 获得查询结果集:
        mydanxuanti = cursor.fetchall()

        timu = tkinter.Label(root, text=mydanxuanti[k][0])  # 题目
        timu.pack()
        f1 = Frame(root)  # 创建第1个Frame组件
        f1.pack()
        # 使用循环创建单选按钮
        options = ['A', 'B', 'C', 'D']
        for i, option in enumerate(options, 1):
            radio = tkinter.Radiobutton(f1, variable=r, value=option, text=mydanxuanti[k][i])
            print(mydanxuanti[k][i])

            radio.pack()

        f2 = Frame(root)  # 创建第2个Frame组件
        f2.pack()

        def tiaozhuan():
            callNext(num=r.get(),leixing = "danxuan")

        Button(f2, text='下一题', command=tiaozhuan).pack(side=LEFT)
        Button(f2, text='结  果', command=callResult).pack(side=LEFT)

    elif k < duoxuantishu+danxuantishu and k >= danxuantishu:
        # 多选题
        # 选项列表
        conn = sqlite3.connect('test2.db')
        cursor = conn.cursor()
        # 执行查询语句:
        cursor.execute('SELECT * FROM exam WHERE (Answer_A IS NOT NULL AND Answer_A <> "") AND (Answer_B IS NULL OR Answer_B = "");')

        # 获得查询结果集:
        # values = cursor.fetchall()
        choices = cursor.fetchall()


        duoxuan_num = duoxuantishu+danxuantishu - k - 1
        duoxuantimu = choices[duoxuan_num][0]
        myanser = choices[duoxuan_num][5]
        choices = choices[duoxuan_num][1]
        choices = choices.split("||")


        # 多选题
        # global vars_list
        clear_window(root)
        timu = tkinter.Label(root, text=duoxuantimu)  # 题目
        timu.pack()
        f1 = Frame(root)  # 创建第1个Frame组件
        f1.pack()
        # 选项列表


        # for choise in values[]
        # choices = ["选项1", "选项2", "选项3", "选项4"]

        # 创建多选框
        check_var = []
        for choice in choices:
            var = tkinter.IntVar()
            check_var.append(var)

            checkbox = tkinter.Checkbutton(root, text=choice, variable=var)
            checkbox.pack(anchor=tkinter.W)

        # 创建按钮，直接定义按钮点击事件
        def print_selected():
            selected_items = [choices[index] for index, value in enumerate(check_var) if value.get() == 1]
            print("Selected items:", selected_items)
            duoxuan_list = ""
            for y in selected_items:

                duoxuan_list = duoxuan_list+"," +y
            callNext(num = duoxuan_list,leixing="duoxuan",myanser = myanser)


            return selected_items

        f2 = Frame(root)  # 创建第2个Frame组件
        f2.pack()



        Button(f2, text='下一题', command=print_selected).pack(side=LEFT)
        Button(f2, text='结  果', command=callResult).pack(side=LEFT)


    elif k < danxuantishu+duoxuantishu+tiankongtishu and k >= duoxuantishu+danxuantishu:
        # 填空题

        # 选项列表
        conn = sqlite3.connect('test2.db')
        cursor = conn.cursor()
        # 执行查询语句:
        cursor.execute('SELECT * FROM exam WHERE (Answer_A IS NULL OR Answer_A = "") AND (Answer_B IS NULL OR Answer_B = "");')

        # 获得查询结果集:
        # values = cursor.fetchall()
        choices = cursor.fetchall()
        tiankong_num = danxuantishu+duoxuantishu+tiankongtishu - k - 1
        tiankong_timu = choices[tiankong_num][0]
        myanser = choices[tiankong_num][5]
        clear_window(root)
        timu = tkinter.Label(root, text=tiankong_timu)  # 题目
        timu.pack()
        # 创建一个输入框
        entry = tkinter.Entry(root)
        entry.pack(pady=5)

        f2 = Frame(root)  # 创建第2个Frame组件
        f2.pack()
        def tiaozhuan():
            print(entry.get())
            callNext(num = entry.get(),leixing="tiankong",daan = myanser)

        Button(f2, text='下一题', command=tiaozhuan).pack(side=LEFT)
        Button(f2, text='结  果', command=callResult).pack(side=LEFT)

    r.set('E')
# def show_selected():
#     selected_options = [option.get() for option in options]
#     print("Selected options:", selected_options)
#
# root = tkinter.Tk()
# root.title("Multiple Checkboxes")

def clear_window(window):
    # 销毁窗口中的所有部件
    for widget in window.winfo_children():
        widget.destroy()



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

# radio5=tkinter.Radiobutton(f1,variable=r,value='D',text=values[k][4])
# radio5.pack()

f2 = Frame(root)						#创建第2个Frame组件
f2.pack()
Button(f2,text = '下一题',command=callNext).pack(side = LEFT)
Button(f2,text = '结  果',command=callResult).pack(side = LEFT)


# window.fill(w_bg)
# if islogin == True:

#
root.mainloop()
# right()