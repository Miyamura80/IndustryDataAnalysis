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
    # Cybersecurity industry snapshot (2025 order-of-magnitude)
    - Global cyber / information security spend for 2025: Gartner \$213B (July 2025 forecast), Fortune Business Insights \$219.0B, MarketsandMarkets \$227.6B, Grand View \$271.9B. The nine segments here sum to about \$226B.
    - Sectors shown: network/perimeter + OT, endpoint, cloud, identity, application/API, data security, security analytics/operations, managed security services, and GRC/compliance.
    - What changed since 2024: consolidation. Google closed its \$32B purchase of Wiz in March 2026, and Palo Alto Networks bought CyberArk in February 2026.
    """
    )
    return


@app.cell
def _():
    import plotly.graph_objects as go

    return (go,)


@app.cell
def _(go):
    segment_data_cyber = [
        {"segment": "Network & perimeter + OT", "value_billion": 49.5},
        {"segment": "Endpoint security", "value_billion": 16.3},
        {"segment": "Cloud security", "value_billion": 39.1},
        {"segment": "Identity security (IAM/PAM/IGA)", "value_billion": 26.0},
        {"segment": "Application & API security", "value_billion": 10.6},
        {"segment": "Data security (DLP/DSPM, 2024)", "value_billion": 13.0},
        {"segment": "Security analytics & operations", "value_billion": 11.4},
        {"segment": "Managed security services (MSS/MDR)", "value_billion": 39.5},
        {"segment": "GRC / security-driven risk & compliance", "value_billion": 20.5},
    ]

    pie_labels_cyber = [entry["segment"] for entry in segment_data_cyber]
    pie_values_cyber = [entry["value_billion"] for entry in segment_data_cyber]

    pie_fig_cyber = go.Figure(
        data=[
            go.Pie(
                labels=pie_labels_cyber,
                values=pie_values_cyber,
                hole=0.4,
                textinfo="label+percent",
                texttemplate="<b>%{label}</b><br>$%{value:.1f}B<br>%{percent}",
                hovertemplate="<b>%{label}</b><br>Market Size: $%{value}B<br><extra></extra>",
                textposition="outside",
            )
        ]
    )

    pie_fig_cyber.update_layout(
        title="Cybersecurity segments (2025, USD billions; directional)",
        annotations=[
            dict(
                text="~$226B<br>segment sum",
                x=0.5,
                y=0.5,
                font_size=14,
                showarrow=False,
            )
        ],
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.08,
            xanchor="center",
            x=0.5,
        ),
        margin=dict(t=90, b=80, l=60, r=60),
        height=800,
        uniformtext_minsize=10,
        uniformtext_mode="hide",
    )

    pie_fig_cyber.update_traces(
        textposition="outside",
        textfont_size=12,
        pull=0.01,
    )

    pie_fig_cyber
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    Notes on the pie:
    - Segments sum to \$225.9B, inside the \$213B to \$272B range of published 2025 totals. Each segment comes from a different publisher, so scopes overlap.
    - Data security (\$13B) is still a 2024 estimate; no comparable 2025 figure was found. All other segments are 2025.
    - Sources vary widely: endpoint runs from \$16B to \$37B and cloud from \$31B to \$50B. Values here lean to the low or middle end.
    - Publisher definitions differ from the 2024 version of this page, so the change from \$212B is not a growth rate.
    """
    )
    return


