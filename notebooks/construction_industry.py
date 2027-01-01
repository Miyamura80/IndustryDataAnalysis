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
    # Construction industry snapshot (2025)

    - Global construction market: ~\$14.8T in 2025 on MarketLine's definition (~\$14.6T in 2024). Other definitions range from \$9.4T (Oxford Economics, constant 2023 prices) to \$15.6T (Allianz Trade).
    - Residential: ~\$5.1T, down from ~\$5.3T in 2024. New construction is ~\$3.0T of that.
    - Non-residential, including infrastructure: ~\$9.7T, up from ~\$9.3T.
    - Infrastructure was ~\$3.0T of non-residential in 2024. No 2025 split was found, so it is no longer shown as its own slice.
    - Real growth in 2025 was close to zero: estimates run from +0.5% (GlobalData) to -2% (Allianz Trade) and -2.4% (Oxford Economics), the last two being forecasts made during the year.
    - Base year is 2025. Last refreshed 1 January 2027.
    """
    )
    return


@app.cell
def _():
    import plotly.graph_objects as go

    return (go,)


@app.cell
def _(go):
    segment_data_construction = [
        {"segment": "Residential: new construction", "value_billion": 2958.2},
        {"segment": "Residential: other work", "value_billion": 2139.3},
        {"segment": "Non-residential incl. infrastructure", "value_billion": 9702.0},
    ]

    pie_labels_construction = [entry["segment"] for entry in segment_data_construction]
    pie_values_construction = [
        entry["value_billion"] for entry in segment_data_construction
    ]

    pie_fig_construction = go.Figure(
        data=[
            go.Pie(
                labels=pie_labels_construction,
                values=pie_values_construction,
                hole=0.4,
                textinfo="label+percent",
                texttemplate="<b>%{label}</b><br>$%{value:,.0f}B<br>%{percent}",
                hovertemplate="<b>%{label}</b><br>Market Size: $%{value}B<br><extra></extra>",
            )
        ]
    )

    pie_fig_construction.update_layout(
        title="Construction segments (2025, USD billions; MarketLine)",
        annotations=[
            dict(text="Segment cuts", x=0.5, y=0.5, font_size=14, showarrow=False)
        ],
        showlegend=True,
    )

    pie_fig_construction
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    Notes on the pie:

    - All three slices now come from one publisher (MarketLine), so they sum to its market total (~\$14.8T). The 2024 edition mixed sources and reached \$13.6T.
    - The change in residential from \$4.3T in the 2024 edition to \$5.1T here is a change of source. On MarketLine's own series residential fell, which it attributes to high interest rates.
    - Residential "other work" is the residential total minus new construction; the publisher summary does not break it down.
    - Infrastructure sits inside non-residential. In 2024 it was \$3,017B, or 32.4% of that segment.
    """
    )
    return


