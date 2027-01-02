import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _(mo):
    mo.md(
        """
    # If the ocean were a country, its \$2.6 trillion economy would rank among the world's five largest (OECD: fifth in 2019).

    More than 80% of global goods trade by volume travels by sea. The ocean economy grew 2.5x between 1995 and 2020, against 1.9x for the world economy (UNCTAD 2025). In 2025, seaborne trade reached 12.3 billion tons, up 1.9% (UNCTAD 2026), roughly 1.5 tons for every person on Earth. UNCTAD had put 2024 at 12.7 billion tons in its previous edition, so its series has been revised and the two figures do not show a fall.

    ---

    ## Blue Economy Overview (2025, or latest year where stated)
    - Two different measures: ocean economy value added was \$2.6T in 2020 in real terms (OECD, its latest global estimate), and ocean trade (exports of goods and services) was ~\$2.5T in 2025 (UNCTAD).
    - Marine and coastal tourism is the largest ocean trade segment at \$785B in 2025 (~31% of ocean trade).
    - Maritime freight moves most goods trade by volume but earned \$487B in 2025, ~19% of ocean trade by value.
    - Offshore wind is among the fastest-growing segments: ~\$46B in 2025, forecast to reach ~\$246B by 2035 at ~18% a year (Precedence Research).
    - Three companies (SubCom, ASN, NEC) control >60% of submarine cables carrying 99% of intercontinental internet traffic.
    """
    )
    return


@app.cell
def _():
    import plotly.graph_objects as go

    return (go,)


@app.cell
def _(go):
    segment_data = [
        {
            "segment": "Marine & Coastal Tourism",
            "value_billion": 785,
            "basis": "2025, services exports (UNCTAD)",
        },
        {
            "segment": "Fisheries & Aquaculture (incl. inland)",
            "value_billion": 545,
            "basis": "2024, first-sale value, marine and freshwater (FAO)",
        },
        {
            "segment": "Maritime Freight Transport",
            "value_billion": 487,
            "basis": "2025, services exports (UNCTAD)",
        },
        {
            "segment": "Shipbuilding & Marine Equipment",
            "value_billion": 256.2,
            "basis": "Shipbuilding $166.2B (2025, Grand View Research) plus older estimates for repair and equipment",
        },
        {
            "segment": "Port Infrastructure & Services",
            "value_billion": 180,
            "basis": "2024 estimate, no like-for-like 2025 figure found",
        },
        {
            "segment": "Offshore Oil & Gas",
            "value_billion": 155.5,
            "basis": "2025, market estimate (Fortune Business Insights)",
        },
        {
            "segment": "Naval Shipbuilding & Maritime Security",
            "value_billion": 111.8,
            "basis": "2025, military shipbuilding $87.1B (IBISWorld) plus maritime security $24.7B (Mordor Intelligence)",
        },
        {
            "segment": "Offshore Wind Energy",
            "value_billion": 46.4,
            "basis": "2025, market estimate (Precedence Research)",
        },
        {
            "segment": "Desalination & Water",
            "value_billion": 42,
            "basis": "2024 estimate; 2025 equipment-only estimates are $12-20B",
        },
        {
            "segment": "Submarine Cables (power & telecom)",
            "value_billion": 33.8,
            "basis": "2025, market estimate (Grand View Research)",
        },
        {
            "segment": "Marine Biotechnology",
            "value_billion": 7.3,
            "basis": "2025, market estimate (Precedence Research)",
        },
        {
            "segment": "Deep-Sea Mining",
            "value_billion": 3.9,
            "basis": "2025, projection for a pre-commercial market (Fairfield Market Research)",
        },
    ]

    pie_labels = [d["segment"] for d in segment_data]
    pie_values = [d["value_billion"] for d in segment_data]

    pie_basis = [d["basis"] for d in segment_data]

    pie_fig = go.Figure(
        data=[
            go.Pie(
                labels=pie_labels,
                values=pie_values,
                hole=0.4,
                textinfo="label+percent",
                texttemplate="<b>%{label}</b><br>$%{value:.1f}B<br>%{percent}",
                customdata=pie_basis,
                hovertemplate="<b>%{label}</b><br>$%{value:.1f}B<br>%{customdata}<extra></extra>",
            )
        ]
    )

    pie_fig.update_layout(
        title="Blue economy segments (2025 or latest year, separate estimates, USD billions)",
        annotations=[
            dict(text="~$2.7T<br>sum", x=0.5, y=0.5, font_size=16, showarrow=False)
        ],
        showlegend=True,
        height=600,
    )

    pie_fig
    return


@app.cell
def _(mo):
    mo.md(
        """
    Segmentation notes:
    - The ~\$2.7T in the center is only the sum of the slices, which come from different publishers with different definitions. It is not a measured total. UNCTAD's own total for ocean trade is ~\$2.5T (2025).
    - The sum was ~\$2.2T in the previous version of this chart. Most of the increase comes from changes of publisher and scope, so it does not show growth. The largest change is fisheries and aquaculture, from \$310B to \$545B, because the FAO figure also counts freshwater fish.
    - Marine and coastal tourism (\$785B, UNCTAD exports, 2025) is the largest slice. Exports count spending by foreign visitors, so domestic beach tourism is outside it. UNCTAD's 2023 figure was \$725B.
    - Maritime freight (\$487B, UNCTAD exports, 2025) carried 12.3 billion tons of cargo. The earlier \$387B was a market-research estimate for 2024. Ports (\$180B) are a separate slice and still a 2024 estimate.
    - Fisheries and aquaculture (\$545B, first-sale value, 2024) includes \$391B from aquaculture, algae included. About 63% of farmed aquatic animals by weight come from fresh water. Farmed aquatic animals first overtook wild capture in 2022 and passed 100 million tonnes in 2024 (FAO).
    - Market-research estimates vary widely for the same segment and year: offshore wind \$16-77B, warships \$75-116B, maritime security \$4-36B, and deep-sea mining \$2-7B. Forecast growth rates vary as much: ~18% a year for offshore wind (Precedence), ~7% for marine biotech (Precedence), and ~6% to ~36% for deep-sea mining.
    - Slices mix exports, first-sale values and market revenue, and none of them is GVA. Some double-counting exists, for example between shipbuilding and naval shipbuilding.
    - Sources: UNCTAD, FAO, Grand View Research, Fortune Business Insights, IBISWorld, Mordor Intelligence, Precedence Research, Fairfield Market Research. Full list at the end.
    """
    )
    return


@app.cell
def _(go):
    import json
    import pathlib

    _base_dir = (
        pathlib.Path(__file__).parent
        if "__file__" in globals()
        else (
            pathlib.Path.cwd() / "notebooks"
            if (pathlib.Path.cwd() / "notebooks").exists()
            else pathlib.Path.cwd()
        )
    )
    _nodes_path = _base_dir / "data" / "ocean_nodes.json"

    if not _nodes_path.exists():
        raise FileNotFoundError(f"Ocean nodes file not found at {_nodes_path}")

    with _nodes_path.open("r", encoding="utf-8") as _f:
        _nodes = json.load(_f)

    _icicle_labels = [node["label"] for node in _nodes]
    _icicle_parents = [node["parent"] for node in _nodes]
    _icicle_values = [node["value"] for node in _nodes]
    _icicle_hover = [node["hover"] for node in _nodes]

    icicle_fig = go.Figure(
        go.Icicle(
            labels=_icicle_labels,
            parents=_icicle_parents,
            values=_icicle_values,
            branchvalues="total",
            customdata=_icicle_hover,
            hovertemplate="<b>%{label}</b><br>%{customdata}<extra></extra>",
            textinfo="label+value+percent parent",
            tiling={"orientation": "v"},
        )
    )

    icicle_fig.update_layout(
        title="Blue economy icicle map: 2025 or latest year (USD billions)",
        margin=dict(t=90, l=30, r=30, b=30),
        uniformtext=dict(minsize=10, mode="hide"),
        height=800,
    )

    icicle_fig.update_traces(
        root_color="lightgrey",
        tiling=dict(orientation="v"),
        maxdepth=4,
    )

    icicle_fig
    return


@app.cell
def _(mo):
    mo.md(
        """
    How to read the icicle:
    - The root (~\$2.7T) is the sum of eight branches: Tourism, Transport, Food, Shipbuilding, Energy, Naval, Infrastructure, and Deep-Sea Mining. It is a sum of separate estimates, as in the donut above, and not a measured total.
    - Company nodes are illustrative. Most show total company revenue for 2025, which often includes other businesses and other countries' markets, so they do not sum to parents. The unnamed space represents other market participants. The hover says when a figure is a segment, an older estimate, or a different fiscal year.
    - Marine and coastal tourism (\$785B) is the largest branch. The cruise box (\$63.3B) is the sum of its four operators and the boating box is an older market estimate. They measure different things from the \$785B of exports, so the rest of the branch is left blank instead of being shown as a remainder.
    - Container shipping is still a 2024 estimate of \$175B. The four named carriers (Maersk, CMA CGM, COSCO, Hapag-Lloyd) had \$119.2B of container shipping revenue in 2025. The unnamed portion includes MSC (#1 by fleet size, private), Evergreen, ONE, and others.
    - The container, bulk and tanker boxes come from an older \$387B estimate, so they leave \$100B blank under UNCTAD's \$487B. The finfish and shellfish boxes are older estimates too and leave space under FAO's aquaculture total.
    - Offshore Energy: oil and gas (\$155.5B) is still about 3x larger than wind (\$46.4B). Floating wind is 0.3% of installed offshore capacity (278 MW of 92.5 GW at the end of 2025, GWEC), and the two wind boxes are split on that share.
    - Submarine cables is a concentrated industry: three companies (SubCom, ASN, NEC) control >60% of wet-plant manufacturing for cables carrying 99% of intercontinental internet data (older estimate). The \$33.8B market box also covers power cables.
    - Currency: company results are converted at 2025 average rates of about EUR 0.886, GBP 0.759, CNY 7.19, KRW 1,421, DKK 6.61, JPY 149.6, SGD 1.31 and THB 32.9 per US dollar.
    - Sources: company results for 2025, UNCTAD, FAO, GWEC and the market-research publishers in the list at the end.
    """
    )
    return


