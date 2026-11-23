import numpy as np
import matplotlib.pyplot as plt

# Styling parameters
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
NAVY = '#17324D'
BLUE = '#2878B5'
TEAL = '#168477'
GOLD = '#D18B26'
RED = '#C0392B'
GRAY = '#7F8C8D'
LIGHT_GRAY = '#BDC3C7'

plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.size': 11,
    'axes.labelsize': 12,
    'axes.titlesize': 13,
    'axes.titleweight': 'bold',
    'axes.labelcolor': NAVY,
    'xtick.color': NAVY,
    'ytick.color': NAVY,
    'legend.fontsize': 10,
    'figure.titlesize': 14,
    'figure.titleweight': 'bold'
})

output_dir = 'theory-note/polynomial_regression_notes/figures/'

# ==============================================================================
# Figure 1: Linear vs. Nonlinear Fit
# ==============================================================================
np.random.seed(42)
x_data = np.linspace(-3, 3, 25)
y_true = 0.8 * x_data**2 - 0.5 * x_data + 1.0
y_data = y_true + np.random.normal(0, 1.2, size=len(x_data))

x_dense = np.linspace(-3.2, 3.2, 200)

# Degree 1 fit
p1 = np.polyfit(x_data, y_data, 1)
y_fit1 = np.polyval(p1, x_dense)
y_pred1 = np.polyval(p1, x_data)

# Degree 2 fit
p2 = np.polyfit(x_data, y_data, 2)
y_fit2 = np.polyval(p2, x_dense)
y_pred2 = np.polyval(p2, x_data)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Subplot 1: Linear Fit
ax1.scatter(x_data, y_data, color=NAVY, s=40, zorder=3, label='Observed Data')
ax1.plot(x_dense, y_fit1, color=RED, lw=2.5, label=f'Linear Fit (d=1):\n$\\hat{{y}} = {p1[0]:.2f}x + {p1[1]:.2f}$')
# Plot residuals
for xi, yi, ypi in zip(x_data, y_data, y_pred1):
    ax1.plot([xi, xi], [yi, ypi], color=RED, linestyle=':', alpha=0.6, lw=1.2)
ax1.set_title('(a) Standard Linear Regression (Underfitting)')
ax1.set_xlabel('Predictor variable ($x$)')
ax1.set_ylabel('Target variable ($y$)')
ax1.legend(loc='upper center', frameon=True)
ax1.grid(True, linestyle='--', alpha=0.5)

# Subplot 2: Quadratic Fit
ax2.scatter(x_data, y_data, color=NAVY, s=40, zorder=3, label='Observed Data')
ax2.plot(x_dense, y_fit2, color=TEAL, lw=2.5, label=f'Quadratic Fit (d=2):\n$\\hat{{y}} = {p2[0]:.2f}x^2 {p2[1]:+.2f}x {p2[2]:+.2f}$')
for xi, yi, ypi in zip(x_data, y_data, y_pred2):
    ax2.plot([xi, xi], [yi, ypi], color=TEAL, linestyle=':', alpha=0.6, lw=1.2)
ax2.set_title('(b) Polynomial Regression (Curvature Captured)')
ax2.set_xlabel('Predictor variable ($x$)')
ax2.set_ylabel('Target variable ($y$)')
ax2.legend(loc='upper center', frameon=True)
ax2.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig(output_dir + '01_linear_vs_nonlinear.png', dpi=300)
plt.close()
print("Figure 1 generated.")

# ==============================================================================
# Figure 2: Visualizing Polynomial Degrees & Shapes
# ==============================================================================
x_vals = np.linspace(-2.2, 2.2, 300)

y_deg1 = 1.5 * x_vals + 0.5
y_deg2 = 1.2 * x_vals**2 - 1.5
y_deg3 = 0.8 * x_vals**3 - 1.8 * x_vals
y_deg4 = 0.5 * x_vals**4 - 2.0 * x_vals**2 + 1.2

fig, axes = plt.subplots(2, 2, figsize=(11, 8))

# Degree 1
axes[0, 0].plot(x_vals, y_deg1, color=NAVY, lw=2.5)
axes[0, 0].set_title('Degree 1: Linear ($d=1$)\n0 Turning Points (Monotonic Line)')
axes[0, 0].set_xlabel('$x$')
axes[0, 0].set_ylabel('$y$')
axes[0, 0].grid(True, linestyle='--', alpha=0.5)
axes[0, 0].axhline(0, color='gray', lw=0.8, linestyle='--')
axes[0, 0].axvline(0, color='gray', lw=0.8, linestyle='--')

