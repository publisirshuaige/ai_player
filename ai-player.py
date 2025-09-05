"""
# -*- coding: utf-8 -*-
Time    : 2024-05-22 11:45
file1    : ai_player
file    : ai-player.py
                                    ——李龙先生
"""
import cv2
import os

def build_dir(dir_path):
    """
    创建目录（当目录不存在时）
    :param dir_path:
    :return:
    """
    if not os.path.exists(dir_path):
        os.makedirs(dir_path)

def main(video_path,image_dir,pick_interval_seconds):
    cap = cv2.VideoCapture(video_path)

    fps = cap.get(cv2.CAP_PROP_FPS)
    pick_number = int(fps * pick_interval_seconds)

    frame_index = 0
    while cap.isOpened():
        ret,frame = cap.read()
        if not ret:
            break

        # 帧索引可以被选取号整除时，保存这张图片
        if frame_index % pick_number == 0:
            image_path = os.path.join(image_dir,f"{frame_index}.jpg")
            cv2.imwrite(image_path,frame)
            print(f"截图已保存：{image_path}")

        frame_index += 1

    print("截图已经完成")

if __name__ == '__main__':
    # 视频地址
    video_path = "G:\\python_workspace\\ai_player\\video\\2024-05-22 11-22-26.mkv"
    # 图片存放路径
    image_dir = "G:\\python_workspace\\ai_player\\video\\image"
    # 截图秒速间隔
    pick_interval_seconds = 3
    build_dir(image_dir)
    main(video_path,image_dir,pick_interval_seconds)