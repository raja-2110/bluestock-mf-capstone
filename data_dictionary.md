# Data Dictionary

## dim_fund

| Column | Description |
|----------|------------|
| amfi_code | Unique AMFI scheme code |
| fund_house | Mutual fund company |
| scheme_name | Name of scheme |
| category | Fund category |
| sub_category | Fund sub-category |
| plan | Direct/Regular |
| risk_category | Risk classification |

---

## fact_nav

| Column | Description |
|----------|------------|
| amfi_code | Scheme code |
| date | NAV date |
| nav | Net Asset Value |

---

## fact_transactions

| Column | Description |
|----------|------------|
| investor_id | Investor identifier |
| transaction_date | Transaction date |
| transaction_type | SIP / Lumpsum / Redemption |
| amount_inr | Transaction amount |

---

## fact_performance

| Column | Description |
|----------|------------|
| return_1yr_pct | One-year return (%) |
| return_3yr_pct | Three-year return (%) |
| return_5yr_pct | Five-year return (%) |
| alpha | Alpha value |
| beta | Beta value |
| sharpe_ratio | Sharpe ratio |
| expense_ratio_pct | Expense ratio (%) |
| aum_crore | Assets under management (₹ crore) |