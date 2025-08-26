import sys
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import Qt
from db import *
import random
import re
from AdminPage import *
from UserPage import *

class MainWindow(QMainWindow):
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

        self.title = QLabel("LOGIN", self)
        self.title.setStyleSheet("color: #007BFF; font-family: Mono Sans; font-size: 44px; font-weight: bold; margin-left:100px;")
        self.containerLayout.addWidget(self.title)

        self.containerLayout.addSpacing(15)

        formLayout = QVBoxLayout()

        # ID Field
        self.idLabel = QLabel("User ID:")
        self.idLabel.setStyleSheet("font-size: 16px; color: #666; font-weight: bold; padding:0px;")
        self.idBox = QLineEdit(self)
        self.idBox.setPlaceholderText("Enter your ID")
        self.idBox.setStyleSheet("""
            font-size: 16px;
            padding: 10px;
            border: 1.5px solid #ccc;
            border-radius: 8px;
            background-color: white;
        """)

        formLayout.addWidget(self.idLabel)
        formLayout.addWidget(self.idBox)

        self.forgotUid = QPushButton("Forgot User-ID?")
        self.forgotUid.setStyleSheet("""
            font-size: 16px;
            color: #007BFF;
            border: none;
            background: transparent;
        """)
        self.forgotUid.setCursor(Qt.PointingHandCursor)
        formLayout.addWidget(self.forgotUid, alignment=Qt.AlignRight)
        self.forgotUid.clicked.connect(self.handleForgotUid)

        # Password Field
        self.passwordLabel = QLabel("Password:")
        self.passwordLabel.setStyleSheet("font-size: 16px; color: #666; font-weight: bold; padding: 0px; margin-top: 20px;")
        self.passwordBox = QLineEdit(self)
        self.passwordBox.setPlaceholderText("Enter your password")
        self.passwordBox.setEchoMode(QLineEdit.Password)
        self.passwordBox.setStyleSheet("""
            font-size: 16px;
            padding: 10px;
            border: 1.5px solid #ccc;
            border-radius: 8px;
            background-color: white;
            margin-bottom: 20px;                                       
        """)

        formLayout.addWidget(self.passwordLabel)
        formLayout.addWidget(self.passwordBox)

        # ** Forgot Password Link **
        self.forgotPassword = QPushButton("Forgot Password?")
        self.forgotPassword.setStyleSheet("""
            font-size: 16px;
            color: #007BFF;
            border: none;
            background: transparent;
            margin-bottom: 20px;                                          
        """)
        self.forgotPassword.setCursor(Qt.PointingHandCursor)
        formLayout.addWidget(self.forgotPassword, alignment=Qt.AlignRight)
        
        self.forgotPassword.clicked.connect(self.handleForgotPassword)

        # ** Radio Buttons for Admin/User Login **
        self.radioLayout = QHBoxLayout()
        self.radioLayout.setContentsMargins(0, 0, 0, 0)
        self.radioLayout.setSpacing(30)

        self.adminRadio = QRadioButton("Admin Login")
        self.adminRadio.setStyleSheet("font-size: 16px; font-weight: bold; color: #333; background-color: transparent;")

        self.userRadio = QRadioButton("User Login")
        self.userRadio.setStyleSheet("font-size: 16px; font-weight: bold; color: #333; background-color: transparent;")
        self.userRadio.setChecked(True)

        self.radioLayout.addWidget(self.adminRadio)
        self.radioLayout.addWidget(self.userRadio)

        self.radioLayout.addStretch(0)  

        formLayout.addLayout(self.radioLayout)
        
        self.containerLayout.addLayout(formLayout)

        self.containerLayout.addSpacing(10)

        # ** Login Button **
        self.loginButton = QPushButton("Login", self)
        self.loginButton.setStyleSheet("""
            font-size: 18px;
            margin-top: 20px;                                      
            padding: 12px;
            background-color: #007BFF;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        """)
        self.loginButton.setCursor(Qt.PointingHandCursor)
        self.loginButton.setFixedWidth(300)

        # ** Button Hover Effect **
        self.loginButton.enterEvent = lambda event: self.loginButton.setStyleSheet("""
            font-size: 18px;
            margin-top: 20px;                                                                                   
            padding: 12px;
            background-color: #0056b3;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        """)
        self.loginButton.leaveEvent = lambda event: self.loginButton.setStyleSheet("""
            font-size: 18px;
            margin-top: 20px;                                                                                   
            padding: 12px;
            background-color: #007BFF;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        """)

        self.containerLayout.addWidget(self.loginButton, alignment=Qt.AlignCenter)
        self.loginButton.clicked.connect(self.handleLoginButton)

        # ** Sign-up Option **
        self.signupText = QLabel("Don't have an account?", self)
        self.signupText.setStyleSheet("font-size: 16px; font-weight: bold; color: #666; margin-left: 75px;")

        self.signupButton = QPushButton("Sign Up")
        self.signupButton.setStyleSheet("""
            font-size: 16px;
            margin-right: 30px;                                        
            color: #007BFF;
            border: none;
            background: transparent;
            font-weight: bold;
        """)
        self.signupButton.setCursor(Qt.PointingHandCursor)

        signupLayout = QHBoxLayout()
        signupLayout.addWidget(self.signupText)
        signupLayout.addWidget(self.signupButton)
        self.containerLayout.addLayout(signupLayout)

        
        self.signupButton.clicked.connect(self.handleSignUp)

        self.mainLayout.addWidget(self.container, alignment=Qt.AlignCenter)
    
    def handleLoginButton(self):
        idText = self.idBox.text()
        passwordText = self.passwordBox.text()

        if hasattr(self, 'invalidLabel'):
            self.containerLayout.removeWidget(self.invalidLabel)
            self.invalidLabel.deleteLater()

        if self.adminRadio.isChecked():
            self.admin = Admin(idText,passwordText)
            adminStatus = self.admin.checkStatus()

            if adminStatus:
                self.second_window = AdminWindow()
                self.second_window.show()
                self.close()
            else:
                self.invalidLabel = QLabel("Invalid User ID or Password!")
                self.invalidLabel.setStyleSheet("font-size: 16px; color: red; padding: 0px; margin-left: 125px;")
                self.containerLayout.insertWidget(2, self.invalidLabel)


        elif self.userRadio.isChecked():
            if (idText == "" and passwordText == ""):
                self.invalidLabel = QLabel("Please enter something!")
                self.invalidLabel.setStyleSheet("font-size: 16px; color: red; padding: 0px; margin-left: 125px;")
                self.containerLayout.insertWidget(2, self.invalidLabel)
            else:
                self.u1 = Users(idText,passwordText)
                userStatus = self.u1.checkStatus()

                if userStatus:
                    plate = self.u1.getPlate(idText)
                    self.second_window = UserWindow(plate)
                    self.second_window.show()
                    self.close()
                else:
                    self.invalidLabel = QLabel("Invalid User ID or Password!")
                    self.invalidLabel.setStyleSheet("font-size: 16px; color: red; padding: 0px; margin-left: 125px;")
                    self.containerLayout.insertWidget(2, self.invalidLabel)

    def handleForgotUid(self):
        self.close()
        self.fuid = ForgetUidWindow()
        self.fuid.show()

    def handleForgotPassword(self):
        self.close()
        self.fp = ForgetPasswordWindow()
        self.fp.show()

    def handleSignUp(self):
        self.close()
        self.signupWindow = SignupWindow()
        self.signupWindow.show()

