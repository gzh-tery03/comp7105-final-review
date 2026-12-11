# 原创模拟卷 JSON 规范（content/mocks.json）

文件是一个 JSON 数组，每个元素是一套卷子。字段名必须完全一致。

```json
[
  {
    "id": "MOCK-A",
    "title_zh": "原创模拟卷 A（基础与典型方法）",
    "title_en": "Original Mock Paper A",
    "basis_zh": "依据：学生提供的今年分值分布 + 2024/25 往年卷的题型与问法；分值与时长是练习设定，不代表今年真题。",
    "minutes": 120,
    "total_marks": 100,
    "questions": [
      {
        "id": "MOCK-A-Q1",
        "unit_ids": ["U01", "U02"],
        "marks": 10,
        "prompt_en": "English question, exactly as it would appear on the exam paper (sub-questions with their marks inside the text).",
        "answer": {
          "approach_zh": "为什么这样答",
          "steps_zh": ["步骤 1", "步骤 2"],
          "answer_zh": "中文结论",
          "answer_en": "A model answer in English that could be written on the exam paper.",
          "check_zh": "如何自检",
          "rubric": [{"criterion": "得分点", "marks": 4}]
        }
      }
    ]
  }
]
```

## 蓝图（两套卷都必须遵守）

9 道大题，合计 100 分：

| 题号 | 板块 | 分值 | unit_ids |
|---|---|---|---|
| Q1 | 概率与统计（概率概念 + 描述统计 + 检验选择） | 10 | U01, U02, U03, U04 |
| Q2 | 数据预处理 | 10 | U05 |
| Q3 | 线性回归 | 10 | U06 |
| Q4 | 监督学习（感知机 / 神经网络） | 10 | U07 |
| Q5 | SVM | 10 | U08 |
| Q6 | KNN | 10 | U09 |
| Q7 | 数据可视化 | 10 | U12 |
| Q8 | SQL 数据定义与修改 | 12 | U13, U14 |
| Q9 | SQL 查询（连接 / 分组 / 子查询） | 18 | U15 |

- 每题 `rubric` 各项之和必须等于该题 `marks`；9 题之和必须等于 `total_marks`。
- 风格：**概念解释为主、计算题少**（与学生提供的考试说明一致）。计算题最多 2 道，且必须是能用手算完成的小数据。
- A 卷侧重基础掌握与典型方法；B 卷提高辨析、迁移与综合要求（同样的蓝图，不同的情景与数据，不是换数字）。
- 不得照抄往年卷原题；可以沿用同类问法。
- SQL 题的参考答案必须能在 `sql/comp7105_practice.db` 上执行（表：prischools / secschools / students / applications / Department / Employee / Skill / EmployeeSkill / Project），并把实际结果写进 `steps_zh`。
- 所有数值题必须用脚本复算过。
- 概念题必须给 `answer_en`（可直接写在考卷上的英文作答，优先用课件与往年官方答案的措辞）。
- 不要引入课件没讲的内容（R²、正则化、交叉验证、Apriori、DBSCAN、窗口函数、CTE、CASE WHEN 等）。
