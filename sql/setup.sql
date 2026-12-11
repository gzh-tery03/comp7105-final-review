-- COMP7105 SQL practice database (SQLite). Rebuild: sqlite3 comp7105_practice.db < setup.sql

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

-- prischools (6 rows)

INSERT INTO prischools (pschoolID, Name, District) VALUES (1, 'ABC Primary School', 'Kowloon Tong');
INSERT INTO prischools (pschoolID, Name, District) VALUES (2, 'XYZ Primary School', 'Tseung Kwan O');
INSERT INTO prischools (pschoolID, Name, District) VALUES (3, 'QWE Primary School', 'Tuen Mun');
INSERT INTO prischools (pschoolID, Name, District) VALUES (4, 'HKL Primary School', 'Sha Tin');
INSERT INTO prischools (pschoolID, Name, District) VALUES (5, 'MNO Primary School', 'Kowloon Tong');
INSERT INTO prischools (pschoolID, Name, District) VALUES (6, 'PQR Primary School', 'Tsuen Wan');

-- secschools (8 rows)

INSERT INTO secschools (sschoolID, Name, District, Banding) VALUES (1, 'DEF Secondary School', 'Kowloon Tong', 1);
INSERT INTO secschools (sschoolID, Name, District, Banding) VALUES (2, 'RST Secondary School', 'Tseung Kwan O', 1);
INSERT INTO secschools (sschoolID, Name, District, Banding) VALUES (3, 'YUI Secondary School', 'Tuen Mun', 2);
INSERT INTO secschools (sschoolID, Name, District, Banding) VALUES (4, 'HKB Secondary School', 'Kowloon Tong', 1);
INSERT INTO secschools (sschoolID, Name, District, Banding) VALUES (5, 'KLT Secondary School', 'Sha Tin', 2);
INSERT INTO secschools (sschoolID, Name, District, Banding) VALUES (6, 'TSW Secondary School', 'Tsuen Wan', 3);
INSERT INTO secschools (sschoolID, Name, District, Banding) VALUES (7, 'WST Secondary School', 'Kowloon Tong', 2);
INSERT INTO secschools (sschoolID, Name, District, Banding) VALUES (8, 'ISL Secondary School', 'Sha Tin', 3);

-- students (40 rows)

INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00001', 'Alice', 1);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00002', 'Bob', 1);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00003', 'Carol', 2);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00004', 'Dave', 3);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00005', 'Erin', 1);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00006', 'Frank', 1);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00007', 'Grace', 2);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00008', 'Henry', 3);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00009', 'Irene', 4);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00010', 'Jack', 5);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00011', 'Karen', 6);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00012', 'Leo', 1);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00013', 'Mandy', 2);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00014', 'Nathan', 4);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00015', 'Olivia', 5);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00016', 'Peter', 3);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00017', 'Queenie', 6);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00018', 'Ryan', 1);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00019', 'Susan', 2);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00020', 'Tony', 5);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00021', 'Uma', 4);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00022', 'Victor', 3);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00023', 'Wendy', 6);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00024', 'Xavier', 1);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00025', 'Yoyo', 1);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00026', 'Zack', 1);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00027', 'Amy', 2);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00028', 'Ben', 3);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00029', 'Chloe', 4);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00030', 'Daisy', 5);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00031', 'Eric', 6);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00032', 'Fiona', 1);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00033', 'Gary', 2);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00034', 'Hazel', 4);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00035', 'Ivan', 5);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00036', 'Julia', 3);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00037', 'Kevin', 6);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00038', 'Lily', 1);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00039', 'Marco', 2);
INSERT INTO students (StudentID, Name, pschoolID) VALUES ('S00040', 'Nina', 5);

-- applications (103 rows)

INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00001', 1, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00001', 2, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00001', 4, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00002', 1, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00002', 2, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00002', 3, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00003', 3, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00003', 5, 'Pending');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00005', 1, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00005', 2, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00005', 4, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00009', 1, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00009', 2, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00009', 4, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00013', 1, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00013', 2, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00013', 4, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00006', 1, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00006', 2, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00006', 5, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00010', 1, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00010', 2, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00010', 5, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00014', 4, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00014', 8, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00014', 6, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00014', 3, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00015', 3, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00015', 8, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00015', 1, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00016', 1, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00016', 8, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00016', 4, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00017', 8, 'Pending');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00017', 2, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00017', 4, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00017', 6, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00018', 6, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00018', 2, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00018', 1, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00018', 7, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00019', 8, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00019', 6, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00019', 7, 'Pending');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00020', 7, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00020', 3, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00020', 6, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00020', 5, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00021', 6, 'Pending');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00021', 5, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00022', 4, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00022', 7, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00023', 6, 'Pending');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00023', 3, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00023', 2, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00024', 1, 'Pending');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00024', 8, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00024', 2, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00025', 3, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00025', 8, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00025', 7, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00026', 8, 'Pending');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00026', 7, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00027', 8, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00027', 7, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00028', 4, 'Pending');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00028', 1, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00029', 1, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00029', 2, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00030', 7, 'Pending');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00030', 2, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00030', 3, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00031', 4, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00031', 8, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00031', 2, 'Pending');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00031', 1, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00032', 2, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00032', 4, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00033', 1, 'Pending');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00033', 8, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00033', 4, 'Pending');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00033', 7, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00034', 5, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00034', 1, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00034', 2, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00035', 2, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00035', 7, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00035', 4, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00035', 1, 'Pending');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00036', 4, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00036', 8, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00037', 5, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00037', 8, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00037', 7, 'Rejected');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00037', 1, 'Pending');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00038', 8, 'Pending');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00038', 6, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00038', 3, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00039', 1, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00039', 2, 'Pending');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00040', 5, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00040', 1, 'Accepted');
INSERT INTO applications (StudentID, sschoolID, Status) VALUES ('S00040', 2, 'Rejected');

-- Department (6 rows)

INSERT INTO Department (deptId, deptName) VALUES (1, 'Research');
INSERT INTO Department (deptId, deptName) VALUES (2, 'Customer Service');
INSERT INTO Department (deptId, deptName) VALUES (3, 'Marketing');
INSERT INTO Department (deptId, deptName) VALUES (4, 'Human Resource');
INSERT INTO Department (deptId, deptName) VALUES (5, 'Account Service');
INSERT INTO Department (deptId, deptName) VALUES (6, 'Legal');

-- Employee (18 rows)

INSERT INTO Employee (empId, empName, deptId, salary, phone, hireDate) VALUES (1, 'Dan', 5, 20000, '34111001', '2019-03-01');
INSERT INTO Employee (empId, empName, deptId, salary, phone, hireDate) VALUES (2, 'Raj', 2, 50000, '34111002', '2018-07-15');
INSERT INTO Employee (empId, empName, deptId, salary, phone, hireDate) VALUES (3, 'Sheldon', 5, 110000, '34111003', '2017-01-09');
INSERT INTO Employee (empId, empName, deptId, salary, phone, hireDate) VALUES (4, 'Penny', 3, 90000, '34111004', '2020-05-20');
INSERT INTO Employee (empId, empName, deptId, salary, phone, hireDate) VALUES (5, 'Bernad', 5, 120000, '34111005', '2016-11-02');
INSERT INTO Employee (empId, empName, deptId, salary, phone, hireDate) VALUES (6, 'Amy', 1, 65000, '34111006', '2021-02-14');
INSERT INTO Employee (empId, empName, deptId, salary, phone, hireDate) VALUES (7, 'Howard', 1, 72000, '34111007', '2019-09-30');
INSERT INTO Employee (empId, empName, deptId, salary, phone, hireDate) VALUES (8, 'Leonard', 2, 45000, '34111008', '2022-04-01');
INSERT INTO Employee (empId, empName, deptId, salary, phone, hireDate) VALUES (9, 'Rajesh', 2, 38000, '34111009', '2023-01-16');
INSERT INTO Employee (empId, empName, deptId, salary, phone, hireDate) VALUES (10, 'Bernadette', 3, 52000, '34111010', '2020-08-24');
INSERT INTO Employee (empId, empName, deptId, salary, phone, hireDate) VALUES (11, 'Stuart', 4, 33000, '34111011', '2021-12-06');
INSERT INTO Employee (empId, empName, deptId, salary, phone, hireDate) VALUES (12, 'Emily', 4, 41000, '34111012', '2022-06-18');
INSERT INTO Employee (empId, empName, deptId, salary, phone, hireDate) VALUES (13, 'Arthur', 3, 15000, '34111013', '2024-02-01');
INSERT INTO Employee (empId, empName, deptId, salary, phone, hireDate) VALUES (14, 'Daisy', 1, 58000, '34111014', '2018-10-11');
INSERT INTO Employee (empId, empName, deptId, salary, phone, hireDate) VALUES (15, 'Oscar', 2, 62000, '34111015', '2017-05-05');
INSERT INTO Employee (empId, empName, deptId, salary, phone, hireDate) VALUES (16, 'Kelly', 5, 48000, '34111016', '2023-07-07');
INSERT INTO Employee (empId, empName, deptId, salary, phone, hireDate) VALUES (17, 'Marcus', 3, 88000, '34111017', '2015-03-19');
INSERT INTO Employee (empId, empName, deptId, salary, phone, hireDate) VALUES (18, 'Nora', 1, 95000, '34111018', '2016-09-01');

