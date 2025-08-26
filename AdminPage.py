from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from db import *
from DetailsPage import *
from numberplate import *
import re

class AdminWindow(QMainWindow):
    def __init__(self):
        super().__init__()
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
        self.title = QLabel("ADMIN PORTAL", self)
        self.title.setStyleSheet("color: #007BFF; font-size: 30px; font-weight: bold; margin-left: 60px;")
        self.containerLayout.addWidget(self.title)

        self.containerLayout.addSpacing(20)

        # ** Buttons Section **
        self.takeMemoBtn = QPushButton("Take Memo", self)
        self.takeMemoBtn.setFixedWidth(300)
        self.takeMemoBtn.setStyleSheet(self.button_style())
        self.takeMemoBtn.setCursor(Qt.PointingHandCursor)
        self.takeMemoBtn.clicked.connect(self.handleTakeMemoBtn)

        self.searchBtn = QPushButton("Search Vehicle Details", self)
        self.searchBtn.setFixedWidth(300)
        self.searchBtn.setStyleSheet(self.button_style())
        self.searchBtn.setCursor(Qt.PointingHandCursor)
        self.searchBtn.clicked.connect(self.handleSearchBtn)

        self.logoutBtn = QPushButton("Logout", self)
        self.logoutBtn.setFixedWidth(300)
        self.logoutBtn.setStyleSheet(self.button_style())
        self.logoutBtn.setCursor(Qt.PointingHandCursor)
        self.logoutBtn.clicked.connect(self.handleBackBtn)

        # ** Add Buttons to Layout **
        self.containerLayout.addWidget(self.takeMemoBtn, alignment=Qt.AlignCenter)
        self.containerLayout.addWidget(self.searchBtn, alignment=Qt.AlignCenter)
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
    
    def handleTakeMemoBtn(self):
        self.tm = TakeMemoWindow()
        self.tm.show()
        self.close()

    def handleSearchBtn(self):
        self.sw = SearchVehicleWindow()
        self.sw.show()
        self.close()

    def handleBackBtn(self):
        from main import MainWindow
        self.mw = MainWindow()
        self.mw.show()
        self.close()

class CameraInputWindow(QMainWindow):
    def __init__(self):
        super().__init__()  # Ensure super is called first
        self.plate = scan_plate()  # Assuming this function gets a plate number
        self.initUI()

    def initUI(self):
        self.show()
        flag = bool(re.fullmatch(r"^[A-Z]{2}\d{2}[A-Z]{2}\d{4}$",self.plate))
        if flag:
            self.showConfirmationDialog()
        else:
            self.showErrorDialog()

    def showConfirmationDialog(self):
        reply = QMessageBox.question(
            self, 
            "Confirmation",  # Title
            f"Is {self.plate} correct?",  # Message
            QMessageBox.Yes | QMessageBox.No,  # Buttons
            QMessageBox.No  # Default button
        )

        if reply == QMessageBox.Yes:
            user = Users()
            flag = user.getUserData(self.plate)
            self.cw = ConfirmDetailsWindow()
            self.cw.initUI(flag[1])
            self.cw.show()
        else:
            self.mw = ManualInputWindow()
            self.mw.show()

        self.deleteLater()
        self.close()

    def showErrorDialog(self):
        self.deleteLater()
        self.close()

        msgBox = QMessageBox()
        msgBox.setIcon(QMessageBox.Information)
        msgBox.setWindowTitle("Error")
        msgBox.setText("Unable to fetch license plate.\nPlease try manual input.")
        msgBox.setStandardButtons(QMessageBox.Ok)
        msgBox.exec_()

        self.mw = ManualInputWindow()
        self.mw.show()

class ManualInputWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(0, 0, 1920, 985)
        self.initUI()

    def initUI(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.mainLayout = QVBoxLayout(self.central_widget)
        self.mainLayout.setAlignment(Qt.AlignCenter)

        # ** Container Frame **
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

        # ** Title Label **
        self.title = QLabel("Enter Vehicle Details", self)
        self.title.setStyleSheet("color: #007BFF; font-size: 30px; font-weight: bold; margin-left: 20px;")
        self.containerLayout.addWidget(self.title)

        self.containerLayout.addSpacing(20)

        # ** Number Plate Input **
        self.numberPlateLabel = QLabel("Number Plate:")
        self.numberPlateLabel.setStyleSheet("font-size: 16px; color: #666; font-weight: bold; padding:0px;")
        self.numberPlateBox = QLineEdit(self)
        self.numberPlateBox.setPlaceholderText("Enter number plate")
        self.numberPlateBox.setStyleSheet("""
            font-size: 16px;
            padding: 10px;
            border: 1.5px solid #ccc;
            border-radius: 8px;
            background-color: white;
        """)

        self.numberPlateBox.setFixedWidth(300)
        # self.containerLayout.addWidget(self.numberPlateLabel, alignment=Qt.AlignCenter)
        self.containerLayout.addWidget(self.numberPlateBox, alignment=Qt.AlignCenter)

        self.containerLayout.addSpacing(20)

        # ** Search Button **
        self.searchButton = QPushButton("Search", self)
        self.searchButton.setFixedWidth(300)
        self.searchButton.setStyleSheet(self.button_style())
        self.searchButton.setCursor(Qt.PointingHandCursor)

        self.searchButton.clicked.connect(self.handleSearchBtn)

        # ** Add Button to Layout **
        self.containerLayout.addWidget(self.searchButton, alignment=Qt.AlignCenter)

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
    
    def handleSearchBtn(self):
        self.plateText = self.numberPlateBox.text()
        self.showVehicleDetails(self.plateText)

    def handleBackBtn(self):
        self.a = AdminWindow()
        self.a.show()
        self.close()

    def showVehicleDetails(self,plate):
        if hasattr(self, 'invalidLabel'):
            self.containerLayout.removeWidget(self.invalidLabel)
            self.invalidLabel.deleteLater()

        user = Users()
        self.plate = plate
        flag = user.getUserData(self.plate)

        if flag[0] == True:
            self.cw = ConfirmDetailsWindow()
            self.cw.initUI(flag[1])
            self.cw.show()
            self.close()
        else:
            self.invalidLabel = QLabel("Invalid Number Plate Syntax")
            self.invalidLabel.setStyleSheet("font-size: 16px; color: red; padding: 0px; margin-left: 125px;")
            self.containerLayout.insertWidget(2, self.invalidLabel)

class TakeMemoWindow(QMainWindow):
    def __init__(self):
        super().__init__()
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

        self.title = QLabel("Take Memo", self)
        self.title.setStyleSheet("color: #007BFF; font-size: 30px; font-weight: bold; margin-left: 85px;")
        self.containerLayout.addWidget(self.title)

        self.containerLayout.addSpacing(20)

        self.cameraBtn = QPushButton("By Camera", self)
        self.cameraBtn.setFixedWidth(300)
        self.cameraBtn.setStyleSheet(self.button_style())
        self.cameraBtn.setCursor(Qt.PointingHandCursor)
        self.cameraBtn.clicked.connect(self.handleCameraBtn)

        self.manualInputBtn = QPushButton("By Manual Input", self)
        self.manualInputBtn.setFixedWidth(300)
        self.manualInputBtn.setStyleSheet(self.button_style())
        self.manualInputBtn.setCursor(Qt.PointingHandCursor)
        self.manualInputBtn.clicked.connect(self.handleManualBtn)

        self.backToPortalBtn = QPushButton("Back to portal", self)
        self.backToPortalBtn.setFixedWidth(300)
        self.backToPortalBtn.setStyleSheet(self.button_style())
        self.backToPortalBtn.setCursor(Qt.PointingHandCursor)
        self.backToPortalBtn.clicked.connect(self.handleBackBtn)

        self.containerLayout.addWidget(self.cameraBtn, alignment=Qt.AlignCenter)
        self.containerLayout.addWidget(self.manualInputBtn, alignment=Qt.AlignCenter)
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
    
    def handleCameraBtn(self):
        self.cw = CameraInputWindow()
        self.cw.show()
        self.close()

    def handleManualBtn(self):
        self.miw = ManualInputWindow()
        self.miw.show()
        self.close()
    
    def handleBackBtn(self):
        self.a = AdminWindow()
        self.a.show()
        self.close()

class SearchVehicleWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(0, 0, 1920, 985)
        self.initUI()

    def initUI(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.mainLayout = QVBoxLayout(self.central_widget)
        self.mainLayout.setAlignment(Qt.AlignCenter)

        # ** Container Frame **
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

        # ** Title Label **
        self.title = QLabel("Search Vehicle Details", self)
        self.title.setStyleSheet("color: #007BFF; font-size: 30px; font-weight: bold;")
        self.containerLayout.addWidget(self.title)

        self.containerLayout.addSpacing(20)

        # ** Number Plate Input **
        self.numberPlateLabel = QLabel("Number Plate:")
        self.numberPlateLabel.setStyleSheet("font-size: 16px; color: #666; font-weight: bold; padding:0px;")
        self.numberPlateBox = QLineEdit(self)
        self.numberPlateBox.setPlaceholderText("Enter number plate")
        self.numberPlateBox.setStyleSheet("""
            font-size: 16px;
            padding: 10px;
            border: 1.5px solid #ccc;
            border-radius: 8px;
            background-color: white;
        """)

        self.numberPlateBox.setFixedWidth(300)
        self.containerLayout.addWidget(self.numberPlateBox, alignment=Qt.AlignCenter)

        self.containerLayout.addSpacing(20)

        # ** Search Button **
        self.searchButton = QPushButton("Search", self)
        self.searchButton.setFixedWidth(300)
        self.searchButton.setStyleSheet(self.button_style())
        self.searchButton.setCursor(Qt.PointingHandCursor)

        self.searchButton.clicked.connect(self.handleSearchBtn)

        self.containerLayout.addWidget(self.searchButton, alignment=Qt.AlignCenter)

        self.backToPortalBtn = QPushButton("Back to portal", self)
        self.backToPortalBtn.setFixedWidth(300)
        self.backToPortalBtn.setStyleSheet(self.button_style())
        self.backToPortalBtn.setCursor(Qt.PointingHandCursor)
        self.backToPortalBtn.clicked.connect(self.handleBackBtn)
        self.containerLayout.addWidget(self.backToPortalBtn, alignment=Qt.AlignCenter)

        self.mainLayout.addWidget(self.container, alignment=Qt.AlignCenter)

    def handleSearchBtn(self):
        plateText = self.numberPlateBox.text()
        self.showVehicleDetails(plateText)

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

    def handleConfirmBtn(self):
        self.gm = GenerateMemoWindow(self.plate)
        self.gm.show()
        self.close()

    def handleBackBtn(self):
        from AdminPage import AdminWindow
        self.a = AdminWindow()
        self.a.show()
        self.close()

    def showVehicleDetails(self,plate):
        if hasattr(self, 'invalidLabel'):
            self.containerLayout.removeWidget(self.invalidLabel)
            self.invalidLabel.deleteLater()

        user = Users()
        self.plate = plate
        flag = user.getUserData(self.plate)

        if flag[0] == True:
            self.d = VehicleDetails()
            self.d.initUI(flag[1])
            self.d.show()
            self.close()
        else:
            self.invalidLabel = QLabel("Invalid Number Plate Syntax")
            self.invalidLabel.setStyleSheet("font-size: 16px; color: red; padding: 0px; margin-left: 125px;")
            self.containerLayout.insertWidget(2, self.invalidLabel)