-- 1 Top 5 funds by AUM
SELECT scheme_name, aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;

-- 2 Funds with expense ratio < 1%
SELECT scheme_name, expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1;

-- 3 Top 5 one-year returns
SELECT scheme_name, return_1yr_pct
FROM fact_performance
ORDER BY return_1yr_pct DESC
LIMIT 5;

-- 4 Average AUM
SELECT AVG(aum_crore)
FROM fact_performance;

-- 5 Highest Sharpe Ratio
SELECT scheme_name, sharpe_ratio
FROM fact_performance
ORDER BY sharpe_ratio DESC
LIMIT 5;

-- 6 Lowest Beta Funds
SELECT scheme_name, beta
FROM fact_performance
ORDER BY beta ASC
LIMIT 5;

-- 7 Highest Alpha Funds
SELECT scheme_name, alpha
FROM fact_performance
ORDER BY alpha DESC
LIMIT 5;

-- 8 Average Expense Ratio
SELECT AVG(expense_ratio_pct)
FROM fact_performance;

-- 9 Top 5 Funds by 5-Year Return
SELECT scheme_name, return_5yr_pct
FROM fact_performance
ORDER BY return_5yr_pct DESC
LIMIT 5;

-- 10 Average 3-Year Return
SELECT AVG(return_3yr_pct)
FROM fact_performance;