# Degree 2
axes[0, 1].plot(x_vals, y_deg2, color=BLUE, lw=2.5)
axes[0, 1].scatter([0], [-1.5], color=RED, s=60, zorder=4)
axes[0, 1].annotate('1 Turning Point\n(Vertex)', xy=(0, -1.5), xytext=(0.3, -2.5),
                    arrowprops=dict(arrowstyle='->', color=RED, lw=1.5), color=RED, fontweight='bold')
axes[0, 1].set_title('Degree 2: Quadratic ($d=2$)\n1 Turning Point (Parabola)')
axes[0, 1].set_xlabel('$x$')
axes[0, 1].set_ylabel('$y$')
axes[0, 1].grid(True, linestyle='--', alpha=0.5)
axes[0, 1].axhline(0, color='gray', lw=0.8, linestyle='--')
axes[0, 1].axvline(0, color='gray', lw=0.8, linestyle='--')

# Degree 3
axes[1, 0].plot(x_vals, y_deg3, color=TEAL, lw=2.5)
axes[1, 0].scatter([-0.866, 0.866], [1.04, -1.04], color=RED, s=60, zorder=4)
axes[1, 0].scatter([0], [0], color=GOLD, s=60, zorder=4)
axes[1, 0].annotate('Inflection\nPoint', xy=(0, 0), xytext=(0.4, 0.5),
                    arrowprops=dict(arrowstyle='->', color=GOLD, lw=1.5), color=GOLD, fontweight='bold')
axes[1, 0].set_title('Degree 3: Cubic ($d=3$)\nUp to 2 Turning Points (S-Shape)')
axes[1, 0].set_xlabel('$x$')
axes[1, 0].set_ylabel('$y$')
axes[1, 0].grid(True, linestyle='--', alpha=0.5)
axes[1, 0].axhline(0, color='gray', lw=0.8, linestyle='--')
axes[1, 0].axvline(0, color='gray', lw=0.8, linestyle='--')

# Degree 4
axes[1, 1].plot(x_vals, y_deg4, color=GOLD, lw=2.5)
axes[1, 1].scatter([-1.414, 0, 1.414], [-0.8, 1.2, -0.8], color=RED, s=60, zorder=4)
axes[1, 1].annotate('3 Turning Points\n(Local Extrema)', xy=(0, 1.2), xytext=(-1.5, 2.2),
                    arrowprops=dict(arrowstyle='->', color=RED, lw=1.5), color=RED, fontweight='bold')
axes[1, 1].set_title('Degree 4: Quartic ($d=4$)\nUp to 3 Turning Points (W / M-Shape)')
axes[1, 1].set_xlabel('$x$')
axes[1, 1].set_ylabel('$y$')
axes[1, 1].grid(True, linestyle='--', alpha=0.5)
axes[1, 1].axhline(0, color='gray', lw=0.8, linestyle='--')
axes[1, 1].axvline(0, color='gray', lw=0.8, linestyle='--')

plt.tight_layout()
plt.savefig(output_dir + '02_polynomial_degrees.png', dpi=300)
plt.close()
print("Figure 2 generated.")

# ==============================================================================
# Figure 3: Underfitting vs Optimal vs Overfitting
# ==============================================================================
np.random.seed(10)
x_sample = np.linspace(-1, 1, 12)
y_true_sample = np.cos(1.5 * np.pi * x_sample)
y_sample = y_true_sample + np.random.normal(0, 0.15, len(x_sample))

x_plot = np.linspace(-1.05, 1.05, 300)
y_true_plot = np.cos(1.5 * np.pi * x_plot)

# Fits
poly_under = np.poly1d(np.polyfit(x_sample, y_sample, 1))
poly_opt = np.poly1d(np.polyfit(x_sample, y_sample, 4))
poly_over = np.poly1d(np.polyfit(x_sample, y_sample, 11))

fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))

# (a) Underfitting
axes[0].plot(x_plot, y_true_plot, '--', color=GRAY, lw=1.5, label='True Function')
axes[0].scatter(x_sample, y_sample, color=NAVY, s=45, zorder=4, label='Training Points')
axes[0].plot(x_plot, poly_under(x_plot), color=RED, lw=2.5, label='Fitted Model ($d=1$)')
axes[0].set_ylim(-1.6, 1.8)
axes[0].set_title('Underfitting (Degree 1)\nHigh Bias, Low Variance', color=RED)
axes[0].set_xlabel('$x$')
axes[0].set_ylabel('$y$')
axes[0].legend(loc='lower center', frameon=True)
axes[0].grid(True, linestyle='--', alpha=0.5)

