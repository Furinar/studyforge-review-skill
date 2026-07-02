# StudyForge LaTeX Guide

Use `ctexart` with XeLaTeX and the bundled `studyforge-study-exam.sty`.

## Minimal Preamble

```tex
\documentclass[UTF8,zihao=-4,fontset=windows]{ctexart}
\usepackage{studyforge-study-exam}
\setmainfont{Times New Roman}
\FSSetHeader{课程名称}
```

## Title Pages

- Review material: `\FSReviewTitlePage{标题}{副标题}{课程名称}`
- Exam material: `\FSExamTitlePage{标题}{副标题}{课程名称}{日期}`
- Exam header: `\FSExamHeader{试卷标题}{学年学期}{课程名称}{专业班级}{考试时间}{说明}`

## Review Boxes

- `FSKeyBox`: core definitions and key conclusions.
- `FSMethodBox`: procedures, answer patterns, and solving methods.
- `FSFormulaBox`: formulas, algorithms, and calculation templates.
- `FSWarnBox`: traps, misconceptions, and easy mistakes.
- `FSExampleBox`: examples and worked illustrations.

Use `\term{}`, `\exam{}`, and `\keyword{}` sparingly for important text.

## Exam Tools

- `\PartTitle{一、选择题}` creates an unnumbered exam part.
- `questions` is the numbered question environment.
- `choices` creates A/B/C/D choices.
- `\blank`, `\shortblank`, and `\wideblank` create fill-in blanks.
- `\QuestionScore{2}` adds a score marker.

Example:

```tex
\PartTitle{一、选择题}
\begin{questions}
  \item 题干。\QuestionScore{2}
  \begin{choices}
    \item 选项A
    \item 选项B
    \item 选项C
    \item 选项D
  \end{choices}
  \begin{solution}
    \AnswerLabel C。\par
    \AnalysisLabel 面向零基础同学解释为什么选 C，以及其他选项为什么不合适。
  \end{solution}
\end{questions}
```

## Answer Visibility

- Write `\HideAnswers` before exam content in the question-only version.
- Write `\ShowAnswers` or rely on default visible answers in the answer-analysis version.
- Always keep the `solution` environment immediately after the corresponding question in answer-analysis files.

## Compile Expectations

Run XeLaTeX twice when a table of contents is present. Fix compile errors by manually editing `.tex`, not by generating replacement TeX with scripts.
