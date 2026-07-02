# ------------------------------------------------------------
# analyze_roe.R
#
# Reads roe01.txt (must be in the same directory as this script)
# and computes:
#   1. Column means
#   2. A correlation (correlation matrix + one highlighted pair)
#   3. A simple linear regression using lm()
# ------------------------------------------------------------

# --- 1. Read in the data -------------------------------------
# roe01.txt is whitespace-delimited with a header row
data <- read.table("roe01.txt", header = TRUE)

# Take a quick look at the data
cat("First few rows of data:\n")
print(head(data))

cat("\nColumn names:\n")
print(names(data))

# --- 2. Column means -------------------------------------------
cat("\n--- Column Means ---\n")
col_means <- colMeans(data)
print(col_means)

# --- 3. Correlation ----------------------------------------------
cat("\n--- Correlation Matrix (all variables) ---\n")
cor_matrix <- cor(data)
print(round(cor_matrix, 3))

# Highlight one specific correlation of interest:
# correlation between ROE and ROEt (prior period ROE)
cat("\n--- Correlation between ROE and ROEt ---\n")
cor_ROE_ROEt <- cor(data$ROE, data$ROEt)
print(cor_ROE_ROEt)

# --- 4. Simple linear model ---------------------------------------
# Model: ROE as a function of ROEt (previous period's ROE)
cat("\n--- Simple Linear Model: ROE ~ ROEt ---\n")
fit <- lm(ROE ~ ROEt, data = data)
print(summary(fit))

# Plot the fit
plot(data$ROEt, data$ROE,
     main = "ROE vs ROEt with Fitted Line",
     xlab = "ROEt (prior period ROE)",
     ylab = "ROE",
     pch = 19, col = "steelblue")
abline(fit, col = "red", lwd = 2)

# --- End of script -------------------------------------------------
