from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from db import *

class UserWindow(QMainWindow):
    def __init__(self,plate):
        super().__init__()
        self.plate = plate
        self.setGeometry(0, 0, 1920, 985)
        self.initUI()
        
    def initUI(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.mainLayout = QVBoxLayout(self.central_widget)
        self.mainLayout.setAlignment(Qt.AlignCenter)

        self.container = QFrame(self)
        self.container.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 15px;
                padding: 40px;
                min-width: 400px;
                max-width: 450px;
            }
        """)
        self.containerLayout = QVBoxLayout(self.container)
        self.containerLayout.setAlignment(Qt.AlignCenter)

        # ** Title **
        self.title = QLabel("USER PORTAL", self)
        self.title.setStyleSheet("color: #007BFF; font-size: 30px; font-weight: bold; margin-left: 60px;")
        self.containerLayout.addWidget(self.title)

        self.containerLayout.addSpacing(20)

        self.profileBtn = QPushButton("View Profile", self)
        self.profileBtn.setFixedWidth(300)
        self.profileBtn.setStyleSheet(self.button_style())
        self.profileBtn.setCursor(Qt.PointingHandCursor)
        self.profileBtn.clicked.connect(self.handleProfileBtn)

        self.payBtn = QPushButton("Pay Pending Memos", self)
        self.payBtn.setFixedWidth(300)
        self.payBtn.setStyleSheet(self.button_style())
        self.payBtn.setCursor(Qt.PointingHandCursor)
        self.payBtn.clicked.connect(self.handlePayBtn)

        self.historyBtn = QPushButton("View Memo History", self)
        self.historyBtn.setFixedWidth(300)
        self.historyBtn.setStyleSheet(self.button_style())
        self.historyBtn.setCursor(Qt.PointingHandCursor)
        self.historyBtn.clicked.connect(self.handleHistoryBtn)

        self.logoutBtn = QPushButton("Logout", self)
        self.logoutBtn.setFixedWidth(300)
        self.logoutBtn.setStyleSheet(self.button_style())
        self.logoutBtn.setCursor(Qt.PointingHandCursor)
        self.logoutBtn.clicked.connect(self.handleBackBtn)

        self.containerLayout.addWidget(self.profileBtn, alignment=Qt.AlignCenter)
        self.containerLayout.addWidget(self.payBtn, alignment=Qt.AlignCenter)
        self.containerLayout.addWidget(self.historyBtn, alignment=Qt.AlignCenter)
        self.containerLayout.addWidget(self.logoutBtn, alignment=Qt.AlignCenter)

        self.mainLayout.addWidget(self.container, alignment=Qt.AlignCenter)

    def button_style(self):
        return """
            QPushButton {
                font-size: 18px;
                padding: 12px;
                background-color: #007BFF;
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
        """
    
    def handleProfileBtn(self):
        self.pw = ProfileWindow(self.plate)
        self.pw.show()
        self.close()

    def handlePayBtn(self):
        self.pw = PayWindow(self.plate)
        self.close()
        
    def handleHistoryBtn(self):
        self.hw = HistoryWindow(self.plate)
        self.close()

    def handleBackBtn(self):
        from main import MainWindow
        self.mw = MainWindow()
        self.mw.show()
        self.close()

class ProfileWindow(QMainWindow):
    def __init__(self,plate):
        super().__init__()
        self.setGeometry(0, 0, 1920, 985)
        self.plate = plate
        self.initUI()

    def initUI(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.mainLayout = QVBoxLayout(self.central_widget)
        self.mainLayout.setAlignment(Qt.AlignCenter)

        self.container = QFrame(self)
        self.container.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 15px;
                padding: 40px;
                min-width: 400px;
                max-width: 450px;
            }
        """)
        self.containerLayout = QVBoxLayout(self.container)
        self.containerLayout.setAlignment(Qt.AlignCenter)

        self.title = QLabel("View Profile", self)
        self.title.setStyleSheet("color: #007BFF; font-size: 30px; font-weight: bold; margin-left: 80px;")
        self.containerLayout.addWidget(self.title)

        self.containerLayout.addSpacing(20)

        user = Users()
        self.details = user.getUserData(self.plate)[1]
        self.name = self.details[0][0]
        self.plate = self.details[0][1]
        self.phone = self.details[0][2]
        self.uid = self.details[0][4]

        self.uidLabel = QLabel(f"User ID: {self.uid}")
        self.uidLabel.setStyleSheet("font-size: 24px; color: #666; font-weight: bold; padding:0px;")
        self.containerLayout.addWidget(self.uidLabel)
        self.containerLayout.addSpacing(20)

        self.nameLabel = QLabel(f"Owner name: {self.name}")
        self.nameLabel.setStyleSheet("font-size: 24px; color: #666; font-weight: bold; padding:0px;")
        self.containerLayout.addWidget(self.nameLabel)
        self.containerLayout.addSpacing(20)

        self.phoneLabel = QLabel(f"Phone number: {self.phone}")
        self.phoneLabel.setStyleSheet("font-size: 24px; color: #666; font-weight: bold; padding:0px;")
        self.containerLayout.addWidget(self.phoneLabel)
        self.containerLayout.addSpacing(20)

        self.plateLabel = QLabel(f"Number Plate: {self.plate}")
        self.plateLabel.setStyleSheet("font-size: 24px; color: #666; font-weight: bold; padding:0px;")
        self.containerLayout.addWidget(self.plateLabel)
        self.containerLayout.addSpacing(30)

        self.backToPortalBtn = QPushButton("Back to portal", self)
        self.backToPortalBtn.setFixedWidth(300)
        self.backToPortalBtn.setStyleSheet(self.button_style())
        self.backToPortalBtn.setCursor(Qt.PointingHandCursor)
        self.backToPortalBtn.clicked.connect(self.handleBackBtn)
        self.containerLayout.addWidget(self.backToPortalBtn, alignment=Qt.AlignCenter)

        self.mainLayout.addWidget(self.container, alignment=Qt.AlignCenter)

    def button_style(self):
        return """
            QPushButton {
                font-size: 18px;
                padding: 12px;
                background-color: #007BFF;
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
        """
    
    def handleBackBtn(self):
        self.uw = UserWindow(self.plate)
        self.uw.show()
        self.close()

