#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the COMP7105 SQL practice database (SQLite) and a reproducible setup.sql.

Schema 1 (school application, mirrors the 2024/25 final exam Q5):
    prischools(pschoolID, Name, District)
    secschools(sschoolID, Name, District, Banding)
    students(StudentID, Name, pschoolID)
    applications(StudentID, sschoolID, Status)

Schema 2 (HR, mirrors L10/L11 lecture examples):
    Department(deptId, deptName)
    Employee(empId, empName, deptId, salary, phone, hireDate)
    Skill(skillId, skillName)
    EmployeeSkill(empId, skillId, skillLevel)
    Project(projectId, projectName, deptId, hours, startDate, endDate)
"""
import os, sqlite3, random

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "comp7105_practice.db")
SETUP = os.path.join(HERE, "setup.sql")

DDL = """
PRAGMA foreign_keys = ON;

CREATE TABLE prischools (
  pschoolID INT PRIMARY KEY,
  Name      VARCHAR(50) NOT NULL,
  District  VARCHAR(50)
);

CREATE TABLE secschools (
  sschoolID INT PRIMARY KEY,
  Name      VARCHAR(50) NOT NULL,
  District  VARCHAR(50),
  Banding   INT
);

CREATE TABLE students (
  StudentID VARCHAR(10) PRIMARY KEY,
  Name      VARCHAR(50) NOT NULL,
  pschoolID INT NOT NULL,
  CONSTRAINT studentPriFk FOREIGN KEY (pschoolID) REFERENCES prischools(pschoolID)
);

CREATE TABLE applications (
  StudentID VARCHAR(10) NOT NULL,
  sschoolID INT NOT NULL,
  Status    VARCHAR(20) NOT NULL,
  CONSTRAINT appPk PRIMARY KEY (StudentID, sschoolID),
  CONSTRAINT appStudentFk FOREIGN KEY (StudentID) REFERENCES students(StudentID) ON DELETE CASCADE,
  CONSTRAINT appSchoolFk  FOREIGN KEY (sschoolID) REFERENCES secschools(sschoolID) ON UPDATE CASCADE
);

CREATE TABLE Department (
  deptId   INT PRIMARY KEY,
  deptName VARCHAR(30) NOT NULL
);

CREATE TABLE Employee (
  empId    INT PRIMARY KEY,
  empName  VARCHAR(25) NOT NULL,
  deptId   INT,
  salary   DECIMAL(10,2),
  phone    VARCHAR(20),
  hireDate DATE,
  CONSTRAINT empDeptFk FOREIGN KEY (deptId) REFERENCES Department(deptId)
);

CREATE TABLE Skill (
  skillId   INT PRIMARY KEY,
  skillName VARCHAR(25) NOT NULL
);

CREATE TABLE EmployeeSkill (
  empId      INT NOT NULL,
  skillId    INT NOT NULL,
  skillLevel INT,
  CONSTRAINT empSkillPk PRIMARY KEY (empId, skillId),
  CONSTRAINT empFk  FOREIGN KEY (empId)  REFERENCES Employee(empId) ON DELETE CASCADE,
  CONSTRAINT skillFk FOREIGN KEY (skillId) REFERENCES Skill(skillId) ON UPDATE CASCADE
);

