# -*- coding: utf-8 -*-
"""
文件名：random_decision.py
作者：[NightShadow]
日期：[2026/2/6 15:45]
描述：让机器帮你做随机决定
"""

import os
import sys
import random
import subprocess
import json
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QMainWindow, QPushButton, QHBoxLayout, QGroupBox, QLabel, QLineEdit, QListWidget, QFrame, QTextEdit, QMessageBox
from PyQt6.QtGui import QIcon


def do_one_cmd(one_cmd):
    result = subprocess.run(one_cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding='utf-8')
    return {'returncode': result.returncode, 'stdout': result.stdout.strip() if result.stdout else result.stdout, 'stderr': result.stderr}


def get_local_appdata_path():
    result = do_one_cmd('reg query "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Explorer\\Shell Folders" /v "Local AppData" |findstr "Local AppData"')
    return result['stdout'].split()[-1].strip().replace('\\', '/')


def get_random_choice(choice_list: list) -> str | None:
    if choice_list:
        count = len(choice_list)
        vote_count = 3 * count + 1
        ind_vote = {}
        max_flag = 0
        max_vote = 0
        for a_n in range(count):
            ind_vote[a_n] = 0
        for b_n in range(vote_count):
            ind_vote[random.randint(0, count - 1)] += 1
        for c_n in ind_vote:
            if ind_vote[c_n] > max_vote:
                max_vote = ind_vote[c_n]
                max_flag = c_n
        return choice_list[max_flag]
    else:
        return None