@app.cell
def _(go):
    strategy_companies = [
        {
            "company": "Maersk",
            "country": "DK",
            "strategy": "Ocean logistics integrators",
            "revenue_b": 54.0,
            "hover": "Total group $54.0B (2025). Ocean $35.0B + Logistics $15.1B + Terminals $5.3B, before eliminations. Integrating end-to-end.",
        },
        {
            "company": "CMA CGM",
            "country": "FR",
            "strategy": "Ocean logistics integrators",
            "revenue_b": 54.4,
            "hover": "Total group $54.4B (2025). Container shipping $34.3B, logistics (CEVA) $18.3B, terminals, air cargo and media $4.3B, before eliminations. Private (Saade family).",
        },
        {
            "company": "COSCO Shipping",
            "country": "CN",
            "strategy": "Ocean logistics integrators",
            "revenue_b": 30.5,
            "hover": "COSCO SHIPPING Holdings: CNY 219.5B (~$30.5B, 2025). State-owned. #4 by container fleet. Container shipping plus terminals.",
        },
        {
            "company": "DP World",
            "country": "AE",
            "strategy": "Ocean logistics integrators",
            "revenue_b": 24.4,
            "hover": "Revenue $24.4B (2025 record, +22%). 93.4M TEU gross throughput. Includes large logistics businesses outside ports.",
        },
        {
            "company": "Equinor",
            "country": "NO",
            "strategy": "Energy transition players",
            "revenue_b": 106.5,
            "hover": "$106.5B total revenues and other income (2025). Mostly oil and gas. Offshore wind includes Dogger Bank and Empire Wind. Dropped its 10-12 GW renewables target for 2030 in 2026; CEO expects about 6-7 GW.",
        },
        {
            "company": "Ørsted",
            "country": "DK",
            "strategy": "Energy transition players",
            "revenue_b": 11.1,
            "hover": "DKK 73.2B (~$11.1B, 2025), including onshore, bioenergy and asset sales. Former DONG Energy (Danish Oil & Natural Gas). 10.2 GW offshore wind installed, 8.1 GW under construction; 18.5 GW renewables in total.",
        },
        {
            "company": "Petrobras",
            "country": "BR",
            "strategy": "Energy transition players",
            "revenue_b": 89.2,
            "hover": "$89.2B (2025; $91.4B in 2024). Total sales revenue, including refining and fuels. Mostly offshore production. Pre-salt deep water is core.",
        },
        {
            "company": "China CSSC Holdings",
            "country": "CN",
            "strategy": "Shipyard conglomerates",
            "revenue_b": 21.1,
            "hover": "CNY 152.0B (~$21.1B, 2025). Listed arm of China State Shipbuilding Corp. Much larger than in earlier years because it absorbed the listed arm of CSIC in 2025. State-owned. Includes naval work.",
        },
        {
            "company": "HD Hyundai Heavy",
            "country": "KR",
            "strategy": "Shipyard conglomerates",
            "revenue_b": 12.4,
            "hover": "KRW 17.58T (~$12.4B, 2025). Includes HD Hyundai Mipo only from the 1 Dec 2025 merger. Includes engines and naval ships. Parent HD KSOE: KRW 29.9T.",
        },
        {
            "company": "Samsung Heavy",
            "country": "KR",
            "strategy": "Shipyard conglomerates",
            "revenue_b": 7.5,
            "hover": "KRW 10.65T (~$7.5B, 2025). LNG carrier and offshore production unit specialist.",
        },
        {
            "company": "Fincantieri",
            "country": "IT",
            "strategy": "Shipyard conglomerates",
            "revenue_b": 10.4,
            "hover": "EUR 9.19B (~$10.4B, 2025). Shipbuilding segment EUR 6.6B. World leader in cruise ship construction. Also naval vessels (Italian/US Navy). Record EUR 63.2B backlog.",
        },
        {
            "company": "Carnival Corp",
            "country": "US",
            "strategy": "Cruise & marine tourism",
            "revenue_b": 26.6,
            "hover": "$26.6B (fiscal year to 30 Nov 2025, a record then; $27.7B in fiscal 2026). World's largest cruise operator.",
        },
        {
            "company": "Royal Caribbean",
            "country": "US",
            "strategy": "Cruise & marine tourism",
            "revenue_b": 17.9,
            "hover": "$17.9B (2025). Icon class = world's largest cruise ships. Celebrity, Silversea brands.",
        },
        {
            "company": "Norwegian Cruise Line",
            "country": "US",
            "strategy": "Cruise & marine tourism",
            "revenue_b": 9.8,
            "hover": "$9.8B (2025). Premium/luxury positioning via Oceania and Regent Seven Seas brands.",
        },
        {
            "company": "Mowi",
            "country": "NO",
            "strategy": "Seafood & aquaculture",
            "revenue_b": 6.5,
            "hover": "EUR 5.73B (~$6.5B at the 2025 average rate; Mowi quotes $6.8B). World's largest Atlantic salmon farmer. Record harvest of 559,000 tonnes. Norway, Scotland, Chile, Canada operations.",
        },
        {
            "company": "Umios (ex-Maruha Nichiro)",
            "country": "JP",
            "strategy": "Seafood & aquaculture",
            "revenue_b": 7.4,
            "hover": "JPY 1,105.9B (~$7.4B, fiscal year to March 2026). Japan's #1 seafood company. Wild capture + aquaculture + processed foods.",
        },
        {
            "company": "Thai Union",
            "country": "TH",
            "strategy": "Seafood & aquaculture",
            "revenue_b": 4.0,
            "hover": "THB 132.7B (~$4.0B, 2025; one trade report converts it to $3.7B). World's largest canned tuna producer. Chicken of the Sea, John West brands. Includes pet food.",
        },
        {
            "company": "Nissui",
            "country": "JP",
            "strategy": "Seafood & aquaculture",
            "revenue_b": 6.2,
            "hover": "JPY 931.3B (~$6.2B, fiscal year to March 2026). Japan's #2 seafood company, formerly Nippon Suisan. Aquaculture, wild capture, processed foods, logistics.",
        },
        {
            "company": "HII",
            "country": "US",
            "strategy": "Naval & defense",
            "revenue_b": 12.5,
            "hover": "$12.5B (2025), including $3.0B from Mission Technologies. US Navy's sole carrier builder, one of two nuclear submarine builders. Newport News + Ingalls yards.",
        },
        {
            "company": "Naval Group",
            "country": "FR",
            "strategy": "Naval & defense",
            "revenue_b": 5.3,
            "hover": "EUR 4.68B (~$5.3B, 2025). Nuclear subs (Barracuda-class), frigates. French state-owned. Order intake of about EUR 18.8B in 2025.",
        },
        {
            "company": "BAE Systems (Maritime sector)",
            "country": "UK",
            "strategy": "Naval & defense",
            "revenue_b": 9.0,
            "hover": "Maritime sector sales GBP 6.8B (~$9.0B, 2025) of GBP 30.7B total. Type 26 frigates, Astute-class subs, Dreadnought program.",
        },
        {
            "company": "Hanwha Ocean",
            "country": "KR",
            "strategy": "Naval & defense",
            "revenue_b": 8.9,
            "hover": "KRW 12.69T (~$8.9B, 2025). Ex-DSME. Mostly commercial ships: naval and special ships were only ~KRW 1.19T (~$0.8B).",
        },
        {
            "company": "Prysmian",
            "country": "IT",
            "strategy": "Subsea specialists",
            "revenue_b": 22.2,
            "hover": "EUR 19.65B total (~$22.2B, 2025), mostly land cables. Transmission segment (submarine and land high-voltage) ~EUR 3.3B (~$3.7B). World leader in submarine power cables.",
        },
        {
            "company": "SLB",
            "country": "US",
            "strategy": "Subsea specialists",
            "revenue_b": 35.7,
            "hover": "$35.7B total (2025), including $1.5B from ChampionX after the acquisition. Offshore/subsea ~$9B is an older estimate. World's largest oilfield services company.",
        },
        {
            "company": "SubCom",
            "country": "US",
            "strategy": "Subsea specialists",
            "revenue_b": 2.0,
            "hover": "~$2B, older estimate: private company, no 2025 revenue found. One of the few global makers of submarine telecom cable systems. Cerberus closed a $2.3B continuation fund for it in 2026.",
        },
    ]

    _flag = {
        "US": "\U0001f1fa\U0001f1f8",
        "UK": "\U0001f1ec\U0001f1e7",
        "DK": "\U0001f1e9\U0001f1f0",
        "FR": "\U0001f1eb\U0001f1f7",
        "CN": "\U0001f1e8\U0001f1f3",
        "NL": "\U0001f1f3\U0001f1f1",
        "NO": "\U0001f1f3\U0001f1f4",
        "KR": "\U0001f1f0\U0001f1f7",
        "IT": "\U0001f1ee\U0001f1f9",
        "AE": "\U0001f1e6\U0001f1ea",
        "BR": "\U0001f1e7\U0001f1f7",
        "JP": "\U0001f1ef\U0001f1f5",
        "TH": "\U0001f1f9\U0001f1ed",
        "CH": "\U0001f1e8\U0001f1ed",
    }

    _root = "Blue Economy Players"
    _tm_labels = [_root]
    _tm_parents = [""]
    _tm_values = [0.0]
    _tm_customdata = [""]

    _strategies = sorted({c["strategy"] for c in strategy_companies})
    _strat_idx: dict[str, int] = {}
    for _s in _strategies:
        _strat_idx[_s] = len(_tm_labels)
        _tm_labels.append(_s)
        _tm_parents.append(_root)
        _tm_values.append(0.0)
        _tm_customdata.append(f"<b>{_s}</b>")

    _total = 0.0
    for _c in strategy_companies:
        _r = float(_c["revenue_b"])
        _total += _r
        _f = _flag.get(_c["country"], "")
        _lbl = f"{_c['company']} {_f}".strip()

        _tm_labels.append(_lbl)
        _tm_parents.append(_c["strategy"])
        _tm_values.append(_r)
        _tm_customdata.append(
            "<b>{lbl}</b>"
            "<br>Strategy: {strat}"
            "<br>Revenue: ${r:.1f}B"
            "<br>{hover}"
            "<extra></extra>".format(
                lbl=_lbl,
                strat=_c["strategy"],
                r=_r,
                hover=_c["hover"],
            )
        )
        _tm_values[_strat_idx[_c["strategy"]]] += _r

    _tm_values[0] = _total

    treemap_fig = go.Figure(
        go.Treemap(
            labels=_tm_labels,
            parents=_tm_parents,
            values=_tm_values,
            branchvalues="total",
            customdata=_tm_customdata,
            hovertemplate="%{customdata}",
            texttemplate="<b>%{label}</b><br>$%{value:.1f}B",
        )
    )

    treemap_fig.update_layout(
        title="Blue economy competitive landscape by strategic archetype (2025, total company revenue unless labelled)",
        margin=dict(t=90, l=10, r=10, b=10),
    )

    treemap_fig
    return


@app.cell
def _(mo):
    mo.md(
        """
    Strategy archetype notes:

    Companies grouped by HOW they compete in the ocean economy, not by traditional industry verticals:

    1. Ocean logistics integrators (Maersk, CMA CGM, COSCO, DP World): These companies are converging from different starting points -- shipping lines acquiring logistics, port operators expanding inland -- all racing to become end-to-end supply chain platforms. Maersk (\$54.0B) and CMA CGM (\$54.4B) were almost the same size in 2025, both down about 2-3% from \$55.5B in 2024 as freight rates fell, but with different strategies: Maersk divested Svitzer (towage) to double down on integrated logistics, while CMA CGM expanded into air cargo and media.
    2. Energy transition players (Equinor, Orsted, Petrobras): Companies with both offshore oil and gas and offshore wind in their history. Orsted is the extreme case -- formerly Danish Oil & Natural Gas, now focused on renewables. Equinor cut its 2030 renewables target to 10-12 GW in February 2025 and dropped it in 2026, while oil and gas output reached a record of about 2.1M barrels of oil equivalent a day in 2025. Petrobras remains mainly an oil and gas company.
    3. Shipyard conglomerates (CSSC, HD Hyundai Heavy, Samsung Heavy, Fincantieri): China (~53%) and South Korea (~28%) together completed ~80% of global gross tonnage in 2025 (S&P Global data via the Shipbuilders' Association of Japan). New orders fell 27% in 2025 from the 2024 peak, measured in compensated gross tonnage (Clarksons). Fincantieri is the European outlier -- dominant in cruise ship construction.
    4. Cruise and marine tourism (Carnival, Royal Caribbean, Norwegian): All three grew again in 2025, to a combined \$54.3B. A record ~37 million people took ocean cruises in 2025 (CLIA). Capital-intensive: a single large cruise ship costs \$1-1.5B to build.
    5. Seafood and aquaculture (Mowi, Umios, Thai Union, Nissui): Umios is the new name of Maruha Nichiro. Japanese companies lead this group by revenue but Norwegian companies lead in high-value Atlantic salmon. The industry is consolidating -- top 10 companies control ~15% of global seafood trade.
    6. Naval and defense (HII, Naval Group, BAE Maritime, Hanwha Ocean): Driven by geopolitical competition. HII is the US Navy's only aircraft carrier builder. Hanwha Ocean is grouped here for its submarines, but more than 80% of its 2025 revenue came from commercial ships. AUKUS submarine deal (Australia-UK-US) is reshaping global naval supply chains.
    7. Subsea specialists (Prysmian, SLB, SubCom): Companies operating on the ocean floor -- cables, subsea oil and gas infrastructure, and deepwater engineering. The submarine cable triopoly (SubCom, ASN, NEC) is a hidden chokepoint for global internet infrastructure.

    Revenue shown is total company revenue for 2025, not ocean-specific, except BAE Systems, where only the Maritime sector is shown. The energy group is the largest because Equinor and Petrobras also refine, trade and sell fuel, so tile size does not measure ocean business. Shell was removed: it does not publish offshore revenue, and the \$45B shown earlier could not be sourced. Carnival's year ends in November and Umios and Nissui's in March 2026.
    """
    )
    return


