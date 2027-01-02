# Insurance market sizes: sources and method

Compiled 19 August 2026, updated 2 January 2027 (2024 and 2025 US lines, 2025 global pools, restated 2024 reinsurance). All values in USD billions, one decimal.

**How the January 2027 figures were read.** Publisher sites were blocked from the research environment. Every figure added in that update was read in a web search excerpt of the named source, not in the publisher's full document. None came from the publisher's own file. Check them against the originals before relying on the last digit. (The secondary summary of NAIC direct premiums used elsewhere in the notebook supplies no cell in these two files.)

Two rules govern every cell below:

1. A non-blank cell traces to a named public source listed here.
2. Where no reputable public figure could be found, the cell is **blank**. No cell has been filled by extrapolation, trend-fitting, or judgement.

Cells that are arithmetic on sourced numbers (a sum, a published percentage share applied to a published total, a currency conversion at the stated rate) are marked **derived** and the arithmetic is shown.

---

## Global FX assumption

EUR figures use two rates. 1.0824 is one fixed rate for all data years up to 2024, whatever year the report itself used. 1.13 is the 2025 average and applies to 2025 only:

| Data years | Rate | Applies to |
|---|---|---|
| 2021 to 2024 | EUR 1 = USD **1.0824** (2024 annual average, used as a fixed rate) | Allianz reports of 2022 to 2025 |
| 2025 | EUR 1 = USD **1.13** (2025 annual average, 1.1300) | Allianz report of 2026 |

Both are annual averages of the ECB euro reference rate (Deutsche Bundesbank, *Exchange rate statistics*; the 2025 average is also in the Bank of Finland table of average annual rates).

Each Allianz report is published at *constant* exchange rates of its own year: the 2025 report uses 2024 rates and the 2026 report uses 2025 rates. The 2025 figures must therefore be converted at the 2025 average. An earlier version of this file used 1.0824 for 2025 as well, which understated the three 2025 pools by about 4%. The 2021 to 2023 figures come from vintages stated at earlier rates, and still use 1.0824 so that those points stay as first compiled.

**Consequence to be aware of:** levels are not comparable *across* Allianz vintages. Allianz reports EUR 7.0trn of global premium for 2024 (2025 report) and EUR 6.9trn for 2025 (2026 report) while simultaneously reporting +7.1% growth in 2025. The apparent decline is a rebasing artefact, not a contraction. In the CSV the 2024 to 2025 change also contains the move from 1.0824 to 1.13, so it is not a growth rate either. Use Allianz's own 2025 growth rates: life +6.9%, p&c +3.8%, health +12.3%.

---

# Deliverable 1: US P&C market sizes

File: `insurance_us_pc_market_sizes_2020_2025.csv`

## Primary source for all Net premiums written rows

Insurance Information Institute (Triple-I), table **"Net Premiums Written By Line, Property/Casualty Insurance"**, archived vintages at <https://www.iii.org/table-archive/21227>.
Underlying data: **NAIC statutory annual statement data, sourced from S&P Global Market Intelligence**.