CREATE TABLE Project (
  projectId   INT PRIMARY KEY,
  projectName VARCHAR(40) NOT NULL,
  deptId      INT,
  hours       INT,
  startDate   DATE,
  endDate     DATE,
  CONSTRAINT projDeptFk FOREIGN KEY (deptId) REFERENCES Department(deptId)
);
"""

prischools = [
    (1, "ABC Primary School", "Kowloon Tong"),
    (2, "XYZ Primary School", "Tseung Kwan O"),
    (3, "QWE Primary School", "Tuen Mun"),
    (4, "HKL Primary School", "Sha Tin"),
    (5, "MNO Primary School", "Kowloon Tong"),
    (6, "PQR Primary School", "Tsuen Wan"),
]

secschools = [
    (1, "DEF Secondary School", "Kowloon Tong", 1),
    (2, "RST Secondary School", "Tseung Kwan O", 1),
    (3, "YUI Secondary School", "Tuen Mun", 2),
    (4, "HKB Secondary School", "Kowloon Tong", 1),
    (5, "KLT Secondary School", "Sha Tin", 2),
    (6, "TSW Secondary School", "Tsuen Wan", 3),
    (7, "WST Secondary School", "Kowloon Tong", 2),
    (8, "ISL Secondary School", "Sha Tin", 3),
]

# first four students are exactly the rows shown in the 2024/25 exam paper
fixed_students = [
    ("S00001", "Alice", 1),
    ("S00002", "Bob", 1),
    ("S00003", "Carol", 2),
    ("S00004", "Dave", 3),
]
extra_names = [
    "Erin", "Frank", "Grace", "Henry", "Irene", "Jack", "Karen", "Leo",
    "Mandy", "Nathan", "Olivia", "Peter", "Queenie", "Ryan", "Susan", "Tony",
    "Uma", "Victor", "Wendy", "Xavier", "Yoyo", "Zack", "Amy", "Ben",
    "Chloe", "Daisy", "Eric", "Fiona", "Gary", "Hazel", "Ivan", "Julia",
    "Kevin", "Lily", "Marco", "Nina",
]
random.seed(7105)
students = list(fixed_students)
pschool_cycle = [1, 1, 2, 3, 4, 5, 6, 1, 2, 4, 5, 3, 6, 1, 2, 5, 4, 3, 6, 1]
for i, nm in enumerate(extra_names):
    sid = "S%05d" % (i + 5)
    students.append((sid, nm, pschool_cycle[i % len(pschool_cycle)]))

# applications: the first rows reproduce the exam paper exactly
applications = [
    ("S00001", 1, "Accepted"),
    ("S00001", 2, "Rejected"),
    ("S00001", 4, "Accepted"),
    ("S00002", 1, "Accepted"),
    ("S00002", 2, "Accepted"),
    ("S00002", 3, "Rejected"),
    ("S00003", 3, "Accepted"),
    ("S00003", 5, "Pending"),
    # S00004 Dave applies nowhere on purpose (no-offer student)
]

# three students collect all three Band 1 offers -> "at least three Band 1 offers"
for sid in ("S00005", "S00009", "S00013"):
    for sc in (1, 2, 4):
        applications.append((sid, sc, "Accepted"))

# a few students get exactly two Band 1 offers
for sid in ("S00006", "S00010"):
    for sc in (1, 2):
        applications.append((sid, sc, "Accepted"))
    applications.append((sid, 5, "Accepted"))

# the rest: random but deterministic applications
band1 = [1, 2, 4]
others = [3, 5, 6, 7, 8]
for sid, nm, ps in students:
    if sid in ("S00001", "S00002", "S00003", "S00004", "S00005", "S00006",
               "S00009", "S00010", "S00013"):
        continue
    if sid in ("S00007", "S00008", "S00011", "S00012"):
        continue  # students with no application at all
    n = random.choice([2, 3, 3, 4])
    pool = band1 + others
    picks = random.sample(pool, n)
    for sc in picks:
        status = random.choices(["Accepted", "Rejected", "Pending"], weights=[5, 3, 2])[0]
        applications.append((sid, sc, status))

departments = [
    (1, "Research"),
    (2, "Customer Service"),
    (3, "Marketing"),
    (4, "Human Resource"),
    (5, "Account Service"),
    (6, "Legal"),          # no employee on purpose
]

employees = [
    (1, "Dan", 5, 20000, "34111001", "2019-03-01"),
    (2, "Raj", 2, 50000, "34111002", "2018-07-15"),
    (3, "Sheldon", 5, 110000, "34111003", "2017-01-09"),
    (4, "Penny", 3, 90000, "34111004", "2020-05-20"),
    (5, "Bernad", 5, 120000, "34111005", "2016-11-02"),
    (6, "Amy", 1, 65000, "34111006", "2021-02-14"),
    (7, "Howard", 1, 72000, "34111007", "2019-09-30"),
    (8, "Leonard", 2, 45000, "34111008", "2022-04-01"),
    (9, "Rajesh", 2, 38000, "34111009", "2023-01-16"),
    (10, "Bernadette", 3, 52000, "34111010", "2020-08-24"),
    (11, "Stuart", 4, 33000, "34111011", "2021-12-06"),
    (12, "Emily", 4, 41000, "34111012", "2022-06-18"),
    (13, "Arthur", 3, 15000, "34111013", "2024-02-01"),
    (14, "Daisy", 1, 58000, "34111014", "2018-10-11"),
    (15, "Oscar", 2, 62000, "34111015", "2017-05-05"),
    (16, "Kelly", 5, 48000, "34111016", "2023-07-07"),
    (17, "Marcus", 3, 88000, "34111017", "2015-03-19"),
    (18, "Nora", 1, 95000, "34111018", "2016-09-01"),
]

skills = [
    (101, "C"),
    (102, "Java"),
    (103, "Python"),
    (104, "SQL"),
    (105, "R"),
    (106, "Tableau"),
]

employee_skills = [
    (1, 101, 5), (1, 102, 3),
    (2, 101, 4), (2, 103, 5),
    (3, 102, 3), (3, 102, 5),   # placeholder, de-duplicated below
    (4, 103, 4), (4, 104, 5), (4, 106, 3),
    (5, 104, 5), (5, 105, 4),
    (6, 103, 3), (6, 104, 4),
    (7, 104, 5), (7, 106, 5),
    (8, 102, 2),
    (9, 101, 3), (9, 103, 2),
    (10, 105, 4), (10, 106, 4),
    (11, 104, 1),
    (12, 103, 3), (12, 104, 3),
    (13, 101, 1),
    (14, 103, 5), (14, 105, 5),
    (15, 102, 4), (15, 104, 4),
    (16, 104, 2), (16, 106, 1),
    (17, 105, 5),
    (18, 103, 5), (18, 104, 5), (18, 105, 5), (18, 106, 4),
]
seen = set()
emp_skill_rows = []
for r in employee_skills:
    if (r[0], r[1]) in seen:
        continue
    seen.add((r[0], r[1]))
    emp_skill_rows.append(r)

projects = [
    (1, "Data Warehouse", 1, 120, "2024-01-05", "2024-06-30"),
    (2, "CRM Upgrade", 2, 80, "2024-02-01", "2024-05-15"),
    (3, "Brand Refresh", 3, 45, "2024-03-10", "2024-04-30"),
    (4, "Hiring Portal", 4, 60, "2024-01-20", "2024-09-01"),
    (5, "Annual Audit", 5, 200, "2024-04-01", "2024-12-31"),
    (6, "Chatbot Pilot", 1, 35, "2024-05-02", "2024-07-31"),
    (7, "Compliance Review", 6, 90, "2024-06-01", "2024-10-31"),
    (8, "Loyalty App", 3, 150, "2023-09-01", "2024-03-31"),
]


def q(v):
    if v is None:
        return "NULL"
    if isinstance(v, str):
        return "'" + v.replace("'", "''") + "'"
    return str(v)


def insert_stmt(table, cols, rows):
    out = []
    for r in rows:
        out.append("INSERT INTO %s (%s) VALUES (%s);" % (table, ", ".join(cols), ", ".join(q(v) for v in r)))
    return "\n".join(out)


def main():
    if os.path.exists(DB):
        os.remove(DB)
    con = sqlite3.connect(DB)
    con.executescript(DDL)
    con.execute("PRAGMA foreign_keys = ON")

    data = [
        ("prischools", ["pschoolID", "Name", "District"], prischools),
        ("secschools", ["sschoolID", "Name", "District", "Banding"], secschools),
        ("students", ["StudentID", "Name", "pschoolID"], students),
        ("applications", ["StudentID", "sschoolID", "Status"], applications),
        ("Department", ["deptId", "deptName"], departments),
        ("Employee", ["empId", "empName", "deptId", "salary", "phone", "hireDate"], employees),
        ("Skill", ["skillId", "skillName"], skills),
        ("EmployeeSkill", ["empId", "skillId", "skillLevel"], emp_skill_rows),
        ("Project", ["projectId", "projectName", "deptId", "hours", "startDate", "endDate"], projects),
    ]
    sql_parts = ["-- COMP7105 SQL practice database (SQLite). Rebuild: sqlite3 comp7105_practice.db < setup.sql",
                 DDL.strip()]
    for table, cols, rows in data:
        con.executemany("INSERT INTO %s (%s) VALUES (%s)" % (table, ", ".join(cols), ", ".join("?" * len(cols))), rows)
        sql_parts.append("-- %s (%d rows)" % (table, len(rows)))
        sql_parts.append(insert_stmt(table, cols, rows))
    con.commit()

    with open(SETUP, "w", encoding="utf-8") as f:
        f.write("\n\n".join(sql_parts) + "\n")

    cur = con.cursor()
    for table, cols, rows in data:
        cur.execute("SELECT COUNT(*) FROM %s" % table)
        print("%-14s %d rows" % (table, cur.fetchone()[0]))
    con.close()
    print("db   ->", DB)
    print("sql  ->", SETUP)


if __name__ == "__main__":
    main()
