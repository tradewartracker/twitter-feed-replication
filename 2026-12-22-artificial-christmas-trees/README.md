# Artificial Christmas trees and the tariffs, October 2026

Replication package for the post of **22 December 2026** (text and link in
`tweet.md`). Two charts were posted, both in the one post:

| File | What it shows |
|---|---|
| `chart_1_trees_cumulative.png` | The number of artificial Christmas trees the US imported from all sources, as a running total from January to December of each calendar year, 2023 to 2026 |
| `chart_2_tariff_all_sources_vs_china.png` | The effective tariff rate (calculated duties ÷ customs value) on those trees, monthly from January 2024, from all sources and from China |

## Reproduce

```
pip install pandas matplotlib
python make_charts.py
```

`make_charts.py` reads `data.csv` and rewrites the two PNGs. On the machine
that produced the post (matplotlib 3.10.6, pandas 2.3.3) the output is
byte-identical to the shipped files. Other versions may differ in font
rendering, not in the data.

## Data (`data.csv`)

One row per source-month, January 2023 to October 2026, 92 rows (two sources,
46 months).

| Column | Meaning |
|---|---|
| `source` | `All sources` (the Census total for all countries) or `China` |
| `month` | Calendar month, `YYYY-MM` |
| `trees` | Number of artificial Christmas trees imported in the month |
| `imports_usd` | Customs value of those trees, US dollars |
| `duties_usd` | Calculated duties on them, US dollars |
| `tariff_rate_pct` | `100 * duties_usd / imports_usd` |
| `trees_year_to_date` | Running total of `trees` from January of the same calendar year |

The script recomputes the last two columns from the first three; they are in
the file so the charts can be read off it without the script. Chart 1 draws
`trees` for `All sources` only. Chart 2 draws the rate for both sources from
January 2024. China's tree counts are in the file but on neither chart.

**The product is two 10-digit HTS lines, added together:**

| HTS10 | Description | US imports, all sources, 2024 | Trees, 2024 |
|---|---|---:|---:|
| 9505.10.40.10 | Artificial Christmas trees, of plastics | $470.0M | 20.76M |
| 9505.10.50.10 | Artificial Christmas trees, of other materials | $34.2M | 2.22M |

Both lines are counted in number of trees. They are the only two lines Census
names as artificial Christmas trees. The other lines under 9505.10 (glass,
wood and other ornaments, nativity scenes, and other Christmas articles of
plastics or of other materials) are not in the file.

## Source and vintage

- **US Census Bureau**, monthly merchandise trade by HTS10 and country (the
  data behind the FT900 release and USA Trade Online), imports for
  consumption: first quantity, customs value and calculated duties.
- **Vintage:** the October 2026 release (FT900 published 8 December 2026).
  The 2026 months were pulled on 2026-12-08; the 2023 to 2025 months were
  pulled on 2026-08-13 and carry the revisions published up to then. Census
  revises monthly data, so a fresh pull will not match this file exactly.
- Quantities, values and duties are the Census total row for each line, not
  the sum of rate-provision components.

## How to read it, and what it cannot tell you

- **The figures behind chart 1**, all sources:

  | Year | Trees, whole year | Trees, Jan to Oct | Customs value, Jan to Oct | Value per tree | Duties ÷ value, Jan to Oct |
  |---|---:|---:|---:|---:|---:|
  | 2023 | 22.19M | 21.26M | $417.9M | $19.66 | 0.00% |
  | 2024 | 22.98M | 21.36M | $464.1M | $21.73 | 0.00% |
  | 2025 | 14.77M | 13.02M | $187.3M | $14.38 | 22.65% |
  | 2026 | not yet published | 13.04M | $178.6M | $13.70 | 9.41% |

- **How to read chart 1.** Each line is one calendar year and climbs as the
  year's trees arrive. A line's last point is the year's total. The 2026 line
  stops at October, the latest month published.
- **The season.** Most trees arrive from July to October: 88.7% of the year's
  total in 2023, 86.8% in 2024 and 76.9% in 2025. By the end of October 95.8%,
  92.9% and 88.2% of the year's trees had landed. So the 2026 line is most of
  the year but not all of it.
- **"About 23 million trees" in the post.** 22.98M in 2024 and 22.19M in 2023.
- **"Cut imports by 45 percent" in the post.** Chart 1 ends at 13.0M trees for
  January to October 2026, against 23.0M for the whole of 2024: 43.3% lower.
  That sets ten months against twelve. Over the same ten months the fall is
  39.0% (13.04M against 21.36M), and 2025, the last complete year, was 35.7%
  below 2024 (14.77M against 22.98M). November and December added 1.62M trees
  in 2024 and 1.74M in 2025.
- **2026 is level with 2025.** January to October 2026 is 0.1% above the same
  months of 2025. The 2026 line ran behind until September (9.35M against
  10.49M) and caught up in October, when 3.69M trees arrived against 2.53M in
  October 2025.