class PayWindow(QMainWindow):
    def __init__(self,plate):
        super().__init__()
        self.setGeometry(0, 0, 1920, 985)
        self.hide()
        self.plate = plate
        self.handleUI()

    def handleUI(self):
        self.user = Users()
        memo_details = self.user.getPendingMemoDetails(self.plate)
        if len(memo_details) == 0:
            self.showDialogBox()
        else:
            self.show()
            self.initUI()

    def initUI(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.mainLayout = QVBoxLayout(self.central_widget)
        self.mainLayout.setAlignment(Qt.AlignCenter)

        self.container = QFrame(self)
        self.container.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 15px;
                padding: 40px;
                min-width: 400px;
                max-width: 450px;
            }
        """)
        self.containerLayout = QVBoxLayout(self.container)
        self.containerLayout.setAlignment(Qt.AlignCenter)

        self.backBtn = QPushButton("⬅️", self)
        self.backBtn.setStyleSheet("""
            font-size: 50px;
            padding: 12px;
            background-color: transparent;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;                                   
        """)
        self.backBtn.setCursor(Qt.PointingHandCursor)
        self.backBtn.setFixedWidth(70)
        self.containerLayout.addWidget(self.backBtn, alignment=Qt.AlignLeft)
        self.backBtn.clicked.connect(self.handleBackBtn)

        self.title = QLabel("Pay Pending Memos", self)
        self.title.setStyleSheet("color: #007BFF; font-size: 30px; font-weight: bold; margin-left: 30px;")
        self.containerLayout.addWidget(self.title)

        self.containerLayout.addSpacing(20)

        # Memo Table

        self.pendingIds = []
        self.a = Admin()
        self.table_data = self.a.getMemoData(self.plate)
        self.tableWidget = QTableWidget()
        self.tableWidget.setRowCount(self.table_data[0][0][0]+2)
        self.tableWidget.setColumnCount(2)
        self.tableWidget.setColumnWidth(0, 200)
        self.tableWidget.setColumnWidth(1, 100)
        
        self.tableWidget.setSpan(0, 0, 1, 2)
        self.tableWidget.setItem(0, 0, QTableWidgetItem("Pending Memo Details"))
        self.tableWidget.item(0, 0).setTextAlignment(4)

        self.tableWidget.setItem(1, 0, QTableWidgetItem("Memo ID"))
        self.tableWidget.setItem(1, 1, QTableWidgetItem("Amount"))

        self.tableWidget.item(1, 0).setTextAlignment(4)
        self.tableWidget.item(1, 1).setTextAlignment(4)

        data = self.table_data[1]
        for row, (memo_id, amount) in enumerate(data, start=2):
            self.pendingIds.append(memo_id)
            memo_item = QTableWidgetItem(memo_id)
            amount_item = QTableWidgetItem(amount)
            memo_item.setFlags(memo_item.flags() & ~Qt.ItemIsEditable)
            amount_item.setFlags(amount_item.flags() & ~Qt.ItemIsEditable)
            self.tableWidget.setItem(row, 0, memo_item)
            self.tableWidget.setItem(row, 1, amount_item)
            
        self.tableWidget.verticalHeader().setVisible(False)
        self.tableWidget.horizontalHeader().setVisible(False)
        self.containerLayout.addWidget(self.tableWidget)

        self.midLabel = QLabel("Memo ID:")
        self.midLabel.setStyleSheet("font-size: 16px; color: #666; font-weight: bold; padding:0px;")
        self.midBox = QLineEdit(self)
        self.midBox.setPlaceholderText("Enter memo id")
        self.midBox.setStyleSheet("""
            font-size: 16px;
            padding: 10px;
            border: 1.5px solid #ccc;
            border-radius: 8px;
            background-color: white;
        """)

        self.midBox.setFixedWidth(300)
        self.containerLayout.addWidget(self.midLabel, alignment=Qt.AlignLeft)
        self.containerLayout.addWidget(self.midBox, alignment=Qt.AlignLeft)
        self.containerLayout.addSpacing(20)

        self.searchButton = QPushButton("Search", self)
        self.searchButton.setFixedWidth(300)
        self.searchButton.setStyleSheet(self.button_style())
        self.searchButton.setCursor(Qt.PointingHandCursor)
        self.searchButton.clicked.connect(self.handleSearchBtn)
        self.containerLayout.addWidget(self.searchButton, alignment=Qt.AlignCenter)

        self.mainLayout.addWidget(self.container, alignment=Qt.AlignCenter)

    def button_style(self):
        return """
            QPushButton {
                font-size: 18px;
                padding: 12px;
                background-color: #007BFF;
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
        """
    
    def handleBackBtn(self):
        from UserPage import UserWindow
        self.uw = UserWindow(self.plate)
        self.uw.show()
        self.close()
    
    def handleSearchBtn(self):
        if hasattr(self, 'invalidLabel'):
            self.containerLayout.removeWidget(self.invalidLabel)
            self.invalidLabel.deleteLater()
        
        self.mid = self.midBox.text()
        if self.mid not in self.pendingIds:
            self.invalidLabel = QLabel("No such memo found!")
            self.invalidLabel.setStyleSheet("font-size: 16px; color: red; padding: 0px; margin-left: 125px;")
            self.containerLayout.insertWidget(3, self.invalidLabel)
        else:
            self.memo_details = self.a.getMemoDetails(self.mid)
            from DetailsPage import ConfirmMemoDetails
            self.cmw = ConfirmMemoDetails()
            self.cmw.initUI(self.memo_details)
            self.cmw.show()
            self.close()

    def showDialogBox(self):
        msgBox = QMessageBox()
        msgBox.setIcon(QMessageBox.Information)
        msgBox.setWindowTitle("Alert")
        msgBox.setText("No Pending Memos!")
        msgBox.setStandardButtons(QMessageBox.Ok)
        msgBox.exec_()
        self.handleBackBtn()

    def handleBackBtn(self):
        self.uw = UserWindow(self.plate)
        self.uw.show()
        self.close()
        
class HistoryWindow(QMainWindow):
    def __init__(self,plate):
        super().__init__()
        self.setGeometry(0, 0, 1920, 985)
        self.hide()
        self.plate = plate
        self.handleUI()

    def handleUI(self):
        self.user = Users()
        self.memo_details = self.user.getAllMemoDetails(self.plate)
        if len(self.memo_details) == 0:
            self.showDialogBox()
        else:
            self.show()
            self.initUI()

    def initUI(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.mainLayout = QVBoxLayout(self.central_widget)
        self.mainLayout.setAlignment(Qt.AlignCenter)

        self.container = QFrame(self)
        self.container.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 15px;
                padding: 40px;
                min-width: 1000px;
                max-width: 1000px;
            }
        """)
        self.containerLayout = QVBoxLayout(self.container)
        self.containerLayout.setAlignment(Qt.AlignCenter)

        self.title = QLabel("Memo History", self)
        self.title.setStyleSheet("color: #007BFF; font-size: 30px; font-weight: bold; margin-left: 350px")
        self.containerLayout.addWidget(self.title)
        self.containerLayout.addSpacing(20)

        self.tableWidget = QTableWidget()
        self.tableWidget.setRowCount(len(self.memo_details)+1)
        self.tableWidget.setColumnCount(4)
        
        self.tableWidget.setItem(0, 0, QTableWidgetItem("Memo ID"))
        self.tableWidget.setItem(0, 1, QTableWidgetItem("Time"))
        self.tableWidget.setItem(0, 2, QTableWidgetItem("Amount"))
        self.tableWidget.setItem(0, 3, QTableWidgetItem("Status"))

        self.tableWidget.setColumnWidth(0, 200)
        self.tableWidget.setColumnWidth(1, 300)
        self.tableWidget.setColumnWidth(2, 100)
        self.tableWidget.setColumnWidth(3, 150)

        data = self.memo_details

        for row, (memo_id, time, amount, status) in enumerate(data, start=1):
                memo_item = QTableWidgetItem(memo_id)
                time_item = QTableWidgetItem(time)
                amount_item = QTableWidgetItem(amount)
                if status == 'true':
                    status_item = QTableWidgetItem("Paid")
                elif status == 'false':
                    status_item = QTableWidgetItem("Pending")


                memo_item.setFlags(memo_item.flags() & ~Qt.ItemIsEditable)
                time_item.setFlags(time_item.flags() & ~Qt.ItemIsEditable)
                amount_item.setFlags(amount_item.flags() & ~Qt.ItemIsEditable)
                status_item.setFlags(status_item.flags() & ~Qt.ItemIsEditable)

                self.tableWidget.setItem(row, 0, memo_item)
                self.tableWidget.setItem(row, 1, time_item)
                self.tableWidget.setItem(row, 2, amount_item)
                self.tableWidget.setItem(row, 3, status_item)

        self.tableWidget.verticalHeader().setVisible(False)
        self.tableWidget.horizontalHeader().setVisible(False)

        self.containerLayout.addWidget(self.tableWidget,alignment=Qt.AlignCenter)
        self.containerLayout.addSpacing(20)

        self.backToPortalBtn = QPushButton("Back to portal", self)
        self.backToPortalBtn.setFixedWidth(300)
        self.backToPortalBtn.setStyleSheet(self.button_style())
        self.backToPortalBtn.setCursor(Qt.PointingHandCursor)
        self.backToPortalBtn.clicked.connect(self.handleBackBtn)
        self.containerLayout.addWidget(self.backToPortalBtn, alignment=Qt.AlignCenter)

        self.mainLayout.addWidget(self.container, alignment=Qt.AlignCenter)

    def button_style(self):
        return """
            QPushButton {
                font-size: 18px;
                padding: 12px;
                background-color: #007BFF;
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
        """

    def showDialogBox(self):
        msgBox = QMessageBox()
        msgBox.setIcon(QMessageBox.Information)
        msgBox.setWindowTitle("Alert")
        msgBox.setText("No Memo History!")
        msgBox.setStandardButtons(QMessageBox.Ok)
        msgBox.exec_()
        self.handleBackBtn()

    def handleBackBtn(self):
        self.uw = UserWindow(self.plate)
        self.uw.show()
        self.close()