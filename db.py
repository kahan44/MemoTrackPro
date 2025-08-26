import mysql.connector
import hashlib
import random
import string
import re
from datetime import datetime

db = mysql.connector.connect(host="localhost",user="root",passwd="1234",database="memotrackpro")
mycursor = db.cursor()

class Admin:
    def __init__(self,gid='',password=''):
        self.def_gid = '7777'
        self.def_password = '4406'
        self.gid = gid
        self.password = password
    
    def checkStatus(self):
        if(self.gid == self.def_gid and self.password == self.def_password) :
            return True
        else:
            return False
        
    def generateMemoDetails(self,plate,amt,isPaid,violationList):
        # Memo ID
        state_code = plate[:4].upper() 
        unique_digits = plate[-4:]
        random_part = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
        memo_id = f"{state_code}{random_part}{unique_digits}"

        # Memo Time
        current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        query = "INSERT INTO memos values (%s,%s,%s,%s,%s,%s);"
        values = (memo_id,plate,current_time,amt,isPaid,violationList)
        mycursor.execute(query,values)
        db.commit()

    def getMemoData(self,plate):
        query1 = 'SELECT COUNT(*) FROM memos WHERE mplate = %s AND paid_status = %s'
        values1 = (plate,'false')
        mycursor.execute(query1,values1)
        rows = mycursor.fetchall()

        query2 = "SELECT mid,fine_amt FROM memos WHERE mplate = %s AND paid_status = %s"
        values2 = (plate,'false')
        mycursor.execute(query2,values2)
        tableData = mycursor.fetchall()

        return [rows,tableData]
    
    def getMemoDetails(self,mid):
        query = "SELECT * FROM memos WHERE mid = %s"
        mycursor.execute(query,(mid,))
        result = mycursor.fetchall()
        return result
    
    def changeToPaid(self,mid):
        query = 'UPDATE memos SET paid_status = %s WHERE mid = %s'
        values = ('true',mid)
        mycursor.execute(query,values)
        db.commit()