@app.cell
def _(go):
    sankey_labels = [
        "Crude Oil & Products",
        "Dry Bulk (ore, coal, grain)",
        "Containerized Goods",
        "LNG / LPG",
        "Vehicles & Machinery",
        "Other Cargo",
        "Intra-Asia",
        "Middle East → Asia",
        "Trans-Pacific",
        "Asia → Europe",
        "Atlantic",
        "Other Routes",
        "Asia-Pacific",
        "Europe",
        "Americas",
    ]

    sankey_links = {
        "source": [
            0,
            0,
            0,
            0,
            1,
            1,
            1,
            1,
            2,
            2,
            2,
            2,
            3,
            3,
            3,
            4,
            4,
            4,
            5,
            5,
            5,
            5,
            6,
            6,
            7,
            8,
            8,
            9,
            10,
            10,
            10,
            11,
            11,
            11,
        ],
        "target": [
            7,
            6,
            10,
            11,
            6,
            8,
            10,
            11,
            6,
            8,
            9,
            10,
            7,
            6,
            11,
            8,
            9,
            10,
            6,
            10,
            11,
            8,
            12,
            13,
            12,
            14,
            12,
            13,
            13,
            14,
            12,
            12,
            14,
            13,
        ],
        "value": [
            15,
            5,
            4,
            3,
            18,
            4,
            5,
            3,
            9,
            6,
            5,
            2,
            6,
            3,
            1,
            3,
            2,
            2,
            8,
            5,
            4,
            3,
            38,
            5,
            21,
            9,
            7,
            7,
            8,
            7,
            3,
            5,
            3,
            3,
        ],
    }

    _node_colors = ["#4e79a7"] * 6 + ["#f28e2b"] * 6 + ["#59a14f"] * 3

    sankey_fig = go.Figure(
        go.Sankey(
            arrangement="snap",
            node=dict(
                pad=20,
                thickness=25,
                line=dict(color="black", width=0.5),
                label=sankey_labels,
                color=_node_colors,
                hovertemplate="<b>%{label}</b><br>Total flow: %{value}<extra></extra>",
            ),
            link=dict(
                source=sankey_links["source"],
                target=sankey_links["target"],
                value=sankey_links["value"],
                hovertemplate="<b>%{source.label}</b> → <b>%{target.label}</b><br>Weight: %{value}<extra></extra>",
            ),
        )
    )

    sankey_fig.update_layout(
        title="Seaborne trade flows: cargo type → major route → importing region (directional, 2024)",
        margin=dict(t=70, l=30, r=30, b=30),
        height=600,
    )

    sankey_fig
    return


@app.cell
def _(mo):
    mo.md(
        """
    Seaborne trade flow notes:
    - Left column (blue): Cargo categories. Tonnages here are for 2024, as no 2025 split was found. Dry bulk is the largest by tonnage at >5.6B tons (~44% of the 12.7B total that UNCTAD first reported for 2024); the narrower "main bulks" (iron ore, coal, grain) are ~3.5B tons. Containerized goods are ~17% by tonnage but carry the highest value per ton.
    - Middle column (orange): Major sea routes. Intra-Asia dominates -- 63% of global container port calls are in Asia. The Middle East to Asia corridor is the primary energy artery (crude oil + LNG to China, India, Japan, South Korea). The chart shows the 2024 pattern, before the 2026 disruption of the Strait of Hormuz.
    - Right column (green): Importing regions. Asia-Pacific is the dominant destination, reflecting China's role as both the world's largest importer of raw materials and a major consumer market.
    - Flows are directional weights illustrating relative volume, not exact tonnage. The intent is to show the structural pattern: raw materials flow east, manufactured goods flow west, and intra-Asian trade is the largest single flow.
    - Key chokepoints not shown: Strait of Malacca (~25% of global trade), Suez Canal (~12%), Panama Canal (~5%), Strait of Hormuz (~20% of global oil).
    - Sources: UNCTAD Review of Maritime Transport 2024, Clarksons Research, Drewry Shipping Consultants.
    """
    )
    return


@app.cell
def _(go):
    from plotly.subplots import make_subplots

    wind_years = ["2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025"]
    cumulative_gw = [23, 29, 35, 57, 64, 75, 83, 92.5]
    annual_invest_b = [26, 31, 50, 43, 31, 77, 31, 39]
    # BNEF full-year 2025 offshore wind total not found: 2025 bar is January to June only
    invest_period = ["full year"] * 7 + ["January to June only"]

    dual_fig = make_subplots(specs=[[{"secondary_y": True}]])

    dual_fig.add_trace(
        go.Bar(
            x=wind_years,
            y=annual_invest_b,
            name="Annual investment ($B)",
            marker_color=["steelblue"] * 7 + ["lightsteelblue"],
            text=[""] * 7 + ["Jan-Jun only"],
            textposition="outside",
            customdata=invest_period,
            hovertemplate="<b>Offshore Wind Investment</b><br>Year: %{x} (%{customdata})<br>$%{y}B<extra></extra>",
        ),
        secondary_y=False,
    )

    dual_fig.add_trace(
        go.Scatter(
            x=wind_years,
            y=cumulative_gw,
            name="Cumulative installed (GW)",
            mode="lines+markers",
            line=dict(color="#59a14f", width=3),
            marker=dict(size=8),
            hovertemplate="<b>Installed Capacity</b><br>Year: %{x}<br>%{y} GW<extra></extra>",
        ),
        secondary_y=True,
    )

    dual_fig.update_layout(
        title="Offshore wind: investment vs. cumulative installed capacity (2018-2025, 2025 investment is half-year)",
        xaxis=dict(title="Year", type="category"),
        hovermode="x unified",
        margin=dict(t=70, l=50, r=50, b=40),
        legend=dict(x=0.01, y=0.99),
    )
    dual_fig.update_yaxes(
        title_text="Annual investment (USD billions)", secondary_y=False
    )
    dual_fig.update_yaxes(
        title_text="Cumulative installed capacity (GW)", secondary_y=True
    )

    dual_fig
    return


@app.cell
def _(mo):
    mo.md(
        """
    Offshore wind investment notes:
    - Cumulative installed offshore wind capacity reached ~92.5 GW by end of 2025 (GWEC), up from ~23 GW in 2018 -- a 4x increase in seven years. 9.3 GW was added in 2025, of which 6.6 GW was in China.
    - Investment fell to ~\$31B in 2024 after a record ~\$77B in 2023, then reached \$39B in the first half of 2025 alone (BloombergNEF). No full-year 2025 figure was found, so the last bar covers six months. BloombergNEF reports a 72% year-on-year drop in the first half of 2026. Offshore-wind investment is lumpy, driven by large project-financing cycles in China (leading by installed capacity), the UK (Dogger Bank), and the US (Vineyard Wind, Empire Wind).
    - The 2022 dip reflects supply chain disruption and Siemens Gamesa turbine quality issues that delayed several European projects.
    - Floating offshore wind is 0.3% of installed capacity (278 MW at end of 2025, with none added that year, GWEC) but unlocks 80%+ of the global ocean wind resource (areas with water depth >60m). Hywind Tampen (Norway) and WindFloat Atlantic (Portugal) are early commercial demonstrators.
    - By 2035, the offshore wind market is projected to reach ~\$246B, growing ~18% a year from \$46.4B in 2025 (Precedence Research). Other publishers forecast 8-15% a year. GWEC expects 420 GW of installed capacity by 2035.
    - Sources: GWEC Global Offshore Wind Report 2026, BloombergNEF, IRENA, Precedence Research.
    """
    )
    return


@app.cell
def _(go):
    growth_data = [
        {
            "period": "2025 (reported)",
            "value_t": 2.5,
            "color": "#4e79a7",
            "source": "UNCTAD, ocean trade (exports)",
        },
        {
            "period": "2030 (projected)",
            "value_t": 3.2,
            "color": "#f28e2b",
            "source": "OECD, GVA",
        },
        {
            "period": "2034 (projected)",
            "value_t": 5.0,
            "color": "#f28e2b",
            "source": "Polaris, market size (~8.6% CAGR)",
        },
        {
            "period": "2050 (projected)",
            "value_t": 5.2,
            "color": "#e15759",
            "source": "OECD, GVA if past trends continue (~4x 1995)",
        },
    ]

    growth_fig = go.Figure(
        go.Bar(
            x=[d["period"] for d in growth_data],
            y=[d["value_t"] for d in growth_data],
            marker_color=[d["color"] for d in growth_data],
            text=[f"${d['value_t']:.1f}T" for d in growth_data],
            textposition="outside",
            customdata=[d["source"] for d in growth_data],
            hovertemplate="<b>%{x}</b><br>$%{y:.1f}T<br>Source: %{customdata}<extra></extra>",
        )
    )

    growth_fig.update_layout(
        title="Blue economy reported value and projections: 2025 to 2050 (USD trillions, different measures)",
        xaxis=dict(title="", type="category"),
        yaxis=dict(title="USD trillions", range=[0, 10.5]),
        margin=dict(t=70, l=60, r=40, b=40),
        height=400,
    )

    growth_fig
    return


@app.cell
def _(mo):
    mo.md(
        """
    Growth projection notes:
    - The ocean economy grew 2.5x between 1995 and 2020, against 1.9x for the world economy (UNCTAD 2025). OECD, on a different measure, finds that it doubled in real terms over the same period.
    - If past trends continue, OECD projects the ocean economy will exceed \$3T GVA by 2030 and reach nearly 4x its 1995 level by 2050. In its accelerated energy transition scenario it reaches only ~2.5x, and in its most pessimistic one it falls ~20% below the 2020 level. Cumulative capex of ~\$20T is implied. (The trajectory bars blend different measures (UNCTAD ocean-trade value, a Polaris market-size estimate and OECD GVA), so read them as directional scale, not a single consistent metric; the 2034→2050 step looks flat only because those two bars use different definitions.)
    - The structural drivers: offshore wind (~18% CAGR forecast), aquaculture (6-8% CAGR replacing stagnant wild capture), submarine cables (surging from AI data center demand), and desalination (water scarcity in MENA, India, Australia).
    - The structural headwind: offshore oil and gas -- currently \$155.5B -- is projected to shrink from dominant to 25% of ocean economy capex by 2050 as the energy transition progresses (OECD). Offshore wind is projected to capture 50% of capex.
    - Deep-sea mining is the wild card: the ISA ended its July 2026 session without a mining code, and no commercial licenses have been granted. The Metals Company is using a US route instead: NOAA certified its application in December 2026, and it expects a permit decision by the end of March 2027. Forecasts for the early 2030s run from \$6B to more than \$65B, and 45 countries oppose starting commercial mining.
    - Sources: OECD "The Ocean Economy to 2050" (March 2025), Polaris Market Research, UNCTAD Global Trade Update (June 2025), Precedence Research.
    """
    )
    return


@app.cell
def _(go):
    chokepoint_data = [
        {
            "chokepoint": "Strait of Malacca",
            "pct_trade": 25,
            "daily_barrels_m": 23.2,
            "risk": "Piracy, congestion. 94,000+ vessels/yr. Narrowest point: 2.8 km.",
        },
        {
            "chokepoint": "Strait of Hormuz",
            "pct_trade": 8,
            "daily_barrels_m": 20.9,
            "risk": "Geopolitical (Iran). Before 2026: 20-25% of global oil, ~20% of seaborne LNG. War from 28 Feb 2026 cut oil flows to 4.9M b/d in Q2 2026.",
        },
        {
            "chokepoint": "Suez Canal",
            "pct_trade": 12,
            "daily_barrels_m": 4.9,
            "risk": "Single point of failure. Ever Given 2021. Houthi attacks 2024 rerouted most container traffic (container tonnage -75-82%; overall Suez tonnage -51-64%).",
        },
        {
            "chokepoint": "Panama Canal",
            "pct_trade": 5,
            "daily_barrels_m": 2.3,
            "risk": "Drought (2023-24 reduced transits 36%). Water-dependent locks. US-China trade route.",
        },
        {
            "chokepoint": "Danish Straits",
            "pct_trade": 3,
            "daily_barrels_m": 4.9,
            "risk": "Baltic Sea access. Russian energy exports. Shallow draft limits.",
        },
        {
            "chokepoint": "Bab el-Mandeb",
            "pct_trade": 7,
            "daily_barrels_m": 4.2,
            "risk": "Yemen/Houthi attacks. Gateway to Suez. Oil flow well below the level before the attacks.",
        },
        {
            "chokepoint": "Cape of Good Hope",
            "pct_trade": 5,
            "daily_barrels_m": 9.1,
            "risk": "Suez alternative. +10-14 days transit. Oil flow up more than 45% due to Red Sea diversions.",
        },
    ]

    _labels = [d["chokepoint"] for d in chokepoint_data]
    _pct = [d["pct_trade"] for d in chokepoint_data]
    _barrels = [d["daily_barrels_m"] for d in chokepoint_data]
    _risk = [d["risk"] for d in chokepoint_data]

    choke_fig = go.Figure()

    choke_fig.add_trace(
        go.Bar(
            y=_labels,
            x=_pct,
            orientation="h",
            name="% of global seaborne trade",
            marker_color="#4e79a7",
            text=[f"{v}%" for v in _pct],
            textposition="outside",
            customdata=list(zip(_risk, _barrels)),
            hovertemplate="<b>%{y}</b><br>%{x}% of global trade · ~%{customdata[1]}M b/d oil (1H 2025)<br>%{customdata[0]}<extra></extra>",
        )
    )

    choke_fig.update_layout(
        title="Maritime chokepoints: approximate share of global seaborne trade before the 2026 Hormuz disruption (%)",
        xaxis=dict(title="% of global seaborne trade", range=[0, 32]),
        yaxis=dict(autorange="reversed"),
        margin=dict(t=70, l=160, r=80, b=40),
        height=400,
    )

    choke_fig
    return


