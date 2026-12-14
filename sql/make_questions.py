#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""COMP7105 SQL practice question bank.

Run:  python3 make_questions.py
It executes every reference solution against comp7105_practice.db and writes
questions.json (with the verified result of each solution) so the study guide can
show the expected output.
"""
import json, os, sqlite3

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "comp7105_practice.db")
OUT = os.path.join(HERE, "questions.json")

Q = []


def add(**kw):
    Q.append(kw)


# ---------------------------------------------------------------- SQL-1 基础
add(
    id="SQL1-Q01", unit="SQL-1", level=1, role="foundation", kind="recognition",
    topic="CREATE TABLE / PRIMARY KEY",
    marks=2,
    prompt_en="Write a SQL statement to create the table prischools. The attributes are pschoolID (integer, primary key), Name (string up to 50 characters, cannot be empty) and District (string up to 50 characters).",
    hint_zh="写 CREATE TABLE 时把主键、NOT NULL、数据类型都写全；主键可以写成列级 PRIMARY KEY，也可以用 CONSTRAINT 命名。",
    sql="""CREATE TABLE prischools (
  pschoolID INT PRIMARY KEY,
  Name      VARCHAR(50) NOT NULL,
  District  VARCHAR(50)
);""",
    pitfalls_zh="漏写 PRIMARY KEY；把 Name 写成 CHAR(50)（固定长度，会补空格）；忘记 NOT NULL。",
    ddl=True,
    verify=[{"db": "empty", "sql": "CREATE TABLE prischools (\n  pschoolID INT PRIMARY KEY,\n  Name      VARCHAR(50) NOT NULL,\n  District  VARCHAR(50)\n);"}],
)

add(
    id="SQL1-Q02", unit="SQL-1", level=1, role="foundation", kind="application",
    topic="INSERT INTO",
    marks=2,
    prompt_en="Write a SQL statement to insert a row of data (4, 'HKB Secondary School', 'Kowloon Tong', 1) into the table secschools.",
    hint_zh="字符串必须用单引号；列名顺序可以自己定，但要和 VALUES 里的值一一对应。",
    sql="""INSERT INTO secschools (sschoolID, Name, District, Banding)
VALUES (4, 'HKB Secondary School', 'Kowloon Tong', 1);""",
    pitfalls_zh="用双引号包字符串（SQL 标准里双引号是标识符）；把数字也加引号；列名和值的个数对不上。",
    ddl=True,
    verify=[{"db": "setup", "prep": ["DELETE FROM applications WHERE sschoolID = 4;", "DELETE FROM secschools WHERE sschoolID = 4;"],
             "sql": "INSERT INTO secschools (sschoolID, Name, District, Banding)\nVALUES (4, 'HKB Secondary School', 'Kowloon Tong', 1);"}],
)

add(
    id="SQL1-Q03", unit="SQL-1", level=1, role="foundation", kind="application",
    topic="SELECT / WHERE / ORDER BY",
    marks=2,
    prompt_en="List the StudentID and Name of all students who study in primary school 1, sorted by their name in ascending order.",
    hint_zh="筛选条件写在 WHERE，排序写在 ORDER BY（默认升序 ASC）。",
    sql="""SELECT StudentID, Name
FROM students
WHERE pschoolID = 1
ORDER BY Name;""",
    pitfalls_zh="把 WHERE 写成 HAVING；ORDER BY 后面写错列名。",
)

add(
    id="SQL1-Q04", unit="SQL-1", level=1, role="foundation", kind="recognition",
    topic="DISTINCT",
    marks=2,
    prompt_en="List all the districts that have at least one secondary school. Each district should appear only once.",
    hint_zh="重复值用 DISTINCT 去掉；注意 DISTINCT 作用于整行，不是单个列。",
    sql="""SELECT DISTINCT District
FROM secschools;""",
    pitfalls_zh="写成 SELECT District, DISTINCT ...（语法错误）；以为 DISTINCT 只对第一列生效。",
)

add(
    id="SQL1-Q05", unit="SQL-1", level=2, role="foundation", kind="application",
    topic="LIKE / wildcard",
    marks=2,
    prompt_en="List the empId and empName of the employees whose name starts with 'D' and whose phone number ends with '001'.",
    hint_zh="% 匹配任意多个字符，_ 匹配恰好一个字符；两个条件用 AND 连接。",
    sql="""SELECT empId, empName
FROM Employee
WHERE empName LIKE 'D%' AND phone LIKE '%001';""",
    pitfalls_zh="把 % 和 _ 用反；写成 LIKE '%D'（那是「以 D 结尾」）。",
)

add(
    id="SQL1-Q06", unit="SQL-1", level=2, role="foundation", kind="application",
    topic="BETWEEN / IN / NOT",
    marks=2,
    prompt_en="List the empName and salary of the employees whose salary is between 40000 and 90000 (inclusive) and who do NOT work in department 1 or 2.",
    hint_zh="BETWEEN 含两端；排除多个值用 NOT IN (1, 2)。",
    sql="""SELECT empName, salary