# (b) Optimal Fit
axes[1].plot(x_plot, y_true_plot, '--', color=GRAY, lw=1.5, label='True Function')
axes[1].scatter(x_sample, y_sample, color=NAVY, s=45, zorder=4, label='Training Points')
axes[1].plot(x_plot, poly_opt(x_plot), color=TEAL, lw=2.5, label='Fitted Model ($d=4$)')
axes[1].set_ylim(-1.6, 1.8)
axes[1].set_title('Optimal Fit (Degree 4)\nBalanced Bias & Variance', color=TEAL)
axes[1].set_xlabel('$x$')
axes[1].set_ylabel('$y$')
axes[1].legend(loc='lower center', frameon=True)
axes[1].grid(True, linestyle='--', alpha=0.5)

# (c) Overfitting
axes[2].plot(x_plot, y_true_plot, '--', color=GRAY, lw=1.5, label='True Function')
axes[2].scatter(x_sample, y_sample, color=NAVY, s=45, zorder=4, label='Training Points')
axes[2].plot(x_plot, poly_over(x_plot), color=GOLD, lw=2.5, label='Fitted Model ($d=11$)')
axes[2].set_ylim(-1.6, 1.8)
axes[2].set_title('Overfitting (Degree 11)\nLow Bias, High Variance (Wild Swings)', color=GOLD)
axes[2].set_xlabel('$x$')
axes[2].set_ylabel('$y$')
axes[2].legend(loc='lower center', frameon=True)
axes[2].grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig(output_dir + '03_underfitting_optimal_overfitting.png', dpi=300)
plt.close()
print("Figure 3 generated.")

# ==============================================================================
# Figure 4: Bias-Variance Trade-off Curve
# ==============================================================================
degrees = np.linspace(1, 10, 100)

# Theoretical curves
bias_sq = 4.0 / (degrees**1.3)
variance = 0.05 * (degrees**1.9)
irreducible_error = 0.5 * np.ones_like(degrees)
test_error = bias_sq + variance + irreducible_error
train_error = bias_sq * 0.7 * np.exp(-0.25 * degrees)

fig, ax = plt.subplots(figsize=(8, 5))

ax.plot(degrees, bias_sq, color=BLUE, lw=2.2, label=r'Squared Bias ($\text{Bias}^2$)')
ax.plot(degrees, variance, color=GOLD, lw=2.2, label=r'Variance ($\text{Var}$)')
ax.plot(degrees, irreducible_error, color=GRAY, lw=1.8, linestyle=':', label=r'Irreducible Error ($\sigma^2$)')
ax.plot(degrees, test_error, color=RED, lw=2.8, label=r'Total Test / Generalization Error')
ax.plot(degrees, train_error, color=TEAL, lw=2.0, linestyle='--', label=r'Training Error')

# Optimal complexity marker
opt_idx = np.argmin(test_error)
opt_deg = degrees[opt_idx]
opt_err = test_error[opt_idx]

ax.axvline(opt_deg, color=NAVY, linestyle='-.', lw=1.5)
ax.scatter([opt_deg], [opt_err], color=RED, s=70, zorder=5)
ax.annotate('Optimal Model Complexity\n(Minimum Generalization Error)',
            xy=(opt_deg, opt_err), xytext=(opt_deg + 0.8, opt_err + 0.8),
            arrowprops=dict(arrowstyle='->', color=NAVY, lw=1.5),
            color=NAVY, fontweight='bold', fontsize=10)

ax.text(2.0, 3.8, 'Underfitting\n(High Bias)', color=BLUE, fontweight='bold', ha='center')
ax.text(8.5, 3.8, 'Overfitting\n(High Variance)', color=GOLD, fontweight='bold', ha='center')

ax.set_xlim(1, 10)
ax.set_ylim(0, 5)
ax.set_title('The Bias-Variance Trade-off in Polynomial Regression')
ax.set_xlabel('Model Complexity (Polynomial Degree $d$)')
ax.set_ylabel('Mean Squared Error')
ax.legend(loc='upper right', frameon=True)
ax.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig(output_dir + '04_bias_variance_tradeoff.png', dpi=300)
plt.close()
print("Figure 4 generated.")

# ==============================================================================
# Figure 5: Level 3 Worked Numerical Example
# ==============================================================================
# Points: (0, 2), (1, 5), (2, 6), (3, 12)
x_pts = np.array([0, 1, 2, 3])
y_pts = np.array([2, 5, 6, 12])
y_hat = np.array([2.35, 3.95, 7.05, 11.65])
res = y_pts - y_hat  # [-0.35, +1.05, -1.05, +0.35]

x_curve = np.linspace(-0.3, 3.3, 200)
y_curve = 2.35 + 0.85 * x_curve + 0.75 * x_curve**2