class RandomDecision(QMainWindow):
    def __init__(self):
        super().__init__()
        self.none = None
        self.init()
        self.icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rdec.ico')
        self.setWindowIcon(QIcon(self.icon_path))
        self.setWindowTitle('随机决策')
        self.setGeometry(300, 300, 600, 400)
        self.setMinimumWidth(540)
        self.stu_bar = self.statusBar()
        self.stu_bar.show()
        self.set_ui()
        self.select_item = None
        self.stu_bar.showMessage('就绪', 5000)
        self.show()

    def init(self):
        log_content = {
            '01决策': ['0', '1'],
            '掷筛子': ['1', '2', '3', '4', '5', '6'],
            '抛硬币': ['正', '反']
        }
        local_path = get_local_appdata_path()
        me_path = os.path.join(local_path, 'My_Folder')
        random_decision_path = os.path.join(me_path, 'random_decision')
        if not os.path.exists(me_path):
            os.mkdir(me_path)
        if not os.path.exists(random_decision_path):
            os.mkdir(random_decision_path)
        self.log_path = os.path.join(random_decision_path, 'log.RDec')
        if not os.path.exists(self.log_path):
            with open(self.log_path, 'w', encoding='utf-8') as f:
                f.write(json.dumps(log_content, ensure_ascii=False))
            self.log = log_content
        else:
            with open(self.log_path, 'r', encoding='utf-8') as f:
                self.log = json.loads(f.read())

    def set_ui(self):
        self.main_widget = QWidget()
        self.setCentralWidget(self.main_widget)
        hlayout = QHBoxLayout(self.main_widget)
        hlayout.setContentsMargins(20, 20, 20, 20)
        hlayout.setSpacing(20)

        lslider = self.create_left_slider()
        rslider = self.create_right_slider()
        hlayout.addWidget(lslider)
        hlayout.addWidget(rslider)

    def create_left_slider(self):
        left_widget = QWidget(self.main_widget)
        left_widget.setFixedWidth(240)
        left_layout = QVBoxLayout(left_widget)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(10)

        item_list_box = QGroupBox(left_widget)
        item_list_box.setTitle('项目列表')
        item_list_layout = QVBoxLayout(item_list_box)
        item_list_layout.setContentsMargins(10, 10, 10, 10)
        left_layout.addWidget(item_list_box)
        self.list_widget = QListWidget(item_list_box)
        item_list_layout.addWidget(self.list_widget)
        for ids in self.log:
            self.list_widget.insertItem(0, ids)
        self.list_widget.itemClicked.connect(self.on_item_clicked)

        new_item_box = QGroupBox(left_widget)
        new_item_box.setTitle('新建项目')
        new_box_layout = QVBoxLayout(new_item_box)
        new_box_layout.setContentsMargins(10, 10, 10, 10)
        new_box_layout.setSpacing(10)
        self.line_edit = QLineEdit(new_item_box)
        self.line_edit.setFrame(False)
        self.line_edit.setPlaceholderText('输入项目名称')
        self.new_item_btn = QPushButton(new_item_box)
        self.new_item_btn.setText('创建项目')
        self.new_item_btn.clicked.connect(self.new_item)
        new_box_layout.addWidget(self.line_edit)
        new_box_layout.addWidget(self.new_item_btn)
        left_layout.addWidget(new_item_box)

        self.del_btn = QPushButton(left_widget)
        self.del_btn.setText('删除选中项目')
        self.del_btn.clicked.connect(self.del_item)
        left_layout.addWidget(self.del_btn)

        self.clear_btn = QPushButton(left_widget)
        self.clear_btn.setText('清空所有项目')
        left_layout.addWidget(self.clear_btn)
        self.clear_btn.clicked.connect(self.clear_items)

        return left_widget

    def create_right_slider(self):
        right_widget = QWidget(self.main_widget)
        right_layout = QVBoxLayout(right_widget)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(10)

        self.current_label = QLabel(right_widget)
        right_layout.addWidget(self.current_label)
        self.current_label.setText('当前项目: ')

        line = QFrame(right_widget)
        line.setFrameShape(QFrame.Shape.HLine)
        right_layout.addWidget(line)

        choices_edit_box = QGroupBox(right_widget)
        right_layout.addWidget(choices_edit_box)
        choices_edit_layout = QVBoxLayout(choices_edit_box)
        choices_edit_layout.setContentsMargins(10, 10, 10, 10)
        choices_edit_box.setTitle('选项列表(一个选项一行)')

        self.choices_edit = QTextEdit(choices_edit_box)
        choices_edit_layout.addWidget(self.choices_edit)
        self.choices_edit.setPlaceholderText("请输入选项，空行、重复不参与决策...")
        self.choices_edit.setFrameShape(QFrame.Shape.Box)
        self.choices_edit.textChanged.connect(self.on_choice_edit_change)

        do_result_widget = QWidget(right_widget)
        do_result_layout = QHBoxLayout(do_result_widget)
        do_result_layout.setContentsMargins(0, 0, 0, 0)
        do_result_layout.setSpacing(10)
        right_layout.addWidget(do_result_widget)

        self.do_btn = QPushButton(do_result_widget)
        self.do_btn.setText('开始随机决策')
        self.do_btn.clicked.connect(self.get_result)
        do_result_layout.addWidget(self.do_btn)

        self.result_label = QLabel(do_result_widget)
        do_result_layout.addWidget(self.result_label)
        self.result_label.setText('决策结果: ')

        do_result_layout.addStretch(1)

        return right_widget

    def set_cur_cho(self, label_text: str, edit_text: str):
        self.current_label.setText(f'当前项目: {label_text}')
        self.stable_ = False
        self.choices_edit.setPlainText(edit_text)
        self.result_label.setText('决策结果: ')
        self.stable_ = True

    def on_item_clicked(self, item):
        item_id = item.text()
        if item_id != self.select_item:
            self.select_item = item_id
            self.set_cur_cho(item_id, '\n'.join(self.log[item_id]))
        else:
            return

    def new_item(self):
        item_id = self.line_edit.text()
        if item_id:
            if item_id not in self.log:
                self.log[item_id] = []
                self.list_widget.insertItem(0, item_id)
                self.list_widget.setCurrentRow(0)
                self.select_item = item_id
                self.set_cur_cho(item_id, '')
                self.stu_bar.showMessage(f'成功创建项目{item_id}', 1000)
            else:
                self.stu_bar.showMessage('已有该项目哦', 1000)
        else:
            self.stu_bar.showMessage('项目名称不能为空呢', 1000)

    def del_item(self):
        item = self.list_widget.selectedItems()
        if item:
            item_id_o = item[0].text()
            row = self.list_widget.currentRow()
            idx = list(self.log.keys()).index(item_id_o)
            take_item = self.list_widget.takeItem(row)
            del take_item
            del self.log[item_id_o]
            if self.log:
                if idx == 0:
                    row -= 1
                self.list_widget.setCurrentRow(row)
                item_id = self.list_widget.item(row).text()
                self.select_item = item_id
                self.set_cur_cho(item_id, '\n'.join(self.log[item_id]))
            else:
                self.set_cur_cho('', '')
            self.stu_bar.showMessage(f'成功删除项目{item_id_o}', 1000)
        else:
            self.stu_bar.showMessage('还没有选择项目哦~', 1000)

    def clear_items(self):
        reply = QMessageBox.question(
            self, "确认清空",
            f"确定要清空所有吗？",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.list_widget.clear()
            self.log = {}
            self.stu_bar.showMessage('已清空所有', 1000)
            self.set_cur_cho('', '')
            self.select_item = ''

    def on_choice_edit_change(self):
        if self.stable_:
            item_id = self.list_widget.selectedItems()[0].text()
            self.log[item_id] = list(set([x for x in self.choices_edit.toPlainText().split('\n') if x]))

    def get_result(self):
        item = self.list_widget.selectedItems()
        if item:
            item_id = item[0].text()
            choices_list = self.log[item_id]
            if not choices_list:
                self.stu_bar.showMessage('选项空空如也~', 1000)
            else:
                result = get_random_choice(choices_list)
                self.result_label.setText(f'决策结果: {result}')
        else:
            self.stu_bar.showMessage('还没有选择项目哦~', 1000)

    def closeEvent(self, e):
        super().closeEvent(e)
        with open(self.log_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(self.log, ensure_ascii=False))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    rdec = RandomDecision()
    app.setWindowIcon(QIcon(rdec.icon_path))
    sys.exit(app.exec())
