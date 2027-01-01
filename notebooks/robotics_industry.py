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
    # Robotics industry snapshot (2025 order-of-magnitude)
    - Six segment estimates for 2025 sum to about \$122.5B. This is a scale marker: each comes from a different publisher and scopes overlap.
    - Working split (ranges are published 2025 estimates):
        - Defense & security robots: about \$37B
        - Industrial / factory: \$15B to \$38B
        - Logistics & warehouse: \$18B to \$27B
        - Medical & surgical: \$15B to \$18B
        - Consumer / home: \$10B to \$15B
        - Agriculture autonomy: about \$8B
    - Service robots as a group cut across these segments; Statista puts them at \$40.6B in 2025.
    - Units, from the IFR: factories installed 603,307 industrial robots in 2025 (up 11%), 59% of them in China, and about 5 million are now in use. Professional service robot sales rose 24% to about 250,000, including about 7,000 full-size humanoids.
    """
    )
    return


@app.cell
def _():
    import plotly.graph_objects as go

    return (go,)


@app.cell
def _(go):
    segment_data_robotics = [
        {"segment": "Industrial / factory", "value_billion": 26.3},
        {"segment": "Logistics & warehouse", "value_billion": 22.2},
        {"segment": "Medical & surgical", "value_billion": 16.7},
        {"segment": "Agriculture autonomy", "value_billion": 8.1},
        {"segment": "Defense & security", "value_billion": 36.8},
        {"segment": "Consumer / home", "value_billion": 12.4},
    ]

    pie_labels_robotics = [entry["segment"] for entry in segment_data_robotics]
    pie_values_robotics = [entry["value_billion"] for entry in segment_data_robotics]

    pie_fig_robotics = go.Figure(
        data=[
            go.Pie(
                labels=pie_labels_robotics,
                values=pie_values_robotics,
                hole=0.4,
                textinfo="label+percent",
                texttemplate="<b>%{label}</b><br>$%{value:.1f}B<br>%{percent}",
                hovertemplate="<b>%{label}</b><br>Market Size: $%{value}B<br><extra></extra>",
            )
        ]
    )

    pie_fig_robotics.update_layout(
        title="Robotics segments (2025 directional, USD billions; overlapping scopes)",
        annotations=[
            dict(
                text="$122.5B<br>direction only",
                x=0.5,
                y=0.5,
                font_size=14,
                showarrow=False,
            )
        ],
        showlegend=True,
    )

    pie_fig_robotics
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    Notes on the pie:
    - Most slices are the middle of a published 2025 range. Defense adds the military (\$23.1B) and security (\$13.7B) robot markets from Research and Markets, which may overlap. Other 2025 estimates run from \$20B to \$33B for military and \$14B to \$18B for security. Agriculture is a single estimate; others go up to \$17.7B.
    - The publishers and ranges are not the same as in the 2024 version of this page (\$106B), so the change is not a growth rate.
    - Consumer robots are smaller than industrial in dollars but dominate unit volumes: 34.2 million sold in 2025, up 37% (IFR).
    """
    )
    return


