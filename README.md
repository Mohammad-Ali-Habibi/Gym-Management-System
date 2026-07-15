# 🏋️ Gym Management System

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![MySQL](https://img.shields.io/badge/MySQL-Database-orange?logo=mysql)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)
![Version](https://img.shields.io/badge/Version-v1.0-purple)

A professional Gym Management System built with Python and MySQL. Designed to manage gym members, payments, and attendance in a real-world environment.

---

## 🗄️ Database Design

### `Members`
| Column | Type | Description |
|---|---|---|
| id | INT (PK, Auto) | Unique member ID |
| name | VARCHAR(100) | Member full name |
| phone | VARCHAR(15) UNIQUE | Member phone number |
| age | INT | Member age |
| gender | VARCHAR(10) | M / W |
| join_date | DATE | Registration date |
| expire_date | DATE | Membership expiry date |
| status | VARCHAR(10) | Active / Expired |

### `Payments`
| Column | Type | Description |
|---|---|---|
| id | INT (PK, Auto) | Unique payment ID |
| member_id | INT (FK) | Reference to Members |
| amount | FLOAT | Payment amount |
| payment_date | DATE | Date of payment |

### `Attendance`
| Column | Type | Description |
|---|---|---|
| id | INT (PK, Auto) | Unique record ID |
| member_id | INT (FK) | Reference to Members |
| attendance_date | DATE | Date of check-in |

---

## 🔗 Relationships

```
Members (1) ──────< Payments (∞)
Members (1) ──────< Attendance (∞)
```

---

## ⚙️ Features

### v1.0
**👑 Owner Panel**
- ✅ Add new member
- ✅ Delete member
- ✅ Update member info
- ✅ Search member by phone
- ✅ Show all members
- ✅ Check membership expiry
- ✅ Register payment + receipt
- ✅ Show all payments
- ✅ Renew membership
- ✅ Member check-in
- ✅ Show attendance records
- ✅ Active members report
- ✅ Expired members report
- ✅ Total income report
- ✅ Today's income report
- ✅ Today's check-ins report

**👤 Member Panel**
- ✅ Check-in
- ✅ View personal info

---

## 📁 Project Structure

```
Gym_Management/
│
├── main.py          # Entry point
├── database.py      # Database connection
├── members.py       # Member management
├── payments.py      # Payment management
├── attendance.py    # Attendance tracking
├── report.py        # Reports
│
├── sql/
│   └── gym.sql      # Database schema
│
├── README.md
└── requirements.txt
```

---

## 🚀 Getting Started

### Requirements
- Python 3.x
- MySQL Server
- `mysql-connector-python`
- `python-dateutil`

### Install dependencies

```bash
pip install -r requirements.txt
```

### Setup Database

```bash
mysql -u root -p < sql/gym.sql
```

### Run

```bash
python main.py
```

---

## 📋 Menu Overview

### 👑 Owner
```
Password protected access
Full control over members, payments, attendance and reports
```

### 👤 Member
```
Check-in and view personal information
```

---

## 🚧 Future Updates (v1.1)
- Top member report
- Members expiring in 3 days alert
- Search by phone number in reports

## 🚧 Future Updates (v2.0)
- Trainers management
- Training programs
- Monthly fee system
- Income chart (Tkinter GUI)

---

## 📦 Version

Current Version: **v1.0**

---

## 📄 License

This project is built for real-world use and educational purposes.

---

## 👨‍💻 Author

Mohammad Ali Habibi
