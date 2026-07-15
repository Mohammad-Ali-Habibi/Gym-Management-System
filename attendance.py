from database import Database
from datetime import date

class Attendance:
    def __init__(self):
        db = Database()
        self.cu1 = db.cu1
        self.c1 = db.c1
    def check_in(self):
        while True:
            try:
                member_phone = input("Exit = 0 , Please enter phone number : ")
                if member_phone == "0":
                    break
                if len(member_phone) < 11:
                    print("Phone number must be 11 digits.")
                    continue
                if len(member_phone) > 11:
                    print("Phone number cannot be more than 11 digits.")
                    continue
                self.cu1.execute("select * from Members where phone = %s", (member_phone,))
                row = self.cu1.fetchone()
                if row is None :    
                 print("Member not found.")
                 continue
                else:
                    if row[7] == "Expired":
                        print("Your membership has expired. Please renew.")
                        continue
                    if row[4] == "M":
                        print(f"Welcome Mr.{row[1]}")
                    else:
                        print(f"Welcome Ms.{row[1]}")
                    self.cu1.execute("insert into Attendance (member_id, attendance_date) values (%s,%s)", (row[0], date.today()))
                    self.c1.commit()
            except ValueError:
                print("Something went wrong .")
    def show_attendance(self):
        self.cu1.execute("select * from Attendance")
        rows = self.cu1.fetchall()
        for id , member_id , attendance_date in rows :
            print(f"ID : {id}")
            print(f"Member ID : {member_id}")
            print(f"Attendance Date : {attendance_date}")
            print("-" * 20)
        if rows ==[]:
            print("No attendance records found .")