@app.cell
def _(go):
    import json
    import pathlib

    base_dir = (
        pathlib.Path(__file__).parent if "__file__" in globals() else pathlib.Path.cwd()
    )
    construction_nodes_path = base_dir / "data" / "construction_nodes.json"

    if not construction_nodes_path.exists():
        raise FileNotFoundError(
            f"Construction nodes file not found at {construction_nodes_path}"
        )

    with construction_nodes_path.open("r", encoding="utf-8") as construction_nodes_file:
        construction_nodes = json.load(construction_nodes_file)

    icicle_labels_construction = [node["label"] for node in construction_nodes]
    icicle_parents_construction = [node["parent"] for node in construction_nodes]
    icicle_values_construction = [node["value"] for node in construction_nodes]
    icicle_hover_construction = [node["hover"] for node in construction_nodes]

    icicle_fig_construction = go.Figure(
        go.Icicle(
            labels=icicle_labels_construction,
            parents=icicle_parents_construction,
            values=icicle_values_construction,
            branchvalues="total",
            customdata=icicle_hover_construction,
            hovertemplate="<b>%{label}</b><br>%{customdata}<extra></extra>",
            textinfo="label+value+percent parent",
            tiling={"orientation": "v"},
        )
    )

    icicle_fig_construction.update_layout(
        title="Construction icicle: 2025 scale (USD billions, directional)",
        margin=dict(t=70, l=0, r=0, b=0),
        uniformtext=dict(minsize=10, mode="hide"),
        height=800,
    )

    icicle_fig_construction
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    How to read the icicle:

    - Root is MarketLine's 2025 total (\$14,799.5B). "Other" nodes hold everything not itemized, so child values sum exactly to their parent.
    - Company nodes show total group revenue converted at 2025 average exchange rates. They include work outside the parent segment (CSCEC builds housing, VINCI runs concessions), so read them as scale, not market share.
    - Non-residential contractors are grouped by home region because 2025 revenue cannot be split cleanly between buildings and infrastructure.
    - US homebuilders shrank in 2025, and Lennar fell further in fiscal 2026 (\$30.3B). D.R. Horton reported about \$33B for fiscal 2026. Turner helped ACS grow almost 20%.
    - Use this for order-of-magnitude sizing, not for precise reconciliation.
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    ## Sources and method

    Refreshed 1 January 2027. MarketLine figures were read from distributor summaries, not the full reports.

    - MarketLine via GII Research, [Construction Global Industry Almanac 2021-2030](https://www.giiresearch.com/report/mkl2070360-construction-global-industry-almanac.html): non-residential \$9,702.0B, 65.6% of the 2025 industry total. The listing prints this number with misplaced commas; the reading used here matches the stated percentage and the residential figure.
    - MarketLine via GII Research, [Residential Construction Global Industry Almanac](https://www.giiresearch.com/report/mkl2070359-residential-construction-global-industry-almanac.html): \$5,097.5B, of which new construction \$2,958.2B.
    - MarketLine, [Global Non-Residential Construction](https://www.marketresearch.com/MarketLine-v3883/Global-Non-Residential-Construction-41229963): infrastructure share, 2024.
    - Cross-checks: [Allianz Trade](https://www.allianz-trade.com/en_global/economic-research/sector-reports/construction.html), [Oxford Economics](https://www.oxfordeconomics.com/resource/global-construction-outlook-2025-26/) and [GlobalData](https://www.marketresearch.com/GlobalData-v3648/Construction-Size-Trends-Growth-Forecasts-43918542) (Q4 2025). The first two were forecasts made during 2025.
    - Homebuilders: [D.R. Horton](https://www.sec.gov/Archives/edgar/data/882184/000088218425000044/a9302025exhibit991.htm) (28 Oct 2025), [Lennar](https://investors.lennar.com/press-releases/2025/12-16-2025-213022894) (16 Dec 2025), [PulteGroup](https://www.businesswire.com/news/home/20260129530503/en) (29 Jan 2026).
    - Contractors: CSCEC 2025 annual report ([Xinhua](https://www.news.cn/energy/20260421/c5ddcb5ee2b04b21baee128826dbdbcd/c.html), 21 Apr 2026), China Railway Group and CRCC 2025 annual reports (30 Mar 2026), [VINCI](https://www.vinci.com/en/newsroom/press-releases/2025-annual-results) (5 Feb 2026), [ACS](https://pressroom.grupoacs.com/en/news/acs-group-increases-its-net-profit-by-15-to-950-million) (Feb 2026), [Bouygues](https://www.bouygues.com/en/publications-at-a-glance/magazine/full-year-2025-results/) (26 Feb 2026).
    - Exchange rates, 2025 averages: \$1.13 per euro (European Central Bank), 7.1875 yuan per dollar ([Federal Reserve G.5A](https://www.federalreserve.gov/releases/g5a/20260105/)).
    """
    )
    return


if __name__ == "__main__":
    app.run()
