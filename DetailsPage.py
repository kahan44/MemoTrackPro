from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from db import *

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.units import inch
from textwrap import wrap


class VehicleDetails(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(0, 0, 1920, 985)
        self.a = Admin()

    def back(self):
        from AdminPage import AdminWindow
        self.a = AdminWindow()
        self.a.show()
        self.close()

    def initUI(self,details):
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
        self.backBtn.clicked.connect(self.back)

        self.containerLayout.addWidget(self.backBtn, alignment=Qt.AlignLeft)

        self.title = QLabel("Vehicle Details", self)
        self.title.setStyleSheet("color: #007BFF; font-size: 30px; font-weight: bold; margin-left: 50px;")
        self.containerLayout.addWidget(self.title)

        self.containerLayout.addSpacing(20)

        self.details = details
        self.name = self.details[0][0]
        self.plate = self.details[0][1]
        self.phone = self.details[0][2]

        states = Details()
        self.state = states.states_ut.get(self.plate[:2])

        self.plateLabel = QLabel(f"Number Plate: {self.plate}")
        self.plateLabel.setStyleSheet("font-size: 24px; color: #666; font-weight: bold; padding:0px;")
        self.containerLayout.addWidget(self.plateLabel)
        self.containerLayout.addSpacing(20)

        self.stateLabel = QLabel(f"State: {self.state}")
        self.stateLabel.setStyleSheet("font-size: 24px; color: #666; font-weight: bold; padding:0px;")
        self.containerLayout.addWidget(self.stateLabel)
        self.containerLayout.addSpacing(20)

        self.nameLabel = QLabel(f"Owner name: {self.name}")
        self.nameLabel.setStyleSheet("font-size: 24px; color: #666; font-weight: bold; padding:0px;")
        self.containerLayout.addWidget(self.nameLabel)
        self.containerLayout.addSpacing(20)

        self.phoneLabel = QLabel(f"Phone number: {self.phone}")
        self.phoneLabel.setStyleSheet("font-size: 24px; color: #666; font-weight: bold; padding:0px;")
        self.containerLayout.addWidget(self.phoneLabel)
        self.containerLayout.addSpacing(20)

        # Create Table
        self.table_data = self.a.getMemoData(self.plate)
        if self.table_data[0][0][0] > 0:
            self.pendingLabel = QLabel(f"Total Pending Memos: {self.table_data[0][0][0]}")
            self.pendingLabel.setStyleSheet("font-size: 24px; color: red; font-weight: bold; padding:0px;")
            self.containerLayout.addWidget(self.pendingLabel)
            self.containerLayout.addSpacing(20)

            self.tableWidget = QTableWidget()
            self.tableWidget.setRowCount(self.table_data[0][0][0]+2)
            self.tableWidget.setColumnCount(2)  # Memo ID, Amount
            self.tableWidget.setColumnWidth(0, 200)  # Adjust width of 'Memo ID' column
            self.tableWidget.setColumnWidth(1, 100)  # Adjust width of 'Amount' column

            # Merge first row for title
            self.tableWidget.setSpan(0, 0, 1, 2)
            self.tableWidget.setItem(0, 0, QTableWidgetItem("Pending Memo Details"))
            self.tableWidget.item(0, 0).setTextAlignment(4)  # Center align

            # Set Column Headers Manually (instead of default headers)
            self.tableWidget.setItem(1, 0, QTableWidgetItem("Memo ID"))
            self.tableWidget.setItem(1, 1, QTableWidgetItem("Amount"))

            # Make Headers Bold
            self.tableWidget.item(1, 0).setTextAlignment(4)
            self.tableWidget.item(1, 1).setTextAlignment(4)

            # Sample Data
            data = self.table_data[1]

            for row, (memo_id, amount) in enumerate(data, start=2):  # Start from row 1 (since row 0 is the title)
                memo_item = QTableWidgetItem(memo_id)
                amount_item = QTableWidgetItem(amount)

                # **Make items read-only**
                memo_item.setFlags(memo_item.flags() & ~Qt.ItemIsEditable)
                amount_item.setFlags(amount_item.flags() & ~Qt.ItemIsEditable)

                self.tableWidget.setItem(row, 0, memo_item)
                self.tableWidget.setItem(row, 1, amount_item)

            # ** Hide Row Numbers ** (Start numbering from actual data)
            self.tableWidget.verticalHeader().setVisible(False)

            # ** Hide Default Column Headers ** (Because we added custom headers)
            self.tableWidget.horizontalHeader().setVisible(False)

            self.containerLayout.addWidget(self.tableWidget)

        else:
            self.noPendingLabel = QLabel(f"No pending memos!")
            self.noPendingLabel.setStyleSheet("font-size: 24px; color: green; font-weight: bold; padding:0px;")
            self.containerLayout.addWidget(self.noPendingLabel)

        self.mainLayout.addWidget(self.container, alignment=Qt.AlignCenter)


class ConfirmDetailsWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(0, 0, 1920, 985)

    def initUI(self,details):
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

        self.title = QLabel("Confirm Vehicle Details", self)
        self.title.setStyleSheet("color: #007BFF; font-size: 30px; font-weight: bold;")
        self.containerLayout.addWidget(self.title)

        self.containerLayout.addSpacing(20)

        self.details = details
        self.name = self.details[0][0]
        self.plate = self.details[0][1]
        self.phone = self.details[0][2]

        states = Details()
        self.state = states.states_ut.get(self.plate[:2])

        self.plateLabel = QLabel(f"Number Plate: {self.plate}")
        self.plateLabel.setStyleSheet("font-size: 24px; color: #666; font-weight: bold; padding:0px;")
        self.containerLayout.addWidget(self.plateLabel)
        self.containerLayout.addSpacing(20)

        self.stateLabel = QLabel(f"State: {self.state}")
        self.stateLabel.setStyleSheet("font-size: 24px; color: #666; font-weight: bold; padding:0px;")
        self.containerLayout.addWidget(self.stateLabel)
        self.containerLayout.addSpacing(20)

        self.nameLabel = QLabel(f"Owner name: {self.name}")
        self.nameLabel.setStyleSheet("font-size: 24px; color: #666; font-weight: bold; padding:0px;")
        self.containerLayout.addWidget(self.nameLabel)
        self.containerLayout.addSpacing(20)

        self.phoneLabel = QLabel(f"Phone number: {self.phone}")
        self.phoneLabel.setStyleSheet("font-size: 24px; color: #666; font-weight: bold; padding:0px;")
        self.containerLayout.addWidget(self.phoneLabel)
        self.containerLayout.addSpacing(30)

        # ** Search Button **
        self.confirmBtn = QPushButton("Confirm Details", self)
        self.confirmBtn.setFixedWidth(300)
        self.confirmBtn.setStyleSheet(self.button_style())
        self.confirmBtn.setCursor(Qt.PointingHandCursor)

        self.confirmBtn.clicked.connect(self.handleConfirmBtn)

        # ** Add Button to Layout **
        self.containerLayout.addWidget(self.confirmBtn, alignment=Qt.AlignCenter)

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

    def handleConfirmBtn(self):
        self.gm = GenerateMemoWindow(self.plate)
        self.gm.show()
        self.close()

    def handleBackBtn(self):
        from AdminPage import AdminWindow
        self.a = AdminWindow()
        self.a.show()
        self.close()

class ConfirmMemoDetails(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(0, 0, 1920, 985)
    
    def initUI(self,details):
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
                max-width: 1700px;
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

        self.title = QLabel("Pay Memo", self)
        self.title.setStyleSheet(f"color: #007BFF; font-size: 30px; font-weight: bold; margin-left: 60px;")
        self.containerLayout.addWidget(self.title, alignment=Qt.AlignCenter)

        self.containerLayout.addSpacing(20)

        self.details = details

        self.mid = self.details[0][0]
        self.plate = self.details[0][1]
        self.time = self.details[0][2]
        self.amount = self.details[0][3]
        self.violations = self.details[0][5]

        self.vL = []
        for i in self.violations:
            if i.isdigit():
                self.vL.append(int(i))

        self.violationLabels = {
            1:"Overspeeding (₹1500)",
            2:"Driving without license (₹2000)",
            3:"Traffic signal violation (₹1000)",
            4:"No insurance (₹2000)",
            5:"Parking violation (₹500)"
        }

        finalVLabel = ""
        for i in self.vL:
            finalVLabel = finalVLabel + self.violationLabels.get(i) + ", "
        finalVLabel = finalVLabel[:-2]
        self.fVL = finalVLabel

        self.midLabel = QLabel(f"Memo ID: {self.mid}")
        self.midLabel.setStyleSheet("font-size: 24px; color: #666; font-weight: bold; padding:0px;")
        self.containerLayout.addWidget(self.midLabel)
        self.containerLayout.addSpacing(20)

        self.plateLabel = QLabel(f"Number Plate: {self.plate}")
        self.plateLabel.setStyleSheet("font-size: 24px; color: #666; font-weight: bold; padding:0px;")
        self.containerLayout.addWidget(self.plateLabel)
        self.containerLayout.addSpacing(20)

        self.timeLabel = QLabel(f"Memo Date-Time: {self.time}")
        self.timeLabel.setStyleSheet("font-size: 24px; color: #666; font-weight: bold; padding:0px;")
        self.containerLayout.addWidget(self.timeLabel)
        self.containerLayout.addSpacing(20)

        self.vLabel = QLabel(f"Violations: {finalVLabel}")
        self.vLabel.setStyleSheet("font-size: 24px; color: #666; font-weight: bold; padding:0px;")
        self.containerLayout.addWidget(self.vLabel)
        self.containerLayout.addSpacing(20)

        self.amtLabel = QLabel(f"Final Fine Amount: ₹{self.amount}")
        self.amtLabel.setStyleSheet("font-size: 24px; color: #666; font-weight: bold; padding:0px;")
        self.containerLayout.addWidget(self.amtLabel)
        self.containerLayout.addSpacing(20)

        self.payMemoButton = QPushButton("Pay Memo", self)
        self.payMemoButton.setFixedWidth(300)
        self.payMemoButton.setStyleSheet(self.button_style())
        self.payMemoButton.setCursor(Qt.PointingHandCursor)
        self.payMemoButton.clicked.connect(self.handlePayMemoBtn)
        self.containerLayout.addWidget(self.payMemoButton, alignment=Qt.AlignCenter)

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

    def create_pdf(self, output_filename, text, amt):
        text = text.replace('₹','INR ')

        c = canvas.Canvas(output_filename, pagesize=letter)
        width, height = letter
        
        c.setFont("Helvetica-Bold", 24)
        c.setFillColor(colors.darkblue)
        c.drawCentredString(width / 2, height - 80, "MemoTrackPro")
        
        c.setFont("Helvetica-Oblique", 16)
        c.setFillColor(colors.black)
        c.drawCentredString(width / 2, height - 105, "Streamline Fines, Simplify Compliance.")

        c.setStrokeColor(colors.black)
        c.setLineWidth(2)
        c.rect(50, height - 550, width - 100, 500)

        c.setStrokeColor(colors.gray)
        c.setLineWidth(1)
        c.line(50, height - 140, width - 50, height - 140)

        c.setFont("Helvetica", 14) 
        y_position = height - 170 
        max_width = 500 
        
        wrapped_text = text.split("\n")
        for line in wrapped_text:
            if line.startswith("Memo ID") or line.startswith("Number Plate") or line.startswith("Memo Date-Time"):
                c.setFont("Helvetica-Bold", 14) 
            else:
                c.setFont("Helvetica", 14)
            
            lines = wrap(line, width=80)
            for sub_line in lines:
                c.drawString(60, y_position, sub_line)
                y_position -= 25

        c.setFont("Helvetica-Bold", 16)
        c.setFillColor(colors.red)
        c.drawString(60, y_position - 10, f"Final Fine Amount: INR {amt}")

        c.save()
    
    def handlePayMemoBtn(self):
        reply = QMessageBox.question(
            self, 
            "Confirmation",
            f"Memo Paid, Do you want a receipt?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.Yes
        )

        if reply == QMessageBox.Yes:
            input_text = self.fVL

            violations = input_text.split(", ")
            formatted_violations = """\n    """.join(f"- {v.replace('', '')}" for v in violations)


            text = f"""Memo ID: {self.mid}
Number Plate: {self.plate}
Memo Date-Time: {self.time}
--------------------------------------------------------
Violations:
    {formatted_violations}
--------------------------------------------------------"""

            self.create_pdf(f"{self.mid}.pdf", text, self.amount)

            self.a = Admin()
            self.a.changeToPaid(self.mid)

            self.handleBackBtn()

        else:
            self.a = Admin()
            self.a.changeToPaid(self.mid)
            self.handleBackBtn()

    def handleBackBtn(self):
        from UserPage import UserWindow
        self.uw = UserWindow(self.plate)
        self.uw.show()
        self.close()

class GenerateMemoWindow(QMainWindow):
    def __init__(self,plate):
        super().__init__()
        self.setGeometry(0, 0, 1920, 985)
        self.plate = plate
        self.vL = []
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

        self.title = QLabel("Generate Memo", self)
        self.title.setStyleSheet("color: #007BFF; font-size: 30px; font-weight: bold; margin-left: 60px;")
        self.containerLayout.addWidget(self.title)

        self.containerLayout.addSpacing(10)

        self.warningLabel = QLabel("Please select at least one option!", self)
        self.warningLabel.setStyleSheet("font-size: 20px; color: red; font-weight: bold;")
        self.warningLabel.hide()
        self.containerLayout.addWidget(self.warningLabel, alignment=Qt.AlignCenter)

        self.containerLayout.addSpacing(10)  

        self.fine_options = {
            "Overspeeding - ₹1500": 1500,
            "Driving without license - ₹2000": 2000,
            "Traffic signal violation - ₹1000": 1000,
            "No insurance - ₹2000": 2000,
            "Parking violation - ₹500": 500
        }

        self.checkboxes = []
        self.total_fine = 0 

        for text, amount in self.fine_options.items():
            checkbox = QCheckBox(text, self)
            checkbox.setStyleSheet("font-size: 24px; color: #666; font-weight: bold;")
            checkbox.stateChanged.connect(self.updateTotalFine)
            self.containerLayout.addWidget(checkbox, alignment=Qt.AlignLeft)
            self.checkboxes.append((checkbox, amount))

        self.containerLayout.addSpacing(10)

        self.totalFineLabel = QLabel("Total Fine: ₹0", self)
        self.totalFineLabel.setStyleSheet("font-size: 24px; font-weight: bold; color: red; padding: 25px 0px 0px 0px;")
        self.containerLayout.addWidget(self.totalFineLabel, alignment=Qt.AlignLeft)

        self.memoLayout = QHBoxLayout()
        self.memoLayout.setSpacing(20)
        self.memoLayout.setAlignment(Qt.AlignLeft)

        self.memoPaidLabel = QLabel("Memo Paid?", self)
        self.memoPaidLabel.setStyleSheet("font-size: 24px; font-weight: bold; color: #666; padding: 30px 0px 30px 0px;")
        self.memoLayout.addWidget(self.memoPaidLabel)

        self.yesRadio = QRadioButton("Yes", self)
        self.yesRadio.setStyleSheet("font-size: 24px; color: green; font-weight: bold;")
        self.memoLayout.addWidget(self.yesRadio)

        self.noRadio = QRadioButton("No", self)
        self.noRadio.setStyleSheet("font-size: 24px; color: red; font-weight: bold;")
        self.noRadio.setChecked(True)
        self.memoLayout.addWidget(self.noRadio)

        self.radioGroup = QButtonGroup(self)
        self.radioGroup.addButton(self.yesRadio)
        self.radioGroup.addButton(self.noRadio)

        self.containerLayout.addLayout(self.memoLayout)

        self.generateButton = QPushButton("Generate", self)
        self.generateButton.setFixedWidth(300)
        self.generateButton.setStyleSheet(self.button_style())
        self.generateButton.setCursor(Qt.PointingHandCursor)
        self.generateButton.clicked.connect(self.handleGenerateBtn)
        self.containerLayout.addWidget(self.generateButton, alignment=Qt.AlignCenter)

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
        from AdminPage import AdminWindow
        self.a = AdminWindow()
        self.a.show()
        self.close()

    def updateTotalFine(self):
        self.vL = []
        total = 0

        for index, (checkbox, amount) in enumerate(self.checkboxes, start=1):
            if checkbox.isChecked():
                total += amount
                self.vL.append(str(index))

        self.total = total
        self.totalFineLabel.setText(f"Total Fine: ₹{total}")

        if total > 0:
            self.warningLabel.hide()

    def isMemoPaid(self):
        if self.yesRadio.isChecked():
            return 'true'
        elif self.noRadio.isChecked():
            return 'false'

    def handleGenerateBtn(self):
        selected_fines = [checkbox.text() for checkbox, amount in self.checkboxes if checkbox.isChecked()]

        if not selected_fines:
            self.warningLabel.show()
        else:
            self.warningLabel.hide()

            self.a = Admin()
            self.finalAmt = str(self.total)
            self.paidStatus = self.isMemoPaid()
            self.finalvL = str(self.vL)
            self.a.generateMemoDetails(self.plate,self.finalAmt,self.paidStatus,self.finalvL)

            msgBox = QMessageBox()
            msgBox.setIcon(QMessageBox.Information)
            msgBox.setWindowTitle("Alert")
            msgBox.setText(f"Memo Generated Successfully!")
            msgBox.setStandardButtons(QMessageBox.Ok)
            msgBox.exec_()

            self.handleBackBtn()