@app.cell
def _(mo):
    mo.md(
        """
    Maritime chokepoint notes:
    - Shares are approximate, from 2024 and earlier sources, and overlap: a ship using Suez also passes Bab el-Mandeb, so the bars should not be added up. Oil flows in the hover are first-half 2025 averages (EIA; Panama is by fiscal year).
    - The Houthi attacks on Red Sea shipping (from late 2023) demonstrated real-world impact: most container traffic rerouted via Cape of Good Hope (container tonnage down ~75-82%; overall Suez tonnage down ~51-64%), adding 10-14 days and ~\$1M per voyage in fuel costs. Container shipping rates spiked 3-4x on Asia-Europe lanes. Container lines began a cautious partial return to Suez during 2026.
    - The Strait of Hormuz is the most consequential for energy, and the risk became real in 2026. After war began on 28 February 2026, oil flows fell from 21.6M barrels/day in Q4 2025 to 4.9M in Q2 2026 (EIA). Traffic recovered and fell again during the summer. The latest traffic reports found are from late August 2026, when transits were still very low.
    - Panama Canal drought (2023-24) reduced daily transits from ~38 to ~24, creating months-long queues. Auction slots sold for \$4M+. Climate change makes this a recurring risk.
    - The Strait of Malacca (25% of global trade, 94,000+ vessels/year) is the world's busiest, and carried more oil than Hormuz in the first half of 2025 -- a single accident or blockage would dwarf the Ever Given disruption.
    - Insurance implications: war risk premiums for Red Sea transit surged from 0.07% to 1.0%+ of hull value in 2024. For Hormuz they rose from about 0.25% before the 2026 war to as much as 10% at times (press reports, December 2026). Global marine premiums were \$42.6B in 2025, up 5.5%, mostly because of a weaker dollar (IUMI).
    - Sources: US EIA, UNCTAD Review of Maritime Transport 2024 and 2026, IUMI, Lloyd's List, Clarksons Research.
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        """
    ---

    ## Blue Economy Market Gaps and Whitespace

    The ocean economy is large but riddled with structural gaps -- underinsured assets, missing infrastructure, regulatory vacuums, and technology that hasn't kept pace with ambition. The chart below quantifies the largest gaps by dollar value.
    """
    )
    return


@app.cell
def _(go):
    gap_data = [
        {
            "gap": "Shipping decarbonization investment needed",
            "value_b": 1000,
            "category": "Technology",
            "detail": "IMO 2050 net-zero requires $1T. Green fuels are about 1% of fuel use today.",
        },
        {
            "gap": "Climate adaptation finance gap (all sectors)",
            "value_b": 275,
            "category": "Finance",
            "detail": "Developing nations need ~$305B/yr by 2035 for all adaptation; $28-32B flowed in 2024 (UNEP 2026). Gap is the difference.",
        },
        {
            "gap": "Offshore wind supply chain (cables + vessels)",
            "value_b": 120,
            "category": "Infrastructure",
            "detail": "117,640 km of subsea cable needed by 2040. Only 3 HVDC cable makers. Vessels ~$400M each.",
        },
        {
            "gap": "IUU fishing economic losses",
            "value_b": 50,
            "category": "Sustainability",
            "detail": "1 in 5 fish caught illegally. $26-50B/yr total impact. AI monitoring at $1.4B by 2029.",
        },
        {
            "gap": "Ocean plastic damage vs cleanup spending",
            "value_b": 19,
            "category": "Sustainability",
            "detail": "11-12.7M tonnes enter ocean/yr. $19B/yr damage; only $1.9B/yr spent on cleanup (10x gap).",
        },
        {
            "gap": "Smart port digitization gap",
            "value_b": 5.7,
            "category": "Infrastructure",
            "detail": "Top ports are smart; ~4,600 ports globally are not. $1.6B to $7.3B market by 2032.",
        },
        {
            "gap": "Blue carbon credit market potential",
            "value_b": 14.8,
            "category": "Sustainability",
            "detail": "Only 81 projects globally, 10 issuing credits. Potential $8.7-14.8B by 2033 at 22-25% CAGR.",
        },
        {
            "gap": "Ocean-based CDR market potential",
            "value_b": 3.2,
            "category": "Technology",
            "detail": "$0.85B today. $209M invested across 56 developers. Ocean absorbs 30% of CO2 but CDR is immature.",
        },
        {
            "gap": "Marine insurance (premium market, gap not quantified)",
            "value_b": 42.6,
            "category": "Finance",
            "detail": "$42.6B of premiums in 2025 (IUMI). Climate claims +37%, cyber risks +42% (older figures). Parametric uptake minimal.",
        },
        {
            "gap": "Aquaculture insurance gap (developing world)",
            "value_b": 7.1,
            "category": "Finance",
            "detail": "Norway/Japan near-universal coverage; Asia-Pacific, Africa minimal. $7.1B market by 2032.",
        },
        {
            "gap": "Seafarer officer shortage",
            "value_b": 4.5,
            "category": "Workforce",
            "detail": "39,100 officers short in 2026; 113,735 more needed by 2030 (BIMCO/ICS 2026). Dollar value is an older estimate. 800,000 need alt-fuel training by mid-2030s.",
        },
        {
            "gap": "Offshore wind workforce gap",
            "value_b": 3.8,
            "category": "Workforce",
            "detail": "628,000 technicians needed by 2030. 38,000 unfilled in US alone.",
        },
    ]

    _sorted = sorted(gap_data, key=lambda d: d["value_b"], reverse=True)

    _cat_colors = {
        "Technology": "#e15759",
        "Finance": "#f28e2b",
        "Infrastructure": "#4e79a7",
        "Sustainability": "#59a14f",
        "Workforce": "#b07aa1",
    }

    gap_fig = go.Figure()

    gap_fig.add_trace(
        go.Bar(
            y=[d["gap"] for d in _sorted],
            x=[d["value_b"] for d in _sorted],
            orientation="h",
            marker_color=[_cat_colors[d["category"]] for d in _sorted],
            text=[
                f"${d['value_b']:,.0f}B"
                if d["value_b"] >= 10
                else f"${d['value_b']:.1f}B"
                for d in _sorted
            ],
            textposition="outside",
            customdata=[f"{d['category']}: {d['detail']}" for d in _sorted],
            hovertemplate="<b>%{y}</b><br>$%{x:,.1f}B<br>%{customdata}<extra></extra>",
        )
    )

    gap_fig.update_layout(
        title="Blue economy market gaps by estimated scale (USD billions, log scale)",
        xaxis=dict(
            title="USD billions (log scale)",
            type="log",
            range=[0.3, 3.3],
        ),
        yaxis=dict(autorange="reversed"),
        margin=dict(t=80, l=340, r=80, b=50),
        height=550,
        annotations=[
            dict(
                text="<b>Legend:</b>  "
                "<span style='color:#e15759'>● Technology</span>  "
                "<span style='color:#f28e2b'>● Finance</span>  "
                "<span style='color:#4e79a7'>● Infrastructure</span>  "
                "<span style='color:#59a14f'>● Sustainability</span>  "
                "<span style='color:#b07aa1'>● Workforce</span>",
                xref="paper",
                yref="paper",
                x=0.5,
                y=1.08,
                showarrow=False,
                font=dict(size=11),
            )
        ],
    )

    gap_fig
    return


@app.cell
def _(mo):
    mo.md(
        """
    Market gap analysis -- key findings:

    The five categories of gaps cluster into two tiers by scale:

    Tier 1 -- systemic, trillion-dollar gaps:
    - Shipping decarbonization (\$1T): The IMO's Net-Zero Framework was approved in April 2025 but never adopted. The vote was postponed in October 2025 and again in December 2026, and the new target is October 2027. Green methanol and ammonia are not cost-competitive. The IMO's 2023 strategy wants zero/near-zero fuels to be 5-10% of shipping's energy mix by 2030. Biofuels were only about 1% of reported fuel in 2025. Up to 800,000 seafarers will need alternative fuel training.
    - Climate adaptation finance gap (\$275B/yr, all sectors): Developing countries need ~\$305B/year by 2035 for adaptation across all sectors; \$28-32B of international public finance flowed in 2024 (UNEP Adaptation Gap 2026). The need is roughly 10x the flow. UNEP lowered its estimate of need from \$310-365B the year before, so the smaller gap mainly reflects the new estimate. Coastal flood protection is among the highest adaptation costs but offers minimal financial returns, leaving public finance as the main path.

    Tier 2 -- addressable, billion-dollar opportunities:
    - Offshore wind supply chain: 117,640 km of submarine cable needed by 2040 (vs. 55,500 km installed today). Only 3 companies make HVDC cable. Installation vessels cost ~\$400M each and take 3-4 years to build. This is a capital-intensive bottleneck with a decade-long runway.
    - IUU fishing (\$26-50B/yr): 1 in 5 fish caught globally is illegal. AI-based vessel monitoring works but is inconsistently deployed, particularly in developing-nation EEZs where the problem is worst. Global Fishing Watch and OceanMind are leading.
    - Marine insurance: The bar shows the size of the premium market (\$42.6B in 2025, IUMI), because the gap itself has not been measured. Climate-linked claims rose 37%, cyber risks up 42%, yet parametric insurance uptake remains minimal. Aquaculture insurance barely exists outside Norway and Japan despite aquaculture being the fastest-growing food sector.
    - Blue carbon credits: Only 81 projects globally, 10 actively issuing credits. Mangroves dominate (72 of 81 projects). Seagrass is growing at 30.9% CAGR but has only 4 projects. Kelp is not yet creditable.

    Emerging whitespace:
    - Ocean-based CDR: \$0.85B today, but corporate offtake agreements (Microsoft, Frontier) have been used to forecast a \$50-250B total CDR market by 2030-2035. The market depends on one buyer: Microsoft holds most contracted volume, and reports in April 2026 that it was slowing its purchases unsettled the sector. Captura (direct ocean capture) and Planetary Technologies (ocean alkalinity enhancement, \$31.3M offtake for 115K tCO2) are furthest along.
    - Seawater mineral extraction: 230 billion tons of lithium dissolved in seawater. Saudi Arabia has 2 industrial-scale brine extraction plants under construction (\$65M). Desalination co-processing is the near-term on-ramp.
    - Deep-sea mining: Clarion-Clipperton Zone holds more cobalt, nickel, and manganese than all known land deposits combined. The ISA still has no mining code, 45 countries oppose starting, and The Metals Company lost \$320M in 2025. It hopes to start production in late 2027 under a US permit that has not yet been granted.

    Sources: UNCTAD, OECD, IMO MEPC 85, UNEP Adaptation Gap Report 2026, IUMI, GWEC, BIMCO/ICS Seafarer Workforce Report 2026, CDR.fyi, Nature npj Ocean Sustainability, TGS/4C Offshore Wind Analysis.
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        """
    ---

    # Appendix: Shipping Decarbonization Deep Dive

    Shipping burns roughly 246 million tonnes of fuel per year. Conventional petroleum fuels still supply more than 90% of it.

    International shipping emits ~700-900 Mt CO2 annually (all shipping ~1,000 Mt, ~3% of global emissions) -- roughly comparable to the aviation industry. In 2024, container shipping alone hit a record 240.6 Mt CO2. The IMO approved a landmark Net-Zero Framework in April 2025 with carbon pricing at \$100-\$380/tCO2, but has postponed its adoption twice, most recently in December 2026. Actual decarbonization in 2025 amounts to approximately 0.7% of bunker sales. Green methanol and ammonia remain 2-4x more expensive than fossil fuels, and the 1,942-ship alternative fuel orderbook (mid-2025) is mostly LNG -- a fuel whose climate credentials are contested due to methane slip.

    Key figures:
    - Global shipping fuel consumption (ships over 5,000 GT): 220.8 Mt reported to the IMO for 2025, down 1.2%. Fewer ships reported, and adjusted for that, demand was flat at ~246 Mt (Ship & Bunker).
    - CO2 emissions: ~1,000 Mt/yr (3% of global). Container shipping alone: 240.6 Mt in 2024 (record, +14% YoY; no like-for-like 2025 figure found).
    - Share of bunker sales (2024-25 estimate): VLSFO 52%, HSFO 32%, MGO 13.3%, biofuels 1%, LNG 1.7%, methanol 0.02%. In the IMO's 2025 fuel reports, which also count cargo gas burned by LNG carriers, LNG is ~6.8% and biofuel ~1.1%.
    - Alternative fuel orderbook (mid-2025): 1,942 ships total -- LNG 1,259 (65%), methanol 385 (20%), LPG 139 (7%), ammonia 45 (2%). Orders have slowed since: 275 in all of 2025, down 47%, and 137 in the first half of 2026 (DNV).
    - IMO Net-Zero Framework: GHG fuel intensity standard + carbon pricing (\$100/\$380 per tCO2), as approved in 2025 but not adopted. The latest outline aims for entry into force in 2029 and a first compliance period from 2030.
    - EU ETS for shipping: phase-in 40% (2024) -> 70% (2025) -> 100% (2026, now in effect). Estimated cost: USD 7.5B/yr at full scope.
    - Dual-fuel container ships and car carriers: 503 in service and 849 on order in September 2026, an investment of more than USD 200B (World Shipping Council). An additional \$1T+ is needed across shipping by 2050.
    """
    )
    return


