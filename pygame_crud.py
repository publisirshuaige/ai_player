import pygame
import sys

pygame.init()

# 设置窗口尺寸和标题
window_width = 600
window_height = 400
window = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption('管理列表')

# 设置颜色
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GRAY = (200, 200, 200)

# 设置字体
font = pygame.font.Font("F:\py\image\GongFanBaDaoTi-2.ttf",32)

# 初始化列表和变量
item_list = ["Item 1", "Item 2", "Item 3"]
selected_item_index = -1
input_active = False
input_text = ''
action = None

# 定义按钮和输入框的位置
add_button_rect = pygame.Rect(450, 50, 100, 40)
edit_button_rect = pygame.Rect(450, 100, 100, 40)
delete_button_rect = pygame.Rect(450, 150, 100, 40)
input_rect = pygame.Rect(50, 300, 400, 40)

# 渲染按钮文字
add_button_text = font.render('新增', True, WHITE)
edit_button_text = font.render('修改', True, WHITE)
delete_button_text = font.render('删除', True, WHITE)

def draw_items():
    """ 渲染列表中的项目 """
    y_offset = 50
    for i, item in enumerate(item_list):
        item_text = font.render(item, True, BLACK)
        item_rect = pygame.Rect(50, y_offset, 350, 35)
        if i == selected_item_index:
            pygame.draw.rect(window, GRAY, item_rect)
        window.blit(item_text, (60, y_offset + 5))
        y_offset += 40

def manage_list_page():
    global input_active, input_text, selected_item_index, action

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                # 检查输入框的激活状态
                input_active = input_rect.collidepoint(event.pos)

                # 检查按钮的点击
                if add_button_rect.collidepoint(event.pos):
                    action = 'add'
                    input_text = ''
                    input_active = True
                elif edit_button_rect.collidepoint(event.pos) and selected_item_index != -1:
                    action = 'edit'
                    input_text = item_list[selected_item_index]
                    input_active = True
                elif delete_button_rect.collidepoint(event.pos) and selected_item_index != -1:
                    del item_list[selected_item_index]
                    selected_item_index = -1

                # 检查是否选中列表中的项目
                y_offset = 50
                for i in range(len(item_list)):
                    item_rect = pygame.Rect(50, y_offset, 350, 35)
                    if item_rect.collidepoint(event.pos):
                        selected_item_index = i
                        break
                    y_offset += 40

            elif event.type == pygame.KEYDOWN:
                if input_active:
                    if event.key == pygame.K_RETURN:
                        if action == 'add' and input_text:
                            item_list.append(input_text)
                        elif action == 'edit' and input_text:
                            item_list[selected_item_index] = input_text
                        input_text = ''
                        input_active = False
                    elif event.key == pygame.K_BACKSPACE:
                        input_text = input_text[:-1]
                    else:
                        input_text += event.unicode

        # 渲染背景
        window.fill(WHITE)

        # 渲染列表中的项目
        draw_items()

        # 渲染输入框
        pygame.draw.rect(window, BLACK, input_rect, 2)
        input_surface = font.render(input_text, True, BLACK)
        window.blit(input_surface, (input_rect.x + 5, input_rect.y + 5))

        # 渲染按钮
        pygame.draw.rect(window, BLACK, add_button_rect)
        window.blit(add_button_text, (add_button_rect.x + 10, add_button_rect.y ))

        pygame.draw.rect(window, BLACK, edit_button_rect)
        window.blit(edit_button_text, (edit_button_rect.x + 10, edit_button_rect.y + 5))

        pygame.draw.rect(window, BLACK, delete_button_rect)
        window.blit(delete_button_text, (delete_button_rect.x + 10, delete_button_rect.y + 5))

        pygame.display.update()

# 调用管理列表页面函数
manage_list_page()
