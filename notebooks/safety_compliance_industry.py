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
    # Operational Safety Compliance Monitoring snapshot (2025)

    - This map covers multiple sectors that analysts slice differently depending on software, systems, or hardware + services scope.
    - Sector market sizes sum to ~\$27B but are not additive into one clean industry total because they mix software-only markets with hardware/systems-heavy markets (maritime and rail especially).
    - The total is lower than the ~\$47B in the 2024 edition mainly because of one source: MarketsandMarkets' latest report puts maritime safety at \$6.0B (2025), against \$30.2B (2024) in its earlier edition. The summary does not say why; a narrower scope is more likely than a market that shrank by 80%.
    - Top companies are shown with total company revenue for fiscal 2025, or the fiscal year ending by March 2026; segment-level safety compliance revenue is rarely disclosed cleanly.
    - Base year is 2025, except aviation SMS (2024). Last refreshed 1 January 2027.

    | Sector | 2025 Market Size | Top Companies (Group Revenue) |
    |--------|------------------|------------------------------|
    | EHS / Workplace Safety software | \$2.6B | IBM \$67.5B, SAP ~\$42B, Wolters Kluwer ~\$6.9B |
    | Process Safety Systems (SIS/ESD/BMS/HIPPS) | \$4.4B | Honeywell \$37.4B, Emerson \$18.0B, Siemens ~\$89B |
    | Aviation SMS | \$3.5B (2024) | RTX \$88.6B, Airbus ~\$83B, Honeywell \$37.4B |
    | Maritime Safety Systems | \$6.0B | Thales ~\$25B, Kongsberg ~\$5.6B, Saab ~\$8.1B |
    | Railway Safety Systems | \$8.7B | Siemens ~\$89B, Alstom ~\$22B, Hitachi ~\$71B |
    | Construction Safety Management software | \$1.8B | Autodesk \$7.2B, Trimble \$3.6B, Procore \$1.3B |
    """
    )
    return


@app.cell
def _():
    import plotly.graph_objects as go

    return (go,)


@app.cell
def _(go):
    segment_data_safety = [
        {"segment": "EHS / Workplace Safety software", "value_billion": 2.6},
        {"segment": "Process Safety Systems", "value_billion": 4.4},
        {"segment": "Aviation SMS (2024)", "value_billion": 3.5},
        {"segment": "Maritime Safety Systems", "value_billion": 6.02},
        {"segment": "Railway Safety Systems", "value_billion": 8.71},
        {"segment": "Construction Safety Management software", "value_billion": 1.79},
    ]

    pie_labels_safety = [entry["segment"] for entry in segment_data_safety]
    pie_values_safety = [entry["value_billion"] for entry in segment_data_safety]

    pie_fig_safety = go.Figure(
        data=[
            go.Pie(
                labels=pie_labels_safety,
                values=pie_values_safety,
                hole=0.4,
                textinfo="label+percent",
                texttemplate="<b>%{label}</b><br>$%{value:.2f}B<br>%{percent}",
                hovertemplate="<b>%{label}</b><br>Market Size: $%{value:.2f}B<br><extra></extra>",
                textposition="outside",
            )
        ]
    )

    pie_fig_safety.update_layout(
        title="Operational Safety Compliance sectors (2025, USD billions; aviation 2024)",
        annotations=[
            dict(text="Sector cuts", x=0.5, y=0.5, font_size=14, showarrow=False)
        ],
        showlegend=True,
        legend=dict(
            orientation="v",
            yanchor="middle",
            y=0.5,
            xanchor="left",
            x=1.02,
        ),
        margin=dict(t=90, b=80, l=60, r=280),
        height=700,
        uniformtext_minsize=10,
        uniformtext_mode="hide",
    )

    pie_fig_safety.update_traces(
        textposition="outside",
        textfont_size=11,
        pull=0.01,
    )

    pie_fig_safety
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    Notes on the pie:

    - Railway (\$8.7B) and maritime (\$6.0B) are the largest slices. Both include hardware such as train control, vessel equipment and communications.
    - The maritime estimate depends heavily on scope. Three 2025 estimates fall between \$4.2B and \$6.2B, while the older MarketsandMarkets edition had \$30.2B for 2024 and Ken Research still lists about \$34B. Treat any single number with care.
    - EHS software is \$2.6B in 2025 (Verdantix). This replaces a narrow \$0.76B workplace-safety cut in the 2024 edition; the jump is a change of definition.
    - Process safety, railway and construction figures are commercial estimates with wide ranges: \$4.4B to \$7.5B, \$8.7B to \$9.7B and \$1.8B to \$2.8B.
    - Sectors are not additive into one clean total because definitions and scope vary across analyst reports.
    """
    )
    return


