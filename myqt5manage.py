import sys
import sqlite3
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QTextEdit, QPushButton, QLabel, \
    QMessageBox, QScrollArea, QLineEdit

class EssayEditor(QWidget):
    def __init__(self, que_id):
        super().__init__()
        self.conn = sqlite3.connect('test2.db')
        self.que_id = que_id
        self.init_ui()

        # app = QApplication(sys.argv)
        # window = EssayEditor("")
        # window.show()
        # sys.exit(app.exec_())


    def closeEvent(self, event):

        self.close()


    def init_ui(self):
        self.setWindowTitle('单选输入选项时请用两个逗号",,"隔开，多选请用|隔开，填空题不填')
        self.setGeometry(100, 100, 800, 600)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)

        self.layout = QVBoxLayout()
        scroll_widget = QWidget()
        scroll_widget.setLayout(self.layout)
        scroll_area.setWidget(scroll_widget)

        # 搜索栏
        search_layout = QHBoxLayout()
        search_label = QLabel('搜索问题:', self)
        self.search_edit = QLineEdit(self)
        self.search_edit.setText(str(self.que_id))
        search_button = QPushButton('搜索', self)
        search_button.clicked.connect(self.search_essay)
        search_layout.addWidget(search_label)
        search_layout.addWidget(self.search_edit)
        search_layout.addWidget(search_button)
        self.layout.addLayout(search_layout)

        self.load_questions()

        # 新增按钮
        bottom_layout = QHBoxLayout()
        add_button = QPushButton('新增', self)
        add_button.clicked.connect(self.add_essay)
        bottom_layout.addStretch(1)
        bottom_layout.addWidget(add_button)

        main_layout = QVBoxLayout()
        main_layout.addWidget(scroll_area)
        main_layout.addLayout(bottom_layout)
        self.setLayout(main_layout)

    def load_questions(self):
        cur = self.conn.cursor()
        if self.que_id == "":
            cur.execute('SELECT * FROM question')
        else:
            cur.execute("SELECT * FROM question WHERE question LIKE ?", ('%' + str(self.que_id) + '%',))
        rows = cur.fetchall()

        for i, row in enumerate(rows):
            question_id = row[3]

            question_label = QLabel(f'问题 {question_id}', self)
            question_label.setAlignment(Qt.AlignLeft)
            question_label.setStyleSheet("font-size: 18px; font-weight: bold;")
            self.layout.addWidget(question_label)

            question_text_edit = QTextEdit(self)
            question_text_edit.setFixedHeight(50)
            question_text_edit.setText(row[0])
            self.layout.addWidget(question_text_edit)

            options_label = QLabel('选项:', self)
            options_label.setAlignment(Qt.AlignLeft)
            options_label.setStyleSheet("font-size: 16px; font-weight: bold;")
            self.layout.addWidget(options_label)

            chose_anser_text_edit = QTextEdit(self)
            chose_anser_text_edit.setFixedHeight(100)
            chose_anser_text_edit.setText(row[1])
            self.layout.addWidget(chose_anser_text_edit)

            answer_label = QLabel('答案:', self)
            answer_label.setAlignment(Qt.AlignLeft)
            answer_label.setStyleSheet("font-size: 16px; font-weight: bold;")
            self.layout.addWidget(answer_label)

            right_anser_edit = QTextEdit(self)
            right_anser_edit.setFixedHeight(50)
            right_anser_edit.setText(row[2])
            self.layout.addWidget(right_anser_edit)

            button_layout = QHBoxLayout()

            save_button = QPushButton('保存', self)
            save_button.setFixedWidth(60)
            save_button.clicked.connect(lambda _, qte=question_text_edit, cte=chose_anser_text_edit, rae=right_anser_edit, qid=question_id: self.save_essay(qid, "update", qte, cte, rae))

            delete_button = QPushButton('删除', self)
            delete_button.setFixedWidth(60)
            delete_button.clicked.connect(lambda _, qid=question_id: self.delete_essay(qid))

            button_layout.addStretch(1)
            button_layout.addWidget(save_button)
            button_layout.addWidget(delete_button)

            self.layout.addLayout(button_layout)

    def search_essay(self):
        search_query = self.search_edit.text().strip().lower()
        self.close()
        self.newWindow = EssayEditor(search_query)
        self.newWindow.show()

    def save_essay(self, question_id, action, qte, cte, rae):
        question_text = qte.toPlainText()
        chose_anser_text = cte.toPlainText()
        right_anser = rae.toPlainText()

        if action == 'create':

            self.conn.execute("INSERT INTO question (question, chose_anser, right_anser) VALUES (?, ?, ?)",
                              (question_text, chose_anser_text, right_anser))
            self.conn.commit()
            QMessageBox.information(self, '作文内容', f'题目 {question_text} 的作文已保存:\n\n{question_text}')
        else:
            self.conn.execute("UPDATE question SET question = ?, chose_anser = ?, right_anser = ? WHERE question_id = ?",
                              (question_text, chose_anser_text, right_anser, question_id))
            self.conn.commit()
            QMessageBox.information(self, '作文内容', f'题目 {question_text} 的作文已保存:\n\n{question_text}')

    def delete_essay(self, question_id):
        self.conn.execute("DELETE FROM question WHERE question_id=?", (question_id,))
        self.conn.commit()
        self.close()
        self.newWindow = EssayEditor("")
        self.newWindow.show()

    def add_essay(self):
        try:
            new_id = len(self.layout) // 6 + 1

            question_label = QLabel(f'问题 {new_id}: 新题目', self)
            question_label.setAlignment(Qt.AlignLeft)
            question_label.setStyleSheet("font-size: 18px; font-weight: bold;")
            self.layout.addWidget(question_label)

            question_text_edit = QTextEdit(self)
            question_text_edit.setFixedHeight(100)
            question_text_edit.setText('新问题')
            self.layout.addWidget(question_text_edit)

            options_label = QLabel('选项:', self)
            options_label.setAlignment(Qt.AlignLeft)
            options_label.setStyleSheet("font-size: 16px; font-weight: bold;")
            self.layout.addWidget(options_label)

            chose_anser_text_edit = QTextEdit(self)
            chose_anser_text_edit.setFixedHeight(50)
            chose_anser_text_edit.setPlaceholderText('在这里输入选项，以逗号分隔...')
            self.layout.addWidget(chose_anser_text_edit)

            answer_label = QLabel('答案:', self)
            answer_label.setAlignment(Qt.AlignLeft)
            answer_label.setStyleSheet("font-size: 16px; font-weight: bold;")
            self.layout.addWidget(answer_label)

            right_anser_edit = QTextEdit(self)
            right_anser_edit.setFixedHeight(50)
            right_anser_edit.setPlaceholderText('在这里输入答案...')
            self.layout.addWidget(right_anser_edit)

            button_layout = QHBoxLayout()

            save_button = QPushButton('保存', self)
            save_button.setFixedWidth(60)
            save_button.clicked.connect(lambda _, qte=question_text_edit, cte=chose_anser_text_edit, rae=right_anser_edit: self.save_essay(None, "create", qte, cte, rae))

            delete_button = QPushButton('删除', self)
            delete_button.setFixedWidth(60)
            delete_button.clicked.connect(lambda _, idx=new_id - 1: self.delete_essay(idx))

            button_layout.addStretch(1)
            button_layout.addWidget(save_button)
            button_layout.addWidget(delete_button)

            self.layout.addLayout(button_layout)
        except Exception as e:
            print("Error:", e)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = EssayEditor("")
    window.show()
    sys.exit(app.exec_())
