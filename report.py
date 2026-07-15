from database import Database
from datetime import date

class Report:
    def __init__(self):
        db = Database()
        self.cu1 = db.cu1
        self.c1 = db.c1
    def active_members(self):
       self.cu1.execute("select * from Members where status = 'Active'")
       rows = self.cu1.fetchall()
       for id , name , age , gender , phone , join_date , expire_date , status , in rows :
            print(f"ID : {id}")
            print(f"Name : {name}")
            print(f"Age : {age}")
            print(f"Sex : {gender}")
            print(f"Phone Number : {phone}")
            print(f"Join Date : {join_date}")
            print(f"Expire Date : {expire_date}")
            print(f"Status : {status}")
            print("-" * 20)
       if rows == []:
            print("No one found .")
    def expired_members(self):
        self.cu1.execute("select * from Members where status = 'Expired'")
        rows = self.cu1.fetchall()
        for id , name , age , gender , phone , join_date , expire_date , status in rows :
            print(f"ID : {id}")
            print(f"Name : {name}")
            print(f"Age : {age}")
            print(f"Sex : {gender}")
            print(f"Phone Number : {phone}")
            print(f"Join Date : {join_date}")
            print(f"Expire Date : {expire_date}")
            print(f"Status : {status}")
            print("-" * 20)
        if rows == []:
            print("No one found .")
    def total_income(self):
        self.cu1.execute("select sum(amount) from Payments")
        rows = self.cu1.fetchone()
        if rows[0] is None:
            print("No payments found.")
        else:
            print(f"Total Income : {rows[0]} $")
    def today_income(self):
        self.cu1.execute("select sum(amount) from Payments where payment_date = %s", (date.today(),))
        rows = self.cu1.fetchone()
        if rows[0] is None:
            print("No payments for today .")
        else:
            print(f"Today Income : {rows[0]} $")
    def today_checkins(self):
        self.cu1.execute("select * from attendance where attendance_date = %s",(date.today(),))
        rows = self.cu1.fetchall()
        for id , member_id , attendance_date in rows :
            print(f"ID : {id}")
            print(f"Member ID : {member_id}")
            print(f"Attendance Date : {attendance_date}")
            print("-" * 20)
        if rows ==[]:
            print("No one come today . ")