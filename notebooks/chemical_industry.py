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
    # Chemicals industry snapshot (2025)

    - World chemical sales excluding pharmaceuticals: ~\$5.5T in 2025. China accounts for about 46% and the EU27 for 12.7% (Cefic).
    - The five functional segments below cover about \$2.2T of that.
    - Base year is 2025. Consumer & care, aromatics, construction chemicals and a few company figures had no usable newer number and are labelled with their own year. Last refreshed 1 January 2027.
    """
    )
    return


@app.cell
def _():
    import plotly.graph_objects as go

    return (go,)


@app.cell
def _(go):
    # Data based on the "How this hangs together" section
    segment_data = [
        {"segment": "Specialty Chemicals", "value_trillion": 1.0},
        {"segment": "Petrochemicals & Polymers", "value_trillion": 0.675},
        {"segment": "Agrochemicals", "value_trillion": 0.300},
        {"segment": "Consumer & Care Chemicals (2024)", "value_trillion": 0.125},
        {"segment": "Industrial Gases", "value_trillion": 0.119},
    ]

    pie_labels = [entry["segment"] for entry in segment_data]
    pie_values_trillion = [entry["value_trillion"] for entry in segment_data]

    # Create the pie chart
    pie_fig = go.Figure(
        data=[
            go.Pie(
                labels=pie_labels,
                values=pie_values_trillion,
                hole=0.4,
                textinfo="label+percent",
                texttemplate="<b>%{label}</b><br>$%{value:.3f}T<br>%{percent}",
                hovertemplate="<b>%{label}</b><br>Market Size: $%{value}T<br><extra></extra>",
            )
        ]
    )

    pie_fig.update_layout(
        title="Global Chemicals Industry Segmentation (2025 estimates; consumer & care 2024)",
        annotations=[
            dict(text="Major<br>Segments", x=0.5, y=0.5, font_size=14, showarrow=False)
        ],
        showlegend=True,
    )

    pie_fig
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    Note on data:

    The chart above shows the major functional segments. They sum to about US\$2.22T.

    The total world market is about US\$5.5T for 2025 excluding pharmaceuticals. Cefic reports EU27 sales of €621B as 12.7% of the world total, which implies roughly €4.9T; the dollar figure is our conversion, not a Cefic number. Cefic's own world figure for 2024 is €5.03T. The gap to the five segments is base inorganics, intermediates and downstream formulated products that do not fit the five buckets, plus differences between publishers.

    Two segments moved because of scope as well as growth: agrochemicals (~\$250B in the 2024 edition, \$300B here) now uses a Grand View Research definition, and petrochemicals (\$675B) uses Fortune Business Insights. Other 2025 petrochemical estimates run from \$578B to \$850B.
    """
    )
    return