FROM Employee
WHERE salary BETWEEN 40000 AND 90000
  AND deptId NOT IN (1, 2);""",
    pitfalls_zh="以为 BETWEEN 不含边界；把 NOT IN 写成 IN；用 <> 1 AND <> 2（写法没错但容易漏）。",
)

add(
    id="SQL1-Q07", unit="SQL-1", level=2, role="variant", kind="application",
    topic="ORDER BY / LIMIT",
    marks=2,
    prompt_en="List the three highest paid employees. Show only their name and salary, with the highest salary first.",
    hint_zh="先 ORDER BY salary DESC，再用 LIMIT 取前三行。注意课件提醒：部分 SQL 服务器不支持 LIMIT。",
    sql="""SELECT empName, salary
FROM Employee
ORDER BY salary DESC
LIMIT 3;""",
    pitfalls_zh="忘记 DESC（默认升序，取到的是最低的三位）；先 LIMIT 再 ORDER BY。",
)

add(
    id="SQL1-Q08", unit="SQL-1", level=2, role="variant", kind="application",
    topic="AS (alias) / 表达式",
    marks=2,
    prompt_en="For every secondary school, list its name and its banding, and label the two columns as \"Secondary School\" and \"Banding\". Sort the result by banding and then by school name.",
    hint_zh="列别名用 AS；别名含空格时要加引号（标准 SQL 用双引号）。",
    sql="""SELECT Name AS "Secondary School", Banding
FROM secschools
ORDER BY Banding, Name;""",
    pitfalls_zh="别名带空格却不加引号；ORDER BY 只能写一个排序键（题目要求两个）。",
)

# ---------------------------------------------------------------- SQL-2 聚合
add(
    id="SQL2-Q01", unit="SQL-2", level=1, role="foundation", kind="recognition",
    topic="COUNT / 聚合函数",
    marks=2,
    prompt_en="How many applications have the status 'Accepted'?",
    hint_zh="COUNT(*) 数的是满足 WHERE 的行数；COUNT(列名) 会忽略该列为 NULL 的行。",
    sql="""SELECT COUNT(*) AS "Number of Accepted Applications"
FROM applications
WHERE Status = 'Accepted';""",
    pitfalls_zh="忘记 WHERE，把所有申请都数进去；写成 COUNT(Status) 却在心里以为是行数（本题结果相同，但概念要清楚）。",
)

add(
    id="SQL2-Q02", unit="SQL-2", level=2, role="foundation", kind="application",
    topic="MIN / MAX / AVG / SUM",
    marks=3,
    prompt_en="Find the minimum, maximum and average salary of all employees. Label the three columns minimumSalary, maximumSalary and averageSalary.",
    hint_zh="聚合函数可以直接并列写在 SELECT 里；它们都作用在 WHERE 过滤之后的数据上。",
    sql="""SELECT MIN(salary) AS minimumSalary,
       MAX(salary) AS maximumSalary,
       AVG(salary) AS averageSalary
FROM Employee;""",
    pitfalls_zh="把 MIN/MAX 写成 GROUP BY 才能用；给聚合函数加 WHERE 条件时误写成 WHERE AVG(salary) > 10000（聚合值不能出现在 WHERE）。",
)

add(
    id="SQL2-Q03", unit="SQL-2", level=3, role="mother", kind="canonical",
    topic="GROUP BY 母题",
    marks=5,
    prompt_en="List the name of every primary school and the number of students studying in it. The list should be sorted by the number of students in descending order. The columns should be named as \"Primary School\" and \"Number of Students\".",
    hint_zh="母题骨架：连接 → WHERE 过滤原始行 → GROUP BY 分组 → SELECT 里放分组列和聚合 → ORDER BY 排序。分组列必须出现在 GROUP BY 里。",
    sql="""SELECT p.Name AS "Primary School",
       COUNT(s.StudentID) AS "Number of Students"
FROM prischools p JOIN students s ON p.pschoolID = s.pschoolID
GROUP BY p.Name
ORDER BY COUNT(s.StudentID) DESC;""",
    pitfalls_zh="SELECT 里出现没有 GROUP BY 的普通列；用 COUNT(*) 时把没有学生的学校也算进去（内连接已排除）；ORDER BY 忘记 DESC。",
)

add(
    id="SQL2-Q04", unit="SQL-2", level=3, role="variant", kind="variation",
    topic="WHERE vs HAVING",
    marks=5,
    prompt_en="(a) List the deptId of the departments that have more than 3 employees. (b) List the deptId and the number of employees of each department, counting only the employees whose salary is higher than 50000.",
    hint_zh="判断口诀：条件里出现聚合值（COUNT/SUM/AVG）→ HAVING；条件只涉及原始列 → WHERE。两者可以同时出现。",
    sql="""-- (a)
SELECT deptId
FROM Employee
GROUP BY deptId
HAVING COUNT(*) > 3;

