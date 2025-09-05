import sqlite3			# 导入SQLite驱动


conn = sqlite3.connect('test2.db')
cursor = conn.cursor()
# 执行查询语句:
cursor.execute('SELECT * FROM exam WHERE (Answer_A IS NOT NULL AND Answer_A <> "") AND (Answer_B IS NULL OR Answer_B = "");')
# 获得查询结果集:
values = cursor.fetchall()
print(values)
cursor.execute('SELECT * FROM exam WHERE (Answer_A IS NULL OR Answer_A = "") AND (Answer_B IS NULL OR Answer_B = "");')
values = cursor.fetchall()
print(values)

cursor.execute('SELECT * FROM exam WHERE (Answer_B IS NOT NULL AND Answer_B <> "");')
values = cursor.fetchall()
print(values)
print(len(values))