@app.cell
def _(go):
    reg_milestones = [
        {
            "milestone": "IMO 2023 GHG Strategy adopted (MEPC 80)",
            "year": 2023,
            "category": "IMO",
        },
        {
            "milestone": "EU ETS for shipping begins (40% phase-in)",
            "year": 2024,
            "category": "EU",
        },
        {
            "milestone": "CII tightening: 9% below 2019 baseline",
            "year": 2025,
            "category": "IMO",
        },
        {"milestone": "FuelEU Maritime enters force", "year": 2025, "category": "EU"},
        {"milestone": "EU ETS 70% phase-in", "year": 2025, "category": "EU"},
        {"milestone": "EU ETS 100% + CH4/N2O in scope", "year": 2026, "category": "EU"},
        {
            "milestone": "IMO Net-Zero Framework adoption vote (planned)",
            "year": 2027,
            "category": "IMO",
        },
        {
            "milestone": "IMO Net-Zero Framework enters force (if adopted)",
            "year": 2029,
            "category": "IMO",
        },
        {
            "milestone": "First IMO compliance period (if adopted)",
            "year": 2030,
            "category": "IMO",
        },
        {
            "milestone": "IMO target: 20% GHG reduction (vs 2008)",
            "year": 2030,
            "category": "IMO",
        },
        {
            "milestone": "FuelEU: -14.5% GHG intensity vs baseline",
            "year": 2035,
            "category": "EU",
        },
        {
            "milestone": "IMO target: 70% GHG reduction (strive 80%)",
            "year": 2040,
            "category": "IMO",
        },
        {
            "milestone": "IMO target: Net-zero emissions",
            "year": 2050,
            "category": "IMO",
        },
    ]

    _cat_colors = {"IMO": "#4e79a7", "EU": "#f28e2b"}

    reg_fig = go.Figure()

    reg_fig.add_trace(
        go.Bar(
            y=[m["milestone"] for m in reg_milestones],
            x=[m["year"] for m in reg_milestones],
            orientation="h",
            marker_color=[_cat_colors[m["category"]] for m in reg_milestones],
            text=[str(m["year"]) for m in reg_milestones],
            textposition="outside",
            hovertemplate="<b>%{y}</b><br>Year: %{x}<extra></extra>",
        )
    )

    reg_fig.update_layout(
        title="Shipping decarbonization regulatory timeline (2023-2050)",
        xaxis=dict(title="Year", range=[2022, 2052]),
        yaxis=dict(autorange="reversed"),
        margin=dict(t=80, l=380, r=80, b=50),
        height=550,
        annotations=[
            dict(
                text="<span style='color:#4e79a7'>IMO (global)</span>  |  "
                "<span style='color:#f28e2b'>EU (regional)</span>",
                xref="paper",
                yref="paper",
                x=0.5,
                y=1.06,
                showarrow=False,
                font=dict(size=12),
            )
        ],
    )

    reg_fig
    return


@app.cell
def _(mo):
    mo.md(
        """
    Regulatory landscape notes:

    IMO Net-Zero Framework (approved MEPC 83, April 2025, not adopted as of January 2027; the details below are the 2025 draft and may change):
    - Would be the first global carbon price for an entire industry sector. Two-tiered system: ships exceeding the Base Target pay \$380/tCO2eq; ships exceeding the stricter Direct Compliance Target pay \$100/tCO2eq. Revenue would flow to a new IMO fund.
    - GHG Fuel Intensity (GFI) targets use a 2008 reference value of 93.3 gCO2eq/MJ. The 2028 base target is 89.6 gCO2eq/MJ (4% reduction), tightening annually to 65.3 gCO2eq/MJ by 2035 (30% reduction). A 2040 target of 65% reduction was also in the draft.
    - Would apply to ships over 5,000 GT (85% of shipping emissions). Adoption was postponed by a year in October 2025 (57 states to 49), and MEPC 85 postponed it again in December 2026. Adoption is now aimed at MEPC 87 in October 2027, with entry into force in 2029 and a first compliance period from January 2030.

    EU ETS for shipping:
    - Phase-in: 40% of emissions (2024), 70% (2025), 100% (2026). CH4 and N2O have also been in scope since January 2026.
    - EU carbon allowance price: EUR 65-90/tCO2 in 2024-2025, just over EUR 80 on average in 2026 and EUR 84-85 in mid-December 2026. Total cost estimated at USD 7.5B/year at full scope (Drewry).
    - Compliance cost per tonne of VLSFO: \$185/t in 2025 and a forecast \$319/t for 2026 (full phase-in + GHG scope expansion).

    FuelEU Maritime (effective January 1, 2025):
    - Requires -2% GHG intensity vs reference value of 91.16 gCO2eq/MJ from 2025, tightening to -6% (2030), -14.5% (2035), -31% (2040), -62% (2045), -80% (2050).
    - Penalty: EUR 2,400 per tonne VLSFO equivalent deficit. Escalating 10% multiplier for consecutive non-compliance.

    CII (Carbon Intensity Indicator):
    - Ships rated A-E. D for 3 consecutive years or E for 1 year requires corrective action plan.
    - ~42% of the global tanker, bulk carrier, and container fleet at risk of D/E ratings without operational changes.
    - D/E ratings cause 5-15% charter rate discounts, ESG-sensitive charterer exclusion, and asset value depreciation.

    Sources: IMO MEPC 83 summary, DNV and Lloyd's Register on MEPC 85, European Commission EU ETS FAQ, Drewry Maritime, Lloyd's Register FuelEU guide.
    """
    )
    return


@app.cell
def _(go):
    fuel_data = [
        {
            "fuel": "VLSFO (fossil baseline)",
            "cost_hfo_eq": 585,
            "trl": "9 - Mature",
            "fleet_pct": "52% of bunker sales",
            "co2_reduction": "0% (baseline)",
            "color": "#636363",
        },
        {
            "fuel": "HSFO + scrubber",
            "cost_hfo_eq": 520,
            "trl": "9 - Mature",
            "fleet_pct": "32% of bunker sales",
            "co2_reduction": "0% (baseline)",
            "color": "#969696",
        },
        {
            "fuel": "LNG (fossil)",
            "cost_hfo_eq": 550,
            "trl": "9 - Mature",
            "fleet_pct": "1.7% of bunker sales",
            "co2_reduction": "~20% tank-to-wake (methane slip offsets)",
            "color": "#4e79a7",
        },
        {
            "fuel": "Bio-LNG",
            "cost_hfo_eq": 1000,
            "trl": "8 - Qualified",
            "fleet_pct": "<0.1%",
            "co2_reduction": "65-85% well-to-wake",
            "color": "#76b7b2",
        },
        {
            "fuel": "Grey methanol",
            "cost_hfo_eq": 700,
            "trl": "9 - Mature",
            "fleet_pct": "0.02% of bunker sales",
            "co2_reduction": "~0% (fossil feedstock)",
            "color": "#f28e2b",
        },
        {
            "fuel": "Bio-methanol",
            "cost_hfo_eq": 1600,
            "trl": "7-8",
            "fleet_pct": "Pilot scale",
            "co2_reduction": "65-95% well-to-wake",
            "color": "#e15759",
        },
        {
            "fuel": "E-methanol",
            "cost_hfo_eq": 2400,
            "trl": "6-7",
            "fleet_pct": "Pre-commercial",
            "co2_reduction": "~95% well-to-wake",
            "color": "#b07aa1",
        },
        {
            "fuel": "Green ammonia",
            "cost_hfo_eq": 1900,
            "trl": "6-7",
            "fleet_pct": "Testing phase",
            "co2_reduction": "~95% well-to-wake (zero carbon)",
            "color": "#59a14f",
        },
        {
            "fuel": "Green hydrogen",
            "cost_hfo_eq": 5000,
            "trl": "4-5 (marine)",
            "fleet_pct": "R&D only",
            "co2_reduction": "100% (zero carbon)",
            "color": "#edc948",
        },
        {
            "fuel": "Biofuel blend (B30)",
            "cost_hfo_eq": 750,
            "trl": "8-9",
            "fleet_pct": "~3.2% of bunker sales",
            "co2_reduction": "20-25% (at B30 blend)",
            "color": "#ff9da7",
        },
    ]

    fuel_fig = go.Figure()

    fuel_fig.add_trace(
        go.Bar(
            y=[f["fuel"] for f in fuel_data],
            x=[f["cost_hfo_eq"] for f in fuel_data],
            orientation="h",
            marker_color=[f["color"] for f in fuel_data],
            text=[f"${f['cost_hfo_eq']:,}/t" for f in fuel_data],
            textposition="outside",
            customdata=[
                f"TRL: {f['trl']}<br>Fleet share: {f['fleet_pct']}<br>CO2 reduction: {f['co2_reduction']}"
                for f in fuel_data
            ],
            hovertemplate="<b>%{y}</b><br>Cost (HFO-equivalent): $%{x:,}/t<br>%{customdata}<extra></extra>",
        )
    )

    fuel_fig.add_vline(
        x=585,
        line_dash="dash",
        line_color="red",
        annotation_text="VLSFO baseline: $585/t",
        annotation_position="top right",
    )

    fuel_fig.update_layout(
        title="Marine fuel cost comparison (USD/tonne, HFO-energy-equivalent basis, 2025)",
        xaxis=dict(
            title="USD per tonne (energy-adjusted to HFO equivalent)", range=[0, 5800]
        ),
        yaxis=dict(autorange="reversed"),
        margin=dict(t=80, l=200, r=100, b=50),
        height=550,
    )

    fuel_fig
    return


@app.cell
def _(mo):
    mo.md(
        """
    Fuel cost comparison notes:

    Prices shown on an energy-equivalent basis (adjusted to HFO energy content). Methanol has roughly half the energy density of HFO, so a tonne of methanol at \$350/t costs ~\$700/t on an HFO-equivalent basis.

    Key observations:
    - VLSFO at \$585/t is the baseline. Prices are from 2025, before the 2026 oil price shock. With EU ETS at full phase-in (2026), the effective cost at that price rises to \$755-795/t for intra-EU voyages.
    - LNG is currently the cheapest alternative (~\$550/t HFO-eq), but methane slip (up 180% since 2016) erodes its GHG advantage to ~20% well-to-wake.
    - Green methanol costs 2.5-4.5x the fossil baseline depending on pathway (bio-methanol vs e-methanol).
    - Green ammonia at ~\$1,900/t HFO-eq is 3-4x the baseline. 45 ammonia-capable ships on order, but bunkering infrastructure is minimal.
    - Carbon price needed for fuel switching: green ammonia needs ~\$360/tCO2 incentive. The IMO's \$100/\$380 framework, if adopted, would get partway there but likely be insufficient alone before 2035.
    - Biofuel blends (B30) are the easiest near-term drop-in option -- no engine modifications, 20-25% CO2 reduction.

    Sources: Ship & Bunker, S&P Global Platts, DNV, SEA-LNG, Methanol Institute, Oxford Institute for Energy Studies.
    """
    )
    return