-- (b)
SELECT deptId, COUNT(*) AS "Number of High Paid Employees"
FROM Employee
WHERE salary > 50000
GROUP BY deptId;""",
    pitfalls_zh="(a) 写成 WHERE COUNT(*) > 3（语法错误）；(b) 把 salary > 50000 放进 HAVING（能跑但概念错，而且 HAVING 里不能用未分组的列）。",
)

add(
    id="SQL2-Q05", unit="SQL-2", level=4, role="variant", kind="error_diagnosis",
    topic="错误诊断：WHERE 中使用聚合函数",
    marks=3,
    prompt_en="A student writes the following query to find the departments with more than 3 employees, but it fails. Explain why it fails and write the correct statement.\n\nSELECT deptId, COUNT(*)\nFROM Employee\nWHERE COUNT(*) > 3\nGROUP BY deptId;",
    hint_zh="SQL 的执行顺序是 FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY。WHERE 发生在分组之前，那时还没有聚合值。",
    sql="""-- 正确写法
SELECT deptId, COUNT(*) AS numberOfEmployees
FROM Employee
GROUP BY deptId
HAVING COUNT(*) > 3;""",
    pitfalls_zh="只说「语法错误」而不解释执行顺序；把 HAVING 写在 GROUP BY 前面。",
)

add(
    id="SQL2-Q06", unit="SQL-2", level=3, role="variant", kind="application",
    topic="GROUP BY 多个列",
    marks=4,
    prompt_en="For each secondary school, count how many applications it received in each status. Show the school name, the status and the count. Sort by school name and then by status.",
    hint_zh="GROUP BY 可以写多个列，SELECT 里的非聚合列必须都在 GROUP BY 中。",
    sql="""SELECT c.Name, a.Status, COUNT(*) AS "Number of Applications"
FROM applications a JOIN secschools c ON a.sschoolID = c.sschoolID
GROUP BY c.Name, a.Status
ORDER BY c.Name, a.Status;""",
    pitfalls_zh="只 GROUP BY c.Name 却 SELECT a.Status；把 COUNT 写成 COUNT(DISTINCT ...)。",
)

# ---------------------------------------------------------------- SQL-3 连接
add(
    id="SQL3-Q01", unit="SQL-3", level=1, role="foundation", kind="recognition",
    topic="INNER JOIN 基础",
    marks=3,
    prompt_en="List the name of every student together with the name of the primary school he/she studies in.",
    hint_zh="连接条件写在 ON 里：students.pschoolID = prischools.pschoolID。表别名可以大幅缩短写法。",
    sql="""SELECT s.Name AS "Student", p.Name AS "Primary School"
FROM students s JOIN prischools p ON s.pschoolID = p.pschoolID;""",
    pitfalls_zh="把连接条件写进 WHERE（能跑，但多表时容易和筛选条件混在一起）；忘了写 ON 导致笛卡尔积。",
)

add(
    id="SQL3-Q02", unit="SQL-3", level=3, role="mother", kind="canonical",
    topic="连接 + 筛选 + 排序（往年真题 c）",
    marks=3,
    prompt_en="Write a SQL statement to list the name of secondary schools and their banding that accept the student Alice (StudentID = 'S00001'), sorted by their banding and school name.",
    hint_zh="这是往年卷 Q5(c) 的原题骨架：applications 连 secschools，用 WHERE 同时限定学生和 Status = 'Accepted'。",
    sql="""SELECT secschools.Name, secschools.Banding
FROM applications JOIN secschools
  ON applications.sschoolID = secschools.sschoolID
WHERE applications.StudentID = 'S00001'
  AND applications.Status = 'Accepted'
ORDER BY secschools.Banding, secschools.Name;""",
    pitfalls_zh="忘记 Status = 'Accepted'（把被拒的学校也列出来）；ORDER BY 只写一个键。",
)

add(
    id="SQL3-Q03", unit="SQL-3", level=3, role="mother", kind="canonical",
    topic="连接 + 子查询 + 分组计数（往年真题 d）",
    marks=5,
    prompt_en="Write a SQL statement to list all secondary schools that accept students from ABC Primary School (pschoolID = 1) and the number of students accepted by each school. The list should be sorted by the number of students accepted in descending order. The columns should be named as \"Secondary School\" and \"Number of Students\".",
    hint_zh="往年卷 Q5(d) 原题骨架。先用子查询找出 pschoolID = 1 的学生，再连接 secschools 统计；注意要加 Status = 'Accepted'。",
    sql="""SELECT secschools.Name AS "Secondary School",
       COUNT(applications.StudentID) AS "Number of Students"
FROM applications JOIN secschools
  ON applications.sschoolID = secschools.sschoolID
WHERE applications.StudentID IN
      (SELECT StudentID FROM students WHERE pschoolID = 1)
  AND applications.Status = 'Accepted'
GROUP BY secschools.Name
ORDER BY COUNT(applications.StudentID) DESC;""",
    pitfalls_zh="漏掉 Status 过滤；GROUP BY 写成 GROUP BY applications.sschoolID 却在 SELECT 里放 Name；ORDER BY 忘记 DESC。",
)

add(
    id="SQL3-Q04", unit="SQL-3", level=4, role="variant", kind="variation",
    topic="LEFT OUTER JOIN（找「没有」的行）",
    marks=5,
    prompt_en="List the name of every student who did not apply to any secondary school.",
    hint_zh="「没有对应记录」必须用 LEFT JOIN + IS NULL。用 INNER JOIN 永远查不到这些学生。",
    sql="""SELECT s.StudentID, s.Name
