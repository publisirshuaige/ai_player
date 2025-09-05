# -*- coding: utf-8 -*-
"""
Time    : 2024-05-23 1:02
file1   : ai_player
file    : auto_clicker.py
                                    ——李龙先生
"""

import pyautogui
import time
import threading
import keyboard

# 连点器类
class AutoClicker:
    def __init__(self, interval=0.1):
        self.interval = interval  # 点击间隔（秒）
        self.running = False  # 连点器状态
        self.thread = None  # 连点器线程

    def start(self):
        if not self.running:
            self.running = True
            self.thread = threading.Thread(target=self._click)
            self.thread.start()

    def stop(self):
        if self.running:
            self.running = False
            self.thread.join()

    def _click(self):
        while self.running:
            pyautogui.click()
            time.sleep(self.interval)

# 创建连点器实例，设置点击间隔为0.1秒
clicker = AutoClicker(interval=0.01)

# 键盘事件处理
def on_key_event(event):
    if event.name == 'j':
        clicker.start()
        print("Auto clicker started.")
    elif event.name == 'k':
        clicker.stop()
        print("Auto clicker stopped.")

# 监听按键j
keyboard.on_press(on_key_event)

# 保持主线程运行
print("Press 'j' to start auto clicker, 'k' to stop. Press 'q' to quit.")
try:
    while True:
        if keyboard.is_pressed('q'):
            break
        time.sleep(0.1)
except KeyboardInterrupt:
    pass
finally:
    clicker.stop()
    print("Program exited.")
