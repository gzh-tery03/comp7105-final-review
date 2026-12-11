# COMP7105 期末复习学案 · Business Data Analytics

An offline, single-file study guide for the COMP7105 (Business Data Analytics) final exam, with a built-in SQL playground.

香港浸会大学 COMP7105（Business Data Analytics）期末复习材料：一个**完全离线的单文件 HTML 学案**，外加一套可实操的 SQL 练习库。覆盖概率与统计、数据预处理、线性回归、感知机与神经网络、SVM、KNN、无监督聚类、数据可视化，以及占 30 分的 SQL 数据管理。

> **AI 生成声明**：本仓库的**全部内容**（知识讲解、题目、参考答案、评分点、模拟卷、勘误分析、复习计划）均由 **MiniMax-M4** 生成，**仅供复习参考**。它**不能贴合、也不代表最终的期末考题**，不能替代课件、任课教师的说明和课堂要求。凡是这里与课件或教师口径不一致的地方，**一律以课件和教师要求为准**。
>
> **版权说明**：这是个人复习整理。课程讲义、往年考卷及其标准答案的版权归原课程教师与学校所有；本仓库**不包含**课件原文文件，只包含据此整理的复习内容与原创练习题。如版权方认为不妥，请提 issue，我会及时处理。

## 快速开始

1. 下载本仓库（或 `git clone`）。
2. 双击打开 **`COMP7105-final-review.html`** —— 不需要联网，也不需要安装任何东西。

## 跨平台使用

- **只下载 HTML（推荐）**：`COMP7105-final-review.html` 完全在浏览器里运行，Windows / macOS / Linux 的 Chrome、Edge、Firefox、Safari 都能用，双击即开，不需要安装任何东西，也不需要联网。内置的 SQL 练习器（sql.js）同样跨平台，Windows 上没有任何差别。
- **想在本地用练习库**：`sql/comp7105_practice.db` 是标准 SQLite 文件，任何平台都能打开。Windows 没有自带 `sqlite3` 命令行，可以装 [DB Browser for SQLite](https://sqlitebrowser.org/)（免费，Windows / macOS / Linux 都有），或者用 Python 自带的 `sqlite3` 模块。
- **想改内容并重新生成**：需要 Python 3.8+ 和 Node.js。**Windows 上命令是 `python`（不是 `python3`）**；脚本全部按 UTF-8 读写、路径用 `os.path.join`，没有平台相关的写法。

## 学案里有什么

| 板块 | 内容 |
|---|---|
| 考试蓝图 + 6 天计划 | 按分值分布排出每天复习什么 |
| 答题模板 | 8 类题的作答骨架（概念解释、概念比较、假设检验六步、感知机迭代表、K-Means、SQL 书写顺序等），每类配本课程示范答案 |
| 题干关键词检索 | 38 条：看到什么词 → 什么题型 → 怎么排除相似题 → 第一步做什么 → 去哪个单元 |
| 15 个知识单元 | 每单元：目标 → 直觉 → 术语 → 原理 → 示范 → 易错点 → 6 道分层题（2 基础 + 1 母题 + 3 变式）→ 掌握核对 |
| SQL 实操 | 32 道题 + 内置练习器（sql.js 已内嵌），参考答案都实际执行过并附结果 |
| 2 套原创模拟卷 | 各 9 题 100 分、120 分钟；A 卷重基础，B 卷重辨析与迁移 |
| 附录 | 公式速查、中英术语表、掌握核对表、来源与勘误 |

共 108 道题（90 道单元题 + 18 道模拟题），每题都给出**可以直接写在考卷上的英文作答**和评分点。

搜索框支持中英文术语、题号和答案里的关键词；搜到折叠的答案会自动展开。勾选进度保存在本机浏览器里。

## SQL 练习器

打开 HTML 就能直接写 SQL、跑结果、载入题目和参考答案。练习库的表与往年卷大题同名同结构：

- `prischools` / `secschools` / `students` / `applications`（小学—中学—学生—申请）
- `Department` / `Employee` / `Skill` / `EmployeeSkill` / `Project`（课件里的 HR 表）

也可以自己用 `sqlite3` 或 DB Browser for SQLite 练：

```bash
cd sql
python3 build_db.py          # 生成 comp7105_practice.db（Windows 用 python）
sqlite3 comp7105_practice.db # macOS / Linux 自带；Windows 可改用 DB Browser for SQLite 打开
```

练习器是 SQLite；课件与考卷用的是标准 SQL（老师上课用的 sqltutorial.org/playground 是 PostgreSQL）。差异只有三处：

1. `ALTER TABLE ... ADD CONSTRAINT`：SQLite 不支持，标准 SQL / PostgreSQL / MySQL 支持。
2. `FULL OUTER JOIN` / `RIGHT JOIN`：需要 SQLite 3.39 以上。
3. 字符串拼接：SQLite / PostgreSQL 用 `||`，MySQL 用 `CONCAT()`（课件与考卷没用到）。

## 仓库结构

```
COMP7105-final-review.html   # 成品：离线单文件学案（含内置 SQL 练习器）
content/                     # 学案的可编辑内容源（单元、模拟卷、蓝图/计划/检索/公式/勘误）
  SCHEMA.md                  # 单元内容 JSON 规范
  MOCKS_SCHEMA.md            # 模拟卷 JSON 规范与卷面蓝图
  units-*.json               # 15 个知识单元
  mocks.json                 # 2 套原创模拟卷
  meta.json                  # 考试蓝图、复习计划、关键词检索、公式速查、勘误、答题模板
assets/                      # 学案用到的样式与前端脚本
sql/                         # SQL 练习库：建表数据、题库、生成与校验脚本
build.py / assemble.py       # 渲染函数与页面组装
validate.py                  # 内容校验（题量、评分点求和、母题-变式关联、ID 唯一性）
```

## 修改内容后重新生成

```bash
python3 sql/build_db.py      # 1. 生成练习库（二进制文件不入库）；Windows 用 python
npm install sql.js@1         # 2. 安装 sql.js（assemble.py 需要它内嵌练习器）
python3 validate.py          # 3. 校验内容（应为 0 error）
python3 assemble.py          # 4. 重新生成 COMP7105-final-review.html
```

（Windows 上把 `python3` 换成 `python`。）

## 已知勘误（往年官方答案里核对出的问题）

1. **Mann-Whitney U**：官方答案写「U > 11 所以拒绝」，比较方向写反，还把 N_x 写成 96。精确分布下 11 是双尾临界值、单尾是 14；U=13 时单尾 p≈0.036（显著）、双尾 p≈0.073（不显著）。课件规则是「U ≤ 临界值才显著」。
2. **K-Means**：官方距离表与题目数据不符；UID5 到两个质心的距离并列（12.25），不同取舍会得到不同的最终分簇。
3. **感知机**：官方迭代表里有一行的 y(wᵀx) 写成 9，按数据应为 5（结论与最终 w 不变）。
4. **ReLU 前向传播**：student 版漏了截断（h₃=−0.1、o=0.61），正确是 h₃=0、o=0.65。

考场上以课件规则和题目数据为准；学案里每处都写了稳妥的作答方式。

## 许可证

[MIT](LICENSE)
