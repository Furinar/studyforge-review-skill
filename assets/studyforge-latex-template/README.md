# StudyForge 中文复习资料与试卷模板

这套模板由两个核心文件组成：

- `studyforge-study-exam.sty`：可复用样式包，包含中文排版、tcolorbox 彩色框、页眉页脚、试卷题型、答案解析开关。
- `studyforge_template_demo.tex`：示例文档，展示复习资料模式和试卷模式的写法。

## 编译方式

在当前目录运行两次：

```powershell
xelatex -interaction=nonstopmode -halt-on-error studyforge_template_demo.tex
xelatex -interaction=nonstopmode -halt-on-error studyforge_template_demo.tex
```

## 最小用法

```tex
\documentclass[UTF8,zihao=-4,fontset=windows]{ctexart}
\usepackage{studyforge-study-exam}
\setmainfont{Times New Roman}
\FSSetHeader{课程复习资料}

\begin{document}
\FSReviewTitlePage{标题}{副标题}{课程名称}
\tableofcontents

\section{第一章}
\begin{FSKeyBox}{核心定义}
这里写重点内容。
\end{FSKeyBox}

\end{document}
```

## 常用组件

- `FSKeyBox`：核心定义、重点结论。
- `FSWarnBox`：易错点、注意事项。
- `FSMethodBox`：解题步骤、答题套路。
- `FSFormulaBox`：公式、算法。
- `FSExampleBox`：例题、说明。
- `solution`：无标题蓝色边框答案解析环境；默认显示，写 `\HideAnswers` 可隐藏。
- `FSAnswerTitleBox`：需要标题时可手动使用的答案框，默认标题为“参考答案”。
- `questions`、`choices`、`\blank`、`\QuestionScore{}`：试卷排版工具。
