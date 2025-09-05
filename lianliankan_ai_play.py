import pyautogui
from PIL import ImageGrab, Image
import numpy as np

def ClickPos(x,y):#鼠标移动到(x,y)并且点击
    pyautogui.moveTo(x,y,0.001)#鼠标在0.001秒内移动到(x，y)
    pyautogui.click()#点击鼠标当前位置
    return

def cal_posX(x):return (x- 0.5) * pic_height + pos1y#通过小图片所在行数计算出在实际屏幕的像素点y坐标
def cal_posY(y):return (y- 0.5) * pic_len + pos1x   #通过小图片所在列数计算出在实际屏幕的像素点x坐标

def getDhash(im):#得到dhash串
    # im_gray = np.array(im.resize((9, 8), Image.ANTIALIAS).convert('L'), 'f')#压缩图片为（9，8）大小，并且转为灰度图，并且使用np.array转成像素数组
    # hash_str=''#dhash串
    # for i in range(8):
    #     for j in range(8):
    #         if im_gray[i,j]>im_gray[i,j+1]:
    #             hash_str+= '1'#如果[i,j]像素点大于[i,j+1]就生成hash值1，否则生成hash值0
    #         else:
    #             hash_str+= '0'
    # return hash_str

    im_gray = np.array(im.resize((9, 8), Image.LANCZOS).convert('L'), 'f')  # 使用 LANCZOS 代替 ANTIALIAS
    hash_str = ''
    for i in range(8):
        for j in range(8):
            if im_gray[i, j] > im_gray[i, j + 1]:
                hash_str += '1'
            else:
                hash_str += '0'
    return hash_str


def isMatch(hash1, hash2):
    mismatch=0#不匹配度,两个01hash串相同位置不同字符的个数
    for i in range(len(hash1)):#遍历长度
        if hash1[i]!=hash2[i]:
            mismatch+=1
    return mismatch < 16#不匹配度很小时，认为两张图片相同，有时候需要自己手动调，太高或者太低都会导致图片种类识别错误

def getIndex(im, im_list):#得到该图片的下标
    for i in range(len(im_list)):#遍历图片列表，查看图片是否存在
        if isMatch(getDhash(im), getDhash(im_list[i])):
            return i#如果存在就返回图片的下标
    return -1#不存在返回-1

def valid(st):#dfs判断点移动到的位置是否合法
    if(0<=st[0]<=row+1 and 0<=st[1]<=col+1 and arr[st[0]][st[1]]==0 ):return True
    return False

def isConnectable(st,e,dir):  #参数：起点，终点，上次转弯方向
    step=vis[st[0]][st[1]]  #当前拐弯次数

    if(st==e and step<=maxTurns):#从起点到达终点并且拐弯次数少于两次
        global flag#声明全局变量，python在函数里改变变量值需要申明，但项列表或者numpy矩阵就不需声明就能直接修改其元素的值
        flag = True
        return

    if((st != e and step == maxTurns)or step>maxTurns):return#减枝，未到终点，拐弯2次，或者超过两次拐弯都可以结束当前的递归

    for value in  direct:   #在四个方向上生成新的节点
        x,y = st[0] + value[0] , st[1] + value[1]#在四个方向上生成新的节点
        next_st = [x, y]#新节点
        if (not valid(next_st)):#新节点不合法直接进入下一次循环
            continue
        if(vis[x][y]<step):continue#拐弯次数超过直接进入下一次循环
        if (dir!=[0,0] and dir != value and vis[x][y] < step + 1):
            continue#如果不是初始方向，并且上次方向和这次不一样（需要拐弯）,但是拐弯次数不小于超过(x，y)就没必要进入（x，y）点，因为其他格子已经有更优的路径
        if (dir!=[0,0] and dir != value):#如果不是初始方向，并且上次方向和这次不一样（需要拐弯）拐弯次数+1
            vis[x][y] = step + 1
        else:
            vis[x][y] = step#不需要拐弯，拐弯次数不变
        arr[x][y]=1 #将走过的路标记，避免来回走陷入死循环
        isConnectable(next_st, e, value)
        arr[x][y]=0 #回溯变成初始状态
        if(flag):return

