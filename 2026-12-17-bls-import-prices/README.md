# US import prices from the BLS: capital goods, computers, chips, and electronics by origin, November 2026

Replication package for the posts of **17 December 2026** (text and links in
`tweet.md`): a thread of three posts, then a separate post 42 minutes later.
Five charts were posted:

| File | Post | What it shows |
|---|---|---|
| `chart_1_all_imports_ex_petroleum.png` | 1 | The BLS import price index for all imports excluding petroleum, 2010 to November 2026 |
| `chart_2_capital_goods.png` | 2 | Import prices of capital goods excluding autos, and of the same goods also excluding computers, peripherals and semiconductors |
| `chart_3_computers_and_semiconductors.png` | 3 | Import prices of computers, peripherals and accessories, and of semiconductors |
| `chart_4_chips_by_origin.png` | 4 | Import prices of semiconductors and other electronic components (NAICS 3344) by origin: four BLS country groups, 2019 to November 2026 |
| `chart_5_electronics_by_origin.png` | 4 | Import prices of all computer and electronic products (NAICS 334) by origin: the same four groups, Mexico and China |

Every index is rebased so that its average over 2024 is 100.

The other packages in this repository use Census trade data. This one uses
price indexes from the US Bureau of Labor Statistics (BLS).

## Reproduce

```
pip install pandas matplotlib
python make_charts.py
```

`make_charts.py` reads `data.csv` and rewrites the five PNGs. On the machine
that produced the posts (matplotlib 3.10.6, pandas 2.3.3) the output is
byte-identical to the shipped files. Other versions may differ in font
rendering, not in the data.

The images in the posts are a few pixels smaller than these files (1343 or
1344 by 779 against 1350 by 780). They appear to be on-screen copies of the
same figures, trimmed to the drawing.

## Data (`data.csv`)

One row per series-month, 2,190 rows, 15 series. The five series of charts 1
to 3 run from January 2006 to November 2026 (250 months each). The ten series
of charts 4 and 5 run from January 2019 to November 2026 (94 months each). No
series has a value for October 2025.

| Column | Meaning |
|---|---|
| `chart` | The chart that draws the series, 1 to 5. Each series is on one chart |
| `series_id` | BLS series ID |
| `series` | Short name of the series |
| `month` | Calendar month, `YYYY-MM` |
| `bls_index` | The index as BLS publishes it, on BLS's own base period |
| `index_2024_100` | `100 * bls_index /` the series' average `bls_index` over the twelve months of 2024 |

The script recomputes the last column from `bls_index`; it is in the file so
the charts can be read off it without the script. Charts 1 to 3 start in 2010;
the file starts in 2006 because those charts were drawn from the whole series.

**The series:**

| Chart | Series ID | BLS series | BLS base |
|---|---|---|---|
| 1 | `EIUIREXPET` | BEA end use: all imports excluding petroleum | 2000 = 100 |
| 2 | `EIUIR2` | BEA end use 2: capital goods, except automotive | 2000 = 100 |
| 2 | `EIUIR2EXCOM` | Capital goods, excluding computers, peripherals, and semiconductors | 2000 = 100 |
| 3 | `EIUIR213COM` | Computers, peripherals, accessories and parts, excluding semiconductors | 2000 = 100 |
| 3 | `EIUIR21320` | BEA end use 21320: semiconductors | 2000 = 100 |
| 4 | `EIUCOOASZ3344`, `EIUCOPRIMZ3344`, `EIUCOASEANZ3344`, `EIUCOINDUSZ3344` | NAICS 3344, semiconductor and other electronic component manufacturing, by origin | June 2012 = 100 (ASEAN: December 2018 = 100) |
| 5 | `EIUCOOASZ334`, `EIUCOPRIMZ334`, `EIUCOASEANZ334`, `EIUCOINDUSZ334`, `EIUCOMEXZ334`, `EIUCOCHNZ334` | NAICS 334, computer and electronic product manufacturing, by origin | June 2012 = 100 |

