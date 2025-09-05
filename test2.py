import tkinter as tk
from tkinter import messagebox

def show_message():
    messagebox.showinfo("消息", "你点击了按钮！")

def show_ranking():
    ranking_window = tk.Toplevel(root)
    ranking_window.title("Ranking")

    # 示例排行榜数据
    ranking_data = [
        "1. Player A - 1000 points",
        "2. Player B - 800 points",
        "3. Player C - 600 points",
        "4. Player D - 400 points",
        "5. Player E - 200 points",
    ]

    ranking_label = tk.Label(ranking_window, text="\n".join(ranking_data), justify=tk.LEFT)
    ranking_label.pack(padx=20, pady=20)

    close_button = tk.Button(ranking_window, text="Close", command=ranking_window.destroy)
    close_button.pack(pady=(0, 20))


# 创建主窗口
root = tk.Tk()
root.title("简单弹窗")

# 设置弹窗大小
root.geometry("200x100")  # 宽度为 300 像素，高度为 200 像素

# 添加按钮
button1 = tk.Button(root, text="确定", command=show_message)
button1.pack(side=tk.LEFT, padx=(50, 5), pady=10)

button2 = tk.Button(root, text="查看排名", command=show_ranking)
button2.pack(side=tk.RIGHT, padx=(5, 45), pady=10)



# 运行主循环
root.mainloop()