@app.cell
def _(go):
    orderbook_data = [
        {"fuel": "LNG", "ships": 1259, "color": "#4e79a7"},
        {"fuel": "Methanol", "ships": 385, "color": "#f28e2b"},
        {"fuel": "LPG", "ships": 139, "color": "#76b7b2"},
        {"fuel": "Ethane", "ships": 55, "color": "#edc948"},
        {"fuel": "Hydrogen", "ships": 33, "color": "#59a14f"},
        {"fuel": "Ammonia", "ships": 45, "color": "#e15759"},
        {"fuel": "Biofuel", "ships": 22, "color": "#ff9da7"},
        {"fuel": "Nuclear", "ships": 4, "color": "#b07aa1"},
    ]

    orderbook_fig = go.Figure(
        data=[
            go.Pie(
                labels=[d["fuel"] for d in orderbook_data],
                values=[d["ships"] for d in orderbook_data],
                hole=0.4,
                marker=dict(colors=[d["color"] for d in orderbook_data]),
                textinfo="label+percent",
                texttemplate="<b>%{label}</b><br>%{value} ships<br>%{percent}",
                hovertemplate="<b>%{label}</b><br>Ships on order: %{value}<br>Share: %{percent}<extra></extra>",
            )
        ]
    )

    orderbook_fig.update_layout(
        title="Alternative fuel vessel orderbook by fuel type (H1 2025, total: 1,942 ships)",
        annotations=[
            dict(text="1,942<br>ships", x=0.5, y=0.5, font_size=16, showarrow=False)
        ],
        showlegend=True,
        height=550,
    )

    orderbook_fig
    return


@app.cell
def _(mo):
    mo.md(
        """
    Orderbook analysis notes:

    LNG dominance (1,259 ships, 65%):
    - LNG led H1 2025 with 87 new orders (14.2M GT), and all of 2025 with 188 of 275 alternative-fuel orders. In H1 2026 it took 73 of 137 (DNV).
    - LNG bunkering available at 222 ports globally, with 62 bunkering vessels in operation.
    - But methane slip is the elephant in the room: CH4 emissions from LNG ships rose 180% since 2016. CH4 has been under EU ETS scope since January 2026.

    Methanol momentum stalls (385 ships, 20%):
    - Methanol orders fell to 61 in 2025 from 149 in 2024 (DNV), and almost stopped in H1 2026 (one report counts 2 ships, down from 40).
    - Only 48 ports have methanol bunkering available or planned (vs 222 for LNG). Lloyd's Register counts just 25 where it is available now.
    - Green methanol supply crisis: ~500,000 t/yr produced today vs potential demand of 13M t/yr by 2030 if all dual-fuel vessels operate at capacity.

    Ammonia lags (45 ships, 2%):
    - Only 3 ammonia-fuelled orders placed in H1 2025 and 4 in H1 2026. The first ocean-going ammonia-fuelled ship, Exmar's gas carrier Antwerpen, was delivered in June 2026. Engine technology advancing: Japan Engine Corporation completed the world's first full-scale commercial ammonia-fueled engine in August 2025.
    - Safety and toxicity remain primary barriers -- IMO issued interim safety guidelines in March 2025.

    Nuclear emerging (4 ships):
    - DNV awarded Approval in Principle for HD Korea Shipbuilding's 15,000 TEU SMR-powered container vessel design.
    - Could eliminate \$68M/yr in operating fuel costs per large container ship.

    Sources: DNV Alternative Fuel Insight, Clarksons Green Technology Tracker, Lloyd's Register.
    """
    )
    return


@app.cell
def _(go):
    carrier_strategies = [
        {
            "company": "Maersk",
            "country": "DK",
            "strategy": "Methanol-first",
            "alt_fuel_vessels": 25,
            "revenue_b": 54.0,
            "hover": "Ten methanol dual-fuel ships joined in 2025, for about 19 in service; 25 due by 2027. Now also ordering LNG dual-fuel ships. Net-zero target 2040 (decade ahead of IMO). Group revenue, 2025.",
        },
        {
            "company": "CMA CGM",
            "country": "FR",
            "strategy": "LNG + methanol pivot",
            "alt_fuel_vessels": 77,
            "revenue_b": 54.4,
            "hover": "77 LNG dual-fuel vessels ordered/delivered (2025 count; its methanol ships are not included). JV with TotalEnergies for LNG bunkering. Also completed inaugural green methanol bunkering in Shanghai. Group revenue, 2025.",
        },
        {
            "company": "MSC",
            "country": "CH",
            "strategy": "LNG pragmatist",
            "alt_fuel_vessels": 150,
            "revenue_b": 40.0,
            "hover": "~40 dual-fuel vessels added in 2025. 150+ ships expected dual-fuel capable. Pragmatic, incremental approach. Revenue is an older estimate: private company.",
        },
        {
            "company": "Hapag-Lloyd",
            "country": "DE",
            "strategy": "LNG + methanol",
            "alt_fuel_vessels": 45,
            "revenue_b": 21.1,
            "hover": "37 LNG dual-fuel ships in service/on order. 8 new methanol ships ordered (>USD 500M). Bio-LNG supply deal with Shell. Agreed in February 2026 to buy ZIM; closing was targeted for Q1 2027. Group revenue, 2025.",
        },
        {
            "company": "Evergreen",
            "country": "TW",
            "strategy": "LNG-led, hedging methanol",
            "alt_fuel_vessels": 41,
            "revenue_b": 11.9,
            "hover": "11 x 24,000 TEU LNG dual-fuel ships (~USD 3.25B). ~30 methanol vessels on order. Chose LNG as primary in Jan 2025. Revenue NT$379.1B, 2025.",
        },
        {
            "company": "ONE",
            "country": "JP",
            "strategy": "Methanol bet",
            "alt_fuel_vessels": 12,
            "revenue_b": 16.6,
            "hover": "12 methanol dual-fuel containerships announced. First deliveries by 2030. Currently using sustainable biofuels. Revenue for fiscal year to March 2026.",
        },
        {
            "company": "COSCO",
            "country": "CN",
            "strategy": "Multi-fuel hedger",
            "alt_fuel_vessels": 16,
            "revenue_b": 30.5,
            "hover": "4 large container vessels retrofitted to methanol dual-fuel. 12 x 18,000 TEU LNG dual-fuel ships ordered. Exploring methanol, ammonia, LNG. COSCO SHIPPING Holdings revenue, 2025.",
        },
    ]

    _flag_decarb = {
        "DK": "\U0001f1e9\U0001f1f0",
        "FR": "\U0001f1eb\U0001f1f7",
        "CH": "\U0001f1e8\U0001f1ed",
        "DE": "\U0001f1e9\U0001f1ea",
        "TW": "\U0001f1f9\U0001f1fc",
        "JP": "\U0001f1ef\U0001f1f5",
        "CN": "\U0001f1e8\U0001f1f3",
    }

    _root_d = "Shipping Line Strategies"
    _tm_labels_d = [_root_d]
    _tm_parents_d = [""]
    _tm_values_d = [0.0]
    _tm_customdata_d = [""]

    _strategies_d = sorted({c["strategy"] for c in carrier_strategies})
    _strat_idx_d: dict[str, int] = {}
    for _s in _strategies_d:
        _strat_idx_d[_s] = len(_tm_labels_d)
        _tm_labels_d.append(_s)
        _tm_parents_d.append(_root_d)
        _tm_values_d.append(0.0)
        _tm_customdata_d.append(f"<b>{_s}</b>")

    _total_d = 0.0
    for _c in carrier_strategies:
        _r = float(_c["alt_fuel_vessels"])
        _total_d += _r
        _f = _flag_decarb.get(_c["country"], "")
        _lbl = f"{_c['company']} {_f}".strip()

        _tm_labels_d.append(_lbl)
        _tm_parents_d.append(_c["strategy"])
        _tm_values_d.append(_r)
        _tm_customdata_d.append(
            "<b>{lbl}</b>"
            "<br>Strategy: {strat}"
            "<br>Alt-fuel vessels: {v}"
            "<br>Revenue: ${r:.1f}B"
            "<br>{hover}"
            "<extra></extra>".format(
                lbl=_lbl,
                strat=_c["strategy"],
                v=int(_r),
                r=_c["revenue_b"],
                hover=_c["hover"],
            )
        )
        _tm_values_d[_strat_idx_d[_c["strategy"]]] += _r

    _tm_values_d[0] = _total_d

    carrier_fig = go.Figure(
        go.Treemap(
            labels=_tm_labels_d,
            parents=_tm_parents_d,
            values=_tm_values_d,
            branchvalues="total",
            customdata=_tm_customdata_d,
            hovertemplate="%{customdata}",
            texttemplate="<b>%{label}</b><br>%{value} vessels",
        )
    )

    carrier_fig.update_layout(
        title="Major shipping lines: decarbonization strategies by alt-fuel vessel count (in service and on order, 2025)",
        margin=dict(t=90, l=10, r=10, b=10),
        height=500,
    )

    carrier_fig
    return


@app.cell
def _(mo):
    mo.md(
        """
    Carrier strategy analysis:

    The industry has split into three camps:

    1. Methanol-first (Maersk, ONE): Maersk is the leader, deploying about 19 methanol vessels by end-2025, with 25 due by 2027. It has since turned to LNG dual-fuel for part of its next orders, citing methanol supply. Net-zero target is 2040, a decade ahead of IMO. The bet: methanol's compatibility with existing port infrastructure and potential for bio/e-methanol blending outweighs the 2-4x cost premium.

    2. LNG pragmatists (CMA CGM, MSC, Evergreen): These carriers chose the fuel with the best available infrastructure (222 ports) and lowest cost premium. MSC alone expects 150+ dual-fuel capable ships. The risk: methane slip, as CH4 has been in EU ETS scope since January 2026.

    3. Multi-fuel hedgers (Hapag-Lloyd, COSCO): Diversifying across LNG and methanol to avoid a single-fuel bet. Hapag-Lloyd has 37 LNG ships plus 8 new methanol orders (\$500M+). Most capital-intensive but least risky approach.

    The customer dimension: ZEMBA (Zero Emission Maritime Buyers Alliance) -- 45+ members including Amazon, IKEA, Nike, Meta -- is creating demand-side pull. Hapag-Lloyd won ZEMBA's first and second tenders for e-fuel deployment.

    Sources: Maersk press releases, gCaptain, Hapag-Lloyd IR, CMA CGM sustainability reports, ZEMBA.
    """
    )
    return


@app.cell
def _(go):
    gfi_years = [2025, 2028, 2029, 2030, 2031, 2032, 2033, 2034, 2035, 2040]
    gfi_base = [93.3, 89.6, 87.7, 85.8, 81.7, 77.6, 73.5, 69.4, 65.3, 32.7]
    gfi_direct = [93.3, 77.4, 75.5, 73.6, 69.5, 65.4, 61.3, 57.2, 53.2, None]

    fuel_gfi = {
        "VLSFO (fossil)": 91.2,
        "LNG (fossil)": 77.0,
        "Bio-methanol": 20.0,
        "E-ammonia": 19.0,
        "Green hydrogen": 0.0,
    }

    gfi_fig = go.Figure()

    gfi_fig.add_trace(
        go.Scatter(
            x=gfi_years,
            y=gfi_base,
            name="Base Target (Tier 2: $380/tCO2 penalty)",
            mode="lines+markers",
            line=dict(color="#e15759", width=3),
            marker=dict(size=8),
            hovertemplate="<b>Base Target</b><br>Year: %{x}<br>GFI: %{y:.1f} gCO2eq/MJ<extra></extra>",
        )
    )

    gfi_fig.add_trace(
        go.Scatter(
            x=[y for y, v in zip(gfi_years, gfi_direct) if v is not None],
            y=[v for v in gfi_direct if v is not None],
            name="Direct Compliance Target (Tier 1: $100/tCO2 levy)",
            mode="lines+markers",
            line=dict(color="#59a14f", width=3, dash="dash"),
            marker=dict(size=8),
            hovertemplate="<b>Direct Target</b><br>Year: %{x}<br>GFI: %{y:.1f} gCO2eq/MJ<extra></extra>",
        )
    )

    _fuel_colors_gfi = {
        "VLSFO (fossil)": "#636363",
        "LNG (fossil)": "#4e79a7",
        "Bio-methanol": "#f28e2b",
        "E-ammonia": "#b07aa1",
        "Green hydrogen": "#edc948",
    }

    for _fname, _fval in fuel_gfi.items():
        gfi_fig.add_hline(
            y=_fval,
            line_dash="dot",
            line_color=_fuel_colors_gfi[_fname],
            annotation_text=f"{_fname}: {_fval} gCO2eq/MJ",
            annotation_position="right",
        )

    gfi_fig.update_layout(
        title="IMO draft GHG Fuel Intensity (GFI) pathway (approved 2025, not adopted) vs fuel options (gCO2eq/MJ)",
        xaxis=dict(title="Year", dtick=2),
        yaxis=dict(title="GFI (gCO2eq/MJ, well-to-wake)", range=[-5, 100]),
        margin=dict(t=80, l=60, r=200, b=50),
        height=500,
        legend=dict(x=0.01, y=0.99),
    )

    gfi_fig
    return


