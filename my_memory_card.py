from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import *

app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle('Memory Card')


text = QLabel('Which nationality does not exist?')
button = QPushButton('Answer')

line = QVBoxLayout()
line.addWidget(text, alignment=Qt.AlignCenter)

RadioGroupBox = QGroupBox('Answer options')

rbtn_1 = QRadioButton('Enets')
rbtn_2 = QRadioButton('Smurfs')
rbtn_3 = QRadioButton('Chulyms')
rbtn_4 = QRadioButton('Aleuts')

layout_ans1 = QHBoxLayout()
layout_ans2 = QVBoxLayout()
layout_ans3 = QVBoxLayout()

layout_ans2.addWidget(rbtn_1)
layout_ans2.addWidget(rbtn_2)

layout_ans3.addWidget(rbtn_3)
layout_ans3.addWidget(rbtn_4)

layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3)

RadioGroupBox.setLayout(layout_ans1)

line.addWidget(RadioGroupBox)
line.addWidget(button, alignment=Qt.AlignCenter)

RadioGroupBox2 = QGroupBox('Test result')
label1 = QLabel('Incorrect')
label2 = QLabel('Correct answer')
button2 = QPushButton('Next question')



layout1 = QVBoxLayout()


layout1.addWidget(label1, alignment=Qt.AlignLeft)
layout1.addWidget(label2, alignment=Qt.AlignCenter)


RadioGroupBox2.setLayout(layout1)
RadioGroupBox2.hide()  

line.addWidget(RadioGroupBox2)

RadioGroup = QButtonGroup()
RadioGroup.addButton(rbtn_1)
RadioGroup.addButton(rbtn_2)
RadioGroup.addButton(rbtn_3)
RadioGroup.addButton(rbtn_4)

line.addWidget(button2, alignment=Qt.AlignCenter)
button2.hide()
def show_answer():
    text.setText('the national langauge of brazil')
    rbtn_1.setText('Portuguese')
    rbtn_2.setText('Spanish')
    rbtn_3.setText('Italian')
    rbtn_4.setText('Brazilian')
    RadioGroup.setExclusive(False)
    rbtn_1.setChecked(False)
    rbtn_2.setChecked(False)
    rbtn_3.setChecked(False)
    rbtn_4.setChecked(False)
    RadioGroup.setExclusive(True)
    RadioGroupBox.hide()
    RadioGroupBox2.show()
    button.hide()
    button2.show()

def return_1():
    
    RadioGroupBox2.hide()
    RadioGroupBox.show()
    button.show()
    button2.hide()
    
    

button.clicked.connect(show_answer)
button2.clicked.connect(return_1)
main_win.setLayout(line)
main_win.show()
app.exec_()
