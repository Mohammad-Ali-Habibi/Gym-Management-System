import mysql.connector as sql
class Database:
    def __init__(self):
        self.c1 = sql.connect(host = "localhost",
                user = "root",
                password = "",
                database = "Gym_Management")
        self.cu1 = self.c1.cursor()
# cu1.execute("create database Gym_Management")
# cu1.execute("""create table Members (
#     id int auto_increment primary key,
#     name varchar(100) not null,
#     phone varchar(15) unique not null,
#     age int not null,
#     gender varchar(10) not null,
#     join_date date not null,
#     expire_date date not null,
#     status varchar(10) default 'Active'
# )""")

# cu1.execute("""create table Payments (
#     id int auto_increment primary key,
#     member_id int not null,
#     amount float not null,
#     payment_date date not null,
#     foreign key (member_id) references Members(id)
# )""")

# cu1.execute("""create table Attendance (
#     id int auto_increment primary key,
#     member_id int not null,
#     attendance_date date not null,
#     foreign key (member_id) references Members(id)
# )""")