# Alberta budget tables

Nine tables of Alberta government revenue, spending and debt, typed or extracted from official budget documents. All files are UTF-8 CSV and open in Excel, Google Sheets, pandas or R. Amounts are millions of Canadian dollars, not adjusted for prices or population. A fiscal year runs from April 1 to March 31, so 2024-25 ended on March 31, 2025.

[SUMMARY.md](SUMMARY.md) shows the ranges and trends. The original documents are in [Budget PDFs](../Budget%20PDFs/).

## Files

| File | One row is | Years | Made by |
|---|---|---|---|
| [alberta_surplus_deficit.csv](alberta_surplus_deficit.csv) | A fiscal year of revenue, expense and balance | 2000-01 to 2024-25 | No script found in this repository |
| [ministry_expenses_detail.csv](ministry_expenses_detail.csv) | One operating expense line in one year | 2011-12 to 2024-25 | [extract_ministry_expenses.py](../2011-2025%20Expense%20Analysis/extract_ministry_expenses.py) |
| [ministry_expenses.csv](ministry_expenses.csv) | One of five ministry groups in one year | 2011-12 to 2024-25 | The same script, by adding up the detail |
| [ministry_expenses_wide.csv](ministry_expenses_wide.csv) | A year, with one column per group | 2011-12 to 2024-25 | The same script |
| [fiscal_plan_2026_revenue.csv](fiscal_plan_2026_revenue.csv) | A revenue source | 2024-25 to 2028-29 | [extract_fiscal_plan_2026.py](../2026-2029%20Fiscal%20Plan/extract_fiscal_plan_2026.py) |
| [fiscal_plan_2026_ministry_expenses.csv](fiscal_plan_2026_ministry_expenses.csv) | A ministry's total program expense | 2024-25 to 2028-29 | The same script |
| [fiscal_plan_2026_fiscal_summary.csv](fiscal_plan_2026_fiscal_summary.csv) | A line of the province-wide summary | 2024-25 to 2028-29 | The same script |
| [fiscal_plan_2026_financial_position.csv](fiscal_plan_2026_financial_position.csv) | An asset, debt or net position line | March 31 of 2025 to 2029 | The same script |
| [fiscal_plan_2026_long.csv](fiscal_plan_2026_long.csv) | One value from the first three Fiscal Plan tables | 2024-25 to 2028-29 | The same script |

[alberta_fiscal_overview.md](alberta_fiscal_overview.md) is an older written summary of the first table, with the premier and party for each year.

## Columns

**alberta_surplus_deficit.csv**

| Column | Meaning |
|---|---|
| fiscal_year | Year, as 2024-25 |
| total_revenue_millions | All revenue |
| personal_income_tax_millions, corporate_income_tax_millions, other_tax_revenue_millions, resource_revenue_millions, investment_income_millions, federal_transfers_millions, other_revenue_millions | The seven parts of total revenue. Investment income can be negative. |
| total_expense_millions | All expense |
| program_expense_millions, debt_servicing_millions, pension_provisions_millions | The three parts of total expense. Pension provisions can be negative, and are blank before 2008-09 because that reporting basis left them out. |
| surplus_deficit_millions, fiscal_status | Revenue minus expense, and whether that is a surplus or deficit |
| reporting_basis | Which accounting basis the year uses (see caution 2) |
| source_document | File in Budget PDFs |

Some parts are not printed in the source as separate lines. Other tax revenue before 2008-09 and other revenue from 2008-09 are sums or remainders.

**ministry_expenses_detail.csv, ministry_expenses.csv and ministry_expenses_wide.csv**

| Column | Meaning |
|---|---|
| fiscal_year | Year, as 2024-25 |
| ministry_raw | Ministry name in the source. Names change as ministries are reorganized. A ministry can appear twice in 2019-20 to 2022-23: once for regular spending and once for COVID-19 or recovery plan spending. Add both. |
| ministry_normalized | One of five groups: Advanced Education, Education (K-12), Health, Social Services, Other. The mapping is in the script. |
| operating_expense_millions | Operating expense. Leaves out capital grants, disaster assistance, amortization and debt servicing. |
| raw_ministries | The ministry names added together for a group |
| source | File in Budget PDFs, except for the first two years (see Sources) |
| total_operating | Sum of the five groups (wide table only) |

**fiscal_plan_2026 tables**

| Column | Meaning |
|---|---|
| Category, Section, Item, Ministry | The line in the Fiscal Plan |
| Year columns | Actual is a final result, Budget is the plan passed for that year, Forecast is the latest estimate for that year, Estimate is the 2026-27 budget, and Target is a later plan |
| At March 31 columns | Balance on that date |
| Table, Fiscal Year, Value ($ millions) | Long table only: which table the value came from, the year and its type, and the value |

