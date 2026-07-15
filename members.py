
from database import Database
from datetime import date
from dateutil.relativedelta import relativedelta
class Member:
    def __init__(self):
        db = Database()
        self.cu1 = db.cu1
        self.c1 = db.c1
    def add_member(self):
        sex = ["M","W"]
        while True:
            try:
                name = input(" Exit = 0 , Name : ")
                if name == "0":
                    break
                age = int(input("Age : "))
                if age <=0:
                    print("Age can't be Zero or negetive . ")
                    continue
                gender = input("sex Man = M , Women = W : ").upper()
                if gender not in sex :
                    print("just enter M or W .")
                    continue
                if gender =="M":
                    print(f"Welcome Mr.{name}")
                elif gender == "W":
                    print(f"Welcome Ms.{name}")
                phone = input("Phone Number e.g 09123456789 : ")
                if len(phone) < 11 :
                    print("Phone number must be 11 digits.")
                    continue
                if len(phone) > 11:
                    print("Phone number cannot be more than 11 digits.")
                    continue
                join_date = date.today()
                expire_date = join_date + relativedelta(months=1)
                self.cu1.execute("insert into Members (name , age , gender , phone , join_date , expire_date) values (%s,%s,%s,%s,%s,%s)", (name,age,gender,phone,join_date,expire_date))
                self.c1.commit()
            except ValueError:
                print("something went wrong .")
    def delete_member(self):
        while True:
            try:
                member_phone = input("Exit = 0 , Please enter phone number : ")
                if member_phone == "0":
                    break
                self.cu1.execute("select * from Members where phone = %s", (member_phone,))
                row = self.cu1.fetchone()
                if row is None:
                    print("Member not found.")
                    continue
                self.cu1.execute("delete from Attendance where member_id = %s", (row[0],))
                self.cu1.execute("delete from Payments where member_id = %s", (row[0],))
                self.cu1.execute("delete from Members where phone = %s", (member_phone,))
                self.c1.commit()
                print("Member deleted.")
            except ValueError:
                print("Something went wrong.")
    def update_member(self):
        while True:
            try:
                old_phone = input("Exit = 0 , Enter current phone number : ")
                if old_phone == "0":
                    break
                name = input("Name : ")
                phone = input("Phone Number e.g 09123456789 : ")
                if len(phone) < 11 :
                    print("Phone number must be 11 digits.")
                    continue
                if len(phone) > 11:
                    print("Phone number cannot be more than 11 digits.")
                    continue
                age = int(input("Age : "))
                if age <=0:
                    print("Age can't be Zero or negetive . ")
                    continue
                self.cu1.execute("update Members set name = %s , age = %s , phone = %s where phone = %s",(name,age,phone,old_phone))
                self.c1.commit()
                if self.cu1.rowcount == 0:
                    print("Member not found .")
                else:
                    print("Member status updated .")
            except ValueError:
                print("Something went wrong . ")
    def search_member(self):
        while True:
            try:
                phone_number = input(" Exit = 0 , Please enter your phone number e.g 09123456789 :  ")
                if phone_number == "0":
                    break
                self.cu1.execute("select * from Members where phone = %s",(phone_number,))
                row = self.cu1.fetchall()
                for id , name , phone , age , gender , join_date , expire_date , status in row :
                    print(f"ID : {id}")
                    print(f"Name : {name}")
                    print(f"Age : {age}")
                    print(f"Sex : {gender}")
                    print(f"Phone Number : {phone}")
                    print(f"Join Date : {join_date}")
                    print(f"Expire Date : {expire_date}")
                    print(f"Status : {status}")
                    print("-" * 20)
                if row == []:
                    print("Member with this Phone number not Found . ")
            except ValueError:
                print("Something went wrong.")
    def show_members(self):
        self.cu1.execute("select * from Members")
        rows = self.cu1.fetchall()
        for id , name , phone , age , gender , join_date , expire_date , status in rows :
                print(f"ID : {id}")
                print(f"Name : {name}")
                print(f"Age : {age}")
                print(f"Sex : {gender}")
                print(f"Phone Number : {phone}")
                print(f"Join Date : {join_date}")
                print(f"Expire Date : {expire_date}")
                print(f"Status : {status}")
                print("-" * 20)
        if rows ==[]:
            print("we don't have Members.")
    def check_expiry(self):
        while True:
            try:
                phone_number = input(" Exit = 0 , Please enter your phone number e.g 09123456789 :  ")
                if phone_number == "0":
                    break
                if len(phone_number) < 11 :
                    print("Phone number must be 11 digits.")
                    continue
                if len(phone_number) > 11:
                    print("Phone number cannot be more than 11 digits.")
                    continue
                self.cu1.execute("select * from Members where phone = %s",(phone_number,))
                row = self.cu1.fetchone()
                if row is None:
                    print("Member not found")
                    continue
                else:
                    print("Member Found.")
                datee = date.today()
                if row[6] < datee:
                    self.cu1.execute("update Members set status = 'Expired' where phone = %s", (phone_number,))
                    self.c1.commit()
                    print("Status : Expired")
                else:
                    print("Status : Active")
            except ValueError:
                print("something went wrong . ")