@app.cell
def _(go):
    import json
    import textwrap
    from pathlib import Path

    base_dir_robotics = Path(__file__).parent if "__file__" in globals() else Path.cwd()
    robotics_nodes_path = base_dir_robotics / "data" / "robotics_nodes.json"

    if not robotics_nodes_path.exists():
        raise FileNotFoundError(
            f"Robotics nodes file not found at {robotics_nodes_path}"
        )

    with robotics_nodes_path.open("r", encoding="utf-8") as robotics_nodes_file:
        robotics_nodes = json.load(robotics_nodes_file)

    icicle_labels_robotics = [node["label"] for node in robotics_nodes]
    icicle_parents_robotics = [node["parent"] for node in robotics_nodes]
    icicle_values_robotics = [node["value"] for node in robotics_nodes]
    icicle_hover_robotics = [node["hover"] for node in robotics_nodes]

    icicle_fig_robotics = go.Figure(
        go.Icicle(
            labels=icicle_labels_robotics,
            parents=icicle_parents_robotics,
            values=icicle_values_robotics,
            branchvalues="total",
            customdata=icicle_hover_robotics,
            hovertemplate="<b>%{label}</b><br>%{customdata}<extra></extra>",
            text=[
                "<br>".join(textwrap.wrap(label, 13, break_long_words=False))
                for label in icicle_labels_robotics
            ],
            texttemplate=[
                "%{text}<br>%{value:,.5~r}" + ("<br>%{percentParent}" if parent else "")
                for parent in icicle_parents_robotics
            ],
            tiling={"orientation": "v"},
        )
    )

    icicle_fig_robotics.update_traces(root_color="lightgrey")
    icicle_fig_robotics.update_layout(
        title="Robotics economy icicle: 2025 directional scale (USD billions)",
        margin=dict(t=70, l=0, r=0, b=0),
        uniformtext=dict(minsize=9, mode="hide"),
        height=800,
    )

    icicle_fig_robotics
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    How to read the icicle:
    - Every "Other" box is calculated and approximate: the segment minus the companies shown. AeroVironment (fiscal year to April 2026) includes some space and cyber work.
    - FANUC now shows only its Robot division (¥378.6B). The 2024 version used the whole company, which also makes CNC systems and machine tools. Ecovacs likewise shows only its robots.
    - Northrop Grumman Aeronautics (\$13.0B in 2025) and Elbit Systems (\$7.9B) are no longer boxes: most of that revenue is crewed aircraft and other defense systems, and neither publishes an uncrewed figure. Kratos, which does, was added.
    - The old "service robots" box was removed because it double counted the logistics, medical and consumer segments and made the children exceed the total.
    - Still 2024: ABB Robotics, iRobot and CNH Precision Technology. Boxes marked illustrative (Stryker Mako, Medtronic, Deere, DJI) are old guesses for undisclosed figures.
    - ABB's sale to SoftBank was agreed in October 2025 at a \$5.375B enterprise value. A later ABB update says China's regulator prohibited the sale of the China part.
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    Sources:
    - IFR, [World Robotics 2026 executive summary, industrial robots](https://ifr.org/img/worldrobotics/Executive_Summary_WR_2026_-_Industrial_Robots.pdf), Sep 2026
    - IFR, [Global Sales of Professional Service Robots Surge 24 Percent](https://ifr.org/news/global-sales-of-professional-service-robots-surge-24-percent/1), Sep 2026
    - Grand View Research, [Industrial Robotics Market](https://www.grandviewresearch.com/industry-analysis/industrial-robotics-market), 2025 base year, accessed Jan 2027
    - MarketsandMarkets, Industrial Robotics Market, 2025 base year, accessed Jan 2027 (seen in search results only)
    - Global Market Insights, [Logistics Robots Market](https://www.gminsights.com/industry-analysis/logistics-robots-market), 2025 base year, accessed Jan 2027
    - IMARC via Research and Markets, [Logistics Robot Market](https://www.researchandmarkets.com/report/logistics-robot), 2025 base year, accessed Jan 2027
    - MarketsandMarkets, [Medical Robots Market](https://www.marketsandmarkets.com/ResearchInsight/medical-robots-industry.asp), 2025 base year, accessed Jan 2027
    - Mordor Intelligence, Medical Robotic Systems Market, 2025 base year, accessed Jan 2027 (seen in search results only)
    - Fortune Business Insights, [Agricultural Robots Market](https://www.fortunebusinessinsights.com/infographics/agricultural-robots-market-109044), 2025 base year, accessed Jan 2027
    - MarketsandMarkets, [Agricultural Robots Market](https://www.marketsandmarkets.com/Market-Reports/agricultural-robot-market-173601759.html) (\$17.7B upper estimate), 2025 base year, accessed Jan 2027
    - Research and Markets, [Military Robots Market](https://www.researchandmarkets.com/reports/5753314/military-robots-market-report-platform), 2025 base year, accessed Jan 2027
    - Research and Markets, [Security Robot Market](https://www.researchandmarkets.com/report/security-robot), 2025 base year, accessed Jan 2027
    - Global Market Insights, [Household Robots Market](https://www.gminsights.com/industry-analysis/household-robots-market), 2025 base year, accessed Jan 2027
    - Mordor Intelligence, [Household Robots Market](https://www.mordorintelligence.com/industry-reports/household-robots-market), 2025 base year, accessed Jan 2027
    - Statista, [Service Robotics, worldwide](https://statista.com/outlook/tmo/robotics/service-robotics/worldwide), 2025
    - Company results: [FANUC](https://www.fanuc.co.jp/en/ir/announce/pdf/2026/financialresult202603_e.pdf), [Yaskawa](https://www.yaskawa-global.com/wp-content/uploads/2026/04/20260410_en.pdf), [ABB on SoftBank](https://www.abb.com/global/en/news/129685), [ABB update](https://www.abb.com/global/en/news/140154), [KION](https://www.kiongroup.com/KION-Website-Main/Investor-Relations/Reports-Presentations/2025-Reports-Presentations/FY-2025/2302_KION_Group_AG_Press_Release_FY_2025.pdf), [AutoStore](https://www.autostoresystem.com/investors-press-releases/autostore-q4-2025-financial-results), [Geek+](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0330/2026033004236.pdf), [Intuitive](https://investor.intuitivesurgical.com/news-releases/news-release-details/intuitive-announces-preliminary-fourth-quarter-and-full-year-5), [Roborock](https://newsroom.roborock.com/gl/news/roborock-reports-56-51-revenue-growth-in-2025-q1-2026-revenue-up-23-31-), [Ecovacs](https://finance.eastmoney.com/a/202605063728098623.html), [iRobot](https://www.therobotreport.com/irobot-emerges-from-chapter-11-picea-u-s-subsidiary/), [Deere](https://s22.q4cdn.com/253594569/files/doc_financials/2025/q4/DE-Q425-News-Release.pdf), [CNH](https://investors.cnh.com/news/news-details/2026/CNH-Industrial-N-V--Reports-Fourth-Quarter-and-Full-Year-2025-Results/default.aspx), [AeroVironment](https://www.businesswire.com/news/home/20260629931447/en/AeroVironment-Announces-Fiscal-2026-Fourth-Quarter-and-Fiscal-Year-Results), [Kratos](https://www.sec.gov/Archives/edgar/data/1069258/000106925826000012/ktos202512288kexhibit991.htm), [Northrop Grumman](https://www.sec.gov/Archives/edgar/data/1133421/000113342126000002/noc-12312025xearningsrelea.htm), [Elbit](https://www.barchart.com/story/news/787615/elbit-systems-reports-fourth-quarter-and-full-year-2025-results), Nov 2025 to Jun 2026
    - Bank of Finland / ECB, [Average annual exchange rates for 2025](https://www.suomenpankki.fi/en/statistics/interest-rates-and-exchange-rates/exchange-rates/average-annual-exchange-rates-for-the-year-2025/), 2026
    - Currency: 2025 average rates, 1.130 USD per EUR, 149.6 JPY per USD and 7.184 CNY per USD, derived from ECB rates
    """
    )
    return


if __name__ == "__main__":
    app.run()
