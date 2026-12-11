# COMP7105 复习学案 · 单元内容 JSON 规范

每个文件是一个 **JSON 数组**，数组里每个元素是一个知识单元。文件名与负责范围由任务说明给出。
所有内容会被脚本渲染进一个离线 HTML 学案，因此**字段名必须完全一致**，不要新增或改名顶层字段。

## 语言约定（硬性）

- 讲解、思路、易错点、提示：**中文**。
- 术语首次出现写成「中文名（English term, 缩写）」，之后沿用同一译法。
- 题干（prompt_en）：**英文**，用考场上的真实问法；不要翻译成中文题干。
- 概念题的答案必须同时给 answer_en：一段可以直接写在考卷上的英文作答（课程/往年官方答案的措辞优先）。

## 单元对象字段

```json
{
  "id": "U05",
  "title_zh": "数据预处理",
  "title_en": "Data Preprocessing",
  "scope": "core",
  "lecture": "L5 p.8–p.44",
  "weight": "约 10 分",
  "prerequisites": ["U01"],
  "goals": ["能判断某列该用哪种归一化并说明理由", "..."],
  "intuition": "1–3 句，用一个贴近商业分析的小情景说明为什么需要这个单元。",
  "terms": [
    {"zh": "等宽分箱", "en": "Equal-width binning", "def": "把取值范围等分成 N 个区间，宽度 w=(max−min)/N", "confuse": "与等深分箱（每箱样本数相近）区分"}
  ],
  "principles": [
    {"title": "归一化三式", "body": "中文解释为什么、什么时候用", "formula": "x' = (x−min)/(max−min)·(max_new−min_new)+min_new", "conditions": "课件明确的使用条件与局限"}
  ],
  "demo": {
    "title": "示范：等宽分箱 + 箱均值平滑",
    "steps": ["第 1 步…（写清为什么这么做）", "第 2 步…"],
    "note": "一句话收束：这个示范对应的通用步骤是什么"
  },
  "pitfalls": [
    {"wrong": "把 min-max 归一化说成能处理任意新数据", "why": "课件 L5 p.43：新数据超出原 min–max 会越界", "right": "说明适用范围，必要时改用 z-score"}
  ],
  "questions": [ 见下 ],
  "mastery": ["不看答案能解释 X 与 Y 的区别", "能独立完成母题并说明为何用该方法", "能识别何时不适用"]
}
```

- scope：core（考试核心）、prerequisite（先修补充）、supplement（拓展，不进模拟卷）。
- prerequisites：只写本文件之外、且排在更前面的单元 ID（U01…U16）；没有就写 []。
- terms 至少 4 条，principles 至少 3 条，pitfalls 至少 3 条。
- formula 用纯文本写（HTML 里按等宽字体显示），例如 J(θ0,θ1) = (1/2m)·Σ(h_θ(x_i) − y_i)²；不要用 LaTeX 的 \frac。

## 题目对象字段

```json
{
  "id": "U05-Q01",
  "role": "foundation",
  "level": 1,
  "kind": "recognition",
  "marks": 2,
  "topic": "等宽分箱",
  "prompt_en": "English question exactly as it could appear on the exam paper.",
  "hint_zh": "中文提示：先看什么、第一步做什么",
  "answer": {
    "approach_zh": "为什么用这个方法（1–2 句）",
    "steps_zh": ["步骤 1", "步骤 2"],
    "answer_zh": "中文结论",
    "answer_en": "A model answer in English that could be written on the exam paper.",
    "check_zh": "如何自检（代回、边界、单位、另一种算法）",
    "rubric": [{"criterion": "写出宽度 w=(max−min)/N", "marks": 1}, {"criterion": "正确划分区间并平滑", "marks": 1}]
  },
  "assessment": {
    "prerequisites": 1, "reasoning": 2, "abstraction": 1, "transfer": 1, "representation": 2,
    "evidence": "一句话说明难度依据（无实测数据，均为教学估计）",
    "confidence": 0.8,
    "knowledge": "概念/程序/推理/表征/应用 中的一个或多个",
    "cognitive": "remember/understand/apply/analyze/evaluate/create 中的一个或多个"
  }
}
```

- role：foundation（基础题）、mother（母题）、variant（变式）。
- 变式必须写 mother_id，指向同单元的母题 ID；并写 transformation：
  {"type":"parameter|condition|representation|inverse|error_diagnosis|transfer","invariants":"保留了什么","changes":"相对母题改了什么","purpose":"为什么改"}。
- level：1–5 教学层级（1 辨认、2 用一次规则、3 母题、4 判断变化、5 迁移综合）。
- marks：整数；rubric 各项之和必须等于 marks。
- 数值题必须真的算过：把中间结果写进 steps_zh，并在 check_zh 写如何验算。
- **每道题都要有 answer_en**（计算题可以是一行结果加一句英文结论句）。

## 题量要求

- 每个单元 **2 道基础题 + 1 道母题 + 3 道变式 = 6 题**。
- 3 道变式里至少 1 道是「改变条件或所求目标」（不是只换数字），至少 1 道是辨错或迁移。
- 题目必须能用本单元讲解的方法做出来，不要引入课件没讲的概念。

## 质量要求

- 内容必须能回查到课件：涉及具体定义/公式时，在 principles.body 或题目 hint_zh 里写上（L5 p.27）这样的页码。
- 课件没讲的（如 R²、正则化、Apriori、DBSCAN、维度灾难）不要写成课程内容；如果要提，只在 pitfalls 里写「课件未讲，不要写进答案」。
- 不要编造课件页码；不确定就写讲义章节名。
