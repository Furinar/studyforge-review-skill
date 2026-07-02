# StudyForge Review Workflow

## Required Control Flow

The main agent must create a `/goal` for the complete user request before task work begins. It must not mark the goal complete until the PDFs exist and both content-validation passes have been applied.

Sub-agents do not need `/goal`, but every core task below must be done by a newly spawned sub-agent. Tell each sub-agent that it is not alone in the workspace, must not revert others' work, and must obey the no-script-TeX rule.

If this skill is loaded inside a sub-agent, the sub-agent should execute only its assigned slice, not the whole workflow. Full workflow orchestration belongs to the main agent.

## Parallel Plan

1. Spawn a source-ingestion sub-agent.
   - It reads the user-provided materials using the best reliable method.
   - It returns the inferred course name, source list, extracted questions, extracted answers if present, knowledge points, uncertain items, and files that need MinerU.
   - If parsing is unreliable, ask the user to convert the source at `https://mineru.net/` to Markdown before continuing with that source.

2. After usable source notes exist, spawn these in parallel when possible:
   - Question-only TeX sub-agent: hand-write `tex/课程名称-题目纯享版.tex`.
   - Knowledge-review TeX sub-agent: hand-write `tex/课程名称-知识点复习.tex`.

3. Spawn the answer-analysis TeX sub-agent after the question structure is available.
   - It hand-writes `tex/课程名称-答案解析版.tex`.
   - Each answer and explanation must immediately follow the corresponding question.
   - Explanations must be written for zero-base learners: define terms, show reasoning, explain why wrong choices are wrong when useful, and avoid unexplained leaps.

4. Spawn validation-and-repair sub-agents:
   - Knowledge validator: check source fidelity, concept accuracy, formulas, examples, terminology, and internal consistency; directly repair `课程名称-知识点复习.tex` by hand.
   - Exam validator: check question text, options, answer keys, calculation steps, explanation correctness, numbering, and hidden-answer behavior; directly repair `课程名称-答案解析版.tex` and, if needed, `课程名称-题目纯享版.tex` by hand.

5. Main agent compiles all three `.tex` files with XeLaTeX, fixes compile errors manually, recompiles, checks that all three PDFs exist, then completes the goal.

## Required Document Structure

Question-only PDF:
- Use a title page or exam header.
- Group questions by type or source paper.
- Hide solutions with `\HideAnswers`; do not include answer text visible in the body.

Answer-analysis PDF:
- Match the question-only version's questions and numbering as closely as practical.
- Show solutions with `\ShowAnswers` or default visible solution behavior.
- Put `\AnswerLabel` and `\AnalysisLabel` inside `solution` immediately after each question.

Knowledge-review PDF:
- Use this default structure unless the user asks otherwise:
  1. 考纲与资料概览
  2. 核心概念
  3. 公式、方法与步骤
  4. 高频题型与解题套路
  5. 易错点与辨析
  6. 考前清单
- Prefer concise teaching prose, tables for comparisons, and StudyForge boxes for definitions, methods, formulas, warnings, and examples.

## Handoff Format

Ask sub-agents to report:
- Files changed.
- Sources used.
- Uncertain or unresolved content.
- Validation fixes made.
- Any compile risks they noticed.
