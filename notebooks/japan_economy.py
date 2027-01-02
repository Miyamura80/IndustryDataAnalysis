import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _(mo):
    mo.md(r"""
    # Japan economy snapshot (2025 nominal GDP basis)

    - Base used here: Japan's calendar 2025 nominal GDP, JPY 672.1T, from the Cabinet Office's 2020-benchmark accounts, whose annual revision came out in December 2026. The fiscal 2025 figure (April 2025 to March 2026) is different: JPY 679.5T.
    - 2024 is now put at JPY 641.0T, so 2025 grew about 4.8%. The JPY 609.3T that this page used before was an older 2024 estimate. About half of the step from 609.3 to 672.1 is revision, so do not read it as a growth rate.
    - Sector slices are older approximate shares multiplied by 2025 GDP. The shares were reconstructed for the 2024 version of this page and have not been updated.
    - These are GDP-equivalent sector sizes, not company TAM estimates.
    - Company nodes use the latest reported fiscal year (mostly the year ended March 2026) and are illustrative scale markers, not sector shares.
    """)
    return


@app.cell
def _():
    import csv
    from pathlib import Path

    return csv, Path


@app.cell
def _():
    import plotly.graph_objects as go

    return (go,)


@app.cell
def _(go, mo):
    sector_data_japan = [
        {
            "segment": "Manufacturing",
            "share_percent": 20.6,
            "value_trillion_yen": 138.5,
        },
        {
            "segment": "Real estate",
            "share_percent": 11.0,
            "value_trillion_yen": 73.9,
        },
        {
            "segment": "Wholesale & retail trade",
            "share_percent": 12.5,
            "value_trillion_yen": 84.0,
        },
        {
            "segment": "Professional, scientific & technical",
            "share_percent": 9.2,
            "value_trillion_yen": 61.8,
        },
        {
            "segment": "Health & social work",
            "share_percent": 8.3,
            "value_trillion_yen": 55.8,
        },
        {
            "segment": "Finance & insurance",
            "share_percent": 4.8,
            "value_trillion_yen": 32.3,
        },
        {
            "segment": "Construction",
            "share_percent": 5.3,
            "value_trillion_yen": 35.6,
        },
        {
            "segment": "Transport & postal",
            "share_percent": 5.3,
            "value_trillion_yen": 35.6,
        },
        {
            "segment": "Public administration",
            "share_percent": 4.9,
            "value_trillion_yen": 32.9,
        },
        {
            "segment": "Information & communications",
            "share_percent": 4.6,
            "value_trillion_yen": 30.9,
        },
        {"segment": "Other services", "share_percent": 4.4, "value_trillion_yen": 29.6},
        {"segment": "Education", "share_percent": 3.6, "value_trillion_yen": 24.2},
        {
            "segment": "Utilities, water, waste",
            "share_percent": 2.6,
            "value_trillion_yen": 17.5,
        },
        {
            "segment": "Accommodation & food services",
            "share_percent": 1.8,
            "value_trillion_yen": 12.1,
        },
        {
            "segment": "Agriculture, forestry & fishing",
            "share_percent": 1.0,
            "value_trillion_yen": 6.7,
        },
        {"segment": "Mining", "share_percent": 0.1, "value_trillion_yen": 0.7},
    ]

    pie_labels_japan = [entry["segment"] for entry in sector_data_japan]
    pie_values_japan = [entry["value_trillion_yen"] for entry in sector_data_japan]
    pie_customdata_japan = [entry["share_percent"] for entry in sector_data_japan]

    pie_fig_japan = go.Figure(
        data=[
            go.Pie(
                labels=pie_labels_japan,
                values=pie_values_japan,
                customdata=pie_customdata_japan,
                hole=0.4,
                textinfo="label+percent",
                texttemplate="<b>%{label}</b><br>JPY %{value:.1f}T<br>%{percent}",
                hovertemplate=(
                    "<b>%{label}</b><br>"
                    "GDP-equivalent size: JPY %{value:.1f}T<br>"
                    "Older approximate share: %{customdata:.1f}%<br><extra></extra>"
                ),
            )
        ]
    )

    pie_fig_japan.update_layout(
        title="Japan economy by sector (older approximate shares x 2025 nominal GDP, JPY trillions)",
        annotations=[
            dict(
                text="GDP-equivalent<br>sector mix",
                x=0.5,
                y=0.5,
                font_size=14,
                showarrow=False,
            )
        ],
        showlegend=True,
    )

    mo.ui.plotly(pie_fig_japan)
    return


