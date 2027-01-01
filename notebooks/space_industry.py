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
    # Space industry snapshot (2025 order-of-magnitude)
    - Global space economy 2025 (Space Foundation): \$686B, up 12%. Commercial \$544.3B, government about \$142B
    - Core satellite industry 2025 (SIA / BryceTech: launch + manufacturing + services + ground): \$303B
    - What changed since 2024: launch revenue grew 33% to \$12.4B and a record 4,434 satellites went up. SpaceX's IPO filing gives segment figures: Starlink's segment made \$11.4B in 2025, against \$4.1B for the launch segment.
    """
    )
    return


@app.cell
def _():
    import plotly.graph_objects as go

    return (go,)


@app.cell
def _(go):
    segment_data_space = [
        {"segment": "Launch services", "value_billion": 12.4},
        {"segment": "Satellite manufacturing", "value_billion": 20.4},
        {"segment": "Satellite services", "value_billion": 105.0},
        {"segment": "Ground equipment (sat)", "value_billion": 165.2},
        {"segment": "Earth observation & analytics (2024)", "value_billion": 5.4},
        {"segment": "Space tourism & crew", "value_billion": 1.4},
    ]

    pie_labels_space = [entry["segment"] for entry in segment_data_space]
    pie_values_space = [entry["value_billion"] for entry in segment_data_space]

    pie_fig_space = go.Figure(
        data=[
            go.Pie(
                labels=pie_labels_space,
                values=pie_values_space,
                hole=0.4,
                textinfo="label+percent",
                texttemplate="<b>%{label}</b><br>$%{value:.1f}B<br>%{percent}",
                hovertemplate="<b>%{label}</b><br>Market Size: $%{value}B<br><extra></extra>",
            )
        ]
    )

    pie_fig_space.update_layout(
        title="Space industry segments (2025, USD billions)",
        annotations=[
            dict(
                text="~$310B<br>core + near-core",
                x=0.5,
                y=0.5,
                font_size=14,
                showarrow=False,
            )
        ],
        showlegend=True,
    )

    pie_fig_space
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    Notes on the pie:
    - Launch, manufacturing, services and ground are SIA figures for 2025. They sum to \$303.0B.
    - Earth observation (\$5.4B) is a 2024 figure from Novaspace; no 2025 figure was found. Part of it is also inside SIA's satellite services.
    - Space tourism is the middle of two 2025 estimates (\$1.2B and \$1.6B). Blue Origin paused New Shepard in January 2026 for at least two years, and Virgin Galactic has paused commercial flights.
    - The pie covers about \$310B, not the full \$686B space economy.
    - Launch and manufacturing are small compared with services and ground equipment.
    """
    )
    return


