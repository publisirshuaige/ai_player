"""
# -*- coding: utf-8 -*-
Time    : 2024-05-23 0:13
file1    : ai_player
file    : display_video.py
                                    ——李龙先生
"""
import cv2

import cv2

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
    cap = cv2.VideoCapture("E:\\video\\2024-05-22 11-22-26.mkv")
    while cap.isOpened():
        ret, frame = cap.read()
        if ret:
            frame = ai_boxes(frame)
            cv2.imshow("video", frame)

        if cv2.waitKey(1) &0xFF == 27: # 按"ESc键退出
            break
    cap.release()
    cv2.destroyAllWindows()
if __name__ == '__main__':
    main()