-- Skill (6 rows)

INSERT INTO Skill (skillId, skillName) VALUES (101, 'C');
INSERT INTO Skill (skillId, skillName) VALUES (102, 'Java');
INSERT INTO Skill (skillId, skillName) VALUES (103, 'Python');
INSERT INTO Skill (skillId, skillName) VALUES (104, 'SQL');
INSERT INTO Skill (skillId, skillName) VALUES (105, 'R');
INSERT INTO Skill (skillId, skillName) VALUES (106, 'Tableau');

-- EmployeeSkill (34 rows)

INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (1, 101, 5);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (1, 102, 3);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (2, 101, 4);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (2, 103, 5);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (3, 102, 3);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (4, 103, 4);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (4, 104, 5);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (4, 106, 3);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (5, 104, 5);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (5, 105, 4);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (6, 103, 3);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (6, 104, 4);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (7, 104, 5);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (7, 106, 5);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (8, 102, 2);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (9, 101, 3);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (9, 103, 2);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (10, 105, 4);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (10, 106, 4);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (11, 104, 1);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (12, 103, 3);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (12, 104, 3);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (13, 101, 1);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (14, 103, 5);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (14, 105, 5);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (15, 102, 4);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (15, 104, 4);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (16, 104, 2);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (16, 106, 1);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (17, 105, 5);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (18, 103, 5);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (18, 104, 5);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (18, 105, 5);
INSERT INTO EmployeeSkill (empId, skillId, skillLevel) VALUES (18, 106, 4);

-- Project (8 rows)

INSERT INTO Project (projectId, projectName, deptId, hours, startDate, endDate) VALUES (1, 'Data Warehouse', 1, 120, '2024-01-05', '2024-06-30');
INSERT INTO Project (projectId, projectName, deptId, hours, startDate, endDate) VALUES (2, 'CRM Upgrade', 2, 80, '2024-02-01', '2024-05-15');
INSERT INTO Project (projectId, projectName, deptId, hours, startDate, endDate) VALUES (3, 'Brand Refresh', 3, 45, '2024-03-10', '2024-04-30');
INSERT INTO Project (projectId, projectName, deptId, hours, startDate, endDate) VALUES (4, 'Hiring Portal', 4, 60, '2024-01-20', '2024-09-01');
INSERT INTO Project (projectId, projectName, deptId, hours, startDate, endDate) VALUES (5, 'Annual Audit', 5, 200, '2024-04-01', '2024-12-31');
INSERT INTO Project (projectId, projectName, deptId, hours, startDate, endDate) VALUES (6, 'Chatbot Pilot', 1, 35, '2024-05-02', '2024-07-31');
INSERT INTO Project (projectId, projectName, deptId, hours, startDate, endDate) VALUES (7, 'Compliance Review', 6, 90, '2024-06-01', '2024-10-31');
INSERT INTO Project (projectId, projectName, deptId, hours, startDate, endDate) VALUES (8, 'Loyalty App', 3, 150, '2023-09-01', '2024-03-31');
