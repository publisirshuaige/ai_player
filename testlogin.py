import pygame
import sys

from PyQt5.QtWidgets import QApplication

from myqt5manage import EssayEditor

import sqlite3

conn = sqlite3.connect('test2.db')
cursor = conn.cursor()
# 执行查询语句:
cursor.execute('select * from user')



# 获得查询结果集:
values = cursor.fetchall()


# 初始化Pygame
pygame.init()

# 设置窗口尺寸
window_width = 400
window_height = 300
window = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption('登录框')

# 设置颜色
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)

# 设置字体
font = pygame.font.Font("F:\py\image\GongFanBaDaoTi-2.ttf", 32)

# 设置输入框
username_rect = pygame.Rect(150, 100, 200, 35)
password_rect = pygame.Rect(150, 160, 200, 35)
username = ''
password = ''
username_active = False
password_active = False

# 设置按钮
button_rect = pygame.Rect(150, 220, 100, 40)

# 设置光标
cursor_visible = False
cursor_counter = 0
cursor_max_counter = 3000  # 光标闪烁的最大计数值

# 设置弹窗
def show_error_message(message):
    pygame.display.set_caption('登录框 - 错误')
    error_font = pygame.font.Font("F:\py\image\GongFanBaDaoTi-2.ttf", 24)
    error_surface = error_font.render(message, True, RED)
    window.blit(error_surface, (50, 25))
    pygame.display.update()
    pygame.time.wait(2000)  # 显示错误信息 2 秒后恢复标题
    pygame.display.set_caption('登录框')

# 渲染文本
username_text_surface = font.render('账号:', True, BLACK)
password_text_surface = font.render('密码:', True, BLACK)
button_text_surface = font.render('登录', True, WHITE)

def login_window():
    global username_active, password_active, username, password, cursor_visible, cursor_counter  # 声明为全局变量
    login_run = True
    # 主循环
    while login_run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                # 检查用户名输入框和密码输入框的激活状态
                username_active = username_rect.collidepoint(event.pos)
                password_active = password_rect.collidepoint(event.pos)
                if button_rect.collidepoint(event.pos):

                    for i in range(len(values)):
                        if username == values[i][0]:
                            if password == values[i][1]:

                                if 1 == 1 and 2 == 2:  # 修改为正确密码
                                    print("Username:", username)
                                    print("Password:", password)
                                    # 用户名密码正确登陆成功，关闭登陆窗口
                                    login_run = False
                                    show_selection_window(username)
                                    print("4444444444444444444444444444")
                                    return username
                                    # break
                                    # pygame.quit()
                                    # sys.exit()
                            else:
                                show_error_message("用户名或密码错误!")  # 密码错误时显示弹窗
                        # else:
                        #     show_error_message("用户名或密码错误!")  # 密码错误时显示弹窗
            if event.type == pygame.KEYDOWN:
                # 根据激活状态更新用户名和密码
                if username_active:
                    if event.key == pygame.K_BACKSPACE:
                        username = username[:-1]
                    else:
                        username += event.unicode
                if password_active:
                    if event.key == pygame.K_BACKSPACE:
                        password = password[:-1]
                    else:
                        password += event.unicode

        # 光标闪烁
        cursor_counter += 1
        if cursor_counter >= cursor_max_counter:
            cursor_visible = not cursor_visible
            cursor_counter = 0

        # 渲染背景
        window.fill(WHITE)

        # 渲染文本输入框
        pygame.draw.rect(window, BLACK, username_rect, 2)
        pygame.draw.rect(window, BLACK, password_rect, 2)

        # 渲染光标
        if username_active and cursor_visible:
            cursor_position = username_rect.x + font.size(username)[0] + 5
            pygame.draw.line(window, BLACK, (cursor_position, username_rect.y + 5),
                             (cursor_position, username_rect.y + username_rect.height - 5), 2)
        if password_active and cursor_visible:
            cursor_position = password_rect.x + font.size('*' * len(password))[0] + 5
            pygame.draw.line(window, BLACK, (cursor_position, password_rect.y + 5),
                             (cursor_position, password_rect.y + password_rect.height - 5), 2)

        # 渲染按钮按钮位置
        pygame.draw.rect(window, BLACK, button_rect)
        window.blit(button_text_surface, (button_rect.x + 10, button_rect.y - 5 ))

        # 渲染文本文本位置
        window.blit(username_text_surface, (10, 92))
        window.blit(password_text_surface, (10, 152))
        username_surface = font.render(username, True, BLACK)
        password_surface = font.render('*' * len(password), True, BLACK)
        window.blit(username_surface, (username_rect.x + 5, username_rect.y + 5))
        window.blit(password_surface, (password_rect.x + 5, password_rect.y + 5))

        pygame.display.update()

    print(username)
    # pygame.quit()
    # sys.exit()
    return True


def show_selection_window(username):
    selection_run = True
    game_button_rect = pygame.Rect(50, 100, 150, 40)# 修改按钮位置
    admin_button_rect = pygame.Rect(230, 100, 150, 40)# 修改按钮位置
    game_button_text_surface = font.render('进入游戏', True, WHITE)
    admin_button_text_surface = font.render('进入管理页面', True, WHITE)

    while selection_run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if game_button_rect.collidepoint(event.pos):
                    print("进入游戏")
                    selection_run = False
                if admin_button_rect.collidepoint(event.pos):
                    print("进入管理页面")
                    selection_run = False
                    # pygame.quit()

                    app = QApplication(sys.argv)
                    window_mange = EssayEditor("")
                    window_mange.show()
                    app.exec_()
                    # sys.exit()

                    print(123123)
                    selection_run = False
                    show_selection_window(username)




        window.fill(WHITE)
        pygame.draw.rect(window, BLACK, game_button_rect)
        pygame.draw.rect(window, BLACK, admin_button_rect)
        window.blit(game_button_text_surface, (game_button_rect.x + 10, game_button_rect.y ))#文字位置
        window.blit(admin_button_text_surface, (admin_button_rect.x + 10, admin_button_rect.y ))#文字位置

        pygame.display.update()

# 调用登录窗口函数
# login_window()