FROM students s LEFT JOIN applications a ON s.StudentID = a.StudentID
WHERE a.StudentID IS NULL;""",
    pitfalls_zh="用 INNER JOIN；把 IS NULL 写成 = NULL（永远为假）；把 WHERE 条件写在 ON 里导致 LEFT JOIN 退化成 INNER JOIN。",
)

add(
    id="SQL3-Q05", unit="SQL-3", level=4, role="variant", kind="variation",
    topic="LEFT JOIN + 聚合（计数含 0）",
    marks=5,
    prompt_en="For every student, list the student name and the number of applications he/she submitted. Students who submitted no application must still appear, with a count of 0.",
    hint_zh="LEFT JOIN 保留左表所有行；计数要写 COUNT(a.sschoolID) 而不是 COUNT(*)，因为 COUNT(*) 会把没有申请的那一行也数成 1。",
    sql="""SELECT s.Name, COUNT(a.sschoolID) AS "Number of Applications"
FROM students s LEFT JOIN applications a ON s.StudentID = a.StudentID
GROUP BY s.StudentID, s.Name
ORDER BY COUNT(a.sschoolID) DESC;""",
    pitfalls_zh="用 COUNT(*) 得到 1 而不是 0；用 INNER JOIN 漏掉没有申请的学生；GROUP BY 只写 Name（同名学生会合并）。",
)

add(
    id="SQL3-Q06", unit="SQL-3", level=4, role="variant", kind="transfer",
    topic="三表连接",
    marks=5,
    prompt_en="List every accepted application with the student name, the primary school name and the secondary school name. Sort the result by primary school name, then by student name.",
    hint_zh="三张表依次连接：applications → students → prischools / secschools。每多一张表就多一个 ON 条件。",
    sql="""SELECT s.Name AS "Student",
       p.Name AS "Primary School",
       c.Name AS "Secondary School"
FROM applications a
JOIN students  s ON a.StudentID = s.StudentID
JOIN prischools p ON s.pschoolID = p.pschoolID
JOIN secschools c ON a.sschoolID = c.sschoolID
WHERE a.Status = 'Accepted'
ORDER BY p.Name, s.Name;""",
    pitfalls_zh="连接路径写错（用 pschoolID 去连 secschools）；漏掉某张表的 ON 条件造成行数膨胀。",
)

add(
    id="SQL3-Q07", unit="SQL-3", level=4, role="variant", kind="error_diagnosis",
    topic="连接等价性（课件 Quick Question）",
    marks=4,
    prompt_en="Suppose deptId in Employee is NOT NULL and is a foreign key referencing Department(deptId). Which of the following joins are equivalent to each other? Explain briefly.\n(a) Employee INNER JOIN Department\n(b) Employee LEFT OUTER JOIN Department\n(c) Department LEFT OUTER JOIN Employee\n(d) Employee RIGHT OUTER JOIN Department\n(e) Employee FULL OUTER JOIN Employee/Department",
    hint_zh="关键在于：Employee 的每一行都能在 Department 找到匹配（外键 + NOT NULL），所以左连接不会产生 NULL 行；而 Department 里可能有没有员工的部门。",
    sql="""-- (a) 与 (b) 等价：Employee 每一行都匹配得上，LEFT JOIN 不会多出 NULL 行
-- (c)、(d)、(e) 三者等价：都会保留「没有员工的部门」（如 Legal）
SELECT e.empName, d.deptName
FROM Employee e INNER JOIN Department d ON e.deptId = d.deptId;""",
    pitfalls_zh="把 (c) 和 (b) 弄反；忘记外键保证「不会出现悬空行」这个前提。",
)

# ---------------------------------------------------------------- SQL-4 子查询
add(
    id="SQL4-Q01", unit="SQL-4", level=2, role="foundation", kind="application",
    topic="非相关子查询 IN",
    marks=4,
    prompt_en="List the empName of the employees who work in a department whose name starts with 'Account'.",
    hint_zh="非相关子查询：内层查询只跑一次，结果是一张临时关系，外层用 IN 匹配。",
    sql="""SELECT empName
FROM Employee
WHERE deptId IN (SELECT deptId FROM Department WHERE deptName LIKE 'Account%');""",
    pitfalls_zh="用 = 代替 IN（子查询可能返回多行）；子查询里 SELECT 了错误的列（必须返回要比较的那一列）。",
)

add(
    id="SQL4-Q02", unit="SQL-4", level=4, role="mother", kind="canonical",
    topic="相关子查询（课件原例）",
    marks=6,
    prompt_en="List the empName of the employees whose salary is higher than the average salary of his/her own department.",
    hint_zh="相关子查询：内层查询引用了外层的别名（e.deptId），因此要对每一行重复执行。别忘了给外层表起别名。",
    sql="""SELECT empName