@app.cell
def _(go):
    import json
    import textwrap
    from pathlib import Path

    base_dir = Path(__file__).parent if "__file__" in globals() else Path.cwd()
    space_nodes_path = base_dir / "data" / "space_nodes.json"

    if not space_nodes_path.exists():
        raise FileNotFoundError(f"Space nodes file not found at {space_nodes_path}")

    with space_nodes_path.open("r", encoding="utf-8") as space_nodes_file:
        space_nodes = json.load(space_nodes_file)

    icicle_labels_space = [node["label"] for node in space_nodes]
    icicle_parents_space = [node["parent"] for node in space_nodes]
    icicle_values_space = [node["value"] for node in space_nodes]
    icicle_hover_space = [node["hover"] for node in space_nodes]

    icicle_fig_space = go.Figure(
        go.Icicle(
            labels=icicle_labels_space,
            parents=icicle_parents_space,
            values=icicle_values_space,
            branchvalues="total",
            customdata=icicle_hover_space,
            hovertemplate="<b>%{label}</b><br>%{customdata}<extra></extra>",
            text=[
                "<br>".join(textwrap.wrap(label, 13, break_long_words=False))
                for label in icicle_labels_space
            ],
            texttemplate=[
                "%{text}<br>%{value:,.5~r}" + ("<br>%{percentParent}" if parent else "")
                for parent in icicle_parents_space
            ],
            tiling={"orientation": "v"},
        )
    )

    icicle_fig_space.update_traces(root_color="lightgrey")
    icicle_fig_space.update_layout(
        title="Space economy icicle: 2025 revenue scale (USD billions, rough)",
        margin=dict(t=70, l=0, r=0, b=0),
        uniformtext=dict(minsize=9, mode="hide"),
        height=800,
    )

    icicle_fig_space
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    How to read the icicle:
    - The root is the Space Foundation total. The core satellite industry is SIA's figure. The two publishers use different definitions: SIA's own total for the space economy is \$429B.
    - Two boxes are calculated across publishers. "Government space budgets" is the total minus commercial. "Other commercial space" is commercial minus the SIA satellite industry, and it is mostly positioning and navigation services. Agencies also buy from the satellite industry, so some overlap remains.
    - Every "Other" box is its parent minus the companies shown, so it is rough: fiscal years differ (Viasat ends March 2026, Planet January 2026) and Garmin is whole-company revenue.
    - The 2024 version showed GNSS downstream (\$260B) as its own box. That figure includes GNSS devices, which SIA already counts as ground equipment, so it is now only mentioned: EUSPA puts GNSS devices and services at about €300B in 2024.
    - Ground equipment is no longer split into GNSS, network and consumer gear, because the 2025 dollar split is not public. SIA gives growth only: GNSS 6%, network 8%.
    - Removed: Qualcomm (its whole \$39B is not GNSS), Maxar (its satellite unit is now Lanteris), Blue Origin and Axiom (no usable revenue figure).
    - Older figures kept and marked: ULA, Kratos space, u-blox (2023) and the planned Airbus/Thales/Leonardo venture (2024 base).
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    Sources:
    - Space Foundation, [State of the Global Space Economy](https://www.spacefoundation.org/wp-content/uploads/2026/07/SF-GSE-REPORT-2026July-FOR-RELEASE.pdf), Jul 2026
    - Payload, [Breaking down the \$686B space economy](https://payloadspace.com/breaking-down-the-686b-space-economy/), Jul 2026
    - Satellite Industry Association, [29th annual State of the Satellite Industry Report](https://sia.org/affordability-productivity-drive-historic-satellite-industry-growth-satellite-industry-association-releases-29th-annual-state-of-the-satellite-industry-report/), 13 May 2026
    - EUSPA, [EU Space Market Report](https://euspa.europa.eu/market-report), 2024 data, accessed Jan 2027
    - Novaspace, [Geopolitical Shifts and AI Reshapes Earth Observation Market](https://nova.space/press-release/geopolitical-shifts-and-ai-reshapes-earth-observation-market/), Oct 2025
    - Fortune Business Insights, [Space Tourism Market](https://www.fortunebusinessinsights.com/space-tourism-market-110744), 2025 base year, accessed Jan 2027
    - Global Market Insights, [Space Tourism Market](https://www.gminsights.com/industry-analysis/space-tourism-market), 2025 base year, accessed Jan 2027
    - Morningstar, [6 Charts on SpaceX's Pre-IPO Financials](https://www.morningstar.com/stocks/6-charts-spacexs-s-1-financials), May 2026
    - Blue Origin, [New Shepard to pause flights](https://www.blueorigin.com/news/new-shepard-to-pause-flights), 30 Jan 2026
    - Aerospace Testing International, [European firms to merge satellite businesses for Project Bromo](https://www.aerospacetestinginternational.com/news/european-firms-to-merge-satellite-businesses-for-project-bromo.html), Oct 2025
    - Company results: [Rocket Lab](https://investors.rocketlabcorp.com/news-releases/news-release-details/rocket-lab-announces-fourth-quarter-and-full-year-2025-financial), [Rocket Lab launch split](https://finance.yahoo.com/markets/stocks/articles/spacex-ipo-fever-hits-one-155802975.html), [Viasat](https://investors.viasat.com/node/27661/pdf), [SES](https://www.ses.com/news/press-release/full-year-2025-results), [Garmin](https://www8.garmin.com/aboutGarmin/invRelations/reports/2025_Q4_Earnings_Press_Release.pdf), [Comtech](https://www.sec.gov/Archives/edgar/data/23197/000002319725000080/cmtl-20250731.htm), [Gilat](https://finviz.com/news/305358/gilat-reports-fourth-quarter-and-full-year-2025-results), [Intellian](https://quartr.com/events/intellian-technologies-inc-189300-q4-2025_F1jNgREH), [Kratos](https://www.sec.gov/Archives/edgar/data/1069258/000106925826000012/ktos202512288kexhibit991.htm), [Planet](https://s29.q4cdn.com/903184914/files/doc_earnings/2026/q4/earnings-result/PL-Q4-26-Press-Release.pdf), [Spire](https://www.sec.gov/Archives/edgar/data/1816017/000119312526112484/spir-ex99_1.htm), [Virgin Galactic](https://s29.q4cdn.com/417755062/files/doc_news/2026/SPCE-2025-12-31_8K-99-1-Earnings-Release-3-30-26-FNAL.pdf), [Intuitive Machines](https://investors.intuitivemachines.com/news-releases/news-release-details/intuitive-machines-reports-fourth-quarter-and-full-year-2025), Nov 2025 to May 2026
    - Bank of Finland / ECB, [Average annual exchange rates for 2025](https://www.suomenpankki.fi/en/statistics/interest-rates-and-exchange-rates/exchange-rates/average-annual-exchange-rates-for-the-year-2025/), 2026
    - Federal Reserve (FRED), [South Korean won to U.S. dollar, annual average](https://fred.stlouisfed.org/series/AEXKOUS), 2026
    - Currency: 2025 average rates, 1.130 USD per EUR and 1,421 KRW per USD
    """
    )
    return


if __name__ == "__main__":
    app.run()