@app.cell
def _(mo):
    mo.md(
        """
    GFI pathway analysis:

    This chart shows the targets in the draft approved in April 2025. They have not been adopted, and the outline agreed in December 2026 would start compliance in 2030 rather than 2028, with a pathway still to be negotiated. Read the years below as the 2025 draft's schedule.

    - VLSFO at ~91.2 gCO2eq/MJ exceeds the 2028 base target (89.6). Under the draft, ships running on pure VLSFO would pay the \$380/tCO2 penalty from day one.
    - Fossil LNG at ~77 gCO2eq/MJ sits below the base target until 2033 but above the direct compliance target from 2029 (when it drops to 75.5 gCO2eq/MJ).
    - By 2033, the draft base target hits 73.5 gCO2eq/MJ -- below fossil LNG. At this point, no fossil fuel would be compliant without blending.
    - Only bio-methanol (~20), e-ammonia (~19), and green hydrogen (0) are comfortably below both targets throughout.
    - The economics: a 15,000 TEU container vessel consuming ~200 t/day on VLSFO would face approximately \$12,000-15,000/day in carbon penalties in the draft's first year.

    If the framework is adopted, carriers would have to begin blending green fuels from about 2030 or face escalating financial penalties. The Base Target at \$380/tCO2 is designed to be punitive enough to drive behavior change.

    Sources: BIMCO IMO Net-Zero Framework update, ICCT analysis, DNV.
    """
    )
    return


@app.cell
def _(go):
    from plotly.subplots import make_subplots as _make_subplots

    supply_years = ["2024", "2025", "2026", "2028", "2030"]
    methanol_supply_kt = [50, 500, 2000, 5000, 11000]
    methanol_demand_kt = [200, 800, 2000, 6000, 13000]

    supply_fig = _make_subplots(specs=[[{"secondary_y": True}]])

    supply_fig.add_trace(
        go.Bar(
            x=supply_years,
            y=methanol_supply_kt,
            name="Green methanol supply, estimate (kt/yr)",
            marker_color="#59a14f",
            hovertemplate="<b>Supply</b><br>Year: %{x}<br>%{y:,} kt/yr<extra></extra>",
        ),
        secondary_y=False,
    )

    supply_fig.add_trace(
        go.Scatter(
            x=supply_years,
            y=methanol_demand_kt,
            name="Projected demand from dual-fuel fleet (kt/yr)",
            mode="lines+markers",
            line=dict(color="#e15759", width=3),
            marker=dict(size=10),
            hovertemplate="<b>Demand</b><br>Year: %{x}<br>%{y:,} kt/yr<extra></extra>",
        ),
        secondary_y=False,
    )

    supply_fig.update_layout(
        title="Green methanol: supply vs potential demand from shipping, estimates (thousand tonnes/yr)",
        xaxis=dict(title="Year", type="category"),
        hovermode="x unified",
        margin=dict(t=80, l=60, r=60, b=50),
        legend=dict(x=0.01, y=0.99),
        height=450,
    )
    supply_fig.update_yaxes(title_text="Thousand tonnes per year", secondary_y=False)

    supply_fig
    return


@app.cell
def _(mo):
    mo.md(
        """
    Green methanol supply-demand gap:

    The gap between rhetoric and reality:
    - 2024: ~50,000 tonnes of green methanol actually available for shipping vs ~200,000 tonnes needed by the deployed fleet.
    - 2025: By December, 273 renewable and low-carbon methanol projects were tracked, with 56.5 Mt of announced capacity by 2030. Of that, e-methanol was 23.3 Mt and bio-methanol 22.1 Mt (GENA Solutions, Methanol Institute). In mid-2025, <5% of announced projects had reached final investment decision. Growth slowed after the IMO postponed its framework in October 2025.
    - 2030 projection: If all 500+ methanol-capable vessels operate at capacity, shipping could absorb 13 Mt/yr of green methanol. GENA expects 8-14 Mt of renewable capacity by 2030 for all uses, not only ships; the chart uses the midpoint, 11 Mt. Its 2026 bar is GENA's ~2 Mt capacity forecast. Other years are rough estimates.

    The chicken-and-egg problem: Carriers won't commit to green methanol volumes without guaranteed supply at predictable prices. Fuel producers won't build plants without long-term offtake agreements. ZEMBA's collective tender model (locking in ~70,000t of e-methanol + 25,000t of e-ammonia for 2027 delivery) is an attempt to break this deadlock.

    Green ammonia faces an even wider gap: only 45 ammonia-capable ships on order vs 385 for methanol. Ammonia's path is 3-5 years behind methanol.

    Sources: GENA Solutions, Methanol Institute, Global Maritime Forum, ZEMBA press releases.
    """
    )
    return


@app.cell
def _(go):
    tech_data_decarb = [
        {
            "technology": "Wind-assisted propulsion\n(Flettner rotors, rigid sails, kites)",
            "fuel_savings_pct": 15,
            "capex_m": 3,
            "vessels_deployed": 50,
            "market_2034_b": 40,
            "trl": "8-9",
            "detail": "75% of installations are retrofits. Up to 25% fuel savings in optimal wind. World's first WAPS-fitted newbuild tanker (114k DWT) delivered June 2025.",
        },
        {
            "technology": "Battery-electric\n(short-sea, ferries)",
            "fuel_savings_pct": 100,
            "capex_m": 50,
            "vessels_deployed": 300,
            "market_2034_b": 18,
            "trl": "8-9",
            "detail": "Market $4.85B (2025) -> $18.4B (2032) at 21% CAGR. World's largest electric ferry: 130m, 40 MWh (Incat, May 2025).",
        },
        {
            "technology": "Air lubrication systems",
            "fuel_savings_pct": 8,
            "capex_m": 2,
            "vessels_deployed": 40,
            "market_2034_b": 2,
            "trl": "7-8",
            "detail": "Micro-bubbles reduce hull friction 5-10%. Silverstream, Samsung. Armada Technologies raised $3.2M seed (2025).",
        },
        {
            "technology": "Nuclear SMR propulsion",
            "fuel_savings_pct": 100,
            "capex_m": 500,
            "vessels_deployed": 0,
            "market_2034_b": 5,
            "trl": "3-4 (marine)",
            "detail": "HD Korea: AiP for 15,000 TEU SMR design. ABB/Blykalla MoU. Could eliminate $68M/yr in fuel costs per ship.",
        },
    ]

    tech_fig_d = go.Figure()
    _colors_d = ["#4e79a7", "#59a14f", "#f28e2b", "#b07aa1"]

    tech_fig_d.add_trace(
        go.Bar(
            y=[t["technology"] for t in tech_data_decarb],
            x=[t["fuel_savings_pct"] for t in tech_data_decarb],
            orientation="h",
            marker_color=_colors_d,
            text=[f"{t['fuel_savings_pct']}% fuel saving" for t in tech_data_decarb],
            textposition="outside",
            customdata=[
                f"TRL: {t['trl']}<br>Vessels deployed: {t['vessels_deployed']}<br>"
                f"Capex: ~${t['capex_m']}M per vessel<br>Market by 2034: ~${t['market_2034_b']}B<br>{t['detail']}"
                for t in tech_data_decarb
            ],
            hovertemplate="<b>%{y}</b><br>Fuel savings: %{x}%<br>%{customdata}<extra></extra>",
        )
    )

    tech_fig_d.update_layout(
        title="Emerging decarbonization technologies: fuel savings potential (%)",
        xaxis=dict(title="Fuel savings (%)", range=[0, 120]),
        yaxis=dict(autorange="reversed"),
        margin=dict(t=80, l=280, r=80, b=50),
        height=400,
    )

    tech_fig_d
    return