FROM Employee e
WHERE salary > (SELECT AVG(salary)
                FROM Employee
                WHERE deptId = e.deptId);""",
    pitfalls_zh="忘了写 e. 别名导致子查询永远算全公司平均；把 e.deptId 写成 Employee.deptId（引用不到外层行）。",
)

add(
    id="SQL4-Q03", unit="SQL-4", level=3, role="variant", kind="variation",
    topic="标量子查询",
    marks=4,
    prompt_en="List the empName and salary of the employees whose salary is higher than the average salary of all employees.",
    hint_zh="只返回一个值的子查询可以直接用 > 比较。",
    sql="""SELECT empName, salary
FROM Employee
WHERE salary > (SELECT AVG(salary) FROM Employee);""",
    pitfalls_zh="把 AVG 写在外层 WHERE；子查询多写了一列导致「子查询返回多列」错误。",
)

add(
    id="SQL4-Q04", unit="SQL-4", level=4, role="variant", kind="variation",
    topic="EXISTS / NOT EXISTS",
    marks=5,
    prompt_en="List the name of the students who have never applied to any Band 1 secondary school.",
    hint_zh="NOT EXISTS 表达「不存在满足条件的记录」；也可以用 NOT IN，但要注意 NOT IN 遇到 NULL 会整张表变空。",
    sql="""SELECT s.Name
FROM students s
WHERE NOT EXISTS (
  SELECT 1
  FROM applications a JOIN secschools c ON a.sschoolID = c.sschoolID
  WHERE a.StudentID = s.StudentID AND c.Banding = 1
);""",
    pitfalls_zh="把 NOT EXISTS 写成 EXISTS；子查询里忘了关联 s.StudentID（变成非相关，逻辑全错）。",
)

add(
    id="SQL4-Q05", unit="SQL-4", level=5, role="variant", kind="transfer",
    topic="FROM 中的子查询（派生表）",
    marks=5,
    prompt_en="Compute the average of the department average salaries (i.e. first compute the average salary of each department, then average those numbers).",
    hint_zh="查询的结果是一张关系，可以放在 FROM 里当表用；派生表必须起别名。",
    sql="""SELECT AVG(deptAvg) AS "Average of Department Averages"
FROM (SELECT deptId, AVG(salary) AS deptAvg
      FROM Employee
      GROUP BY deptId) AS deptAverages;""",
    pitfalls_zh="派生表忘记起别名；把 AVG(AVG(...)) 写在一起（聚合函数不能嵌套）。",
)

# ---------------------------------------------------------------- SQL-5 整题演练
add(
    id="SQL5-Q01", unit="SQL-5", level=4, role="mother", kind="canonical",
    topic="整题演练：学校申请（往年 Q5 同构）",
    marks=18,
    prompt_en="""The tables are the same as in the 2024/25 final exam: prischools, secschools, students, applications.

(a) (2 marks) Write a SQL statement to create the table secschools (sschoolID is the primary key).
(b) (2 marks) Write a SQL statement to insert a row of data (9, 'STC Secondary School', 'Sha Tin', 2) into secschools.
(c) (3 marks) List the name of the secondary schools and their banding that accept the student Bob (StudentID = 'S00002'), sorted by banding and school name.
(d) (5 marks) List all secondary schools that accept students from XYZ Primary School (pschoolID = 2) and the number of students accepted by each school, sorted by the number of students accepted in descending order. The columns should be named "Secondary School" and "Number of Students".
(e) (6 marks) Output the name of the students who receive at least three offers from Band 1 secondary schools. The list should contain the name of the student, their primary school name, and the number of offers received.""",
    hint_zh="(e) 是整张卷子最典型的一问：四表连接 + WHERE Banding = 1 AND Status = 'Accepted' + GROUP BY 学生 + HAVING COUNT >= 3。注意「offer」= Accepted。",
    sql="""-- (a)
CREATE TABLE secschools (
  sschoolID INT PRIMARY KEY,
  Name      VARCHAR(50) NOT NULL,
  District  VARCHAR(50),
  Banding   INT
);

-- (b)
INSERT INTO secschools (sschoolID, Name, District, Banding)
VALUES (9, 'STC Secondary School', 'Sha Tin', 2);

-- (c)
SELECT c.Name, c.Banding
FROM applications a JOIN secschools c ON a.sschoolID = c.sschoolID
WHERE a.StudentID = 'S00002' AND a.Status = 'Accepted'
ORDER BY c.Banding, c.Name;

-- (d)
SELECT c.Name AS "Secondary School",
       COUNT(a.StudentID) AS "Number of Students"
FROM applications a JOIN secschools c ON a.sschoolID = c.sschoolID
WHERE a.StudentID IN (SELECT StudentID FROM students WHERE pschoolID = 2)
  AND a.Status = 'Accepted'
GROUP BY c.Name
ORDER BY COUNT(a.StudentID) DESC;