class BackToLoginWindow():
    def goBack(self):
        self.mw = MainWindow()
        self.mw.show()

class ValidateOtpWindow(QMainWindow):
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

        self.title = QLabel("RESET PASSWORD", self)
        self.title.setStyleSheet("color: #007BFF; font-size: 30px; font-weight: bold;")
        self.containerLayout.addWidget(self.title)

        self.containerLayout.addSpacing(15)

        formLayout = QVBoxLayout()

        # ** OTP Field **
        self.otpLabel = QLabel("OTP:")
        self.otpLabel.setStyleSheet("font-size: 16px; color: #666; font-weight: bold; padding:0px;")
        self.otpBox = QLineEdit(self)
        self.otpBox.setPlaceholderText("Enter OTP")
        self.otpBox.setStyleSheet("""
            font-size: 16px;
            padding: 10px;
            border: 1.5px solid #ccc;
            border-radius: 8px;
            background-color: white;
        """)

        formLayout.addWidget(self.otpLabel)
        formLayout.addWidget(self.otpBox)

        # ** Password Field **
        self.passwordLabel = QLabel("New Password:")
        self.passwordLabel.setStyleSheet("font-size: 16px; color: #666; font-weight: bold; padding:0px;")
        self.passwordBox = QLineEdit(self)
        self.passwordBox.setPlaceholderText("Enter new password")
        self.passwordBox.setEchoMode(QLineEdit.Password)
        self.passwordBox.setStyleSheet("""
            font-size: 16px;
            padding: 10px;
            border: 1.5px solid #ccc;
            border-radius: 8px;
            background-color: white;
        """)

        formLayout.addWidget(self.passwordLabel)
        formLayout.addWidget(self.passwordBox)

        # ** Confirm Password Field **
        self.confirmPasswordLabel = QLabel("Confirm Password:")
        self.confirmPasswordLabel.setStyleSheet("font-size: 16px; color: #666; font-weight: bold; padding:0px; margin-top: 20px;")
        self.confirmPasswordBox = QLineEdit(self)
        self.confirmPasswordBox.setPlaceholderText("Re-enter new password")
        self.confirmPasswordBox.setEchoMode(QLineEdit.Password)
        self.confirmPasswordBox.setStyleSheet("""
            font-size: 16px;
            padding: 10px;
            border: 1.5px solid #ccc;
            border-radius: 8px;
            background-color: white;
            margin-bottom: 20px;
        """)    

        formLayout.addWidget(self.confirmPasswordLabel)
        formLayout.addWidget(self.confirmPasswordBox)

        self.containerLayout.addLayout(formLayout)
        self.containerLayout.addSpacing(10)

        # ** Reset Password Button **
        self.resetButton = QPushButton("Reset Password", self)
        self.resetButton.setStyleSheet("""
            font-size: 18px;
            margin-top: 20px;
            padding: 12px;
            background-color: #007BFF;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        """)
        self.resetButton.setCursor(Qt.PointingHandCursor)
        self.resetButton.setFixedWidth(300)

        self.resetButton.enterEvent = lambda event: self.resetButton.setStyleSheet("""
            font-size: 18px;
            margin-top: 20px;
            padding: 12px;
            background-color: #0056b3;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        """)
        self.resetButton.leaveEvent = lambda event: self.resetButton.setStyleSheet("""
            font-size: 18px;
            margin-top: 20px;
            padding: 12px;
            background-color: #007BFF;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        """)

        self.containerLayout.addWidget(self.resetButton, alignment=Qt.AlignCenter)

        self.mainLayout.addWidget(self.container, alignment=Qt.AlignCenter)

class OtpWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(0, 0, 1920, 985)
        self.setStyleSheet('background-color: #e8ecf1;')
        self.initUI()

    def initUI(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.mainLayout = QVBoxLayout(self.central_widget)
        self.mainLayout.setAlignment(Qt.AlignCenter)

    def generateOtp(self,uid):
        self.uid = uid
        otp = random.randint(100000, 999999)
    
        msgBox = QMessageBox()
        msgBox.setIcon(QMessageBox.Information)
        msgBox.setWindowTitle("OTP Generated")
        msgBox.setText(f"Your OTP is: {otp}")
        msgBox.setStandardButtons(QMessageBox.Ok)

        self.stringOtp = str(otp)

        msgBox.exec_()

        self.validateOtp()

    def validateOtp(self):
        self.close()
        self.otpWindow = ValidateOtpWindow()
        self.otpWindow.show()
        self.otpWindow.resetButton.clicked.connect(self.resetPassword)

    def resetPassword(self):
        if len(self.otpWindow.otpBox.text()) == 6 and re.fullmatch(r"^\d{6}$",self.otpWindow.otpBox.text()):
            pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,16}$"
            if re.fullmatch(pattern,self.otpWindow.passwordBox.text()):
                if re.fullmatch(pattern,self.otpWindow.confirmPasswordBox.text()):
                    if hasattr(self, 'invalidLabel'):
                        self.otpWindow.containerLayout.removeWidget(self.invalidLabel)
                        self.invalidLabel.deleteLater()

                    if self.stringOtp == self.otpWindow.otpBox.text():
                        if self.otpWindow.passwordBox.text() == self.otpWindow.confirmPasswordBox.text():
                            Users.resetPassword(self,self.uid,self.otpWindow.passwordBox.text())
                            msgBox = QMessageBox()
                            msgBox.setIcon(QMessageBox.Information)
                            msgBox.setWindowTitle("Alert")
                            msgBox.setText("Password successfully reset!")
                            msgBox.setStandardButtons(QMessageBox.Ok)
                            msgBox.exec_()         
                            self.otpWindow.close()
                            self.mw = MainWindow()
                            self.mw.show()
                        else:
                            self.invalidLabel = QLabel("Both password does not match!")
                            self.invalidLabel.setStyleSheet("font-size: 16px; color: red; padding: 0px; margin-left: 125px;")
                            self.otpWindow.containerLayout.insertWidget(1, self.invalidLabel)
                    else:
                        self.invalidLabel = QLabel("Incorrect OTP!")
                        self.invalidLabel.setStyleSheet("font-size: 16px; color: red; padding: 0px; margin-left: 125px;")
                        self.otpWindow.containerLayout.insertWidget(1, self.invalidLabel)
                else :
                    self.otpWindow.confirmPasswordBox.clear()
                    self.otpWindow.confirmPasswordBox.setPlaceholderText("Invalid Password Syntax!")
                    palette = self.otpWindow.confirmPasswordBox.palette()
                    palette.setColor(QPalette.PlaceholderText, QColor("red"))
                    self.otpWindow.confirmPasswordBox.setPalette(palette)
            else :
                self.otpWindow.passwordBox.clear()
                self.otpWindow.passwordBox.setPlaceholderText("Invalid Password Syntax!")
                palette = self.otpWindow.passwordBox.palette()
                palette.setColor(QPalette.PlaceholderText, QColor("red"))
                self.otpWindow.passwordBox.setPalette(palette)
        else :
            self.otpWindow.otpBox.clear()
            self.otpWindow.otpBox.setPlaceholderText("Invalid OTP Syntax!")
            palette = self.otpWindow.otpBox.palette()
            palette.setColor(QPalette.PlaceholderText, QColor("red"))
            self.otpWindow.otpBox.setPalette(palette)

class OtpForUidWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(0, 0, 1920, 985)
        self.setStyleSheet('background-color: #e8ecf1;')
        self.uid = ""
        self.otp = ""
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

        self.containerLayout.addSpacing(15)

        formLayout = QVBoxLayout()

        # ** OTP Field **
        self.otpLabel = QLabel("OTP:")
        self.otpLabel.setStyleSheet("font-size: 16px; color: #666; font-weight: bold; padding:0px;")
        self.otpBox = QLineEdit(self)
        self.otpBox.setPlaceholderText("Enter OTP")
        self.otpBox.setStyleSheet("""
            font-size: 16px;
            padding: 10px;
            border: 1.5px solid #ccc;
            border-radius: 8px;
            background-color: white;
        """)

        formLayout.addWidget(self.otpLabel)
        formLayout.addWidget(self.otpBox)

        self.containerLayout.addLayout(formLayout)
        self.containerLayout.addSpacing(10)

        # ** Validate OTP Button **
        self.validateOtpBtn = QPushButton("Validate OTP", self)
        self.validateOtpBtn.setStyleSheet("""
            font-size: 18px;
            margin-top: 20px;
            padding: 12px;
            background-color: #007BFF;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        """)
        self.validateOtpBtn.setCursor(Qt.PointingHandCursor)
        self.validateOtpBtn.setFixedWidth(300)

        # ** Hover Effect for Button **
        self.validateOtpBtn.enterEvent = lambda event: self.validateOtpBtn.setStyleSheet("""
            font-size: 18px;
            margin-top: 20px;
            padding: 12px;
            background-color: #0056b3;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        """)
        self.validateOtpBtn.leaveEvent = lambda event: self.validateOtpBtn.setStyleSheet("""
            font-size: 18px;
            margin-top: 20px;
            padding: 12px;
            background-color: #007BFF;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        """)

        self.containerLayout.addWidget(self.validateOtpBtn, alignment=Qt.AlignCenter)

        self.mainLayout.addWidget(self.container, alignment=Qt.AlignCenter)

    def validateOtp(self):
        if len(self.otpBox.text()) == 6 and re.fullmatch(r"^\d{6}$",self.otpBox.text()):
            if hasattr(self, 'invalidLabel'):
                        self.containerLayout.removeWidget(self.invalidLabel)
                        self.invalidLabel.deleteLater()

            if self.otp == self.otpBox.text():
                msgBox = QMessageBox()
                msgBox.setIcon(QMessageBox.Information)
                msgBox.setWindowTitle("Alert")
                msgBox.setText(f"Your User-ID is {self.uid}")
                msgBox.setStandardButtons(QMessageBox.Ok)
                msgBox.exec_()         
                self.close()
                self.mw = MainWindow()
                self.mw.show()
            else :
                self.invalidLabel = QLabel("Incorrect OTP!")
                self.invalidLabel.setStyleSheet("font-size: 16px; color: red; padding: 0px; margin-left: 125px;")
                self.containerLayout.insertWidget(1, self.invalidLabel)
        else :
            self.otpBox.clear()
            self.otpBox.setPlaceholderText("Invalid OTP Syntax!")
            palette = self.otpBox.palette()
            palette.setColor(QPalette.PlaceholderText, QColor("red"))
            self.otpBox.setPalette(palette)


class ForgetUidWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(0, 0, 1920, 985)
        self.setStyleSheet('background-color: #e8ecf1;')
        self.initUI()

    def back(self):
        self.close()
        self.bl = BackToLoginWindow()
        self.bl.goBack()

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
                padding: 0px 40px 40px 40px;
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
        self.bl = BackToLoginWindow()
        self.backBtn.clicked.connect(self.back)


        self.title = QLabel("FORGOT User-ID", self)
        self.title.setStyleSheet("color: #007BFF; font-size: 30px; font-weight: bold; margin-left: 55px; margin-top: 50px;")
        self.containerLayout.addWidget(self.title)

        self.containerLayout.addSpacing(15)

        formLayout = QVBoxLayout()

        # ** Phone Number Field **
        self.phoneLabel = QLabel("Phone Number:")
        self.phoneLabel.setStyleSheet("font-size: 16px; color: #666; font-weight: bold; padding:0px; margin-top: 20px;")
        self.phoneBox = QLineEdit(self)
        self.phoneBox.setPlaceholderText("Enter your phone number")
        self.phoneBox.setStyleSheet("""
            font-size: 16px;
            padding: 10px;
            border: 1.5px solid #ccc;
            border-radius: 8px;
            background-color: white;
            margin-bottom: 20px;
        """)

        formLayout.addWidget(self.phoneLabel)
        formLayout.addWidget(self.phoneBox)

        self.vehicleLabel = QLabel("Vehicle Number Plate:")
        self.vehicleLabel.setStyleSheet("font-size: 16px; color: #666; font-weight: bold; padding:0px; margin-top: 20px;")
        self.vehicleBox = QLineEdit(self)
        self.vehicleBox.setPlaceholderText("Enter your vehicle number plate")
        self.vehicleBox.setStyleSheet("""
            font-size: 16px;
            padding: 10px;
            border: 1.5px solid #ccc;
            border-radius: 8px;
            background-color: white;
            margin-bottom: 20px;
        """)

        formLayout.addWidget(self.vehicleLabel)
        formLayout.addWidget(self.vehicleBox)

        self.containerLayout.addLayout(formLayout)
        self.containerLayout.addSpacing(10)

        # ** Validate Button **
        self.validateButton = QPushButton("Generate OTP", self)
        self.validateButton.setStyleSheet("""
            font-size: 18px;
            margin-top: 20px;
            padding: 12px;
            background-color: #007BFF;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        """)
        self.validateButton.setCursor(Qt.PointingHandCursor)
        self.validateButton.setFixedWidth(300)

        # ** Hover Effect for Button **
        self.validateButton.enterEvent = lambda event: self.validateButton.setStyleSheet("""
            font-size: 18px;
            margin-top: 20px;
            padding: 12px;
            background-color: #0056b3;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        """)
        self.validateButton.leaveEvent = lambda event: self.validateButton.setStyleSheet("""
            font-size: 18px;
            margin-top: 20px;
            padding: 12px;
            background-color: #007BFF;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        """)

        self.containerLayout.addWidget(self.validateButton, alignment=Qt.AlignCenter)
        self.validateButton.clicked.connect(self.validateForUid)

        self.mainLayout.addWidget(self.container, alignment=Qt.AlignCenter)

    def validateForUid(self):
        if re.fullmatch(r"^\d{10}$", self.phoneBox.text()):
            if len(self.vehicleBox.text()) == 10 and re.fullmatch(r"^[A-Z]{2}\d{2}[A-Z]{2}\d{4}$",self.vehicleBox.text()):
                flag = Users.validateForUid(self,self.phoneBox.text(),self.vehicleBox.text())
                if flag[0] == True:
                    self.generateOtp()
                    self.close()
                    self.otpUidWindow = OtpForUidWindow()
                    self.otpUidWindow.uid = Users.getUid(self.vehicleBox.text())
                    self.otpUidWindow.otp = self.stringOtp
                    self.otpUidWindow.validateOtpBtn.clicked.connect(self.otpUidWindow.validateOtp)
                    self.otpUidWindow.show()
                else:
                    if hasattr(self, 'invalidLabel'):
                        self.containerLayout.removeWidget(self.invalidLabel)
                        self.invalidLabel.deleteLater()

                    self.invalidLabel = QLabel("No such user found!")
                    self.invalidLabel.setStyleSheet("font-size: 16px; color: red; padding: 0px; margin-left: 125px;")
                    self.containerLayout.insertWidget(1, self.invalidLabel)
            else :
                self.vehicleBox.clear()
                self.vehicleBox.setPlaceholderText("Invalid Number plate Syntax!")
                palette = self.vehicleBox.palette()
                palette.setColor(QPalette.PlaceholderText, QColor("red"))
                self.vehicleBox.setPalette(palette)
        else :
            self.phoneBox.clear()
            self.phoneBox.setPlaceholderText("Invalid Phone no. Syntax!")
            palette = self.phoneBox.palette()
            palette.setColor(QPalette.PlaceholderText, QColor("red"))
            self.phoneBox.setPalette(palette)

    def generateOtp(self):
        otp = random.randint(100000, 999999)
    
        msgBox = QMessageBox()
        msgBox.setIcon(QMessageBox.Information)
        msgBox.setWindowTitle("OTP Generated")
        msgBox.setText(f"Your OTP is: {otp}")
        msgBox.setStandardButtons(QMessageBox.Ok)

        self.stringOtp = str(otp)

        msgBox.exec_()