@app.cell
def _(go):
    import json
    import pathlib

    safety_base_dir = (
        pathlib.Path(__file__).parent
        if "__file__" in globals()
        else (
            pathlib.Path.cwd() / "notebooks"
            if (pathlib.Path.cwd() / "notebooks").exists()
            else pathlib.Path.cwd()
        )
    )
    safety_nodes_path = safety_base_dir / "data" / "safety_compliance_nodes.json"

    if not safety_nodes_path.exists():
        raise FileNotFoundError(
            f"Safety compliance nodes file not found at {safety_nodes_path}"
        )

    with safety_nodes_path.open("r", encoding="utf-8") as safety_nodes_file:
        safety_nodes = json.load(safety_nodes_file)

    icicle_labels_safety = [node["label"] for node in safety_nodes]
    icicle_parents_safety = [node["parent"] for node in safety_nodes]
    icicle_values_safety = [node["value"] for node in safety_nodes]
    icicle_hover_safety = [node["hover"] for node in safety_nodes]

    icicle_fig_safety = go.Figure(
        go.Icicle(
            labels=icicle_labels_safety,
            parents=icicle_parents_safety,
            values=icicle_values_safety,
            branchvalues="total",
            customdata=icicle_hover_safety,
            hovertemplate="<b>%{label}</b><br>%{customdata}<extra></extra>",
            textinfo="label+value+percent parent",
            tiling={"orientation": "v"},
        )
    )

    icicle_fig_safety.update_layout(
        title="Operational Safety Compliance icicle (2025 scale, USD billions, directional)",
        margin=dict(t=90, l=30, r=30, b=30),
        uniformtext=dict(minsize=10, mode="hide"),
        height=800,
    )

    icicle_fig_safety.update_traces(
        root_color="lightgrey",
        tiling=dict(orientation="v"),
        maxdepth=4,
    )

    icicle_fig_safety
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    How to read the icicle:

    - Root sums sector slices to ~\$27B; this is not a clean industry total because sectors mix software with hardware/systems markets.
    - Company boxes have a nominal size (10% of their sector each) and do not show market share. The 2024 edition used illustrative shares; hover text gives each company's reported total revenue instead.
    - "Other suppliers" balances each sector, so child values sum exactly to their parent.
    - Software-only sectors (EHS, construction safety) are narrower slices; hardware/systems sectors (maritime, railway, process) are larger.
    - Use this for order-of-magnitude sizing, not for precise market reconciliation.
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    ## Sources and method

    Refreshed 1 January 2027. Market sizes are research-firm estimates read from publisher summaries; four of the six sectors changed publisher or definition since the 2024 edition, so do not compute growth from the two editions.

    - EHS software: Verdantix, [EHS Software Market Reached \$2.6 Billion In 2025](https://www.verdantix.com/expertise/blog/ehs-software-market-reached-2-6-billion-in-2025).
    - Process safety: IMARC, [Process Safety Systems Market](https://www.imarcgroup.com/process-safety-systems-market).
    - Aviation SMS: Exactitude Consultancy, [press release](https://www.globenewswire.com/news-release/2025/06/19/3102288/0/en/Aviation-Safety-Management-Systems-Market-is-expected-to-reach-USD-5-8-billion-by-2034-Exactitude-Consultancy.html) (19 Jun 2025), 2024 value.
    - Maritime: MarketsandMarkets, [Maritime Safety System Market](https://www.marketsandmarkets.com/Market-Reports/maritime-security-market-1033.html) (2026 edition); earlier edition via [PR Newswire](https://prnewswire.com/news-releases/maritime-safety-system-market-worth-47-8-billion-by-2029---exclusive-report-by-marketsandmarkets-302157687.html) (May 2024).
    - Railway: WiseGuy Reports, [Railway Safety System Market](https://www.wiseguyreports.com/reports/railway-safety-system-market).
    - Construction safety: Growth Market Reports, [Construction Safety Management Software Market](https://growthmarketreports.com/report/construction-safety-management-software-market).
    - Companies: [IBM](https://newsroom.ibm.com/2026-01-28-IBM-RELEASES-FOURTH-QUARTER-RESULTS), [SAP](https://www.nasdaq.com/press-release/sap-quarterly-statement-q4-2025-2026-01-29), [Wolters Kluwer](https://www.wolterskluwer.com/en/news/wolters-kluwer-2025-full-year-report), [RTX](https://www.rtx.com/news/news-center/2026/01/27/rtx-reports-2025-results-and-announces-2026-outlook), [Airbus](https://airbus.com/en/newsroom/press-releases/2026-02-airbus-reports-full-year-fy-2025-results), [Thales](https://www.thalesgroup.com/en/news-centre/press-releases/thales-reports-its-2025-full-year-results), [Saab](https://www.saab.com/newsroom/press-releases/2026/saab-year-end-report-2025record-order-bookings---building-for-growth), [Alstom](https://www.alstom.com/press-releases-news/2026/5/alstoms-fiscal-year-202526-results), [Trimble](https://news.trimble.com/2026-02-10-Trimble-Announces-Fourth-Quarter-and-Full-Year-2025-Results-and-Initiates-2026-Guidance?asPDF=1), [Procore](https://procore.com/press/procore-announces-fourth-quarter-and-full-year-2025-financial-results); also Honeywell, Emerson, Siemens, Kongsberg, Hitachi and Autodesk annual results.
    - Exchange rates, 2025 averages: \$1.13 per euro, 149.6 yen and 9.79 kronor per dollar (European Central Bank averages, via the [Bank of Finland](https://www.suomenpankki.fi/en/statistics/interest-rates-and-exchange-rates/exchange-rates/average-annual-exchange-rates-for-the-year-2025/)); 10.39 Norwegian kroner per dollar (Federal Reserve).
    """
    )
    return


if __name__ == "__main__":
    app.run()