@app.cell
def _(mo):
    mo.md(r"""
    Notes on the pie:
    - Each slice is an older approximate share multiplied by JPY 672.1T, the 2025 nominal GDP. It is not a published 2025 sector value.
    - The Cabinet Office published 2025 industry shares on 22 December 2026, but only the three-group totals could be read for this update: primary 1.1%, secondary 25.7%, tertiary 73.2% (2024: 1.0%, 24.4%, 74.7%). The older shares used here add up to 1.0%, 26.0% and 73.0%, so the broad mix is close.
    - Single slices can be further off. For example, manufacturing was 19.0% in 2024 in the JILPT international comparison table, against 20.6% here.
    - The official shares are of total value added by industry, which differs slightly from GDP. Real estate includes the imputed rent of owner-occupied homes.
    - This is an economy map, not an investable-market map: it mixes public, private, nonprofit, and imputed activity.
    - Manufacturing is still the largest single sector, but the combined service sectors are much larger.
    """)
    return


@app.cell
def _(Path, go, mo):
    import json

    icicle_base_dir = (
        Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    )
    icicle_candidate_paths = [
        icicle_base_dir / "data" / "japan_economy_nodes.json",
        Path.cwd() / "notebooks" / "data" / "japan_economy_nodes.json",
    ]

    japan_nodes_path = next(
        (path for path in icicle_candidate_paths if path.exists()), None
    )
    if japan_nodes_path is None:
        icicle_tried_paths = ", ".join(str(path) for path in icicle_candidate_paths)
        raise FileNotFoundError(
            f"Japan economy nodes file not found (tried: {icicle_tried_paths})"
        )

    with japan_nodes_path.open("r", encoding="utf-8") as japan_nodes_file:
        japan_nodes = json.load(japan_nodes_file)

    icicle_labels_japan = [node["label"] for node in japan_nodes]
    icicle_parents_japan = [node["parent"] for node in japan_nodes]
    icicle_values_japan = [node["value"] for node in japan_nodes]
    icicle_hover_japan = [node["hover"] for node in japan_nodes]

    icicle_fig_japan = go.Figure(
        go.Icicle(
            labels=icicle_labels_japan,
            parents=icicle_parents_japan,
            values=icicle_values_japan,
            branchvalues="total",
            customdata=icicle_hover_japan,
            hovertemplate="<b>%{label}</b><br>%{customdata}<extra></extra>",
            textinfo="label+value+percent parent",
            tiling={"orientation": "v"},
        )
    )

    icicle_fig_japan.update_traces(root_color="lightgrey")
    icicle_fig_japan.update_layout(
        title="Japan economy icicle: 2025 GDP with older sector shares and representative listed leaders",
        margin=dict(t=70, l=0, r=0, b=0),
        uniformtext=dict(minsize=10, mode="hide"),
        height=950,
    )

    mo.ui.plotly(icicle_fig_japan)
    return


@app.cell
def _(mo):
    mo.md(r"""
    How to read the icicle:
    - Root is JPY 672.1T, the same 2025 nominal GDP base used for the sector map.
    - First-level nodes are older approximate shares multiplied by 2025 GDP. For large private sectors, second-level nodes show the revenue of representative leaders.
    - Fiscal years differ: most companies close in March 2026, Sekisui House in January 2026, Seven & i and AEON in February 2026, and Fast Retailing in August 2026.
    - The company nodes are not sector share estimates. Revenue is worldwide, covers all of a group's businesses, and is a different accounting concept from value added. The "Other" nodes are only what is left after subtraction.
    - Sony's JPY 12.48T covers continuing operations only, because its financial services business was spun off in October 2025.
    - Public administration, education, health, and several service categories are kept mostly as remainder or fragmented nodes because listed-company ranking is much less meaningful there.
    - Read the information & communications branch with care: telecom operators' revenues are large relative to the sector's value added, so this is a structure map and not a reconciliation.
    """)
    return


