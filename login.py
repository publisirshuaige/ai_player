# # -*- coding: utf-8 -*-

import PySimpleGUI as sg  # Part 1 - 导入库
import xlrd
import xlwt
import yaml
from xlutils.copy import copy

class LoginUI():

    def __init__(self):
        self.is_login = False
        #1是账号未注册，2是密码错误，3是登录成功
        self.login_statu = 0

    def login(self):
        while True:
            if self.login_statu == 1:
                break

            # 定义窗口的内容
            layout = [[sg.Text("请输入你的账号")],  # Part 2 - 排版
                      [sg.Input()],
                      [sg.Text("请输入你的密码")],
                      [sg.Input()],
                      [sg.Button('确认'),sg.Button("注册")]]
            # 创建窗口
            window = sg.Window('Window Title', layout)  # Part 3 - 窗口定义
            # 取到事件和输入值数据格式类似这样('确认', {0: '123', 1: '123'})
            event, values = window.read()  # Part 4 - 开启主循环 window.read()
            # print(window.read())
            if event =="注册":
                window.close()
                self.register()
                break

            #点击X关闭窗口
            if event == None:
                window.close()
                break
            print('Hello', values[0],values[1],event, "! Thanks for trying PySimpleGUI")
            # with open('.../material/userInfo/user.yaml', 'r', encoding='utf8') as file:  # utf8可识别中文
            #     userList = yaml.safe_load(file)
            wb = xlrd.open_workbook('../material/userInfo/zhanghaomim.xls')
            wb.sheet_names()
            sh = wb.sheet_by_index(0)
            # sh = wb.sheet_by_name(u'zhanghaomima')
            self.userName = ""
            # for rownum in range(sh.nrows):
                # print(sh.col_values(rownum))
            userList = sh.col_values(0)
            # print(userList)
            num=0
            for i in userList:
                i = str(i)
                num = num+1
                print(i)
                if values[0] == i:
                    print(i)
                    print("用户名正确")
                    userMima = sh.col_values(1)[num-1]
                    userMima = str(userMima)
                    if values[1] == userMima:
                        self.is_login = True
                        #用户名赋值
                        self.userName = i
                        print("用户名，密码正确")
                        self.login_statu = 1
                        userNotfind = sg.Window("", [[sg.Text("登录成功，点击开始进入游戏")], [sg.Button("开始")]])
                        userNotfind.read()
                        userNotfind.close()
                        # window.close()  # Part 5 - 关闭窗口
                        break
                    else:
                        userNotfind = sg.Window("", [[sg.Text("密码错误")], [sg.Button("确认")]])
                        userNotfind.read()
                        userNotfind.close()
                        print("密码错误")
                        self.login_statu = 2
                        break
            if self.login_statu !=2 and self.login_statu != 1:
                userNotfind = sg.Window("",[[sg.Text("该账户未注册")],[sg.Button("确定")]])
                userNotfind.read()
                userNotfind.close()

            if self.is_login == True:
                window.close()  # Part 5 - 关闭窗口
                break
        return self.login_statu,self.userName

    def register(self):
        while True:
            # 定义窗口的内容
            layout = [[sg.Text("请输入需要注册账号")],  # Part 2 - 排版
                      [sg.Input()],
                      [sg.Text("请输入需要注册密码")],
                      [sg.Input()],
                      [sg.Button('确认'),sg.Button("返回登录")]]

            # 创建窗口
            window = sg.Window('Window Title', layout)  # Part 3 - 窗口定义
            event, values = window.read()  # Part 4 - 开启主循环 window.read()
            # 点击X关闭窗口
            if event == None:
                window.close()
                break
            print('Hello', values[0],values[1], "! Thanks for trying PySimpleGUI")
            res = {str(values[0]): values[1]}
            if event =="返回登录":
                window.close()  # Part 5 - 关闭窗口
                self.login()
                break

            # with open('.../material/userInfo/user.yaml', 'r', encoding='utf8') as file:  # utf8可识别中文
            #     userList = yaml.safe_load(file)
            wb = xlrd.open_workbook('../material/userInfo/zhanghaomim.xls')
            wb.sheet_names()
            sh = wb.sheet_by_index(0)
            # sh = wb.sheet_by_name(u'zhanghaomima')
            self.userName = ""
            for rownum in range(sh.nrows):
                print(sh.row_values(rownum))
                userList = sh.row_values(rownum)[0]
                print(userList)

                if str(values[0]) == userList:
                    print(userList)
                    print("用户已存在")
                    userNotfind = sg.Window("", [[sg.Text("用户已存在")], [sg.Button("确定")]])
                    userNotfind.read()
                    userNotfind.close()
                    window.close()
                    self.login_statu = 2
                    break

                # else:
                #     #a是追加数据，w是写入数据
                #     # with open('.../material/userInfo/user.yaml', "a", encoding="utf-8") as f:
                #     #     yaml.dump(res, f)
                #     book2 = copy(wb)
                #     worksheet = wb.sheet_by_name("zhanghaomima")
                #     sheet = book2.get_sheet(0)  # 获取第几个sheet页，book2现在的是xlutils里的方法，不是xlrd的
                #     # sh = sheet.sheet_by_index(0)
                #     sheet.write(worksheet.nrows, 0, values[0])
                #     sheet.write(worksheet.nrows, 1, values[1])
                #     userNotfind = sg.Window("飞机大战",[[sg.Text("注册成功")], [sg.Button("进入游戏")]])
                #     event2 = userNotfind.read()[0]
                #     book2.save('../material/userInfo/zhanghaomim.xls')
                #     if event2 == "进入游戏":
                #         self.login_statu = 1
                #         userNotfind.close()
                #         window.close()  # Part 5 - 关闭窗口
                #         self.login()
                #         break
            if self.login_statu ==0:
                book2 = copy(wb)
                worksheet = wb.sheet_by_name("zhanghaomima")
                sheet = book2.get_sheet(0)  # 获取第几个sheet页，book2现在的是xlutils里的方法，不是xlrd的
                # sh = sheet.sheet_by_index(0)
                sheet.write(worksheet.nrows, 0, values[0])
                sheet.write(worksheet.nrows, 1, values[1])
                userNotfind = sg.Window("飞机大战",[[sg.Text("注册成功")], [sg.Button("进入游戏")]])
                event2 = userNotfind.read()[0]
                book2.save('../material/userInfo/zhanghaomim.xls')
                if event2 == "进入游戏":
                    self.login_statu = 1
                    userNotfind.close()
                    window.close()  # Part 5 - 关闭窗口
                    self.userName = values[0]
                    self.login()
                    break
            if self.login_statu == 1:
                break
        return self.login_statu,self.userName

            # Finish up by removing from the screen

if __name__ == '__main__':

    test = LoginUI().register()