- 2020 values are taken from the **2018-2020** vintage of that table (values stated in USD millions).
- 2024 values are taken from the **2022-2024** vintage, or from the 2024 column of the **2023-2025** vintage where that revises it.
- 2025 values are from Triple-I, with one exception (commercial auto, AM Best). See the second table below.
- 2021, 2022 and 2023 values are taken from the **2021-2023** vintage (values stated in USD thousands despite the table's "$ millions" caption; the "Total, all lines" of $715,937,546 for 2021 confirms the unit, reconciling to $715.9bn).

All these are **actual / reported** statutory figures, not estimates or projections.

### Per-row detail (USD bn, converted from the source units)

| Row | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | Source line item |
|---|---|---|---|---|---|---|---|
| Private Passenger Auto | 243.7 | 252.9 | 268.0 | 306.6 | 345.9 | 359.7 | "Private passenger auto" (liability + collision/comprehensive) |
| Commercial Auto | 39.9 | 46.6 | 51.7 | 55.8 | 61.8 | 65.8 | "Commercial auto" (liability + collision/comprehensive) |
| Homeowners | 97.0 | 103.4 | 113.9 | 128.0 | 145.7 | 160.1 | "Homeowners multiple peril" |
| Workers Compensation | 42.5 | 43.1 | 47.5 | 48.0 | 46.3 | 45.6 | "Workers compensation" (excludes the separate "Excess workers compensation" line) |
| Other/General Liability | 69.4 | 84.6 | 94.2 | 95.6 | 98.8 | 106.6 | "Other liability" |
| Commercial Multi-Peril | 41.0 | 43.7 | 48.4 | 54.6 | 58.3 | 61.2 | "Commercial multiple peril" |
| Commercial Property - Fire | 13.2 | 15.6 | 16.5 | 21.0 | 23.8 | 23.2 | "Fire" |
| Commercial Property - Allied Lines | 13.2 | 14.8 | 15.7 | 19.4 | 20.0 | 19.9 | "Allied lines" |
| Commercial Property - Fire + Allied (combined) | 26.4 | 30.3 | 32.1 | 40.4 | 43.8 | 43.1 | **derived**: Fire + Allied lines, summed at source precision then rounded |
| Inland Marine | 14.9 | 17.6 | 21.2 | 22.7 | 20.1 | 21.1 | "Inland marine" |
| Medical Professional Liability | 9.0 | 10.0 | 10.6 | 11.0 | 11.8 | 12.3 | "Medical professional liability" |

### Source per row, 2024 and 2025

Source values are in USD thousands unless stated. "Lines table" is the Triple-I table named above; "Standard lines" is Triple-I, *Standard Lines Premiums*, <https://www.iii.org/publication/commercial-insurance/what-it-does/lines-of-business/standard-lines-premiums>.

| Row | 2024 source | 2025 source |
|---|---|---|
| Private Passenger Auto | Lines table, 345,889,358 | Lines table, 359,654,755. Matches the sum of liability and collision/comprehensive on Triple-I's *Auto insurance* page |
| Commercial Auto | Lines table, 61,801 (USD millions) | **AM Best, not Triple-I**: USD 65.8bn, +6% (Risk & Insurance, <https://riskandinsurance.com/commercial-auto-underwriting-results-show-signs-of-long-awaited-improvement-am-best/>) |
| Homeowners | Lines table, 145,689,078 | **Footnote on Triple-I's *Homeowners and renters insurance* page, not the lines table**: USD 160.1bn, <https://www.iii.org/fact-statistic/facts-statistics-homeowners-and-renters-insurance>. Consistent with the 9.9% growth Triple-I reports for 2025 |
| Workers Compensation | Lines table, USD 46.3bn. Equals NCCI's total including state funds | Triple-I, 45,629,472 |
| Other/General Liability | Lines table, USD 98.8bn | Standard lines, 106,570,346 |
| Commercial Multi-Peril | Standard lines, 58,301,810 | Standard lines, 61,195,234 |
| Commercial Property - Fire | Revised value, 23,761,635 (first published as 23,650,777) | Triple-I, 23,209,624 |
| Commercial Property - Allied Lines | Revised value, 19,997,235 (first published as 19,996,360) | Triple-I, 19,938,220 |
| Commercial Property - Fire + Allied (combined) | **derived**: 43,758,870 | **derived**: 43,147,844 |
| Inland Marine | Revised value, 20,147,562, excludes pet | Triple-I, 21,064,009, excludes pet |
| Medical Professional Liability | Lines table, 11,751,133 | Standard lines, 12,328,745 |

The combined Fire + Allied row is computed from unrounded source values, so it will not always equal the sum of the two rounded rows above it (2020: 13,196.2 + 13,156.8 = 26,353.0 thousand-USD-millions, rounding to 26.4, not 26.2). **Do not sum the two component rows and the combined row together.**

### Definitional caveats on the NPW rows

- **Net, not direct.** These are premiums *after* reinsurance transactions. NAIC and S&P Global also publish direct premiums written (DPW) by line, which are materially larger (2024 industry DPW was $1.05trn against industry NPW of roughly $0.93trn). Do not mix the two series.
- **Excludes state funds.** The Triple-I table footnote states "After reinsurance transactions, excludes state funds." Note one apparent inconsistency worth flagging: the table's 2023 workers compensation figure of $48.0bn matches NCCI's *state-fund-inclusive* total for 2023 ($48.0bn) rather than its private-carrier figure ($43.0bn). Treat the workers compensation row as state-fund-inclusive when comparing to NCCI.
- **Total does not tie to other published totals.** The table's own footnote: "May not match total premiums shown elsewhere in this book because of the use of different exhibits from S&P Global Market Intelligence." For context, the same period has at least four published industry NPW totals: Triple-I/S&P $857.4bn for 2023; NAIC $863.4bn (2023) and $934.8bn (2024, from the *2024 Full Year Results* release — later revised to $938.7bn in the NAIC year-end 2025 snapshot, see below); Verisk/APCIA $926bn (2024); Triple-I "at a glance" $932.5bn (2024).
- **Inland marine breaks in 2024.** From the 2024 data year, pet insurance is reported as a separate NAIC line of business and is no longer inside inland marine (NAIC, *2024 Market Share Reports for Property/Casualty Groups and Companies*, technical notes). Inland marine 2024 onward is therefore not comparable to 2020-2023 on a like-for-like basis. AM Best put pet premium at roughly $4bn to $4.5bn for 2024.

### How the 2024 and 2025 cells were filled

These cells were blank in the August 2026 version, because the newer Triple-I vintages could not be read then. They were filled in January 2027 from search excerpts of the 2022-2024 and 2023-2025 vintages and related Triple-I pages. No NPW cell is blank now.

- The 2025 column mixes two publishers and two Triple-I pages. Commercial auto and homeowners are the exceptions shown above, so a 2025 total of these rows is approximate.
- All values are reported results, not forecasts. Triple-I's December 2025 forecast of 11.8% homeowners growth was not used.
- All rows are net premiums. No direct premium was substituted.

Related figures, for cross-checking:

- **Industry NPW total, Triple-I (actual).** $933.6bn (2024), $980.3bn (2025).
- **Industry NPW totals (actual).** NAIC: $934.8bn (2024), $863.4bn (2023). NAIC year-end 2025 snapshot: $976.8bn (2025), $938.7bn (2024), $863.4bn (2023), $781.7bn (2022), $719.9bn (2021). Sources: NAIC, *U.S. Property & Casualty and Title Insurance Industries 2024 Full Year Results*; NAIC 2025 year-end industry snapshot.
- **Workers compensation NPW 2024 (actual).** NCCI *2025 State of the Line Guide*: $41.6bn private carriers, $46.3bn including state funds. NCCI's basis is NAIC Insurance Expense Exhibit Part II, net of reinsurance. Total P&C net written premium for private carriers: $927.1bn (2024), $852bn (2023).
- **2024 DPW by line (actual, wrong metric for this table, not used).** S&P Global Market Intelligence, March 2025: private auto $358.8bn, homeowners $169.6bn, commercial auto $70.9bn, workers compensation $55.4bn, "other liability" $123.3bn, three commercial property lines combined $104.0bn. NAIC's own 2024 report gives personal auto liability $182.4bn, personal auto physical damage $158.5bn, homeowners $173.2bn, fire $31.8bn, allied lines $31.2bn, other liability occurrence $83.6bn, other liability claims-made $40.4bn, commercial MP non-liability $45.5bn, commercial MP liability $21.6bn, commercial auto liability $54.6bn, commercial auto physical damage $16.4bn, workers compensation $57.5bn.

## Cyber row

Metric is **Direct premiums written**, not NPW, as specified. Cyber is reported through the NAIC Cybersecurity Insurance Coverage Supplement to the P&C annual statement, which collects DWP only.

Source: **NAIC, *Report on the Cybersecurity Insurance Market*, 2025 edition**, Figure 2 ("Direct Written Premium ... Does not Include Alien Surplus Lines"), <https://content.naic.org/sites/default/files/inline-files/2025_Cybersecurity_Insurance%20Report.pdf>. Actual / reported.

| Year | Figure 2 value (USD) | CSV value |
|---|---|---|
| 2020 | 2,753,782,002 | 2.8 |
| 2021 | 4,827,263,153 | 4.8 |
| 2022 | 7,264,592,270 | 7.3 |
| 2023 | 7,248,231,390 | 7.2 |
| 2024 | 7,082,935,371 | 7.1 |
| 2025 | about 7.46bn (2026 edition, see below) | 7.5 |

The 2025 value is from **NAIC, *Report on the Cybersecurity Insurance Market*, 2026 edition**, <https://content.naic.org/sites/default/files/2026-report-cybersecurity-insurance-market.pdf>: USD 7.46bn for US-domiciled insurers, the same scope as Figure 2. It was read in search excerpts rounded to USD 0.01bn.

Caveats:

- **Scope: US-domiciled insurers only.** Including alien surplus lines carriers writing in the US, the same report's Figure 1 gives $4.07bn (2020), $6.54bn (2021), $9.69bn (2022), $9.84bn (2023), $9.14bn (2024). The 2026 edition gives about $9.46bn for 2025, up 3.5%. The US-domiciled series was chosen because it is the statutory filing basis and matches the `geo = US` convention of the rest of the file. If the notebook wants the full addressable US cyber pool, use the Figure 1 series instead and say so.
- **Internal inconsistency in the source.** Figure 3 of the same report gives slightly different domestic totals for the early years ($2,774.5m for 2020, $4,795.8m for 2021, $7,237.2m for 2022) against Figure 2. The differences are under 0.8%. Figure 2 was used because it is the report's own five-year comparable series.
- **2024 definition change.** From the 2024 filing year the supplement replaced the stand-alone/package split with a primary/excess/endorsement split, and dropped identity-theft reporting. Totals remain comparable; the sub-splits do not.
- **Package cyber premium is partly estimated by filers.** The NAIC only required package cyber DWP to be filed "if available or estimable." Aon's 2023 market update put roughly 18% of reported package cyber premium as filer-estimated rather than exactly broken out.

---

# Deliverable 2: global premium pools

File: `insurance_global_market_size_proxies_2020_2025.csv`

## Structural notes

**These are proxy estimates, not statutory actuals.** Every cell in this file is either a published market estimate or simple arithmetic on one.

**Total rows.** Each segment carries a `... (total)` subsegment row alongside its component rows. **Do not sum a total row together with its component rows.** The totals are included because they are better sourced than the component splits for most years.

**Segment definitions differ between the two anchor sources, and that is the main driver of the bands:**

- **Swiss Re Institute (sigma)** splits the world into *life* and *non-life*, and allocates all accident and health business to **non-life**, regardless of which carrier type writes it. So sigma's "non-life" = this file's Health + Property & Casualty.
- **Allianz Research (Global Insurance Report)** splits into *life*, *p&c* and *health* as three separate segments, closer to this file's structure. Japan is a known exception: Allianz reports Japanese health inside life (third-sector products).
- Neither is wrong. The Health and P&C bands are wide for 2024 precisely because the two houses draw the health/P&C line differently. For 2025 only Allianz is used, so **the fall in Health from 2024 (2015.8) to 2025 (1907.4) is a change of source, not a decline**.

**Reinsurance double-counts primary premium.** The Reinsurance segment measures premium ceded by primary carriers to reinsurers. That premium is already inside the Life, Health and P&C pools as gross/direct written premium. **Reinsurance must not be added to the other three segments to get a world total.**

**Basis: gross/direct written premium.** Swiss Re's world series is explicitly "before reinsurance transactions." Allianz reports gross written premiums. This is the opposite convention to Deliverable 1, which is net of reinsurance. The two files are not summable.

## Band method

`low` and `high` span the reputable published estimates found for that cell. Where only one estimate exists, the band is set to **±2.5%** of the point estimate. That figure is not arbitrary: it is the observed magnitude of Swiss Re's own vintage-to-vintage revisions to the same year (2020 life was revised from $2,797.4bn to $2,727.2bn, a 2.6% move; 2021 life from $2,997.6bn to $2,940.3bn, 1.9%). Single-source bands are flagged below.

Where a source published a figure rounded to EUR 0.1trn, the band spans ±EUR 50bn (±EUR 100bn for the health rounding) converted at the stated rate, rather than ±2.5%.

Point estimates are the midpoint of the band where two independent sources (or two vintages) disagree, and the sourced value itself where only one source exists. Life 2022 is the one variation: its point is the midpoint of the two estimates, because its band is a rounding band.

**Corrections, January 2027.** Three point values in the tables below did not match the CSV: Life 2021 (said 2940.3), All reinsurance 2022 (said 364.0) and Life reinsurance 2023 (said 99.5). The CSV values are the band midpoints, as the rule above requires, so the tables now show those. The CSV was not changed for these three cells.

## Source inventory

| Tag | Source | Coverage used |
|---|---|---|
| SR-a | Swiss Re Institute *sigma* world DPW series, republished by Triple-I at <https://www.iii.org/table-archive/20964> (vintages cite *sigma* 3/2024 and the sigma database) | World life and non-life totals, 2020-2023, USD, actual/reported |
| SR-b | Swiss Re Institute, *sigma* 2/2025, "World insurance in 2025: a riskier, more fragmented world order" | 2024 non-life volume and line-of-business split (Figure 16); life/savings-risk shares (Figure 22); 2025 non-life forecast USD 4.8trn |
| SR-c | Swiss Re Institute, *sigma* 5/2024 and press release 19 Nov 2024 | Global life premium pool USD 3.1trn in 2024 |
| SR-d | Swiss Re Institute, *sigma* 3/2025, "Growing stronger: Property & Casualty market adapts to riskier world" | "USD 2.4 trillion global property and casualty insurance market" (2024), used as a cross-check |
| AZ-22 | Allianz Global Insurance Report 2022 | 2021: total EUR 4.2trn, life EUR 2.5trn, p&c EUR 1.7trn (no separate health segment in this vintage) |
| AZ-23 | Allianz Global Insurance Report 2023 | 2022: total EUR 5.6trn, life EUR 2.6trn, p&c EUR 1.8trn, health EUR 1.1trn |
| AZ-24 | Allianz Global Insurance Report 2024 | 2023: total EUR 6.2trn, life EUR 2,620bn, p&c EUR 2,153bn, health EUR 1,427bn |
| AZ-25 | Allianz Global Insurance Report 2025 | 2024: total EUR 7.0trn, life EUR 2,902bn, p&c EUR 2,424bn, health EUR 1,682bn |
| AZ-26 | Allianz Global Insurance Report 2026 | 2025: total EUR 6.9trn, life EUR 2,861bn, p&c EUR 2,320bn, health EUR 1,688bn. Published 28 May 2026, <https://www.allianz.com/content/dam/onemarketing/azcom/Allianz_com/economic-research/publications/specials/en/2026/may/28-05-2026-Global-Insurance-report-AZ.pdf>, read in search excerpts |
| SR-e | Swiss Re Institute, *sigma* 2/2026, World insurance | 2025 world premiums USD 8,479bn and non-life USD 4.8trn. Cross-check only, no cell uses it. Read in search excerpts |
| ATL | Atlas Magazine, *Reinsurance Reports* / "Global reinsurance market" statistics, compiled from 143-148 reinsurers' accounts | Global reinsurance GWP 2022-2023, and the 2024 non-life and life rows |
| ATL-26 | Atlas Magazine, *World's largest reinsurers: top 20*, 2025 data, 161 reinsurers, <https://www.atlas-mag.net/en/articles/worlds-largest-reinsurers-top-20> | Reinsurance total 2025 and restated 2024. Read in search excerpts |
| BBK | Deutsche Bundesbank, *Exchange rate statistics*, ECB euro reference rates | EUR/USD annual averages: 1.0824 (2024), 1.1300 (2025) |
| III | Triple-I by-line tables and pages (see Deliverable 1) | US NPW by line, 2020-2025 |
| AMB | AM Best, commercial auto results, via Risk & Insurance | US commercial auto NPW 2025 |
| NAIC | NAIC cybersecurity insurance reports, 2025 and 2026 editions | US cyber DWP, 2020-2025 |

## Row-by-row

### Life, All life products (total)

| Year | Point | Low | High | Basis |
|---|---|---|---|---|
| 2020 | 2762.3 | 2727.2 | 2797.4 | SR-a, two vintages of the same year: $2,727,176m (2019-2021 vintage) and $2,797,437m (2018-2020 vintage). Point = midpoint. Actual/reported, revised. |
| 2021 | 2851.8 | 2706.0 | 2997.6 | SR-a two vintages: $2,940,266m (*sigma* 3/2024) and $2,997,569m (earlier). Low = AZ-22 EUR 2,500bn **derived** × 1.0824. Point = midpoint of the band. The current sigma vintage alone is 2940.3. |
| 2022 | 2813.6 | 2760.1 | 2868.4 | SR-a $2,813,032m; AZ-23 EUR 2.6trn **derived** × 1.0824 = 2814.2, with ±EUR 50bn rounding band. Point = midpoint of the two. |
| 2023 | 2862.5 | 2835.9 | 2889.0 | SR-a $2,888,998m; AZ-24 EUR 2,620bn **derived** × 1.0824 = 2835.9. Point = midpoint. |
| 2024 | 3120.6 | 3100.0 | 3141.1 | SR-c USD 3.1trn (estimated at time of publication); AZ-25 EUR 2,902bn **derived** × 1.0824 = 3141.1. Point = midpoint. |
| 2025 | 3232.9 | 3152.1 | 3313.8 | AZ-26 EUR 2,861bn **derived** × 1.13. Single-source ±2.5% band. **Estimated.** |

**2025 caveat:** AZ-26 is stated at 2025 exchange rates while AZ-25 is stated at 2024 rates, and the two are converted at different rates here. The step from 2024 to 2025 (+3.6%) is therefore not growth; Allianz reports +6.9%. No Swiss Re USD-native 2025 life figure was found; *sigma* 2/2026 was read only in excerpts, which gave the world and non-life totals. *sigma* 2/2025 gives USD 3.5trn for 2026 and USD 5.1trn for 2035, both forecasts.

### Life, Savings and annuities / Risk protection

Populated for **2020 and 2024 only**.

Shares are from SR-b Figure 22, "shares of savings and risk premiums": savings 77.8% / risk 22.2% in 2020, savings 79.5% / risk 20.5% in 2024. **Derived**: share applied to the Life total point, low and high above.

- 2020: 0.778 × 2762.3 = 2149.1 savings; 0.222 × 2762.3 = 613.2 risk.
- 2024: 0.795 × 3120.6 = 2480.9 savings; 0.205 × 3120.6 = 639.7 risk.

2021, 2022, 2023 and 2025 are **blank on purpose**. In SR-b, Swiss Re publishes the savings/risk split as a chart with labels only on 2020, 2024 and 2028F. Interpolating a share for the intervening years would be inventing a precise figure, so those cells are left empty. The 2028F share (savings 79.7% / risk 20.3%) is available if a forecast row is ever wanted.

Note this split is savings-vs-protection, not the individual/group/annuity cut suggested in the brief. It was chosen because it is the split Swiss Re actually publishes; no comparable public individual/group/annuity global series was found.

### Health, Private health (all products)

| Year | Point | Low | High | Basis |
|---|---|---|---|---|
| 2020 | blank | | | No public global health premium pool found for 2020. AZ-22 did not yet report health as a separate segment. |
| 2021 | blank | | | Same. |
| 2022 | 1190.6 | 1136.5 | 1244.8 | AZ-23 EUR 1.1trn **derived** × 1.0824, ±EUR 50bn rounding band. **Estimated.** |
| 2023 | 1544.6 | 1506.0 | 1583.2 | AZ-24 EUR 1,427bn **derived** × 1.0824. Single-source ±2.5%. **Estimated.** |
| 2024 | 2015.8 | 1820.6 | 2211.0 | Low = AZ-25 EUR 1,682bn **derived** × 1.0824. High = SR-b Figure 16 health block, USD 2,211bn. Point = midpoint. **Estimated.** |
| 2025 | 1907.4 | 1859.8 | 1955.1 | AZ-26 EUR 1,688bn **derived** × 1.13. Single-source ±2.5%. **Estimated.** Allianz alone, so not comparable with the 2024 midpoint; Allianz reports +12.3%. |

**The 2024 band is wide (21% from low to high) and that is the honest answer, not a data error.** Swiss Re allocates all accident and health business to non-life and counts the full US private health pool; Allianz's health segment is drawn more narrowly and puts Japanese third-sector business in life. Any figure inside that band is defensible depending on which definition the notebook wants.

No sub-split of Health is provided. Neither anchor source publishes a global private-health versus supplemental/third-sector breakdown, so the suggested two-way split could not be sourced.

### Property & Casualty, All P&C lines (total)

| Year | Point | Low | High | Basis |
|---|---|---|---|---|
| 2020 | blank | | | AZ-22 covers 2021 forward; no separate 2020 p&c figure found on a consistent basis. Swiss Re's 2020 non-life ($3,489.6bn to $3,564.7bn) cannot be split into health and P&C without a 2020 global health figure, which is also blank above. |
| 2021 | 1840.1 | 1786.0 | 1894.2 | AZ-22 EUR 1.7trn **derived** × 1.0824, ±EUR 50bn rounding band. **Estimated.** |
| 2022 | 1948.3 | 1894.2 | 2002.4 | AZ-23 EUR 1.8trn **derived** × 1.0824, ±EUR 50bn rounding band. **Estimated.** |
| 2023 | 2330.4 | 2272.1 | 2388.7 | AZ-24 EUR 2,153bn **derived** × 1.0824. Single-source ±2.5%. **Estimated.** |
| 2024 | 2508.4 | 2393.0 | 2623.8 | Low = SR-b, non-life total 4,604 less health 2,211 = 2,393 (**derived**, and independently corroborated by SR-d's "USD 2.4 trillion global P&C market"). High = AZ-25 EUR 2,424bn **derived** × 1.0824. Point = midpoint. **Estimated.** |
| 2025 | 2621.6 | 2556.1 | 2687.1 | AZ-26 EUR 2,320bn **derived** × 1.13. Single-source ±2.5%. **Estimated.** Same cross-vintage FX rebasing caveat as the Life 2025 row. Swiss Re's non-life total for 2025 is USD 4.8trn (SR-e), including health, and is not used. |

### Property & Casualty, Motor / Property / Liability / Specialty and other

Populated for **2024 only**.

Source: SR-b **Figure 16**, "Global non-life premiums market share and volumes in 2024, by lines of business (USD billion)." The figure reports eight blocks summing to 4,604, matching Swiss Re's stated 2024 non-life total of USD 4.6trn, with shares of 48% health, 28% personal lines, 24% commercial lines:

- Health 2,211 (48.0% of 4,604)
- Personal lines: motor 725, property 340, other 225 (sum 1,290 = 28.0%)
- Commercial lines: property 296, liability 253, other 305, motor 249 (sum 1,103 = 24.0%)

CSV rows are **derived** by combining personal and commercial:

- Motor = 725 + 249 = **974.0**
- Property = 340 + 296 = **636.0**
- Liability = **253.0** (commercial only; Swiss Re does not report a personal liability block)
- Specialty and other = 305 + 225 = **530.0**
- These four sum to 2,393, which is the P&C 2024 low bound above.

**Band is ±5%, wider than the ±2.5% default, and here is why.** These values were read off a chart's data labels rather than from a tabulated series, and the assignment of individual labels to individual blocks is partly inferred from reading order. The block totals are firm (the personal-lines pair 340 + 225 = 565 reconciles exactly to 28% less motor, and the commercial four reconcile exactly to 24%), but the personal-versus-commercial attribution of the property and motor components carries some risk. Verify against Swiss Re's sigma explorer before relying on the personal/commercial cut.

2020 to 2023 and 2025 are blank: Swiss Re publishes this line-of-business decomposition only for the current data year in the public report, and no equivalent prior-year split was found in a public source.

### Reinsurance

Source: **ATL** (Atlas Magazine reinsurance statistics, compiled from the published accounts of 143 reinsurers for 2023 and 148 for 2024) and **ATL-26** (161 reinsurers) for the 2025 total and the restated 2024 total. The totals mix gross written premium with IFRS 17 reinsurance revenue. This is a company-accounts aggregation, not a regulator series, and the reinsurer sample changes year to year.

| Row | Year | Point | Low | High | Basis |
|---|---|---|---|---|---|
| All reinsurance (total) | 2022 | 382.0 | 364.0 | 400.0 | **Derived** from ATL "2023 GWP of $378.543bn, up 4% on 2022" = 363.98. High = a separate Atlas vintage quoted as $400bn for 2022. The two vintages genuinely disagree; the band spans both and the point is its midpoint. **Estimated.** |
| All reinsurance (total) | 2023 | 378.5 | 369.1 | 388.0 | ATL $378.543bn. Single-source ±2.5%. Actual/reported for the sample. |
| All reinsurance (total) | 2024 | 397.7 | 387.8 | 407.7 | ATL-26 $397.738bn, **restated** by Atlas from $394.694bn. Single-source ±2.5%. Actual/reported for the sample. |
| All reinsurance (total) | 2025 | 423.3 | 412.7 | 433.9 | ATL-26 $423.290bn. Single-source ±2.5%. Actual/reported for the sample. |
| Non-life reinsurance | 2022 | 256.7 | 250.3 | 263.1 | ATL $256.7bn. Single-source ±2.5%. |
| Non-life reinsurance | 2023 | 277.0 | 275.0 | 279.0 | Two ATL vintages: $279bn (2023 report, 136 reinsurers, 73.7% of total) and $275bn (2024 report, restated). Point = midpoint. |
| Non-life reinsurance | 2024 | 293.0 | 285.7 | 300.3 | ATL $293bn, 148 companies, 74% of total. Single-source ±2.5%. |
| Life reinsurance | 2023 | 101.5 | 99.5 | 103.5 | **Derived** from ATL "2024 life premiums of $101.5bn, up 2% from the previous year" = 99.5. High = 378.5 total less 275.0 non-life = 103.5, the alternative implied value. Point = midpoint. **Estimated.** |
| Life reinsurance | 2024 | 101.5 | 99.0 | 104.0 | ATL $101.5bn across 74 life-writing reinsurers. Single-source ±2.5%. |

The 2024 non-life and life rows keep the earlier Atlas vintage (293.0 + 101.5 = 394.5), because no restated split was found. They do not sum to the restated total.

2020 and 2021 are blank, and so are the 2025 non-life and life rows: no 2025 split was found. For 2021 two Atlas vintages imply materially different levels (roughly $384bn against a level consistent with $364bn for 2022) and the discrepancy could not be resolved to a band worth publishing.

Other reinsurance datapoints found but **not** used, because they measure capital rather than premium: Gallagher Re puts global reinsurance dedicated capital at USD 769bn at full-year 2024, up 5.4%. AM Best's "World's 50 Largest Reinsurers" ranks individual carriers (Swiss Re USD 36.2bn reinsurance revenue in 2024, Munich Re USD 32.6bn, Berkshire Hathaway USD 26.9bn GWP, Lloyd's USD 23.5bn) but does not publish a market total on a single accounting basis; note AM Best's own caveat that IFRS 17 and non-IFRS 17 filers are ranked on different measures and are not directly comparable.

---

## Summary of what is deliberately missing

| Gap | Reason |
|---|---|
| Global Life savings/risk split, 2021-2023 and 2025 | Swiss Re labels the chart only for 2020, 2024 and 2028F. |
| Global Health, 2020 and 2021 | Allianz introduced health as a separate segment from its 2023 report; no earlier global pool found. |
| Global P&C total, 2020 | Requires a 2020 global health figure to net off Swiss Re non-life; that figure is itself unsourced. |
| Global P&C line split, all years except 2024 | Swiss Re publishes the decomposition only for the current data year. |
| Reinsurance total, 2020 and 2021 | 2021 vintages conflict irreconcilably; 2020 not found. |
| Non-life reinsurance, 2020, 2021 and 2025 | No figure found for 2025; earlier years as for the total. |
| Life reinsurance, 2020, 2021, 2022 and 2025 | No figure found. |
