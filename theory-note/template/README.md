# Machine Learning Theory Notes — LaTeX Template

This template is crafted for creating high-quality, beautifully typeset theory and revision notes for Machine Learning and Statistics, based on the layout and visual system used in `linear_regression_from_scratch.tex`.

---

## 📁 Directory Structure

```text
your_topic_notes/
├── template.tex          # (Rename to main.tex or your_topic.tex)
├── figures/              # Place your diagram PNG/PDF files here
├── README.md             # Documentation & compilation instructions
└── template.pdf          # Compiled reference preview
```

---

## 🚀 Quick Start & Compilation

Compile with `pdflatex` (run twice to generate the Table of Contents, page numbers, and cross-references):

```bash
pdflatex template.tex
pdflatex template.tex
```

Or using `latexmk`:

```bash
latexmk -pdf template.tex
```

---

## 🏷️ Setting the Topic Name

Define your topic name once at the top of `template.tex`. It automatically updates the document title, headers, and PDF metadata:

```latex
\newcommand{\topicname}{Linear Regression} % Replace with your topic (e.g., Logistic Regression)
```

The header and footer bars will automatically render on every content page:
- **Upper Line Bar (Header)**: `Machine Learning` on the left, `\topicname` on the right, with a horizontal rule below.
- **Lower Line Bar (Footer)**: Horizontal rule with the centered page number below.

---

## 📐 Document Hierarchy (Article-based)

This template uses `\documentclass[11pt,a4paper]{article}` with section and subsection hierarchy (no `\chapter`):

- **Section (`\section`)**: Top-level topic divider (e.g., `1  The Big Picture & Motivation`)
- **Subsection (`\subsection`)**: Sub-topic modules (e.g., `1.1  Introduction and Problem Formulation`)
- **Subsubsection (`\subsubsection`)**: Fine-grained subheadings (e.g., `1.1.1  Comparison Table`)
- **Equations**: Automatically numbered per section `(1.1)`, `(1.2)`, `(2.1)` via `\numberwithin{equation}{section}`.

---

## 🎨 Visual System & Color Palette

| Color Name | Hex Code | Purpose / Usage |
| :--- | :--- | :--- |
| **Navy** | `#17324D` | Section titles, subsection titles, primary emphasis |
| **Blue** | `#2878B5` | `keyidea` callout frames |
| **Teal** | `#168477` | Subsubsections, `intuition` callout frames |
| **Gold** | `#D18B26` | `warningbox` callout frames, critical alerts |
| **PaleBlue** | `#EDF5FB` | Background for `keyidea` boxes |
| **PaleTeal** | `#EAF6F3` | Background for `intuition` boxes |
| **PaleGold** | `#FFF6E6` | Background for `warningbox` callouts |
| **Ink** | `#263238` | Primary body text |
| **Muted** | `#61717D` | Header, footer, and metadata text |
| **CodeBg** | `#F7F8FA` | Source code listing background |

---

## 📦 Styled Callout Environments

### 1. Key Idea (`keyidea`)
Used for core definitions, foundational laws, and key takeaways:
```latex
\begin{keyidea}[title=Core concept]
Lasso balances fit and simplicity by augmenting RSS with an L1 penalty.
\end{keyidea}
```

### 2. Intuition (`intuition`)
Used for geometric visualizations, analogies, and conceptual models:
```latex
\begin{intuition}[title=Geometric diamond]
The L1 constraint has corners on axes, causing level curves to hit sparse vertices first.
\end{intuition}
```

### 3. Important Note / Warning (`warningbox`)
Used for edge cases, common pitfalls, and regularity conditions:
```latex
\begin{warningbox}[title=Feature scaling]
Always standardize features before fitting regularized linear models!
\end{warningbox}
```

### 4. Worked Example (`worked`)
Used for algebraic derivations, step-by-step arithmetic, or proof steps:
```latex
\begin{worked}[title=Soft thresholding calculation]
Given z = 3.5 and threshold = 1.0, S(3.5, 1.0) = 2.5.
\end{worked}
```

---

## 💻 Code Snippets (`listings`)

The template includes syntax highlighting configured for Python:

```latex
\begin{lstlisting}
import numpy as np

def soft_threshold(z, threshold):
    return np.sign(z) * max(abs(z) - threshold, 0.0)
\end{lstlisting}
```