@app.cell
def _(csv, Path, go, mo):
    treemap_base_dir = (
        Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    )
    treemap_candidate_paths = [
        treemap_base_dir / "data" / "japan_top50_revenue_treemap_dataset.csv",
        Path.cwd() / "notebooks" / "data" / "japan_top50_revenue_treemap_dataset.csv",
    ]

    revenue_csv_path = next(
        (path for path in treemap_candidate_paths if path.exists()), None
    )
    if revenue_csv_path is None:
        treemap_tried_paths = ", ".join(str(path) for path in treemap_candidate_paths)
        raise FileNotFoundError(
            f"Japan revenue treemap CSV not found (tried: {treemap_tried_paths})"
        )

    with revenue_csv_path.open("r", encoding="utf-8", newline="") as csv_file:
        revenue_rows = list(csv.DictReader(csv_file))

    color_map = {
        "Public": "#1f77b4",
        "Private": "#e4572e",
    }

    public_total = sum(
        float(row["RevenueUsdBillions"])
        for row in revenue_rows
        if row["Type"] == "Public"
    )
    private_total = sum(
        float(row["RevenueUsdBillions"])
        for row in revenue_rows
        if row["Type"] == "Private"
    )
    overall_total = public_total + private_total

    treemap_labels = [
        "50 large companies",
        "Public companies",
        "Private companies",
    ]
    treemap_parents = ["", "50 large companies", "50 large companies"]
    treemap_values = [overall_total, public_total, private_total]
    treemap_text = [
        "50 large companies by revenue, latest fiscal year, USD billions. Not a complete top 50.",
        "Companies listed at their fiscal year end.",
        "Large mutual life insurers. Other private firms and cooperatives were not checked, so some may be missing.",
    ]
    treemap_colors = ["#d3d3d3", color_map["Public"], color_map["Private"]]

    for row in revenue_rows:
        company_type = row["Type"]
        parent_label = {
            "Public": "Public companies",
            "Private": "Private companies",
        }[company_type]
        treemap_labels.append(row["Company"])
        treemap_parents.append(parent_label)
        treemap_values.append(float(row["RevenueUsdBillions"]))
        treemap_text.append(
            f"Rank {row['Rank']} • {company_type}<br>"
            f"{row['RevenueMeasure']}: JPY {float(row['RevenueJpyBillions']) / 1000:.2f}T"
            f" (${float(row['RevenueUsdBillions']):.2f}B at JPY 150.71)<br>"
            f"Fiscal year ended {row['FiscalYearEnd']}"
        )
        treemap_colors.append(color_map[company_type])

    treemap_fig = go.Figure(
        go.Treemap(
            labels=treemap_labels,
            parents=treemap_parents,
            values=treemap_values,
            branchvalues="total",
            customdata=treemap_text,
            texttemplate="<b>%{label}</b><br>$%{value:.2f}B",
            hovertemplate="<b>%{label}</b><br>%{customdata}<extra></extra>",
            marker=dict(colors=treemap_colors),
        )
    )

    treemap_fig.update_layout(
        title="Japanese company revenue treemap: 50 large companies, latest fiscal year (USD billions)",
        margin=dict(t=70, l=0, r=0, b=0),
        height=950,
    )

    mo.ui.plotly(treemap_fig)
    return