All are monthly and not seasonally adjusted. Titles and base periods are from
the BLS series catalog (`download.bls.gov/pub/time.series/ei/ei.series`).

**The origins in charts 4 and 5** are BLS's own groups. The members, as the
key inside each chart lists them:

| Code in the series ID | Group | Members |
|---|---|---|
| `OAS` | Asian NICs (newly industrialized countries) | Hong Kong, Singapore, South Korea, Taiwan |
| `PRIM` | Pacific Rim | The four Asian NICs plus China, Japan, Malaysia, Philippines, Indonesia, Australia, New Zealand, Brunei, Macao, Papua New Guinea |
| `ASEAN` | ASEAN | Vietnam, Malaysia, Thailand, Singapore, Philippines, Indonesia, Cambodia, Brunei, Laos, Myanmar |
| `INDUS` | Industrialized countries | Western Europe, Canada, Japan, Australia, New Zealand, South Africa |
| `MEX`, `CHN` | Mexico, China | Single countries |

## Source and vintage

- **US Bureau of Labor Statistics**, International Price Program: monthly
  import price indexes. Charts 1 to 3 use the series by BEA end-use category.
  Charts 4 and 5 use the series by NAICS industry and locality of origin.
- **Vintage:** pulled from the BLS public data API on 17 December 2026, the
  day the thread says the November 2026 figures came out. The series of
  charts 1 to 3 were pulled at 15:43 UTC and those of charts 4 and 5 at 16:34
  UTC. The latest month is November 2026.
- BLS revises each month's import price indexes in the three months after
  first publication, so a fresh pull will not match the last months of this
  file exactly.
- The series IDs work as they are in the BLS public API
  (`https://api.bls.gov/publicAPI/v2/timeseries/data/`).

## How to read it, and what it cannot tell you

- **The figures behind the five charts** (index, 2024 average = 100):

  | Chart | Series | Nov 2026 | On Nov 2025 | Since Dec 2025 |
  |---|---|---:|---:|---:|
  | 1 | All imports excluding petroleum | 108.2 | +6.7% | +6.3% |
  | 2 | Capital goods, excluding autos | 113.5 | +11.8% | +11.8% |
  | 2 | Also excluding computers and semiconductors | 104.4 | +2.9% | +3.0% |
  | 3 | Computers, peripherals and accessories | 137.2 | +35.1% | +34.8% |
  | 3 | Semiconductors | 124.6 | +20.8% | +20.6% |
  | 4 | NAICS 3344, Asian NICs | 175.4 | +63.3% | +63.3% |
  | 4 | NAICS 3344, Pacific Rim | 162.4 | +57.1% | +57.6% |
  | 4 | NAICS 3344, ASEAN | 119.0 | +4.7% | +4.9% |
  | 4 | NAICS 3344, Industrialized countries | 106.4 | +7.8% | +8.0% |
  | 5 | NAICS 334, Asian NICs | 147.4 | +43.0% | +43.2% |
  | 5 | NAICS 334, Pacific Rim | 122.4 | +24.7% | +24.7% |
  | 5 | NAICS 334, ASEAN | 110.3 | +8.3% | +8.3% |
  | 5 | NAICS 334, Industrialized countries | 106.7 | +2.1% | +2.3% |
  | 5 | NAICS 334, Mexico | 105.7 | +3.9% | +4.1% |
  | 5 | NAICS 334, China | 99.0 | +4.3% | +4.2% |

- **These are prices, not trade values, and they leave out duties.** A BLS
  import price is the price paid to the foreign seller, before any tariff.
  That is what "measured before #tariffs" in post 1 means. A tariff moves
  these indexes only if the foreign seller changes the price.
- **The rebasing.** Each series is divided by its own 2024 average, so every
  line passes through 100 in 2024 (the dotted line). The charts compare how
  far prices have moved, not how expensive one group is next to another.
