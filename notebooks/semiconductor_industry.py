import marimo

__generated_with = "0.18.3"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _(mo):
    mo.md(
        r"""
    # Semiconductor industry snapshot (2025)
    - WSTS total semiconductor market, 2025 actual: \$795.6B, up 26.2% on 2024
    - Broader 2025 stack (chips + equipment + OSAT + EDA/ESD): about \$998B (rough, overlapping spend)
    - What changed since 2024: AI. Logic (which holds the AI accelerators) is now 38% of chip sales and memory is 29%, together two thirds of the market. Gartner counts \$125.7B of NVIDIA chip sales in 2025.
    - 2026 is a forecast, not in the charts: WSTS (December 2026) expects \$1,803B, with memory at \$1,023B, more than four times its 2025 level, as AI demand pushed up memory prices.
    """
    )
    return


@app.cell
def _():
    import plotly.graph_objects as go

    return (go,)


@app.cell
def _(go):
    segment_data_semi = [
        {"segment": "Logic IC", "value_billion": 299.547},
        {"segment": "Memory IC", "value_billion": 230.04},
        {"segment": "Analog IC", "value_billion": 86.52},
        {"segment": "Micro IC (CPU/MCU/DSP)", "value_billion": 84.87},
        {"segment": "Optoelectronics", "value_billion": 43.04},
        {"segment": "Discrete semiconductors", "value_billion": 30.73},
        {"segment": "Sensors (non-opto)", "value_billion": 20.89},
    ]

    pie_labels_semi = [entry["segment"] for entry in segment_data_semi]
    pie_values_semi = [entry["value_billion"] for entry in segment_data_semi]

    pie_fig_semi = go.Figure(
        data=[
            go.Pie(
                labels=pie_labels_semi,
                values=pie_values_semi,
                hole=0.4,
                textinfo="label+percent",
                texttemplate="<b>%{label}</b><br>$%{value:.1f}B<br>%{percent}",
                hovertemplate="<b>%{label}</b><br>Market Size: $%{value}B<br><extra></extra>",
            )
        ]
    )

    pie_fig_semi.update_layout(
        title="Semiconductor product mix (WSTS 2025 actual, USD billions)",
        annotations=[
            dict(text="$795.6B<br>chips", x=0.5, y=0.5, font_size=14, showarrow=False)
        ],
        showlegend=True,
    )

    pie_fig_semi
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    Notes on the pie:
    - Source: WSTS 2025 actuals, totaling \$795.6B.
    - Shares: logic 37.6%, memory 28.9%, analog 10.9%, micro 10.7%, opto 5.4%, discrete 3.9%, sensors 2.6%.
    - The earlier version of this page used the WSTS Autumn 2024 forecast for 2024 (\$626.9B): logic was 33.3% and memory 26.6%.
    - Category sums equal the WSTS total but do not map cleanly to company segment reporting.
    """
    )
    return


@app.cell
def _(go, mo):
    import json
    import textwrap
    from pathlib import Path

    base_dir = (
        Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    )
    candidate_paths = [
        base_dir / "data" / "semiconductor_nodes.json",
        Path.cwd() / "notebooks" / "data" / "semiconductor_nodes.json",
    ]

    semiconductor_nodes_path = next(
        (path for path in candidate_paths if path.exists()), None
    )
    if semiconductor_nodes_path is None:
        tried = ", ".join(str(path) for path in candidate_paths)
        raise FileNotFoundError(f"Semiconductor nodes file not found (tried: {tried})")

    with semiconductor_nodes_path.open(
        "r", encoding="utf-8"
    ) as semiconductor_nodes_file:
        semiconductor_nodes = json.load(semiconductor_nodes_file)

    icicle_labels_semi = [node["label"] for node in semiconductor_nodes]
    icicle_parents_semi = [node["parent"] for node in semiconductor_nodes]
    icicle_values_semi = [node["value"] for node in semiconductor_nodes]
    icicle_hover_semi = [node["hover"] for node in semiconductor_nodes]

    icicle_fig_semi = go.Figure(
        go.Icicle(
            labels=icicle_labels_semi,
            parents=icicle_parents_semi,
            values=icicle_values_semi,
            branchvalues="total",
            customdata=icicle_hover_semi,
            hovertemplate="<b>%{label}</b><br>%{customdata}<extra></extra>",
            text=[
                "<br>".join(textwrap.wrap(label, 13, break_long_words=False))
                for label in icicle_labels_semi
            ],
            texttemplate=[
                "%{text}<br>%{value:,.5~r}" + ("<br>%{percentParent}" if parent else "")
                for parent in icicle_parents_semi
            ],
            tiling={"orientation": "v"},
        )
    )

    icicle_fig_semi.update_traces(root_color="lightgrey")
    icicle_fig_semi.update_layout(
        title="Semiconductor stack icicle: 2025 revenue scale (USD billions, rough)",
        margin=dict(t=70, l=0, r=0, b=0),
        uniformtext=dict(minsize=9, mode="hide"),
        height=850,
    )

    return mo.ui.plotly(icicle_fig_semi)


@app.cell
def _(mo):
    mo.md(
        r"""
    How to read the icicle:
    - Root sums chips (\$795.6B), equipment (\$135.1B), OSAT (\$45.9B) and EDA/ESD (\$21.2B) to about \$998B. The layers overlap (equipment and packaging are costs inside chip revenue), so it is a scale marker, not a market size.
    - Every "Other" box is calculated: the parent minus the companies shown. Company revenue often spans several WSTS categories, so read these boxes as approximate.
    - Fiscal years differ. Most are calendar 2025 or fiscal 2025; Microchip, Sony and Tokyo Electron end in March 2026, and Coherent ends in June 2025. Each box gives its period on hover.
    - TSMC (2025 revenue \$122.4B) is no longer a box under logic. WSTS counts chips when they are sold, so TSMC's wafers are already inside NVIDIA's, Qualcomm's and others' sales.
    - NVIDIA, Qualcomm and Broadcom use Gartner's preliminary chip-only revenue instead of whole-company revenue, which for NVIDIA includes full systems.
    - Infineon is now split by its reported segments, and onsemi and STMicro show only their power segments, so no revenue is counted twice.
    - Memory: DRAM and NAND are TrendForce figures and NOR is Omdia. They total \$226.7B against \$230.0B at WSTS; the gap is shown as its own box. Nothing is scaled. The old MRAM/ReRAM boxes are gone because no 2025 split was found.
    - HBM (\$34B) is a mid-2025 estimate split by projected shares, not a reported figure.
    - OSAT now uses DIGITIMES, a different publisher from the 2024 figure (\$44.1B), so do not read a growth rate from the two. ASE counts only assembly and test.
    - Siemens EDA is a carried-over estimate; Siemens does not disclose it.
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    Sources (company figures come from results releases where available, otherwise from secondary reports of them):
    - WSTS via JEITA, [WSTS Spring 2026 forecast tables, with 2025 actuals](https://www.jeita.or.jp/japanese/stat/wsts/docs/20260602WSTS.pdf), 2 Jun 2026
    - WSTS, [Global Semiconductor Market grows 26% in 2025 to 796B](https://www.wsts.org/76/103/Global-Semiconductor-Market-grows-26-in-2025-to-796B), 6 Mar 2026
    - ESIA / WSTS, [Autumn 2026 forecast release](https://www.eusemiconductors.eu/sites/default/files/ESIA_WSTS_PR_AuFc2026.pdf), 1 Dec 2026
    - Gartner, [Worldwide Semiconductor Revenue Grew 21% in 2025 (preliminary)](https://www.gartner.com/en/newsroom/press-releases/2026-01-12-gartner-says-worldwide-semiconductor-revenue-grew-21-percent-in-2025), 12 Jan 2026
    - SEMI, [Global Semiconductor Equipment Billings Reached \$135 Billion in 2025](https://www.semi.org/en/SEMI-Reports-Global-Semiconductor-Equipment-Billings-Reached-135-Billion-in-2025), Apr 2026
    - ESD Alliance / SEMI, [EDMD Q4 2025 newsletter](https://www.semi.org/sites/semi.org/files/2026-04/EDMD_Q4_2025_Newsletter.pdf), Apr 2026
    - DIGITIMES, [2025 OSAT market](https://apps.digitimes.com/news/a20260126RS400.html), 26 Jan 2026
    - TrendForce quarterly rankings, DRAM: [1Q25](https://www.trendforce.com/presscenter/news/20250603-12603.html), [2Q25](https://www.trendforce.com/presscenter/news/20250902-12694.html), [3Q25](https://www.trendforce.com/presscenter/news/20251126-12802.html), [4Q25](https://www.trendforce.com/presscenter/news/20260226-12937.html), Jun 2025 to Feb 2026
    - TrendForce quarterly rankings, NAND: [1Q25](https://www.trendforce.com/presscenter/news/20250529-12600.html), [2Q25](https://www.trendforce.com/presscenter/news/20250828-12688.html), [3Q25](https://www.trendforce.com/presscenter/news/20251203-12813.html), [4Q25](https://www.trendforce.com/presscenter/news/20260303-12943.html), May 2025 to Mar 2026
    - TrendForce, [2025 NAND revenue estimate](https://trendforce.com/presscenter/news/20260122-12893.html), 22 Jan 2026
    - Yole Group, [Memory Market Surges Beyond Expectations (HBM estimate)](https://www.edge-ai-vision.com/2025/06/memory-market-surges-beyond-expectations-almost-200-billion-in-2025-driven-by-hbm-ai/), Jun 2025
    - Omdia, [Winbond's Infineon deal could reshape automotive NOR flash competition](https://omdia.tech.informa.com/blogs/2026/oct/winbonds-infineon-deal-could-reshape-automotive-nor-flash-competition), Oct 2026
    - Yole Group, [Status of the MEMS Industry 2026](https://www.yolegroup.com/product/report/status-of-the-mems-industry-2026/), 2026
    - TSMC, [Fourth quarter 2025 results](https://pr.tsmc.com/english/news/3281), Jan 2026
    - NVIDIA, [Fourth quarter and fiscal 2026 results](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-fourth-quarter-and-fiscal-2026), Feb 2026
    - Infineon, [Annual Report 2025](https://www.infineon.com/row/public/documents/corporate/investors/annual-reports/2025/2025-annual-report-v01-00-en.pdf), Nov 2025
    - Other company results: [Texas Instruments](https://ti.com/about-ti/newsroom/news-releases/2026/2026-01-27-ti-reports-q4-2025-and-2025-financial-results-and-shareholder-returns.html), [Analog Devices](https://www.analog.com/en/newsroom/press-releases/2025/11-25-2025-adi-reports-4th-qtr-fiscal-2025-financial-results.html), [NXP](https://media.nxp.com/news-releases/news-release-details/nxp-semiconductors-reports-fourth-quarter-and-full-year-2025), [Renesas](https://www.businesswire.com/news/home/20260204441256/en/renesas-reports-financial-results-for-the-year-ended-december-31-2025/), [Microchip](https://www.barchart.com/story/news/1785221/microchip-technology-announces-financial-results-for-fourth-quarter-and-fiscal-year-2026), [ams-OSRAM](https://ams-osram.com/news/press-releases/q4-2025-results), [Coherent](https://www.coherent.com/news/press-releases/fourth-quarter-and-fiscal-year-2026-results), [onsemi](https://www.barchart.com/story/news/114824/onsemi-reports-fourth-quarter-and-full-year-2025-results), [ASML](https://www.asml.com/en/news/press-releases/2026/q4-2025-financial-results), [Applied Materials](https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-announces-fourth-quarter-and-fiscal-year-2025), [Tokyo Electron](https://stockanalysis.com/quote/tyo/8035/financials/), [Amkor](https://www.businesswire.com/news/home/20260209569058/en/Amkor-Technology-Reports-Financial-Results-for-the-Fourth-Quarter-and-Full-Year-2025/), [Synopsys](https://news.synopsys.com/2025-12-10-Synopsys-Posts-Financial-Results-for-Fourth-Quarter-and-Fiscal-Year-2025), [Cadence](https://investor.cadence.com/news/news-details/2026/Cadence-Reports-Fourth-Quarter-and-Fiscal-Year-2025-Financial-Results/default.aspx), [Sony](https://investgame.net/news/pdf/2026-05-08-25q4_sony_earnings_clean_wp/), [STMicro](https://live.euronext.com/en/products/equities/company-news/2026-01-29-stmicroelectronics-reports-q4-and-fy-2025-financial), [ASE](https://finviz.com/news/300707/ase-technology-holding-co-ltd-reports-its-unaudited-consolidated-financial-results-for-the-fourth-quarter-and-the-full-year-of-2025), [JCET](https://www.prnewswire.com/apac/news-releases/jcet-releases-2025-annual-report-posts-record-high-full-year-revenue-and-higher-profit-before-tax-302738488.html), Nov 2025 to Aug 2026
    - Bank of Finland / ECB, [Average annual exchange rates for 2025](https://www.suomenpankki.fi/en/statistics/interest-rates-and-exchange-rates/exchange-rates/average-annual-exchange-rates-for-the-year-2025/), 2026
    - Currency: 2025 average rates, 1.130 USD per EUR, 149.6 JPY per USD and 7.184 CNY per USD, derived from ECB rates
    """
    )
    return


if __name__ == "__main__":
    app.run()
