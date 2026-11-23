# Polynomial Regression — Complete Theory & Learning Journey Notes

Comprehensive educational theory notes on **Polynomial Regression**, systematically structured following the standard template architecture (`template.tex`).

## Document Details
- **Title**: Polynomial Regression
- **Author**: Noted by Md. Inzamamul Lohani (Software Engineering, IIT, DU)
- **Primary TeX Document**: [polynomial_regression.tex](file:///Users/Inz_mac/Developer/ML/theory-note/polynomial_regression_notes/polynomial_regression.tex)
- **Compiled PDF**: [polynomial_regression.pdf](file:///Users/Inz_mac/Developer/ML/theory-note/polynomial_regression_notes/polynomial_regression.pdf) (17 pages)
- **Figures Directory**: [figures/](file:///Users/Inz_mac/Developer/ML/theory-note/polynomial_regression_notes/figures/)

## Educational Figures Included
All figures were custom-generated for beginner learners with high-resolution Matplotlib (300 DPI):
1. `01_linear_vs_nonlinear.png`: Visualizing why standard Linear Regression fails on curved data (high systematic bias) vs. how a quadratic fit captures the true curvature.
2. `02_polynomial_degrees.png`: Geometric behavior of polynomial degrees $d \in \{1, 2, 3, 4\}$, local turning points (extrema), and inflection points.
3. `03_underfitting_optimal_overfitting.png`: Three-panel comparison of Underfitting ($d=1$), Optimal Fit ($d=4$), and severe Overfitting with boundary oscillations ($d=11$).
4. `04_bias_variance_tradeoff.png`: Theoretical decomposition of prediction error into $\text{Bias}^2$, $\text{Variance}$, and irreducible error $\sigma^2$ across polynomial degrees.
5. `05_worked_example_fit.png`: Complete visualization of the 4-point worked numerical example ($x \in \{0, 1, 2, 3\}$), showing observed points, predictions, and exact residuals.
6. `06_regularization_comparison.png`: Taming high-degree polynomials ($d=9$) using Ridge ($L_2$) shrinkage and Lasso ($L_1$) feature selection against unregularized OLS swings.

## Table of Contents
1. **The Big Picture & Motivation**
   - 1.1 Why Do We Need Polynomial Regression?
   - 1.2 What Exactly is a Polynomial?
   - 1.3 The Crucial Distinction: Linear in Parameters, Nonlinear in Features
   - 1.4 Comparison Table: Linear vs. Polynomial vs. Non-Parametric Models
2. **Mathematical Formulation & Normal Equations**
   - 2.1 The Univariate Polynomial Regression Model
   - 2.2 The Vandermonde Design Matrix Representation
   - 2.3 First-Principles Derivation of the OLS Estimator
3. **Model Fitting: A Complete Worked Numerical Example**
   - 3.1 The Dataset and Problem Definition
   - 3.2 Step-by-Step Construction of the Design Matrix
   - 3.3 Computing the Gram Matrix $\mathbf{X}^T\mathbf{X}$
   - 3.4 Computing the Moment Vector $\mathbf{X}^T\mathbf{y}$
   - 3.5 Matrix Inversion and Coefficient Estimation ($\hat{\boldsymbol{\beta}} = [2.35, 0.85, 0.75]^T$)
   - 3.6 Predictions, Residual Analysis, and RSS Verification
4. **Multivariate Polynomials & Feature Transformation**
   - 4.1 Multivariate Polynomial Expansion
   - 4.2 Interaction Terms: Modeling Synergistic Relationships ($\frac{\partial \hat{y}}{\partial X_1} = \beta_1 + 2\beta_3 X_1 + \beta_5 X_2$)
   - 4.3 The Combinatorial Explosion of Feature Space ($\binom{p+d}{d}$)
   - 4.4 Data Leakage Prevention during Transformation
5. **Bias-Variance Trade-off, Overfitting & Regularization**
   - 5.1 Underfitting vs. Optimal Fit vs. Overfitting (Runge's Phenomenon)
   - 5.2 The Bias-Variance Decomposition
   - 5.3 Regularization: Taming Complex Polynomials (Ridge & Lasso)
   - 5.4 The Absolute Necessity of Feature Scaling
6. **Revision Sheet & Self-Test**
   - 6.1 The Essential Formulas
   - 6.2 Conceptual Checklist
   - 6.3 Self-Test Questions
   - 6.4 Short Answers

## Compilation
To compile from source:
```bash
pdflatex -interaction=nonstopmode polynomial_regression.tex
pdflatex -interaction=nonstopmode polynomial_regression.tex
```