- **October 2025 is missing.** BLS published no value for that month in any
  of these series. The lines run straight from September to November 2025.
  The labels at the end of each line compare November 2026 with November 2025.
- **"Overall import prices" in post 1.** Chart 1 draws all imports excluding
  petroleum, not the all-imports index. It was 6.7% above a year earlier in
  November 2026; in November 2025 that figure was 0.7%. The last month with a
  12-month change this large was April 2022. From 2010 to 2019 the 12-month
  change averaged +0.4% and never passed +5.5%.
- **"Capital goods are up nearly 12% yoy" in post 2.** 11.8%. It is the
  largest 12-month change in the file, which gives 12-month changes from
  January 2007. From 2010 to 2019 the 12-month change averaged −0.4% and
  never passed +1.6%.
- **"Excluding AI-related categories" in post 2.** The second line of chart 2
  is the BLS index for capital goods excluding computers, peripherals and
  semiconductors. It was 2.9% above a year earlier. This is a BLS category,
  not a classification of AI-related products: it removes computers,
  peripherals and semiconductors whatever they are used for, and nothing else.
- **"Strong relative to pre-2020 period" in post 2.** From 2010 to 2019 that
  index's 12-month change averaged +0.3%, and was at or above +2.9% in 11 of
  the 120 months, with a peak of +4.1% in July 2011. The last month at this
  pace before 2026 was February 2023.
- **Post 3, computers.** The index was 137.2 in November 2026, 35.1% above a
  year earlier and its highest since May 2008. It had fallen 19.0% from
  January 2010 to December 2025, and 6.0% from November 2016 to December 2025.
- **Post 3, semiconductors.** The index was 124.6, 20.8% above a year
  earlier. It had fallen 18.0% from January 2010 to December 2025, and was
  about flat from November 2016 to December 2025 (+1.5%). Before 2026 the last
  month at or above the current level was February 2010. October 2026 was
  slightly higher, at 124.9.
- **Charts 1 to 3 and charts 4 and 5 use different classifications.**
  "Semiconductors" in chart 3 is a BEA end-use category. NAICS 3344 in chart 4
  is wider: semiconductors and other electronic components, which takes in
  memory modules and circuit boards. Solid-state drives are not in NAICS 3344;
  they are in NAICS 334, chart 5.
- **The origin groups overlap.** The Pacific Rim contains all four Asian NICs
  and China. Singapore is in the Asian NICs, the Pacific Rim and ASEAN. Japan
  is in the Pacific Rim and the industrialized countries. So the lines are
  not parts that add up to a total, and the Pacific Rim line (+57.1% in
  chart 4) is not evidence separate from the Asian NICs line (+63.3%).
- **"Components from Taiwan and South Korea" in post 4.** The fastest line in
  both charts is the Asian NICs: Hong Kong, Singapore, South Korea and Taiwan
  together. Its NAICS 3344 index rose from 108.7 in January 2026 to 175.4 in
  November, and 10.1% in the last month alone. The file has no separate
  series for Taiwan or South Korea, so it cannot say how much of the rise
  comes from each.
- **ASEAN in chart 4.** The index stepped from 97.9 in July 2025 to 113.7 in
  August 2025 and has risen slowly since. The step is now more than twelve
  months back, which is why the 12-month change is only +4.7%.
- **China in chart 5.** The index for electronics from China was 99.0 in
  November 2026, below its 2024 average, and 4.3% above a year earlier.
- **What the file cannot say.** It holds price indexes only: no quantities,
  no trade values and no product detail below each series. It shows where
  import prices rose and by how much, not why.
- Nothing is seasonally adjusted. The dashed rules mark July 2018 (the first
  tariffs on China), February 2020 (COVID) and January 2025 (the start of the
  2025 tariff era), for orientation; charts 4 and 5 start in 2019, after the
  first. The y-axes do not start at zero.

Charts are in the house style of [tradewartracker.com](https://tradewartracker.com).