These tables contain subtotals and totals beside their parts. Leave out rows with "total" in the name before adding up. Two rows are percentages, not millions: "Operating expense % change", which is also in the long table, and "Net debt to GDP".

## Sources

Many files in Budget PDFs are named "Budget" but are annual reports or year-end results. This matters because they hold actual results, not plans. Page numbers count from the first page of the PDF.

| Fiscal year | File in Budget PDFs | What it is | Ministry table |
|---|---|---|---|
| 2011-12 and 2012-13 | Not in this repository | [Budget 2012 Fiscal Plan](https://open.alberta.ca/dataset/f81b6318-5563-42a6-9074-79f8d9dd5071/resource/d7105925-1519-4d3c-84a4-f6e2f26d1645/download/fiscal-plan-complete.pdf), retrieved December 26, 2026 | page 114 |
| 2013-14 | 2013-2014 Annual Report.pdf | 2013-14 Annual Report | page 14 |
| 2014-15 | 2014-2015 Annual Report.pdf | 2014-15 Annual Report | page 12 |
| 2015-16 | 2015-2016 Annual Report.pdf | 2015-16 Annual Report | page 12 |
| 2016-17 | 2016-2017 Budget.pdf | 2016-17 Annual Report | page 14 |
| 2017-18 | 2017 Budget.pdf | 2017-18 Annual Report | page 16 |
| 2018-19 | 2018-19 Budget.pdf | 2018-19 Final Results | page 6 |
| 2019-20 | 2019-20 Budget.pdf | 2019-20 Final Results | page 7 |
| 2020-21 | 2020-21 Budget.pdf | 2020-21 Final Results | page 7 |
| 2021-22 | 2021-22 Budget.pdf | 2021-22 Final Results | page 7 |
| 2022-23 | 2022-2023 Budget.pdf | 2022-23 Final Results | page 7 |
| 2023-24 | tbf-goa-2023-2024 Budget.pdf | 2023-24 Final Results | page 7 |
| 2024-25 | 2024-2025 Budget.pdf | 2024-25 Final Results | page 7 |

- **First two ministry years:** the source column says "2012-2013 Budget.pdf (page 114)". The file with that name here is the 2012-13 Annual Report, whose page 114 is blank. The figures are on page 114 of the Budget 2012 Fiscal Plan linked above.
- **Surplus and deficit table:** the historical tables are on page 27 of 2011-2012 Budget.pdf, page 15 of 2018-19 Budget.pdf and page 14 of 2024-2025 Budget.pdf.
- **Fiscal Plan tables:** Government of Alberta, Fiscal Plan 2026-29, February 26, 2026, pages 19 and 150 to 153 according to the extraction script. The document is not in this repository, and a direct link was not found.
- The retrieval dates of the files in Budget PDFs were not recorded.

## Cautions

1. **Ministry spending is not on one basis across all years.** The 2014-15 Annual Report gives total operating expense of 38,947 for 2014-15, which is the figure used here. One year later, the 2015-16 Annual Report restates the same year as 42,047. So 2015-16 is up 4,238 from 2014-15 in this table, but only 1,142 in the government's own comparison. Advanced Education is affected most: 2,695 became 4,966. Growth measured across 2014-15 and 2015-16 mixes real change with this reporting change.
2. **The province-wide history changes basis in 2008-09.** Earlier years use the Fiscal Plan basis and leave out some public bodies and pension costs.
3. **The first two ministry years are not final results.** 2011-12 is a forecast and 2012-13 is a budget estimate. The 2012-13 Annual Report (page 12) gives final totals of 34,096 and 36,312, compared with 34,175 and 36,526 here. Every later year, including 2024-25, is a final result.
4. **Later reports restate earlier years.** Each year here comes from its own year's report, so it can differ from the comparison column in the next report.
5. **Two tables measure ministries differently.** ministry_expenses files hold operating expense. fiscal_plan_2026_ministry_expenses.csv holds total program expense, which is larger. The long table files those rows under "Operating", but they are total program expense too.
6. **Small rounding gaps are normal.** Parts can differ from published totals by up to 4 million.
7. **One ministry line combines two.** Executive Council in 2014-15 is 56, which is Executive Council (24) plus International and Intergovernmental Relations (32) in the report. Both belong to the Other group, so group totals are unaffected.
8. **"COVID-19 Other" covers several ministries.** The 2019-20 report says its line includes Health, Advanced Education, Education and Treasury Board. These tables put all "COVID-19 Other" lines in the Other group.

## Checking and updating

```
python Data/explore_data.py          # check the tables and rewrite SUMMARY.md
python Data/explore_data.py --check  # check only, as GitHub does
```

It needs only Python. It checks for repeated rows, unexpected blanks, text in number columns, parts that do not add up, and tables that disagree with each other.

GitHub also fails any change to a data file that Casper has not approved. See [AGENTS.md](../AGENTS.md).