class ForgetPasswordWindow(OtpWindow,MainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(0, 0, 1920, 985)
        self.setStyleSheet('background-color: #e8ecf1;')
        self.initUI()

    def back(self):
        self.close()
        self.bl = BackToLoginWindow()
        self.bl.goBack()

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
                padding: 0px 40px 40px 40px;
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
        self.bl = BackToLoginWindow()
        self.backBtn.clicked.connect(self.back)

        self.title = QLabel("FORGOT PASSWORD", self)
        self.title.setStyleSheet("color: #007BFF; font-size: 30px; font-weight: bold; margin-left: 30px; margin-top: 50px;")
        self.containerLayout.addWidget(self.title)

        self.containerLayout.addSpacing(15)

        formLayout = QVBoxLayout()

        # ** User ID Field **
        self.idLabel = QLabel("User ID:")
        self.idLabel.setStyleSheet("font-size: 16px; color: #666; font-weight: bold; padding:0px;")
        self.idBox = QLineEdit(self)
        self.idBox.setPlaceholderText("Enter your ID")
        self.idBox.setStyleSheet("""
            font-size: 16px;
            padding: 10px;
            border: 1.5px solid #ccc;
            border-radius: 8px;
            background-color: white;
        """)

        formLayout.addWidget(self.idLabel)
        formLayout.addWidget(self.idBox)

        # ** Phone Number Field **
        self.phoneLabel = QLabel("Phone Number:")
        self.phoneLabel.setStyleSheet("font-size: 16px; color: #666; font-weight: bold; padding:0px; margin-top: 20px;")
        self.phoneBox = QLineEdit(self)
        self.phoneBox.setPlaceholderText("Enter your phone number")
        self.phoneBox.setStyleSheet("""
            font-size: 16px;
            padding: 10px;
            border: 1.5px solid #ccc;
            border-radius: 8px;
            background-color: white;
            margin-bottom: 20px;
        """)

        formLayout.addWidget(self.phoneLabel)
        formLayout.addWidget(self.phoneBox)

        self.containerLayout.addLayout(formLayout)
        self.containerLayout.addSpacing(10)

        # ** Validate Button **
        self.validateButton = QPushButton("Generate OTP", self)
        self.validateButton.setStyleSheet("""
            font-size: 18px;
            margin-top: 20px;
            padding: 12px;
            background-color: #007BFF;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        """)
        self.validateButton.setCursor(Qt.PointingHandCursor)
        self.validateButton.setFixedWidth(300)

        # ** Hover Effect for Button **
        self.validateButton.enterEvent = lambda event: self.validateButton.setStyleSheet("""
            font-size: 18px;
            margin-top: 20px;
            padding: 12px;
            background-color: #0056b3;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        """)
        self.validateButton.leaveEvent = lambda event: self.validateButton.setStyleSheet("""
            font-size: 18px;
            margin-top: 20px;
            padding: 12px;
            background-color: #007BFF;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        """)

        self.containerLayout.addWidget(self.validateButton, alignment=Qt.AlignCenter)
        self.validateButton.clicked.connect(self.validatePhone)

        self.mainLayout.addWidget(self.container, alignment=Qt.AlignCenter)

    def validatePhone(self):
        if len(self.idBox.text()) == 9 and re.fullmatch(r"^[A-Z]{2}[0-9]{2}[A-Z0-9]{5}$", self.idBox.text()):
            if re.fullmatch(r"^\d{10}$", self.phoneBox.text()):
                flag = Users.validatePhone(self,self.idBox.text(),self.phoneBox.text())
                if flag:
                    self.generateOtp(self.idBox.text())
                else:
                    if hasattr(self, 'invalidLabel'):
                        self.containerLayout.removeWidget(self.invalidLabel)
                        self.invalidLabel.deleteLater()

                    self.invalidLabel = QLabel("No such user found!")
                    self.invalidLabel.setStyleSheet("font-size: 16px; color: red; padding: 0px; margin-left: 125px;")
                    self.containerLayout.insertWidget(1, self.invalidLabel)
            else :
                self.phoneBox.clear()
                self.phoneBox.setPlaceholderText("Invalid Phone no. Syntax!")
                palette = self.phoneBox.palette()
                palette.setColor(QPalette.PlaceholderText, QColor("red"))
                self.phoneBox.setPalette(palette)
        else :
            self.idBox.clear()
            self.idBox.setPlaceholderText("Invalid User-ID Syntax!")
            palette = self.idBox.palette()
            palette.setColor(QPalette.PlaceholderText, QColor("red"))
            self.idBox.setPalette(palette)
            

class SignupWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(0, 0, 1920, 985)
        self.setStyleSheet('background-color: #e8ecf1;')
        self.initUI()

    def back(self):
        self.close()
        self.bl = BackToLoginWindow()
        self.bl.goBack()

    def initUI(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.mainLayout = QVBoxLayout(self.central_widget)
        self.mainLayout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.container = QFrame(self)
        self.container.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 15px;
                padding: 0px 40px 40px 40px;
                min-width: 400px;
                max-width: 450px;
            }
        """)
        self.containerLayout = QVBoxLayout(self.container)
        self.containerLayout.setAlignment(Qt.AlignmentFlag.AlignCenter)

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
        self.bl = BackToLoginWindow()
        self.backBtn.clicked.connect(self.back)

        self.title = QLabel("SIGN UP", self)
        self.title.setStyleSheet("color: #007BFF; font-size: 30px; font-weight: bold; margin-left: 115px; margin-top: 50px;")
        self.containerLayout.addWidget(self.title)
        self.containerLayout.addSpacing(15)

        formLayout = QVBoxLayout()

        # ** Common Style for Input Fields **
        inputStyle = """
            font-size: 16px;
            padding: 10px;
            border: 1.5px solid #ccc;
            border-radius: 8px;
            background-color: white;
        """
        labelStyle = "font-size: 16px; color: #666; font-weight: bold; padding: 0px; margin-top: 20px;"

        # ** Name Field **
        self.nameLabel = QLabel("Full Name:")
        self.nameLabel.setStyleSheet(labelStyle)
        self.nameBox = QLineEdit(self)
        self.nameBox.setPlaceholderText("Enter your full name")
        self.nameBox.setStyleSheet(inputStyle)

        formLayout.addWidget(self.nameLabel)
        formLayout.addWidget(self.nameBox)

        # ** Phone Number Field **
        self.phoneLabel = QLabel("Phone Number:")
        self.phoneLabel.setStyleSheet(labelStyle)
        self.phoneBox = QLineEdit(self)
        self.phoneBox.setPlaceholderText("Enter your phone number")
        self.phoneBox.setStyleSheet(inputStyle)

        formLayout.addWidget(self.phoneLabel)
        formLayout.addWidget(self.phoneBox)

        # ** Vehicle Number Field **
        self.vehicleLabel = QLabel("Vehicle Number Plate:")
        self.vehicleLabel.setStyleSheet(labelStyle)
        self.vehicleBox = QLineEdit(self)
        self.vehicleBox.setPlaceholderText("Enter your vehicle number plate")
        self.vehicleBox.setStyleSheet(inputStyle)

        formLayout.addWidget(self.vehicleLabel)
        formLayout.addWidget(self.vehicleBox)

        # ** Password Field **
        self.passwordLabel = QLabel("Password:")
        self.passwordLabel.setStyleSheet(labelStyle)
        self.passwordBox = QLineEdit(self)
        self.passwordBox.setPlaceholderText("Enter password")
        self.passwordBox.setEchoMode(QLineEdit.EchoMode.Password)
        self.passwordBox.setStyleSheet(inputStyle)

        formLayout.addWidget(self.passwordLabel)
        formLayout.addWidget(self.passwordBox)

        # ** Confirm Password Field **
        self.confirmPasswordLabel = QLabel("Confirm Password:")
        self.confirmPasswordLabel.setStyleSheet(labelStyle)
        self.confirmPasswordBox = QLineEdit(self)
        self.confirmPasswordBox.setPlaceholderText("Re-enter password")
        self.confirmPasswordBox.setEchoMode(QLineEdit.EchoMode.Password)
        self.confirmPasswordBox.setStyleSheet(inputStyle)

        formLayout.addWidget(self.confirmPasswordLabel)
        formLayout.addWidget(self.confirmPasswordBox)

        self.containerLayout.addLayout(formLayout)
        self.containerLayout.addSpacing(10)

        # ** Signup Button **
        self.signupButton = QPushButton("Sign Up", self)
        self.signupButton.setStyleSheet("""
            font-size: 18px;
            margin-top: 20px;
            padding: 12px;
            background-color: #007BFF;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        """)
        self.signupButton.setCursor(Qt.CursorShape.PointingHandCursor)
        self.signupButton.setFixedWidth(300)

        # ** Hover Effect for Button **
        self.signupButton.enterEvent = lambda event: self.signupButton.setStyleSheet("""
            font-size: 18px;
            margin-top: 20px;
            padding: 12px;
            background-color: #0056b3;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        """)
        self.signupButton.leaveEvent = lambda event: self.signupButton.setStyleSheet("""
            font-size: 18px;
            margin-top: 20px;
            padding: 12px;
            background-color: #007BFF;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: bold;
        """)

        self.containerLayout.addWidget(self.signupButton, alignment=Qt.AlignmentFlag.AlignCenter)
        self.signupButton.clicked.connect(self.handleSignUpButton)

        self.mainLayout.addWidget(self.container, alignment=Qt.AlignmentFlag.AlignCenter)

    def handleSignUpButton(self):
        if re.fullmatch(r"^[A-Za-z\s]+$",self.nameBox.text()):
            if re.fullmatch(r"^\d{10}$", self.phoneBox.text()):
                if len(self.vehicleBox.text()) == 10 and re.fullmatch(r"^[A-Z]{2}\d{2}[A-Z]{2}\d{4}$",self.vehicleBox.text()):
                    count = Users.checkVehicleStatus(self.vehicleBox.text())
                    if count == 0 :
                        pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,16}$"
                        if re.fullmatch(pattern,self.passwordBox.text()):
                            if re.fullmatch(pattern,self.confirmPasswordBox.text()):
                                if(self.passwordBox.text() == self.confirmPasswordBox.text()):
                                    Users.signUpNewUser(self,self.nameBox.text(),self.phoneBox.text(),self.vehicleBox.text(),self.passwordBox.text())

                                    uid = Users.getUid(self.vehicleBox.text())

                                    msgBox = QMessageBox()
                                    msgBox.setIcon(QMessageBox.Information)
                                    msgBox.setWindowTitle("Alert")
                                    msgBox.setText(f"SignUp Successfull!\nYour User-ID is {uid}.")
                                    msgBox.setStandardButtons(QMessageBox.Ok)
                                    msgBox.exec_()

                                    self.close()
                                    self.loginWindow = MainWindow()
                                    self.loginWindow.show()
                                else :
                                    self.confirmPasswordBox.clear()
                                    self.confirmPasswordBox.setPlaceholderText("Both Password does not match!")
                                    palette = self.confirmPasswordBox.palette()
                                    palette.setColor(QPalette.PlaceholderText, QColor("red"))
                                    self.confirmPasswordBox.setPalette(palette)
                            else :
                                self.confirmPasswordBox.clear()
                                self.confirmPasswordBox.setPlaceholderText("Invalid Password Syntax!")
                                palette = self.confirmPasswordBox.palette()
                                palette.setColor(QPalette.PlaceholderText, QColor("red"))
                                self.confirmPasswordBox.setPalette(palette)
                        else :
                            self.passwordBox.clear()
                            self.passwordBox.setPlaceholderText("Invalid Password Syntax!")
                            palette = self.passwordBox.palette()
                            palette.setColor(QPalette.PlaceholderText, QColor("red"))
                            self.passwordBox.setPalette(palette)
                    else :
                        self.vehicleBox.clear()
                        self.vehicleBox.setPlaceholderText("Number plate already registered!")
                        palette = self.vehicleBox.palette()
                        palette.setColor(QPalette.PlaceholderText, QColor("red"))
                        self.vehicleBox.setPalette(palette)
                else :
                    self.vehicleBox.clear()
                    self.vehicleBox.setPlaceholderText("Invalid Number plate Syntax!")
                    palette = self.vehicleBox.palette()
                    palette.setColor(QPalette.PlaceholderText, QColor("red"))
                    self.vehicleBox.setPalette(palette)
            else :
                self.phoneBox.clear()
                self.phoneBox.setPlaceholderText("Invalid Phone no. Syntax!")
                palette = self.phoneBox.palette()
                palette.setColor(QPalette.PlaceholderText, QColor("red"))
                self.phoneBox.setPalette(palette)
        else :
            self.nameBox.clear()
            self.nameBox.setPlaceholderText("Invalid Name Syntax!")
            palette = self.nameBox.palette()
            palette.setColor(QPalette.PlaceholderText, QColor("red"))
            self.nameBox.setPalette(palette)

def main():
    app = QApplication(sys.argv)

    font = QFont("Segoe UI", 12)
    app.setFont(font)

    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
    