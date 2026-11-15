# 📉 Customer Churn Analysis

**Who is cancelling, why, and how much revenue is at risk?**
An end-to-end analysis of a subscription business using SQL, Python and pandas.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-data%20analysis-150458?logo=pandas&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-database-003B57?logo=sqlite&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-notebook-F37626?logo=jupyter&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-visualisation-4C72B0)

---

## 🎯 Why this project

Subscription businesses lose money quietly: a customer cancels, and the monthly revenue goes with them.
I wanted to answer three practical questions that a retention or product team would ask:

1. How many customers are we losing, and how much revenue does that represent?
2. Which segments (plan, contract, acquisition channel) churn the most?
3. Do support problems (complaints, escalations, low satisfaction) show up before a customer leaves?

## 📊 Headline numbers

| Metric | Value |
|---|---|
| Customers analysed | 21 |
| **Churn rate** | **28.6%** (6 customers) |
| Retention rate | 71.4% |
| Revenue at risk (monthly charges from churned customers) | 73.94, about 19% of total monthly charges |
| Average revenue per user (ARPU) | 18.85 |
| Escalation rate | 19.0% |
| Average complaints per customer | 0.43 |

## 🔍 Key findings

**1. Basic-plan customers leave the most.** Churn is 60% on Basic, 22% on Standard and 14% on Premium.

![Churn by plan](images/01_churn_by_plan.png)

**2. Monthly contracts are the biggest risk.** 5 of 9 monthly-contract customers cancelled, against 1 of 12 on annual contracts.

![Churn by contract type](images/02_churn_by_contract.png)

**3. Support problems are an early warning.** Every customer who escalated a complaint went on to cancel, and no customer without a complaint did. Escalations have a 0.77 correlation with churn, and 5 of the 6 churned customers gave a satisfaction score of 30 or lower.

**4. Referral sign-ups churned most.** 5 of 6 referral customers cancelled, while none of the 9 organic customers did. This is worth checking on more data: it may point to how referrals are incentivised or onboarded.

**5. Reasons are mixed.** Competitors, price, content and streaming quality each appear, so there is no single fix.

| | |
|---|---|
| ![Cancellations by month](images/03_monthly_churn_trend.png) | ![Cancellation reasons](images/04_cancellation_reasons.png) |

**6. The churn score separates the groups cleanly.** Churned customers scored 76 to 99 and retained customers scored 3 to 62, so the score works as a ready-made risk flag for a retention team.

![Correlation heatmap](images/05_correlation_heatmap.png)

## 💡 What I would recommend

- Offer a discount or incentive to move **monthly customers onto annual plans**.
- Treat any **escalated complaint as a retention case** and follow up quickly.
- Review the **onboarding and incentives for referral customers**.
- Look at the **Basic plan's value** against what customers expect for the price.

## 🛠️ How I did it

1. **Load** three tables from a SQLite database (`customer`, `subscription`, `support`) straight into pandas.
2. **Clean**: standardise gender labels, convert dates, fill missing countries from the state, and drop empty columns.
3. **Engineer features**: build a `Churn_Flag`, count complaints per customer, and merge all tables on `customerid`. Customers with several complaints caused duplicate rows, so I kept each customer's latest complaint.
4. **Calculate KPIs**: churn and retention rate, ARPU, tenure, revenue at risk, escalation rate.
5. **Segment risk** into low, medium and high from the churn score.
6. **Visualise** with matplotlib and seaborn (trends, bar charts, correlation heatmap, pivot tables).

## 🗂️ Data

The SQLite database has three tables, joined on `customerid`.

| Table | Contents |
|---|---|
| `db_customer` | Name, country, state, gender, date of birth |
| `db_subscription` | Start and renewal dates, plan, contract type, monthly charges, CLTV, churn score, cancellation date and reason |
| `db_support` | Complaint date, escalation (Y/N), CSAT score |

The cleaned, merged dataset is in [`data/churn_cleaned_data.csv`](data/churn_cleaned_data.csv).

**Data notes**
- The sample has only 21 customers, so the results are directional and the method is the main point.
- One Premium customer pays 92.99 a month against about 23 for the rest of the plan. It looks like an outlier and pushes ARPU up.
- The `subscription_type` value `Refferal` is spelled that way in the source data and was kept as is.

## 📁 Repository structure

```
customer-churn-analysis/
├── README.md
├── requirements.txt
├── notebooks/
│   └── churn_analysis.ipynb      # full analysis with commentary
├── data/
│   ├── customer_churn.db         # source SQLite database
│   └── churn_cleaned_data.csv    # cleaned and merged dataset
├── images/                       # charts used in this README
└── scripts/
    └── generate_charts.py        # rebuilds the README charts
```

## ▶️ Run it yourself

```bash
git clone https://github.com/<your-username>/customer-churn-analysis.git
cd customer-churn-analysis
pip install -r requirements.txt
jupyter notebook notebooks/churn_analysis.ipynb
```

To rebuild the charts: `python scripts/generate_charts.py`

## 🧰 Skills shown

SQL (SQLite) · Python · pandas · data cleaning · feature engineering · KPI design · exploratory analysis · data visualisation (matplotlib, seaborn) · business storytelling

## 🔭 Next steps

- Repeat the analysis on a larger dataset to test whether these patterns hold.
- Train a simple classification model (logistic regression or a decision tree) to predict churn.
- Build a Power BI or Tableau dashboard on top of the cleaned data.

---

**Urvashi Kori** · Data / Research Analyst
🔗 [LinkedIn](https://linkedin.com/in/urvashi07)