- **What the file can and cannot say about the cause.** Imports of these
  trees rose in every year from 2017 (12.2M) to 2024, and fell by more than a
  third in 2025, the first year they paid any duty. The file holds imports
  and duties only. It cannot separate the tariff from other causes, such as
  stock that retailers carried over from 2024 or weaker demand.
- **In dollars the fall is larger.** The customs value for January to October
  went from $464.1M in 2024 to $178.6M in 2026, down 61.5%, because the value
  per tree fell from $21.73 to $13.70. Customs value is the price paid to the
  foreign seller. It leaves out freight, the duty and the retail margin.
- **"Most are small" in the post.** The count is trees of every size,
  tabletop trees included; the data have no size breakdown. Shipping weight
  gives a rough idea. It is reported for vessel and air shipments, which
  carried 92% to 95% of the value from China. Spread over every tree from
  China it comes to 4.64 kg a tree in January to October 2024, 4.41 kg in
  2025 and 4.57 kg in 2026: about 10 pounds with the packaging.
- **The trees did not get smaller.** The weight per tree from China is about
  the same in 2026 as in 2024, while the customs value per kilogram of those
  shipments fell from $4.40 to $2.45. The data do not say why: lower prices
  from suppliers, cheaper trees of the same weight and lower declared values
  would all look the same.
- **Chart 2.** These trees paid no duty in 2023 or 2024, from China included:
  `duties_usd` is zero in every month of both years. The first duty is in
  February 2025. In October 2026 trees from China paid 12.5% and trees from
  all sources 10.6%.
- **How China's rate got there.** The steps match the announced actions by
  date and by rate. The data do not say which duty an entry paid.

  | Months | China's rate | Action in force |
  |---|---:|---|
  | Jun to Oct 2025 | 28.1% to 30.0% | 10% reciprocal duty plus 20% fentanyl duty, after the US-China joint statement of May 2025 |
  | Nov 2025 to Jan 2026 | 21.9%, 20.0%, 19.2% | Fentanyl duty cut to 10% in November 2025 |
  | Feb to Jun 2026 | 8.8% to 10.7% | The duties above were revoked on 20 February 2026, after the Supreme Court ruled that IEEPA does not authorize tariffs; a 10% Section 122 surcharge ran from 24 February to 23 July |
  | Aug to Oct 2026 | 12.2%, 12.5%, 12.5% | Section 301 forced-labor action from 24 July 2026: 12.5% on China |

  The dates are from the timeline in the
  [Tracking U.S. Tariffs](https://github.com/tradewartracker/trade-war-redux-2025)
  repository (`METHODOLOGY.md`).
- **The spike is a small month.** China's rate was 58.4% in May 2025, on
  $1.6M of imports. The duty on China changed within April 2025 and again
  within May 2025, so each month's rate is an average over entries at
  different rates.
- **July 2026.** China's rate fell to 5.4% in the month the Section 122
  surcharge ended and the Section 301 duty began. Of the $23.3M of trees from
  China that month, $10.8M entered free under a chapter 99 provision and
  $12.1M paid 10.5%. The data do not say which provision the free entries
  used. In August $0.07M entered that way.
- **Off-season months rest on little trade.** Imports from China were between
  $0.2M and $0.3M a month from January to April 2026. The all-sources rate of
  2.9% in February and 2.0% in March 2026 is an average over about $1.0M and
  $0.9M of imports, of which $0.7M and $0.8M came from other countries and
  paid no duty.
- **Why the all-sources rate is below China's.** In October 2026 trees from
  countries other than China were $13.8M and paid 5.3% on average: $6.5M from
  Mexico paid nothing, and $4.8M from Cambodia and $1.5M from Indonesia paid
  10.0%.
- **Duties paid.** $46.9M in 2025, 22.33% of the customs value, of which
  $39.3M on trees from China. $16.8M in January to October 2026, 9.41% of the
  value, of which $14.4M on trees from China.
- **Other countries did not fill the gap.** Trees from China were 18.99M in
  January to October 2024, 10.60M in the same months of 2025 and 10.73M in
  2026. Trees from everywhere else were 2.36M, 2.42M and 2.31M. China's share
  of the count was 89.5% in 2024, 81.9% in 2025 and 82.3% in January to
  October 2026; its share of the customs value was 88.1%, 67.3% and 73.0%.
- **The next sources.** In January to October 2026 Cambodia shipped 1.00M
  trees, Mexico 0.93M and Indonesia 0.15M, against 0.64M, 1.15M and 0.34M in
  the same months of 2024. Indonesia's trees carry a customs value of $113
  each, against $12 for China's.
- **The effective rate is not the statutory rate.** It is calculated duties
  divided by customs value for goods entered in the month.
- The split by HTS line, the years before 2023, the shipping weights, the
  July 2026 split by provision and the figures for countries other than China
  come from the underlying HTS10 data; they cannot be recomputed from
  `data.csv`.
- Nothing is seasonally adjusted. The dashed rule on chart 2 marks January
  2025 (the start of the 2025 tariff era, for orientation). The y-axes start
  at zero.

Charts are in the house style of [tradewartracker.com](https://tradewartracker.com).