class Users:
    def __init__(self,uid='',password=''):
        self.uid = uid
        self.password = password

    def getPlate(self,uid):
        query = "SELECT plate FROM users WHERE uid = %s"
        mycursor.execute(query,(uid,))
        result = mycursor.fetchall()
        return result[0][0]

    def checkStatus(self):
        query = "SELECT * FROM users WHERE uid = %s AND password = %s;"
        values = (self.uid, self.password)
        mycursor.execute(query, values)
        result = mycursor.fetchall()

        if result:
            return True
        else:
            return False
        
    def validateForUid(self,phone,plate):
        query = "SELECT uid FROM users WHERE phone = %s AND plate = %s;"
        mycursor.execute(query, (phone,plate))
        result = mycursor.fetchall()

        if len(result) == 1:
            return [True,result[0][0]]
        else: 
            return [False]
        
    def validatePhone(self,uid,phone):
        query = "SELECT * FROM users WHERE uid = %s AND phone = %s;"
        mycursor.execute(query, (uid,phone))
        result = mycursor.fetchall()

        if len(result) == 1:
            return True
        else: 
            return False
        
    def resetPassword(self,uid,newPassword):
        query = "UPDATE users SET password = %s WHERE uid = %s;"
        mycursor.execute(query, (newPassword, uid))
        db.commit()

    def generate_uid(number_plate):
        rto_code = number_plate[:4]

        hash_object = hashlib.md5(number_plate.encode())
        hash_part = hash_object.hexdigest()[:5].upper()

        return f"{rto_code}{hash_part}"

    def signUpNewUser(self,name,phone,plate,password):
        query = "INSERT INTO users values (%s,%s,%s,%s,%s);"
        uid = Users.generate_uid(plate)
        values = (name,plate,phone,password,uid)
        mycursor.execute(query,values)
        db.commit()

    def checkVehicleStatus(plate):
        query = "SELECT COUNT(*) FROM users WHERE plate = %s"
        mycursor.execute(query, (plate,))
        result = mycursor.fetchall()
        return result[0][0]
    
    def getUid(plate):
        query = "SELECT uid FROM users WHERE plate = %s"
        mycursor.execute(query,(plate,))
        result = mycursor.fetchall()
        return result[0][0]
    
    def getUserData(self,plate):
        if self.validate_number_plate(plate):
            query = "SELECT * FROM users WHERE plate = %s"
            mycursor.execute(query,(plate,))
            result = mycursor.fetchall()
            
            if len(result) == 1:
                return [True,result]
            else :
                self.generateRandomNewUser(plate)
                query = "SELECT * FROM users WHERE plate = %s"
                mycursor.execute(query,(plate,))
                result = mycursor.fetchall()
                return [True,result]
        else: 
            return [False]
    
    def generateRandomNewUser(self,plate):
        first_names = [
            "Aarav", "Rakshit", "Vatsal", "Arya", "Riya", "Priya", "Rohan", "Rochan", "Rahul", "Ishita",
            "Khushal", "Sneha", "Siddharth", "Meera", "Arjun", "Viraj", "Dev", "Pooja", "Amit", "Sanya"
        ]

        last_names = [
            "Sharma", "Verma", "Patel", "Reddy", "Nair", "Singh", "Gupta", "Das", "Choudhary", "Mehta",
            "Shah", "Kumar", "Malhotra", "Bose", "Mishra", "Joshi", "Menon", "Agarwal", "Bhatt", "Trivedi"
        ]

        first_name = random.choice(first_names)
        last_name = random.choice(last_names)
        uname = f"{first_name} {last_name}"

        # Random Phone number
        first_digit = random.choice(["6", "7", "8", "9"])
        remaining_digits = ''.join(random.choices("0123456789", k=9))
        phone_num =  first_digit + remaining_digits

        # Random Password
        length = random.randint(8, 16)

        uppercase = random.choice(string.ascii_uppercase)
        lowercase = random.choice(string.ascii_lowercase)
        digit = random.choice(string.digits)
        special = random.choice("!@#$%^&*")

        all_chars = string.ascii_letters + string.digits + "!@#$%^&*"
        remaining_chars = ''.join(random.choices(all_chars, k=length - 4))

        password = list(uppercase + lowercase + digit + special + remaining_chars)
        random.shuffle(password)
        final_password = ''.join(password)

        # Random User-ID
        uid = Users.generate_uid(plate)

        query = "INSERT INTO users values (%s,%s,%s,%s,%s);"
        values = (uname,plate,phone_num,final_password,uid)
        mycursor.execute(query,values)
        db.commit()


    def validate_number_plate(self,number_plate):
        rto_codes = {'AP':37,'AR':20,'AS':34,'BR':56,'CG':30,'GA':11,'GJ':38,'HR':99,'HP':98,'JH':24,'KA':66,'KL':35,'MP':70,'MH':26,'MN':7,'ML':13,'MZ':9,'NL':8,'OD':35,'PB':87,'RJ':52,'SK':8,'TN':99,'TG':36,'TR':7,'UP':95,'UK':20,'WB':99,'AN':1,'CH':4,'DH':3,'DL':18,'JK':22,'LA':2,'LD':9,'PY':4}

        pattern = r"^([A-Z]{2})(\d{2})([A-Z]{2})(\d{4})$"
        match = re.match(pattern, number_plate)

        if not match:
            return False

        state, rto_code, _, _ = match.groups()

        try:
            rto_code_int = int(rto_code)
        except ValueError:
            return False

        if state in rto_codes and 1 <= rto_code_int <= rto_codes[state]:
            return True
        else:
            return False
        
    def getPendingMemoDetails(self,plate):
        query = "SELECT * FROM memos WHERE mplate = %s AND paid_status = %s"
        mycursor.execute(query,(plate,'false'))
        result = mycursor.fetchall()
        return result
    
    def getAllMemoDetails(self,plate):
        query = "SELECT mid,mtime,fine_amt,paid_status FROM memos WHERE mplate = %s"
        mycursor.execute(query,(plate,))
        result = mycursor.fetchall()
        return result


class Details(Users):
    def __init__(self):
        self.states_ut = {

        # States
        'AP': 'Andhra Pradesh',
        'AR': 'Arunachal Pradesh',
        'AS': 'Assam',
        'BR': 'Bihar',
        'CG': 'Chhattisgarh',
        'GA': 'Goa',
        'GJ': 'Gujarat',
        'HR': 'Haryana',
        'HP': 'Himachal Pradesh',
        'JH': 'Jharkhand',
        'KA': 'Karnataka',
        'KL': 'Kerala',
        'MP': 'Madhya Pradesh',
        'MH': 'Maharashtra',
        'MN': 'Manipur',
        'ML': 'Meghalaya',
        'MZ': 'Mizoram',
        'NL': 'Nagaland',
        'OD': 'Odisha',
        'PB': 'Punjab',
        'RJ': 'Rajasthan',
        'SK': 'Sikkim',
        'TN': 'Tamil Nadu',
        'TG': 'Telangana',
        'TR': 'Tripura',
        'UP': 'Uttar Pradesh',
        'UK': 'Uttarakhand',
        'WB': 'West Bengal',

        # Union Territories
        'AN': 'Andaman and Nicobar Islands',
        'CH': 'Chandigarh',
        'DH': 'Dadra and Nagar Haveli and Daman and Diu',
        'DL': 'Delhi',
        'JK': 'Jammu and Kashmir',
        'LA': 'Ladakh',
        'LD': 'Lakshadweep',
        'PY': 'Puducherry'
    }