fig, ax = plt.subplots(figsize=(8, 5.2))

# Plot curve
ax.plot(x_curve, y_curve, color=NAVY, lw=2.8, label=r'Fitted Model: $\hat{y} = 2.35 + 0.85x + 0.75x^2$')

# Plot points
ax.scatter(x_pts, y_pts, color=BLUE, s=70, zorder=5, label='Observed Data $(x_i, y_i)$')
ax.scatter(x_pts, y_hat, color=TEAL, marker='s', s=55, zorder=5, label=r'Predicted Values $\hat{y}_i$')

# Draw residuals
for xi, yi, yhi, ri in zip(x_pts, y_pts, y_hat, res):
    ax.plot([xi, xi], [yi, yhi], color=RED, lw=2.0, linestyle='--')
    sign_str = f'+{ri:.2f}' if ri > 0 else f'{ri:.2f}'
    offset_x = 0.08
    ax.annotate(f'$e = {sign_str}$', xy=(xi, (yi + yhi) / 2),
                xytext=(xi + offset_x, (yi + yhi) / 2),
                color=RED, fontweight='bold', fontsize=10)

ax.set_title('Worked Numerical Example: Quadratic Fit & Residuals')
ax.set_xlabel('Study Hours ($X$)')
ax.set_ylabel('Exam Score ($Y$)')
ax.set_xticks([0, 1, 2, 3])
ax.legend(loc='upper left', frameon=True)
ax.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig(output_dir + '05_worked_example_fit.png', dpi=300)
plt.close()
print("Figure 5 generated.")

# ==============================================================================
# Figure 6: Regularization Comparison (OLS vs Ridge vs Lasso on High Degree)
# ==============================================================================
from sklearn.linear_model import Ridge, Lasso
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.pipeline import Pipeline

np.random.seed(42)
X_train = np.linspace(-2, 2, 14)[:, np.newaxis]
y_train_clean = 0.5 * X_train**3 - X_train**2 + 0.5 * X_train + 1.0
y_train_noisy = y_train_clean + np.random.normal(0, 0.8, size=X_train.shape)
y_train_noisy = y_train_noisy.ravel()

X_test_plot = np.linspace(-2.1, 2.1, 300)[:, np.newaxis]

# Pipeline 1: Pure High Degree Polynomial (Unregularized OLS)
pipe_ols = Pipeline([
    ('poly', PolynomialFeatures(degree=9, include_bias=False)),
    ('scaler', StandardScaler()),
    ('ols', Ridge(alpha=1e-8)) # approximately OLS
])
pipe_ols.fit(X_train, y_train_noisy)
y_pred_ols = pipe_ols.predict(X_test_plot)

# Pipeline 2: Ridge Regularization (L2)
pipe_ridge = Pipeline([
    ('poly', PolynomialFeatures(degree=9, include_bias=False)),
    ('scaler', StandardScaler()),
    ('ridge', Ridge(alpha=10.0))
])
pipe_ridge.fit(X_train, y_train_noisy)
y_pred_ridge = pipe_ridge.predict(X_test_plot)

# Pipeline 3: Lasso Regularization (L1)
pipe_lasso = Pipeline([
    ('poly', PolynomialFeatures(degree=9, include_bias=False)),
    ('scaler', StandardScaler()),
    ('lasso', Lasso(alpha=0.3, max_iter=10000))
])
pipe_lasso.fit(X_train, y_train_noisy)
y_pred_lasso = pipe_lasso.predict(X_test_plot)

fig, ax = plt.subplots(figsize=(9, 5.2))

ax.scatter(X_train, y_train_noisy, color=NAVY, s=50, zorder=5, label='Noisy Data Points ($n=14$)')
ax.plot(X_test_plot, y_pred_ols, color=RED, lw=2.2, linestyle=':', label='Unregularized OLS ($d=9$, Severe Swings)')
ax.plot(X_test_plot, y_pred_ridge, color=TEAL, lw=2.6, label='Ridge $L_2$ Regularization (Smooth & Stable)')
ax.plot(X_test_plot, y_pred_lasso, color=GOLD, lw=2.4, linestyle='--', label='Lasso $L_1$ Regularization (Sparse Selection)')

ax.set_ylim(-7, 7)
ax.set_title('Taming Complex Polynomials: Regularization in Action ($d=9$)')
ax.set_xlabel('Predictor variable ($x$)')
ax.set_ylabel('Target variable ($y$)')
ax.legend(loc='lower center', frameon=True)
ax.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig(output_dir + '06_regularization_comparison.png', dpi=300)
plt.close()
print("Figure 6 generated.")