-- (e)
SELECT s.Name, p.Name AS "Primary School",
       COUNT(a.sschoolID) AS "Number of Offers"
FROM applications a
JOIN students  s ON a.StudentID = s.StudentID
JOIN prischools p ON s.pschoolID = p.pschoolID
JOIN secschools c ON a.sschoolID = c.sschoolID
WHERE c.Banding = 1 AND a.Status = 'Accepted'
GROUP BY s.StudentID, s.Name, p.Name
HAVING COUNT(a.sschoolID) >= 3
ORDER BY COUNT(a.sschoolID) DESC;""",
    pitfalls_zh="(e) 忘记 Status = 'Accepted'（把 Rejected 也算成 offer）；HAVING 写成 WHERE；GROUP BY 只写学生姓名导致同名合并；GROUP BY 里漏掉 prischools.Name。",
    ddl=True,
    verify=[
        {"db": "empty", "sql": "CREATE TABLE secschools (\n  sschoolID INT PRIMARY KEY,\n  Name      VARCHAR(50) NOT NULL,\n  District  VARCHAR(50),\n  Banding   INT\n);"},
        {"db": "setup", "prep": ["DELETE FROM secschools WHERE sschoolID = 9;"],
         "sql": "INSERT INTO secschools (sschoolID, Name, District, Banding)\nVALUES (9, 'STC Secondary School', 'Sha Tin', 2);"},
        {"db": "setup", "sql": "SELECT c.Name, c.Banding\nFROM applications a JOIN secschools c ON a.sschoolID = c.sschoolID\nWHERE a.StudentID = 'S00002' AND a.Status = 'Accepted'\nORDER BY c.Banding, c.Name;"},
        {"db": "setup", "sql": "SELECT c.Name AS \"Secondary School\",\n       COUNT(a.StudentID) AS \"Number of Students\"\nFROM applications a JOIN secschools c ON a.sschoolID = c.sschoolID\nWHERE a.StudentID IN (SELECT StudentID FROM students WHERE pschoolID = 2)\n  AND a.Status = 'Accepted'\nGROUP BY c.Name\nORDER BY COUNT(a.StudentID) DESC;"},
        {"db": "setup", "sql": "SELECT s.Name, p.Name AS \"Primary School\",\n       COUNT(a.sschoolID) AS \"Number of Offers\"\nFROM applications a\nJOIN students  s ON a.StudentID = s.StudentID\nJOIN prischools p ON s.pschoolID = p.pschoolID\nJOIN secschools c ON a.sschoolID = c.sschoolID\nWHERE c.Banding = 1 AND a.Status = 'Accepted'\nGROUP BY s.StudentID, s.Name, p.Name\nHAVING COUNT(a.sschoolID) >= 3\nORDER BY COUNT(a.sschoolID) DESC;"},
    ],
)

# ---------------------------------------------------------------- SQL-6 DDL 约束
add(
    id="SQL6-Q01", unit="SQL-6", level=3, role="mother", kind="canonical",
    topic="CREATE TABLE + 主键/外键/级联",
    marks=6,
    prompt_en="Write a SQL statement to create the table EmployeeSkill with attributes empId, skillId and skillLevel. The primary key is the combination of empId and skillId. empId references Employee(empId) and skillId references Skill(skillId). Deleting an employee must automatically delete his/her skill records, and updating a skillId in Skill must automatically update the related records in EmployeeSkill.",
    hint_zh="复合主键必须用表级 CONSTRAINT ... PRIMARY KEY(empId, skillId)；级联写在 REFERENCES 后面：ON DELETE CASCADE / ON UPDATE CASCADE。",
    sql="""CREATE TABLE EmployeeSkill (
  empId      INT NOT NULL,
  skillId    INT NOT NULL,
  skillLevel INT,
  CONSTRAINT empSkillPk PRIMARY KEY (empId, skillId),
  CONSTRAINT empFk   FOREIGN KEY (empId)   REFERENCES Employee(empId) ON DELETE CASCADE,
  CONSTRAINT skillFk FOREIGN KEY (skillId) REFERENCES Skill(skillId)    ON UPDATE CASCADE
);""",
    pitfalls_zh="把 PRIMARY KEY (empId, skillId) 写成两个列级 PRIMARY KEY（语法错误）；把 ON DELETE CASCADE 写成 ON UPDATE CASCADE；漏写 NOT NULL。",
    ddl=True,
    verify=[{"db": "setup", "prep": ["DROP TABLE EmployeeSkill;"],
             "sql": "CREATE TABLE EmployeeSkill (\n  empId      INT NOT NULL,\n  skillId    INT NOT NULL,\n  skillLevel INT,\n  CONSTRAINT empSkillPk PRIMARY KEY (empId, skillId),\n  CONSTRAINT empFk   FOREIGN KEY (empId)   REFERENCES Employee(empId) ON DELETE CASCADE,\n  CONSTRAINT skillFk FOREIGN KEY (skillId) REFERENCES Skill(skillId)    ON UPDATE CASCADE\n);"}],
)

add(
    id="SQL6-Q02", unit="SQL-6", level=3, role="variant", kind="variation",
    topic="ALTER TABLE ADD CONSTRAINT",
    marks=4,
    prompt_en="The table students already exists but has no constraints. Write the SQL statements to (a) make StudentID the primary key, and (b) add a foreign key so that pschoolID references prischools(pschoolID).",
    hint_zh="ALTER TABLE ... ADD CONSTRAINT 名字 约束类型(列)。主键和外键都可以事后补加。",
    sql="""-- (a)