@app.cell
def _(go):
    import json
    from pathlib import Path

    data_path = Path(__file__).parent / "chemical_nodes.json"
    with data_path.open("r", encoding="utf-8") as f:
        icicle_nodes = json.load(f)

    icicle_labels = [node["label"] for node in icicle_nodes]
    icicle_parents = [node["parent"] for node in icicle_nodes]
    icicle_values = [node["value"] for node in icicle_nodes]
    icicle_hover_texts = [node["hover"] for node in icicle_nodes]

    icicle_fig = go.Figure(
        go.Icicle(
            labels=icicle_labels,
            parents=icicle_parents,
            values=icicle_values,
            branchvalues="total",
            customdata=icicle_hover_texts,
            hovertemplate="<b>%{label}</b><br>%{customdata}<extra></extra>",
            textinfo="label+value+percent parent",
            tiling={"orientation": "v"},
        )
    )

    icicle_fig.update_layout(
        title="Chemicals Industry Icicle: 2025 market size (billions USD, rough)",
        margin=dict(t=70, l=0, r=0, b=0),
        uniformtext=dict(minsize=10, mode="hide"),
        height=800,
    )

    icicle_fig
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    How to read the icicle:

    - Root uses the ~US\$5.5T ex-pharma estimate. Parents have an "Other" node for everything not itemized, except Petrochemicals & Polymers, which is a gross sum (next point).
    - Petrochemicals & Polymers is the gross sum of its product slices (ethylene, propylene, aromatics, PE, PP, PVC, PET, styrenics). It is larger than the \$675B net figure in the pie because feedstocks are counted again in the polymers made from them, and the BASF and Dow segment boxes sit next to product slices that already include their sales.
    - Company sizes inside the petrochemical product slices (for example ExxonMobil ethylene) are illustrative. Companies do not disclose them and they were not updated.
    - Specialty Chemicals is broken down into key sub-segments (paints, adhesives, electronics, etc.) with representative market leaders.
    - Other company nodes use reported 2025 segment or group sales converted at 2025 average exchange rates, unless the label or hover text gives another year. Some include sales outside the parent segment.
    - Logos for the highlighted companies live in `media/companies/chemical_industry/` and can be linked or layered into custom tooltips if desired.
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    ## Sources and method

    Refreshed 1 January 2027. Market sizes are research-firm estimates, mostly read from publisher summaries. Publishers differ between slices, so compare sizes, not growth against the 2024 edition.

    - World market: Cefic, [Facts and Figures of the European Chemical Industry 2026](https://cefic.org/facts-and-figures-of-the-european-chemical-industry/) (Dec 2026).
    - Segments: Grand View Research, [Specialty Chemicals](https://www.grandviewresearch.com/industry-analysis/specialty-chemicals-market), [Agrochemicals](https://www.grandviewresearch.com/industry-analysis/agrochemicals-market), [Industrial Gases](https://www.grandviewresearch.com/industry-analysis/industrial-gases-market); Fortune Business Insights, [Petrochemicals](https://www.fortunebusinessinsights.com/petrochemicals-market-102363).
    - Polymers and olefins: Grand View Research, [PE](https://www.grandviewresearch.com/industry-analysis/polyethylene-pe-market), [PP](https://www.grandviewresearch.com/industry-analysis/polypropylene-market), [PET](https://www.grandviewresearch.com/industry-analysis/polyethylene-terephthalate-market); Fortune Business Insights (propylene, PVC); VPA Research (ethylene, polystyrene).
    - Specialty sub-segments: Grand View Research, [Paints & Coatings](https://www.grandviewresearch.com/industry-analysis/paints-coatings-market), [Construction Chemicals](https://www.grandviewresearch.com/industry-analysis/construction-chemicals-market), [Adhesives & Sealants](https://www.grandviewresearch.com/industry-analysis/adhesives-and-sealants-market), [Water Treatment](https://www.grandviewresearch.com/industry-analysis/water-treatment-chemical-market), [Oilfield](https://www.grandviewresearch.com/industry-analysis/oilfield-chemicals-market), [Personal Care Specialty Ingredients](https://www.grandviewresearch.com/industry-analysis/personal-care-specialty-ingredients-market), [Flavors & Fragrances](https://www.grandviewresearch.com/industry-analysis/flavors-fragrances-market), [Textile](https://www.grandviewresearch.com/industry-analysis/textile-chemical-market); BCC Research (electronic chemicals).
    - Companies: 2025 annual results published January to May 2026, including [BASF Report 2025](https://report.basf.com/2025), [Clariant](https://www.clariant.com/corporate/news/2026/02/clariant-delivers-third-year-of-strong-ebitda-margin-improvement), [Givaudan](https://www.givaudan.com/files/giv-2025-financial-summary.pdf), [Symrise](https://www.symrise.com/newsroom/article/symrise-delivered-solid-organic-sales-growth-and-strong-profitability-improvement-for-2025/), [IFF](https://www.businesswire.com/news/home/20260211087848/en/), [Kemira](https://www.kemira.com/news-and-stories/newsroom/releases/kemira-oyjs-financial-statements-bulletin-2025-solid-profitability-in-a-continued-weak-market-environment/) and [SLB on ChampionX](https://www.slb.com/news-and-insights/newsroom/press-release/2025/slb-completes-acquisition-of-championx). Halliburton's segment revenue and JSR's sales come from secondary summaries.
    - Exchange rates: 2025 averages of \$1.13 per euro, 149.6 yen per dollar and \$1.32 per pound, from European Central Bank averages published by the [Bank of Finland](https://www.suomenpankki.fi/en/statistics/interest-rates-and-exchange-rates/exchange-rates/average-annual-exchange-rates-for-the-year-2025/); 0.831 francs per dollar (IRS yearly average, read from a third-party copy).
    """
    )
    return


if __name__ == "__main__":
    app.run()
