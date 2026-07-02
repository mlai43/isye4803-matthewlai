# ------------------------------------------------------------
# analyze_roe.py
#
# Reads roe01.txt (must be in the same directory as this script)
# and computes:
#   1. Column means
#   2. A correlation (correlation matrix + one highlighted pair)
#   3. A simple linear regression using statsmodels
#
# Requires: numpy, pandas, statsmodels, matplotlib
#   pip install numpy pandas statsmodels matplotlib
# ------------------------------------------------------------

import numpy as np
import pandas as pd
import statsmodels.api as sm
import matplotlib.pyplot as plt

# --- 1. Read in the data -------------------------------------
# roe01.txt is whitespace-delimited with a header row
data = pd.read_csv('roe01.txt', sep=r"\s+")

print("First few rows of data:")
print(data.head())

print("\nColumn names:")
print(list(data.columns))

# --- 2. Column means -------------------------------------------
print("\n--- Column Means ---")
col_means = data.mean(axis=0)  # equivalent to np.mean(data.values, axis=0)
print(col_means)

# --- 3. Correlation ----------------------------------------------
print("\n--- Correlation Matrix (all variables) ---")
cor_matrix = data.corr()  # equivalent to np.corrcoef(data.values, rowvar=False)
print(cor_matrix.round(3))

# Highlight one specific correlation of interest:
# correlation between ROE and ROEt (prior period ROE)
print("\n--- Correlation between ROE and ROEt ---")
cor_ROE_ROEt = np.corrcoef(data["ROE"], data["ROEt"])[0, 1]
print(cor_ROE_ROEt)

# --- 4. Simple linear model ---------------------------------------
# Model: ROE as a function of ROEt (previous period's ROE)
print("\n--- Simple Linear Model: ROE ~ ROEt ---")
X = sm.add_constant(data["ROEt"])   # adds an intercept term
y = data["ROE"]

fit = sm.OLS(y, X).fit()
print(fit.summary())

# Plot the fit
plt.figure(figsize=(7, 5))
plt.scatter(data["ROEt"], data["ROE"], color="steelblue", label="Data")
plt.plot(data["ROEt"], fit.predict(X), color="red", linewidth=2, label="Fitted line")
plt.title("ROE vs ROEt with Fitted Line")
plt.xlabel("ROEt (prior period ROE)")
plt.ylabel("ROE")
plt.legend()
plt.tight_layout()
plt.savefig("roe_fit_plot.png", dpi=150)
plt.show()

# --- End of script -------------------------------------------------