def getArr():#截取大图片，返回小图片，图片处理后返回二维数字矩阵
    arr = np.zeros((row + 2, col + 2), dtype=np.int32)  #数字矩阵,外围设为0，并且初始化为0
    image_type_list = []  # 列表去重后的所有图片种类
    image_list = {}#小图片元组
    # 图片位置需要与当前屏幕分辨率相匹配
    image = ImageGrab.grab((pos1x, pos1y, pos2x, pos2y))  # 截图获取整张图片
    # 显示截取的图像
    # image.show()
    for x in range(row):#将图片分割成小块存入二维数组
        image_list[x] = {}#将x行全部赋值为空
        for y in range(col):
            left = y * pic_len + cor
            top = x * pic_height + cor
            right = (y + 1) * pic_len - cor
            bottom = (x + 1) * pic_height - cor
            im = image.crop((left, top, right, bottom))# 用crop函数切割成小图标，参数为图标的左上角和右下角左边(在整张大图片中的位置)
            # im.show()
            image_list[x][y] = im   # 将切割好的图标存入对应的位置

    for i in range(row):#将图片数字化
        for j in range(col):
            im = image_list[i][j]#识别出不同的图片，将图片矩阵转换成数字矩阵

            index = getIndex(im,image_type_list)# index验证当前图标是否已存入
            if index < 0:
                image_type_list.append(im)
                arr[i + 1][j + 1] = len(image_type_list)
            else:
                arr[i + 1][j + 1] = index + 1
    return arr

###全局变量
flag=False#两张相同图片是否可以联通，初始换为Flase
pos1x,pos1y,pos2x,pos2y=378, 408, 1190, 932#左上角坐标，右下角坐标
row,col=10,14   #行数，列数
pic_len= (pos2x - pos1x) / col #图片长
pic_height= (pos2y - pos1y) / row #图片高
total=row*col#图片总数
cor=10#小图片边框误差消除误差
direct=[[1,0],[-1,0],[0,1],[0,-1]]#搜索时可行走的四个方向
maxTurns =2#连连看情况下的最大拐弯数
vis =  np.full((row+2, col+2), maxTurns + 10)#记录拐弯的次数,初始化为比拐弯次数更大的数
###全局变量

####玩游戏过程
# ClickPos(1691,17)#点击缩小键,缩小当前pycharm编辑器，运行程序之前需要把游戏窗口先打开，其实也可以用类似selenium这样的自动化库来打开，但是懒得写了。。。
ClickPos(1750,17)#点击缩小键,缩小当前pycharm编辑器，运行程序之前需要把游戏窗口先打开，其实也可以用类似selenium这样的自动化库来打开，但是懒得写了。。。

arr=getArr()#得到图片的二维数字矩阵
print(arr)

Maxcnt=0#防止图片识别不精准时，程序死循环
while total>0:
    Maxcnt+=1
    if(Maxcnt>300):exit()#超过300次循环结束程序
    for xi in range(1,row+1):
        for yi in range(1, col + 1):#枚举所有起点
            if(arr[xi][yi]==0):continue#如果该点已被消去就跳过
            for xj in range(1, row + 1):
                for yj in range(1, col + 1):#枚举所有终点
                    if (arr[xi][yi]!=arr[xj][yj] or arr[xj][yj] == 0 or [xi,yi]==[xj,yj]): continue#起点终点不能是被消去的点，而且必须是同一张图片
                    temp_v=arr[xj][yj]
                    arr[xj][yj]=0   #j作为终点，暂且变成空白，变成通路

                    vis = np.full((row + 2, col + 2), maxTurns + 10)#将标记拐弯步数的数组赋值为最大值
                    vis[xi][yi]=0#起点的拐弯数赋值为0
                    isConnectable([xi, yi], [xj, yj], [0, 0])#判断两点是否可连接参数：起点坐标，终点坐标，【0，0】为初始方向
                    if(flag):#如果可以连接
                        flag=False
                        total-=2#总数减去被消去的两块
                        arr[xi][yi]=0#把起点的值赋值为0，意思是以消去
                        print(xi,yi,xj,yj)
                        ClickPos(cal_posY(yi),cal_posX(xi))
                        ClickPos(cal_posY(yj),cal_posX(xj))#点击两点在屏幕的实际位置
                    else:
                        arr[xj][yj]=temp_v#如果两点不可连接就复原终点的值
print(arr)
###玩游戏过程






