ALTER TABLE students
ADD CONSTRAINT studentPk PRIMARY KEY (StudentID);

-- (b)
ALTER TABLE students
ADD CONSTRAINT studentPriFk FOREIGN KEY (pschoolID) REFERENCES prischools(pschoolID);""",
    pitfalls_zh="把 ADD CONSTRAINT 写成 ADD PRIMARY KEY；忘记给约束命名；引用了不存在的父表列。",
    ddl=True,
    dialect_note_zh="SQLite 不支持 ALTER TABLE ... ADD CONSTRAINT（这是标准 SQL / PostgreSQL / MySQL 的写法，课件与考卷用的就是它）。本题在练习器里无法执行，请只写不跑，或到 sqltutorial.org/playground（PostgreSQL）上验证。",
    verify=[{"db": "empty", "note": "SQLite 语法不支持，参考答案未在本机执行",
             "sql": "ALTER TABLE students ADD CONSTRAINT studentPk PRIMARY KEY (StudentID);"}],
)

add(
    id="SQL6-Q03", unit="SQL-6", level=3, role="variant", kind="application",
    topic="UPDATE / DELETE",
    marks=4,
    prompt_en="(a) Give every employee in department 5 a salary increase of 10%. (b) Delete all applications with the status 'Pending'. (c) Explain what happens if the WHERE clause is omitted in (b).",
    hint_zh="UPDATE 用 SET 改值、WHERE 选行；省略 WHERE 会作用到整张表。",
    sql="""-- (a)
UPDATE Employee
SET salary = salary * 1.1
WHERE deptId = 5;

-- (b)
DELETE FROM applications
WHERE Status = 'Pending';

-- (c) 省略 WHERE 会删掉 applications 表里的所有行（只删数据，表结构仍在）""",
    pitfalls_zh="把 UPDATE 写成 UPDATE ... WHERE salary = salary * 1.1；用 DELETE * FROM（语法错误）。",
    ddl=True,
)

add(
    id="SQL6-Q04", unit="SQL-6", level=4, role="variant", kind="error_diagnosis",
    topic="参照完整性 / 级联",
    marks=5,
    prompt_en="(a) What happens if we insert an application for a student 'S99999' who does not exist in students? (b) What happens to the applications of student 'S00002' if we delete the row of 'S00002' from students, given that the foreign key is defined with ON DELETE CASCADE? (c) What happens to applications if we change secschools.sschoolID from 8 to 88, given ON UPDATE CASCADE?",
    hint_zh="参照完整性：外键值必须在父表里存在。级联是「跟着父表一起改/删」。",
    sql="""-- (a) DBMS 报错拒绝插入（参照完整性约束）
-- (b) 该学生的申请记录被自动删除
-- (c) 申请表里的 sschoolID 8 自动变成 88
-- 下面这条语句可以用来验证 (c)：
UPDATE secschools SET sschoolID = 88 WHERE sschoolID = 8;""",
    pitfalls_zh="以为 (a) 会插入成功、只是显示 NULL；把级联说成「删除父表所有数据」。",
    ddl=True,
)

add(
    id="SQL6-Q05", unit="SQL-6", level=4, role="variant", kind="variation",
    topic="CHECK / DROP",
    marks=4,
    prompt_en="(a) Add a constraint to the Project table so that startDate must be earlier than endDate. (b) Write the statement to remove the whole EmployeeSkill table.",
    hint_zh="CHECK 约束可以事后用 ALTER TABLE ADD CONSTRAINT 添加；DROP TABLE 会连表结构和数据一起删除。",
    sql="""-- (a)
ALTER TABLE Project
ADD CONSTRAINT projectCheckDates CHECK (startDate < endDate);