@app.cell
def _(mo):
    mo.md(
        """
    Emerging technology notes:

    Wind-assisted propulsion (WAPS):
    - Market projected to reach \$40B by 2034. Over 50 large vessels deployed, doubling every year. 75% are retrofits.
    - Best-case 25% fuel savings, typical 8-15%. Performance varies with wind direction and route.

    Battery-electric ships:
    - Viable only for short-sea, ferries, and harbor craft. Not viable for transoceanic routes (batteries ~100x heavier than diesel for equivalent energy).
    - Market growing at 21% CAGR. World's largest electric ferry: 130m, 40 MWh battery (Incat, May 2025).

    Nuclear SMR propulsion:
    - Zero operational emissions. Could eliminate \$68M/year in fuel costs per large container ship.
    - HD Korea received DNV AiP for 15,000 TEU SMR-powered design. US DOT Maritime Administration launched SMR-for-shipping initiative.
    - Barriers: regulatory framework doesn't exist, port access restrictions, public acceptance, 10-15 year payback.

    Sources: NaviStrat Analytics, IDTechEx, MarketsandMarkets, Maritime Executive, DNV.
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        """
    Challenges, barriers, and the path to 2050:

    Six structural barriers:

    1. Green fuel availability crisis: Green methanol production is ~500kt/yr vs potential demand of 13Mt/yr by 2030. In mid-2025, <5% of announced projects had reached final investment decision.

    2. Bunkering infrastructure gaps: LNG at 222 ports, methanol at 25-48 ports depending on the count, ammonia essentially non-existent for commercial use.

    3. Safety and handling: Ammonia is acutely toxic. Methanol has a low flashpoint. Each fuel introduces distinct safety regimes -- 800,000 seafarers need alternative fuel training by the mid-2030s.

    4. First-mover disadvantage: Carriers using green fuels face a 2-4x cost premium. The IMO's \$380/tCO2 penalty has not been adopted, and would likely be insufficient before 2035.

    5. LNG stranded asset risk: 1,259 LNG dual-fuel ships represent billions in capital. Methane slip has risen 180% since 2016. The "transition fuel" narrative requires a bio/e-methane supply chain that barely exists.

    6. Scrapping rate mismatch: Global fleet average age is 12.7 years. The alt-fuel orderbook (1,942 ships in mid-2025) is <2% of the 109,000-ship total fleet.

    Timeline to 2050:
    - 2025-2027: FuelEU Maritime and EU ETS create European compliance pressure. Biofuel blends are the path of least resistance.
    - 2028-2030: The IMO framework could enter into force in 2029 and start compliance in 2030, if it is adopted in October 2027. Green methanol supply ramps if investment decisions materialize.
    - 2031-2035: Under the 2025 draft, the base target drops below fossil LNG and large-scale blending of green fuels becomes necessary. The adopted pathway may differ. Ammonia infrastructure buildout accelerates.
    - 2036-2040: 65% fuel intensity reduction target in the 2025 draft. Ammonia and e-methanol become primary fuels for newbuilds. Fossil-only vessels face severe commercial penalties.
    - 2041-2050: Path to net-zero. Fleet turnover accelerates. Zero-emission transoceanic voyages become routine.

    Expert consensus (AGU Earth's Future, 2025): 30-40% carbon intensity reduction by 2030 is achievable, but only 40-75% GHG reduction by 2050 -- falling short of net-zero.

    Sources: DNV Maritime Forecast to 2050, Global Maritime Forum, UNCTAD, AGU Earth's Future (Laskar et al. 2025), BIMCO.
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        """
    Sources

    Most publisher sites could not be opened during the January 2027 refresh, so the new figures below were taken from search-result excerpts of these pages, not from a full reading. Figures in the notebook without a 2025 or 2026 date are from earlier versions and were not rechecked.

    - UNCTAD, [Ocean services lead trade, opening new opportunities for developing economies](https://unctad.org/news/ocean-services-lead-trade-opening-new-opportunities-developing-economies), 2026
    - UNCTAD, [Global Trade Update: sustainable ocean economy](https://unctad.org/publication/global-trade-update-june-2025-sustainable-ocean-economy), June 2025
    - UNCTAD, [Review of Maritime Transport 2026](https://unctad.org/publication/review-maritime-transport-2026), 2026
    - OECD, [The Ocean Economy to 2050](https://www.oecd.org/en/publications/the-ocean-economy-to-2050_a9096fb1-en), March 2025
    - FAO, [SOFIA 2026: Global fisheries and aquaculture production reaches new highs](https://www.fao.org/newsroom/detail/sofia-2026--global-fisheries-and-aquaculture-production-reaches-new-highs/en), June 2026
    - Mongabay, [Aquatic animal and terrestrial meat trades now almost on par, FAO report finds (aquaculture value)](https://news.mongabay.com/2026/06/aquatic-animal-and-terrestrial-meat-trades-now-almost-on-par-fao-report-finds/), June 2026
    - Eastleigh Voice, [Africa faces fish supply challenge despite record global production (FAO total first-sale value)](https://eastleighvoice.co.ke/coast/368917/africa-faces-fish-supply-challenge-despite-record-global-production-un-report-warns), 2026
    - Grand View Research, [Shipbuilding Market](https://www.grandviewresearch.com/industry-analysis/shipbuilding-market-report), 2025 base year
    - Grand View Research, [Submarine Cables Market](https://www.grandviewresearch.com/industry-analysis/submarine-cables-market), 2025 base year
    - Grand View Research, [Water Desalination Equipment Market](https://www.grandviewresearch.com/industry-analysis/water-desalination-equipment-market), 2025 base year
    - Fortune Business Insights, [Offshore Oil and Gas Market](https://www.fortunebusinessinsights.com/offshore-oil-and-gas-market-116971), 2025 base year
    - Precedence Research, [Offshore Wind Energy Market](https://www.precedenceresearch.com/offshore-wind-energy-market), 2025 base year
    - Precedence Research, [Marine Biotechnology Market](https://www.precedenceresearch.com/marine-biotechnology-market), 2025 base year
    - IBISWorld, [Global Military Shipbuilding and Submarines, Market Size](https://www.ibisworld.com/global/market-size/military-shipbuilding-submarines/1040/), 2025
    - Mordor Intelligence, [Maritime Security Market](https://www.mordorintelligence.com/industry-reports/maritime-security-market), 2025 base year
    - Fairfield Market Research, [Marine Mining, Global Size and Share](https://www.marketresearch.com/Fairfield-Market-Research-v4228/Marine-Mining-Global-Size-Share-41047844), 2025
    - GWEC, [Global Offshore Wind Report 2026](https://gwec.net/reports/globaloffshorewindreport), June 2026
    - Anadolu Agency, [Floating offshore wind sees first pause in new installations in decade (GWEC)](https://www.aa.com.tr/en/energy/finance/floating-offshore-wind-sees-first-pause-in-new-installations-in-decade-gwec/57629), 2026
    - BloombergNEF, [Global renewable energy investment reaches new record (1H 2025)](https://about.bnef.com/insights/clean-energy/global-renewable-energy-investment-reaches-new-record-as-investors-reassess-risks/), 2025
    - BloombergNEF, [Renewable energy investments show one booming sector (1H 2026)](https://about.bnef.com/insights/clean-energy/renewable-energy-investments-show-one-booming-sector/), 2026
    - US EIA, [World Oil Transit Chokepoints](https://www.eia.gov/international/content/analysis/special_topics/World_Oil_Transit_Chokepoints), March 2026
    - Anadolu Agency, [Around 70% of global oil demand transported through strategic maritime chokepoints (EIA first-half 2025 flows)](https://www.aa.com.tr/en/energy/general/around-70-of-global-oil-demand-transported-through-strategic-maritime-chokepoints/55347), 2026
    - Transport Topics, [US expects oil supply disruptions through end of 2027 (EIA Hormuz flows)](https://www.ttnews.com/articles/iran-oil-disruptions-2027), August 2026
    - Hellenic Shipping News, [Hormuz transits still limited; carriers eye return to Suez route](https://www.hellenicshippingnews.com/?p=1145759), August 2026
    - Insurance Journal, [Hormuz war-risk rates](https://www.insurancejournal.com/news/international/2026/12/21/896623.htm), 21 December 2026
    - gCaptain, [Global marine insurance premiums reach USD 42.6 billion (IUMI)](https://gcaptain.com/global-marine-insurance-premiums-reach-42-6-billion-as-competition-keeps-market-soft/), September 2026
    - Shipbuilders' Association of Japan, [Current status of shipbuilding (2025 completions)](https://www.jsea.or.jp/wp_2022/wp-content/themes/nihon_senpaku/img/publications/sameij_2026/other-information/2026%20current%20status.pdf), 2026
    - SteelOrbis, [China claims 63% of new shipbuilding orders globally in 2025 (Clarksons)](https://www.steelorbis.com/steel-news/latest-news/china-claims-63-of-new-shipbuilding-orders-globally-in-2025-1428444.htm), January 2026
    - CLIA, [State of the Cruise Industry 2026, global overview](https://cruising.org/sites/default/files/2026-05/CLIA%20001%20Overview%20Global.pdf), 2026
    - UNEP, [Adaptation Gap Report 2026](https://unep.org/en/publications/report/adaptation-gap-report-2026), 2026
    - BIMCO and ICS, [Seafarer Workforce Report 2026](https://www.bimco.org/news-insights/press-media/press-releases/2026/0625-workforce-report/), June 2026
    - Earth Negotiations Bulletin, [International Seabed Authority, July 2026 summary](https://enb.iisd.org/international-seabed-authority-isa-council-31-2-summary), August 2026
    - gCaptain, [The Metals Company says deep-sea mining bid clears NOAA certification](https://gcaptain.com/the-metals-company-says-deep-sea-mining-bid-clears-noaa-certification/), December 2026
    - The Metals Company, [Fourth quarter and full year 2025 results](https://metals.gcs-web.com/news-releases/news-release-details/tmc-announces-fourth-quarter-and-full-year-2025-results), 2026
    - Edison Group, [The Metals Company: focus on accelerated execution in 2026 (production target)](https://www.edisongroup.com/research/focus-on-accelerated-execution-in-2026/BM-3104/), 2026
    - DNV, [IMO MEPC 85: outline for an adjusted GHG framework](https://www.dnv.com/news/2026/imo-mepc-85-outline-for-an-adjusted-ghg-framework/), December 2026
    - Lloyd's Register, [MEPC 85 summary report](https://www.lr.org/en/knowledge/regulatory-updates/imo-meetings-and-future-legislation/mepc-85-summary-report/), December 2026
    - Ship & Bunker, [Implied bunker demand of ships reporting to IMO flat at 246 million mt in 2025](https://shipandbunker.com/news/world/461704-analysis-implied-bunker-demand-of-ships-reporting-to-imo-flat-at-246-million-mt-in-2025-as-share-of-tonnage-reporting-falls), 2026
    - Ship Universe, [New IMO data from 30,000 ships (fuel mix)](https://www.shipuniverse.com/news/new-imo-data-from-30000-ships-reveals-conventional-fuels-still-dominate-global-shipping/), 2026
    - DNV, [LNG-fuelled container ships sustain alternative fuel share of global orderbook (2025 orders)](https://www.dnv.com/news/2026/LNG-fuelled-container-ships-sustain-alternative-fuel-share-of-global-orderbook-amid-industry-slowdown/), January 2026
    - Argus Media, [Alternative fuel vessel orders fall in 1H 2026 (DNV)](https://www.argusmedia.com/en/news-and-insights/latest-market-news/2847293-alternative-fuel-vessel-orders-fall-in-1h-2026-dnv), July 2026
    - Ship & Bunker, [Dual-fuel container ship and vehicle carrier fleet surpasses 500 (World Shipping Council)](https://shipandbunker.com/news/world/666347-dual-fuel-container-ship-and-vehicle-carrier-fleet-surpasses-500-wsc), October 2026
    - Ship & Bunker, [LNG bunkering available at 222 ports, methanol at just 25 (Lloyd's Register)](https://shipandbunker.com/news/world/798145-lng-bunkering-available-at-222-ports-methanol-at-just-25-lr), 2026
    - gCaptain, [Shipping's ammonia era begins as Exmar receives landmark newbuild](https://gcaptain.com/shippings-ammonia-era-begins-as-exmar-receives-landmark-newbuild/), June 2026
    - Bioenergy International, [2025 a watershed year for renewable and low-carbon methanol projects (GENA, Methanol Institute)](https://bioenergyinternational.com/2025-a-watershed-year-for-renewable-and-low-carbon-methanol-projects), 2026
    - GMK Center, [European carbon prices stand at EUR 84-85/t in mid-December](https://gmk.center/en/news/european-carbon-prices-stand-at-e84-85-t-in-mid-december/), December 2026
    - Quantum Commodity Intelligence, [EUA prices to average at EUR 88/t in 2027 (2026 average)](https://www.qcintel.com/carbon/article/eua-prices-to-average-at-88-t-in-2027-amid-tight-supply-bank-79225.html), December 2026
    - Maersk, [All the way to net zero (fleet counts)](https://www.maersk.com/sustainability/all-the-way-to-net-zero), 2026
    - ESG Today, [Equinor drops renewable energy goal](https://www.esgtoday.com/equinor-drops-renewable-energy-goals-seen-for-several-years-we-wont-reach-that-target/), 2026
    - US Federal Reserve, [Foreign Exchange Rates, G.5A Annual (2025 averages: CNY, DKK, KRW, JPY)](https://www.federalreserve.gov/releases/g5a/20260105/), January 2026
    - Bright!Tax, [IRS exchange rates (2025 averages: EUR, GBP)](https://brighttax.com/blog/irs-exchange-rates/), 2026
    - Company results for 2025 (fiscal years as noted above): [Maersk](https://www.maersk.com/news/articles/2026/02/05/maersk-strong-performance-2025-business-progress), [CMA CGM](https://www.cmacgm-group.com/en/news-media/annual-financial-results-2025), [COSCO SHIPPING Holdings](https://chuanwei.cnss.com.cn/html/ShippingNews/20260320/359226.html), [Hapag-Lloyd](https://www.hapag-lloyd.com/content/dam/website/downloads/ir/HLAG_Investor_Report_FY_2025.pdf), [ONE](https://www.one-line.com/sites/oneglobal/files/2026-04/FY2025%204Q%20ONE_EN_Clean_0.pdf), [Evergreen](https://quartr.com/events/evergreen-marine-corporation-taiwan-2603-q4-2025_FG31ggwf), [DP World](https://www.dpworld.com/en/news/releases/uae/dp-world-reports-record-244-bn-revenue-and-64bn-ebitda-for-2025), [PSA](https://www.globalpsa.com/wp-content/uploads/2026/03/nr260309.pdf), [Carnival 2025](https://cruiseindustrynews.com/cruise-news/2025/12/carnival-corp-reports-record-full-year-net-income-for-2025/), [Carnival 2026](https://cruiseindustrynews.com/cruise-news/2026/12/carnival-announces-2026-q4-and-full-year-earnings/), [Royal Caribbean](https://www.barchart.com/story/news/37292611/royal-caribbean-group-reports-2025-results-issues-2026-guidance), [Norwegian Cruise Line](https://finviz.com/news/326594/norwegian-cruise-line-holdings-reports-fourth-quarter-and-full-year-2025-financial-results), [Equinor](https://www.equinor.com/en/investors/annual-reports), [Ørsted](https://www.enerdata.net/publications/daily-energy-news/orsted-denmark-reports-2025-results-and-outlines-2026-guidance.html), [Petrobras](https://www.offshore-technology.com/news/petrobras-2025-net-income-jumps/), [SLB](https://www.businesswire.com/news/home/20260121043645/en/), [Prysmian](https://www.prysmian.com/en/media/press-releases/prysmian-continues-growth-and-margin-expansion-in-q4-25-2025-is-prysmian-s-best-year-yet), [China CSSC](https://www.imarinenews.com/34734.html), [HD Hyundai Heavy](https://www.koreaherald.com/article/10672799), [Samsung Heavy](https://www.asiae.co.kr/en/article/2026021008460582665), [Hanwha Ocean](https://files-scs.pstatic.net/2026/02/04/shBslYReOI/hanwhaocean2025Q4_kor.pdf), [Fincantieri](https://www.fincantieri.com/en/newsroom/press-releases/2026/2025-financial-results-approved), [HII](https://hii.com/news/hii-reports-fourth-quarter-and-full-year-2025-results), [Naval Group](https://www.naval-group.com/sites/default/files/2026-04/Rapport%20annuel%20Naval%20Group%202025%20EN.pdf), [BAE Systems](https://www.baesystems.com/investors/annual-report/2025), [Mowi](https://mowi.com/news/a-record-fourth-quarter-ends-a-record-year-for-mowi/), [Umios](https://www2.jpx.co.jp/disc/13330/081220260508520896_tse-acedjpsm-13330-20260511313330-ixbrl.htm), [Nissui](https://minkabu.jp/stock/1332/settlement), [Thai Union](https://thaiunion.com/newsroom/business-and-finance-news/thai-unions-gross-profit-margin-for-fy2025-reaches-all-time-high-of-189-with-earnings-per-share-grow), [Aker BioMarine](https://quartr.com/events/aker-biomarine-akbm-q4-2025_33X5kMQO), [ACWA Power](https://tradearabia.com/News/389957/Acwa-s-2025-revenue-soars-to-%241.97bn-net-profit-up-60pc), 2026 unless stated
    """
    )
    return


if __name__ == "__main__":
    app.run()
