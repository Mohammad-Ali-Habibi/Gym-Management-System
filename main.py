from members import Member
from payments import Payment
from attendance import Attendance
from report import Report
def main():
    member = Member()
    payment = Payment()
    attendance = Attendance()
    report = Report()
    passkey = 458596
    while True:
        try:
            print("""
=== MAIN MENU ===
0. Exit
1. Owner
2. Member
=================
""")
            who_are_you = int(input("Enter your choice : "))
            if who_are_you == 0:
                break
            if who_are_you == 1:
                password = int(input("Enter Password : "))
                if password == passkey:
                    print("Welcome Owner!")
                    while True:
                        try:
                            print("""
=== OWNER MENU ===
0.  Exit
1.  Add Member
2.  Delete Member
3.  Update Member
4.  Search Member
5.  Show Members
6.  Check Expiry
7.  Add Payment
8.  Show Payments
9.  Renew Member
10. Check In
11. Show Attendance
12. Active Members
13. Expired Members
14. Total Income
15. Today Income
16. Today Checkins
==================
""")
                            owner = int(input("Enter your choice : "))
                            if owner == 0:
                                break
                            if owner == 1:
                                member.add_member()
                            if owner == 2:
                                member.delete_member()
                            if owner == 3:
                                member.update_member()
                            if owner == 4:
                                member.search_member()
                            if owner == 5:
                                member.show_members()
                            if owner == 6:
                                member.check_expiry()
                            if owner == 7:
                                payment.add_payment()
                            if owner == 8:
                                payment.show_payments()
                            if owner == 9:
                                payment.renew_member()
                            if owner == 10:
                                attendance.check_in()
                            if owner == 11:
                                attendance.show_attendance()
                            if owner == 12:
                                report.active_members()
                            if owner == 13:
                                report.expired_members()
                            if owner == 14:
                                report.total_income()
                            if owner == 15:
                                report.today_income()
                            if owner == 16:
                                report.today_checkins()
                        except ValueError:
                            print("Value Error . ")
                else:
                    print("Wrong Password . ")
            elif who_are_you == 2:
                print("Welcome Member!")
                while True:
                    try:
                        print("""
=== MEMBER MENU ===
0. Exit
1. Check In
2. Search Member
===================
""")
                        user = int(input("Enter your choice : "))
                        if user == 0:
                            break
                        if user == 1:
                            attendance.check_in()
                        if user == 2:
                            member.search_member()
                    except ValueError:
                        print("Value Error . ")
        except ValueError:
            print("Value Error . ")

main()