@app.cell
def _(mo):
    mo.md(r"""
    Notes on the treemap:
    - Blue denotes public companies and orange denotes private companies (here, three mutual life insurers).
    - Figures are for the fiscal year ended March 2026, except Canon and Bridgestone (December 2025), Sekisui House (January 2026), and Aeon and Seven & i (February 2026).
    - Every yen figure is converted at one rate, JPY 150.71 per dollar. That is the rate implied by Toyota's and Honda's yen results and their dollar figures in the 2026 Fortune Global 500. For 21 companies the yen figure is the Fortune dollar figure converted back at the same rate; the data file marks which.
    - Revenues are global consolidated revenues of Japanese-headquartered companies, not revenue earned inside Japan.
    - Measures differ. Banks and most insurers report ordinary income, which includes investment and interest income. Sompo is insurance revenue under IFRS, a narrower measure. Meiji Yasuda and Sumitomo Life are shown on Fortune's own revenue definition. Nomura is revenue before interest expense.
    - Fortune shows higher figures for Sony (\$87.3B) and Mitsubishi Heavy (\$37.3B), and lower ones for ENEOS (\$64.3B) and Idemitsu (\$47.3B). The chart uses the companies' own reported revenue for these.
    - Listed subsidiaries already inside a parent's total are left out (SoftBank Corp., Japan Post Insurance). Toyota Industries is counted as public because it was still listed at its March 2026 year end; its delisting was set for June 2026.
    - The previous version of this chart had no year. Its figures match the fiscal year ended March 2024 at about JPY 146.6 per dollar for most companies, and it used a narrower revenue measure for banks. Do not read the change as growth.
    - The grey "Rest of covered universe" block was removed because no total for the newer year was found.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    Sources (accessed January 2027). Publisher sites could not be opened for this update, so the new figures were read from search result excerpts of these pages.

    GDP and sectors:
    - Cabinet Office (ESRI), [National accounts front page](https://www.esri.cao.go.jp/jp/sna/menu.html), second preliminary estimate for July to September 2026 with the fiscal 2025 annual revision, 8 Dec 2026
    - Cabinet Office (ESRI), [Annual Report on National Accounts for fiscal 2025, flow accounts, key points](https://www.esri.cao.go.jp/jp/sna/data/data_list/kakuhou/files/2025/sankou/pdf/point_flow20261222.pdf), 22 Dec 2026 (2025 three-group shares)
    - Cabinet Office (ESRI), [Annual Report on National Accounts for fiscal 2024, flow accounts](https://www.esri.cao.go.jp/en/sna/data/kakuhou/files/2024/pdf/point_flow_en20251223.pdf), 23 Dec 2025 (2024 three-group shares)
    - Nikkei, [Japan's GDP stays fourth in the world in 2025](https://www.nikkei.com/article/DGXZQOUA220HC0S6A221C2000000/), 22 Dec 2026 (JPY 672T for calendar 2025)
    - Kashikapedia, [Japan's GDP over time](https://kashikapedia.com/japan-gdp-trend/), 2026 (secondary source citing Cabinet Office data: JPY 672.1T for 2025 and JPY 641.0T for 2024)
    - JILPT, [Databook of International Labour Statistics 2026, table 1-6](https://www.jil.go.jp/kokunai/statistics/databook/2026/01/d2026_1T-06.pdf), 2026 (19.0% manufacturing share in 2024)
    - The 16 sector shares are this notebook's own earlier reconstruction from Cabinet Office industry data, not a published table.

    Company revenue, 50 large companies:
    - Fortune China, [Fortune Global 500 for 2026](https://www.fortunechina.com/fortune500/c/2026-07/28/content_475298.htm), 28 Jul 2026 (dollar figures and implied exchange rate)
    - Kigyo Scope, [Revenue ranking 2026](https://kigyo-scope.jp/ranking/revenue/), compiled from EDINET securities reports, Dec 2026
    - Minkabu, [Revenue ranking](https://minkabu.jp/financial_item_ranking/sales), 2026, and Yahoo! Finance Japan, [Revenue ranking](https://finance.yahoo.co.jp/stocks/ranking/amountOfSales?market=all), 2026
    - Nippon Life, [Fiscal 2025 results summary](https://www.nissay.co.jp/sites/default/files/assets/news/files/kessan202605_gaiyo.pdf), 26 May 2026
    - Tokio Marine Holdings, [Securities report](https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100YLS8.pdf), 26 Jun 2026
    - Sompo Holdings, [Revenue and results](https://s.minkabu.jp/stock/8630/settlement), via Minkabu, 2026
    - Sony Group, [Fiscal 2025 earnings presentation](https://investgame.net/news/pdf/2026-05-08-25q4_sony_earnings_clean_wp/), 8 May 2026 (copy hosted by InvestGame)
    - ENEOS Holdings, [Results](https://minkabu.jp/stock/5020/settlement), via Minkabu, 2026
    - Idemitsu Kosan, [Results for the year ended March 2026](https://www2.jpx.co.jp/disc/50190/081220260512524694_tse-acedjpsm-50190-20260512350190-ixbrl.htm), 12 May 2026
    - Nomura Holdings, [Total revenue history](https://the-shashi.com/tse/8604/financials/sales/), via The Shashi, 2026
    - Toyota Industries, [Results for the year ended March 2026](https://www.logi-today.com/945515), via Logistics Today, 2026

    Company revenue, icicle:
    - Toyota, [Results for the year ended March 2026](https://bestcarweb.jp/news/business/1514726), via Best Car Web, May 2026
    - Mitsui Fudosan, [Results for the year ended March 2026](https://www.mitsuifudosan.co.jp/corporate/ir/presentation/pdf/tanshin260513.pdf), 13 May 2026
    - Mitsubishi Estate, [Results for the year ended March 2026](https://www.mec.co.jp/ir/library/2026/4Q/summary_2025_4.pdf), 13 May 2026
    - Sumitomo Realty & Development, [Results](https://s.minkabu.jp/stock/8830/settlement), via Minkabu, 2026
    - Seven & i Holdings, [Securities report](https://disclosure2dl.edinet-fsa.go.jp/searchdocument/pdf/S100Y4VB.pdf), 2026
    - AEON, [Results for the year ended February 2026](https://www.ryutsuu.biz/accounts/s040912.html), via Ryutsuu News, Apr 2026
    - Fast Retailing, [Results for the year ended August 2026](https://www.ryutsuu.biz/accounts/s100842.html), via Ryutsuu News, Oct 2026
    - Daiwa House, [Results](https://s.minkabu.jp/stock/1925/settlement), via Minkabu, 2026
    - Obayashi, [Results for the year ended March 2026](https://built.itmedia.co.jp/bt/articles/2605/13/news133.html), via BUILT, 13 May 2026
    - JR East, [Results for the year ended March 2026](https://honichi.com/news/2026/05/12/jr-east-settlement-of-accounts-202603-04/), via Honichi Lab, 12 May 2026
    - ANA Holdings, [Results for the year ended March 2026](https://www.anahd.co.jp/group/pr/202604/20260430.html), 30 Apr 2026
    - Yamato Holdings, [Results](https://finance.matsui.co.jp/stock/9064/settlement/index), via Matsui Securities, 2026
    - SoftBank Corp., [Results for the year ended March 2026](https://k-tai.watch.impress.co.jp/docs/news/2107720.html), via K-tai Watch, May 2026
    - Honda, NTT, KDDI and Sekisui House: the revenue rankings listed above
    """)
    return


if __name__ == "__main__":
    app.run()