@app.cell
def _(go):
    import json
    import textwrap
    import pathlib

    # Resolve data path robustly for notebook and script runs
    cyber_base_dir = (
        pathlib.Path(__file__).parent
        if "__file__" in globals()
        else (
            pathlib.Path.cwd() / "notebooks"
            if (pathlib.Path.cwd() / "notebooks").exists()
            else pathlib.Path.cwd()
        )
    )
    cyber_nodes_path = cyber_base_dir / "data" / "cyber_nodes.json"

    if not cyber_nodes_path.exists():
        raise FileNotFoundError(f"Cyber nodes file not found at {cyber_nodes_path}")

    with cyber_nodes_path.open("r", encoding="utf-8") as cyber_nodes_file:
        cyber_nodes = json.load(cyber_nodes_file)

    icicle_labels_cyber = [node["label"] for node in cyber_nodes]
    icicle_parents_cyber = [node["parent"] for node in cyber_nodes]
    icicle_values_cyber = [node["value"] for node in cyber_nodes]
    icicle_hover_cyber = [node["hover"] for node in cyber_nodes]

    icicle_fig_cyber = go.Figure(
        go.Icicle(
            labels=icicle_labels_cyber,
            parents=icicle_parents_cyber,
            values=icicle_values_cyber,
            branchvalues="total",
            customdata=icicle_hover_cyber,
            hovertemplate="<b>%{label}</b><br>%{customdata}<extra></extra>",
            text=[
                "<br>".join(textwrap.wrap(label, 13, break_long_words=False))
                for label in icicle_labels_cyber
            ],
            texttemplate=[
                "%{text}<br>%{value:,.5~r}" + ("<br>%{percentParent}" if parent else "")
                for parent in icicle_parents_cyber
            ],
            tiling={"orientation": "v"},
        )
    )

    icicle_fig_cyber.update_layout(
        title="Cybersecurity icicle: 2025 scale (USD billions, directional)",
        margin=dict(t=90, l=30, r=30, b=30),
        uniformtext=dict(minsize=9, mode="hide"),
        height=800,
    )

    icicle_fig_cyber.update_traces(
        root_color="lightgrey",
        tiling=dict(orientation="v"),
        maxdepth=4,
    )

    icicle_fig_cyber
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    How to read the icicle:
    - Every "Other" box is calculated: the segment minus the companies shown.
    - Company boxes use reported revenue where it exists. Fiscal years differ: Palo Alto Networks and Zscaler end in July 2025; CrowdStrike, SentinelOne, Okta and SailPoint end in January 2026.
    - Companies with reported revenue are counted once. Microsoft and a few other illustrative ones appear in several segments. Palo Alto Networks sits under network, and Splunk is inside Cisco, although both sell across several segments.
    - Boxes marked 2024 illustrative are old rough allocations for companies that do not disclose the figure (Microsoft, IBM, Broadcom, telcos, Big 4). Microsoft last gave a security total in 2023 (over \$20B). Treat these as guesses.
    - ServiceNow now shows only its security and risk products (over \$1B in annual contract value), and Akamai only its security revenue. The 2024 version used much larger figures for both.
    - OT and SASE sit inside network/perimeter; SIEM, SOAR and XDR sit inside security operations; managed services includes MSSP and MDR.
    """
    )
    return


@app.cell
def _(mo):
    mo.md(
        r"""
    Sources:
    - Gartner, [Forecasts Worldwide End-User Spending on Information Security](https://www.gartner.com/en/newsroom/press-releases/2025-07-29-gartner-forecasts-worldwide-end-user-spending-on-information-security-to-total-213-billion-us-dollars-in-2025), 29 Jul 2025
    - Fortune Business Insights, [Cyber Security Market](https://fortunebusinessinsights.com/press-release/cyber-security-market-9280), 2025 base year, accessed Jan 2027
    - Grand View Research, [Cyber Security Market](https://www.grandviewresearch.com/industry-analysis/cyber-security-market), 2025 base year, accessed Jan 2027
    - MarketsandMarkets, [Cybersecurity Market](https://marketsandmarkets.com/Market-Reports/cyber-security-market-505.html), 2025
    - Dell'Oro Group, [Application Security and Delivery Up 15 Percent in 2025](https://www.delloro.com/newsroom/ai-accelerates-api-sprawl-application-security-and-delivery-up-15-percent-in-2025/), 2026
    - MarketsandMarkets, [Operational Technology Security Market](https://www.marketsandmarkets.com/Market-Reports/operative-technology-ot-security-market-18524133.html), 2025
    - Fortune Business Insights, [Endpoint Security Market](https://www.fortunebusinessinsights.com/endpoint-security-market-100614), 2025 base year, accessed Jan 2027
    - Grand View Research, [Cloud Security Market](https://www.grandviewresearch.com/industry-analysis/cloud-security-market), 2025 base year, accessed Jan 2027
    - MarketsandMarkets, [Identity and Access Management Market](https://www.marketsandmarkets.com/ResearchInsight/identity-access-management-iam-market.asp), 2025
    - Grand View Research, [Application Security Market](https://www.grandviewresearch.com/industry-analysis/application-security-market), 2025 base year, accessed Jan 2027
    - MarketsandMarkets, [Managed Security Services Market](https://marketsandmarkets.com/Market-Reports/managed-security-services-market-5918403.html), 2025
    - MarketsandMarkets, [Enterprise GRC Market](https://www.marketsandmarkets.com/ResearchInsight/enterprise-governance-risk-compliance-market.asp), 2025
    - Verified Market Research, Security Analytics and SIEM Platforms Market, 2025 base year, accessed Jan 2027 (seen in search results only)
    - TechCrunch, [Google completes \$32B acquisition of Wiz](https://techcrunch.com/2026/03/11/google-completes-32b-acquisition-of-wiz), 11 Mar 2026
    - Palo Alto Networks, [Completes Acquisition of CyberArk](https://paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-cyberark-to-secure-the-ai-era), Feb 2026
    - Company results: [Palo Alto Networks](https://www.paloaltonetworks.com/company/press/2025/palo-alto-networks-reports-fiscal-fourth-quarter-and-fiscal-year-2025-financial-results), [Fortinet](https://www.barchart.com/story/news/57297/fortinet-reports-strong-fourth-quarter-and-full-year-2025-financial-results), [Check Point](https://www.checkpoint.com/press-releases/check-point-software-reports-fourth-quarter-and-2025-full-year-results/), [CrowdStrike](https://www.barchart.com/story/news/544572/crowdstrike-reports-fourth-quarter-and-fiscal-year-2026-financial-results), [SentinelOne](https://www.barchart.com/story/news/722807/sentinelone-announces-fourth-quarter-and-fiscal-year-2026-financial-results), [Zscaler](https://ir.zscaler.com/node/15186), [Okta](https://www.okta.com/newsroom/press-releases/okta-announces-fourth-quarter-fiscal-year-2026-financial-results/), [CyberArk](https://www.businesswire.com/news/home/20260204139598/en/CyberArk-Announces-Record-Fourth-Quarter-and-Full-Year-2025-Results), [SailPoint](https://investor.sailpoint.com/news-releases/news-release-details/sailpoint-announces-fiscal-fourth-quarter-and-full-year-2026), [Akamai](https://www.barchart.com/story/news/313933/akamai-reports-fourth-quarter-2025-and-full-year-2025-financial-results), [Cloudflare](https://www.cloudflare.com/press/press-releases/2026/cloudflare-announces-fourth-quarter-and-fiscal-year-2025-financial-results/), [Cisco](https://investor.cisco.com/news/news-details/2025/CISCO-REPORTS-FOURTH-QUARTER-AND-FISCAL-YEAR-2025-EARNINGS/default.aspx), [ServiceNow Q3 2025 call](https://www.fool.com/earnings/call-transcripts/2025/10/30/servicenow-now-q3-2025-earnings-call-transcript/), Aug 2025 to Mar 2026
    """
    )
    return


if __name__ == "__main__":
    app.run()
