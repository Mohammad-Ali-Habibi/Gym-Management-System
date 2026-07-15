from database import Database
from datetime import date
from dateutil.relativedelta import relativedelta
class Payment:
    def __init__(self):
        db = Database()
        self.cu1 = db.cu1
        self.c1 = db.c1
    def add_payment(self):
        price = 1100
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
                if row is None:
                    print("Member not found.")
                    continue
                amount = float(input("Amount is 1100 $ : "))
                if amount < price:
                    print("You must pay the full amount.")
                    continue
                self.cu1.execute("insert into Payments (member_id, amount, payment_date) values (%s,%s,%s)", (row[0], amount, date.today()))
                self.c1.commit()
                print("Payment successful.")
                print("=" * 35)
                print("         GYM RECEIPT          ")
                print("=" * 35)
                print(f"Name     : {row[1]}")
                print(f"Amount   : {amount} Toman")
                print(f"Date     : {date.today()}")
                print("=" * 35)
                print("        Thank you !           ")
                print("=" * 35)
            except ValueError:
                print("Something went wrong . ")
    def show_payments(self):
        self.cu1.execute("select * from Payments")
        rows = self.cu1.fetchall()
        for id , member_id , amount , payment_date in rows:
            print(f"ID : {id}")
            print(f"Member ID : {member_id}")
            print(f"Amount : {amount} $")
            print(f"Payment Date : {payment_date}")
            print("-" * 20)
        if rows == []:
            print("With out Payment . ")
    def renew_member(self):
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
                if row is None:
                    print("Member not found.")
                    continue
                join_date = date.today()
                expire_date = join_date + relativedelta(months=1)
                self.cu1.execute("update Members set expire_date = %s , status = 'Active' where phone = %s", (expire_date, member_phone))
                self.c1.commit()
                self.cu1.execute("insert into Payments (member_id, amount, payment_date) values (%s,%s,%s)", (row[0], 1100, date.today()))
                self.c1.commit()
                print("Member renewed successfully.")
            except ValueError:
                print("Something went wrong . ")
                