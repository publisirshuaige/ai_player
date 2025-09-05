"""
# -*- coding: utf-8 -*-
Time    : 2024-05-23 0:50
file1    : ai_player
file    : dispaly_game.py
                                    ——李龙先生
"""
import cv2
from ultralytics import YOLO
import win32gui
import numpy as np
from PIL import ImageGrab


from ultralytics import YOLO
#加载模型
model = YOLO( 'runs/detect/train/weights/best.pt' )#类别对应的名宁,及rgb颜色
clazz_dict = {
    0: ( 'famer', (255,0,0)),
    1: ( 'kongdi', (0,255,0)),
    2: ( 'yibozhong', (0,0,255)),
    3: ( 'yichengshu',(255,255,0)),
    4: ('yisashui', (255, 255, 0)),

}

def ai_boxes(image ) :
    """
    增加ai识别的框
    : param image:图片像素张量: return:增加显示后的张量
    """

    result = model(image)[0]
    boxes = result.boxes.data.cpu().numpy().tolist()
    for x1, y1, x2, y2, conf,cls in boxes:
        x1, y1, x2, y2, cls = int(x1), int(y1),int(x2),int(y2),int(cls)
        cls_name,cls_rgb = clazz_dict[cls]
        #增加框
        cv2.rectangle(image,(x1, y1),(x2,y2), cls_rgb,1)
        #增加文字
        cv2.putText(image,cls_name,(x1,y1),cv2.FONT_HERSHEY_COMPLEX,0.5,cls_rgb,  1)
    return image


def main():
#读取游戏窗口,需要先打开游戏
    win_id = win32gui.FindWindow (None,'Pixels: An Infinite World of Endless Adventure - Google Chrome' )
    while True:
        #获取窗口位置信息
        win_bbox = win32gui.GetWindowRect(win_id)
        #读取窗口位置像素信息
        game_window = np.array(ImageGrab. grab(bbox=win_bbox))#两个库色彩模式不同，转换色彩模式
        image = cv2.cvtColor(game_window,cv2.COLOR_BGR2RGB)

        image = ai_boxes(image)

        cv2.imshow("video", image)
        #按"Esc"键退出
        if cv2.waitKey(1)&0xFF == 27:
            break
    cv2.destroyAllWindows()

if __name__ == '__main__':
    main()