-- (b)
DROP TABLE EmployeeSkill;""",
    pitfalls_zh="把 CHECK 写成 WHERE；以为 DROP TABLE 只是清空数据；忘记外键依赖会导致删除失败（需先删子表）。",
    ddl=True,
    dialect_note_zh="(a) 的 ALTER TABLE ... ADD CONSTRAINT 在 SQLite 里不支持（标准 SQL / PostgreSQL 写法）；(b) 的 DROP TABLE 可以直接跑。",
    verify=[{"db": "setup", "note": "SQLite 语法不支持，参考答案未在本机执行",
             "sql": "ALTER TABLE Project ADD CONSTRAINT projectCheckDates CHECK (startDate < endDate);"},
            {"db": "setup", "sql": "DROP TABLE EmployeeSkill;"}],
)


def run_solution(con, sql):
    """Execute a (possibly multi-statement) reference solution and capture output."""
    cur = con.cursor()
    parts = [p.strip() for p in sql.split(";") if p.strip() and not all(
        line.strip().startswith("--") or not line.strip() for line in p.splitlines())]
    results = []
    for p in parts:
        try:
            cur.execute(p)
            rows = cur.fetchall()
            cols = [d[0] for d in cur.description] if cur.description else []
            results.append({"sql": p, "columns": cols, "rows": [list(r) for r in rows]})
        except Exception as ex:
            results.append({"sql": p, "error": str(ex)})
    return results


# 练习器环境准备：载入这些题目前自动执行的语句，以及给用户的说明
EXTRAS = {
    "SQL1-Q01": {
        "prep_sql": ["PRAGMA foreign_keys = OFF;", "DROP TABLE IF EXISTS prischools;", "PRAGMA foreign_keys = ON;"],
        "note_zh": "本题是建表题：练习库里已经建好 prischools，所以直接运行会报 table already exists。点「在练习器中打开」或「把参考答案载入练习器」时，练习器会先自动删掉这张表（并暂时关闭外键检查），这样你的建表语句就能真正跑通；跑完点「重置数据库」恢复原样。",
    },
    "SQL1-Q02": {
        "prep_sql": ["DELETE FROM applications WHERE sschoolID = 4;", "DELETE FROM secschools WHERE sschoolID = 4;"],
        "note_zh": "本题是插入题：库里已经有 sschoolID = 4 这一行，主键不能重复，所以直接运行会报 UNIQUE constraint failed。载入本题时练习器会先删掉这一行（以及引用它的申请记录），跑完点「重置数据库」恢复。",
    },
    "SQL5-Q01": {
        "note_zh": "(b)–(e) 可以直接在练习器里运行。(a) 是建表题，库里已经有 secschools，所以会报 table already exists——这恰好说明你写对了（库里的表就是用同样的语句建的）。想真正跑一遍 (a)，可以先手动运行 DROP TABLE secschools;，跑完 (a) 再点「重置数据库」恢复，否则 (c)(d)(e) 会因为表被删掉而查不到数据。载入参考答案时练习器会逐条执行：(a) 报错不影响 (b)–(e) 的结果。",
    },
    "SQL6-Q01": {
        "prep_sql": ["DROP TABLE IF EXISTS EmployeeSkill;"],
        "note_zh": "本题是建表题：库里已经有 EmployeeSkill 表。载入本题时练习器会先删掉它，跑完点「重置数据库」恢复。",
    },
    "SQL6-Q03": {
        "note_zh": "本题会真的修改数据（给部门 5 加薪、删除 Pending 申请）。跑完请点「重置数据库」，否则重复运行会叠加加薪。",
    },
    "SQL6-Q04": {
        "note_zh": "本题的验证语句会把 sschoolID 8 改成 88（级联更新）。跑完请点「重置数据库」，否则第二次运行会因为找不到 8 而报错。",
    },
    "SQL6-Q05": {
        "note_zh": "(a) 的 ALTER TABLE ... ADD CONSTRAINT 在 SQLite 里不支持（标准 SQL / PostgreSQL 写法），只能写不能跑；(b) 的 DROP TABLE 可以直接跑，但会把表删掉，跑完点「重置数据库」恢复。",
    },
}


def make_scratch(kind):
    con = sqlite3.connect(":memory:")
    con.execute("PRAGMA foreign_keys = ON")
    if kind == "setup":
        con.executescript(open(os.path.join(HERE, "setup.sql"), encoding="utf-8").read())
        con.execute("PRAGMA foreign_keys = ON")
    return con


def main():
    con = sqlite3.connect(DB)
    con.execute("PRAGMA foreign_keys = ON")
    out = []
    for q in Q:
        item = dict(q)
        item.update(EXTRAS.get(q["id"], {}))
        if q.get("verify"):
            results = []
            for part in q["verify"]:
                if part.get("note"):
                    results.append({"sql": part["sql"], "note": part["note"]})
                    continue
                scratch = make_scratch(part.get("db", "setup"))
                for p in part.get("prep", []):
                    scratch.execute(p)
                scratch.commit()
                results.extend(run_solution(scratch, part["sql"]))
                scratch.close()
            item["verified"] = results
        elif q.get("ddl"):
            scratch = make_scratch("setup")
            item["verified"] = run_solution(scratch, q["sql"])
            scratch.close()
        else:
            item["verified"] = run_solution(con, q["sql"])
        out.append(item)
    con.close()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("questions:", len(out))
    bad = [i["id"] for i in out if any("error" in r for r in i["verified"])]
    print("errors in:", bad if bad else "none")
    for i in out:
        if i.get("ddl"):
            continue
        for r in i["verified"]:
            print("\n== %s [%s]" % (i["id"], i["topic"]))
            print(r["sql"])
            print("cols:", r["columns"])
            for row in r["rows"][:8]:
                print("   ", row)
            if len(r["rows"]) > 8:
                print("    ... (%d rows)" % len(r["rows"]))


if __name__ == "__main__":
    main()
