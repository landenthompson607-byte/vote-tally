from PyQt6 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(420, 380)
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.verticalLayout_main = QtWidgets.QVBoxLayout(self.centralwidget)
        self.verticalLayout_main.setContentsMargins(24, 20, 24, 20)
        self.verticalLayout_main.setSpacing(12)
        self.verticalLayout_main.setObjectName("verticalLayout_main")

        self.label_title = QtWidgets.QLabel(parent=self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.label_title.setFont(font)
        self.label_title.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label_title.setObjectName("label_title")
        self.verticalLayout_main.addWidget(self.label_title)

        self.label_candidate_menu = QtWidgets.QLabel(parent=self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(12)
        self.label_candidate_menu.setFont(font)
        self.label_candidate_menu.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label_candidate_menu.setObjectName("label_candidate_menu")
        self.verticalLayout_main.addWidget(self.label_candidate_menu)

        self.horizontalLayout_input = QtWidgets.QHBoxLayout()
        self.horizontalLayout_input.setObjectName("horizontalLayout_input")
        self.label_candidate_prompt = QtWidgets.QLabel(parent=self.centralwidget)
        self.label_candidate_prompt.setObjectName("label_candidate_prompt")
        self.horizontalLayout_input.addWidget(self.label_candidate_prompt)
        self.input_candidate = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.input_candidate.setObjectName("input_candidate")
        self.horizontalLayout_input.addWidget(self.input_candidate)
        self.verticalLayout_main.addLayout(self.horizontalLayout_input)

        self.horizontalLayout_buttons = QtWidgets.QHBoxLayout()
        self.horizontalLayout_buttons.setObjectName("horizontalLayout_buttons")
        self.button_vote = QtWidgets.QPushButton(parent=self.centralwidget)
        self.button_vote.setObjectName("button_vote")
        self.horizontalLayout_buttons.addWidget(self.button_vote)
        self.button_exit = QtWidgets.QPushButton(parent=self.centralwidget)
        self.button_exit.setObjectName("button_exit")
        self.horizontalLayout_buttons.addWidget(self.button_exit)
        self.verticalLayout_main.addLayout(self.horizontalLayout_buttons)

        self.label_message = QtWidgets.QLabel(parent=self.centralwidget)
        self.label_message.setMinimumSize(QtCore.QSize(0, 28))
        self.label_message.setText("")
        self.label_message.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label_message.setObjectName("label_message")
        self.verticalLayout_main.addWidget(self.label_message)

        self.label_tally = QtWidgets.QLabel(parent=self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.label_tally.setFont(font)
        self.label_tally.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label_tally.setObjectName("label_tally")
        self.verticalLayout_main.addWidget(self.label_tally)

        spacerItem = QtWidgets.QSpacerItem(
            20, 40,
            QtWidgets.QSizePolicy.Policy.Minimum,
            QtWidgets.QSizePolicy.Policy.Expanding,
        )
        self.verticalLayout_main.addItem(spacerItem)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Vote Tally"))
        self.label_title.setText(_translate("MainWindow", "VOTE MENU"))
        self.label_candidate_menu.setText(
            _translate("MainWindow", "CANDIDATE MENU\n1: John\n2: Jane")
        )
        self.label_candidate_prompt.setText(_translate("MainWindow", "Candidate (1/2):"))
        self.input_candidate.setPlaceholderText(_translate("MainWindow", "Type 1 or 2"))
        self.button_vote.setText(_translate("MainWindow", "Vote"))
        self.button_exit.setText(_translate("MainWindow", "Exit"))
        self.label_tally.setText(_translate("MainWindow", "John – 0, Jane – 0, Total – 0"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec())
