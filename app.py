import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Performance and Resilience Design",
    page_icon=":chart_with_upwards_trend:",
    layout="wide",
    initial_sidebar_state="expanded",
)

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700;800&family=JetBrains+Mono:wght@500&display=swap');

:root {
  --bg-top: #f1efe7;
  --bg-bot: #dce8f5;
  --ink: #11253a;
  --muted: #4d647a;
  --panel: #eaf2fa;
  --panel-2: #dbe9f6;
  --line: #b7ccdd;
  --teal: #0e8b82;
  --blue: #1f62a9;
  --amber: #d18823;
  --green: #2e8b4d;
  --red: #b53a3a;
}

html, body, [class*="css"] {
  font-family: 'Manrope', sans-serif;
  color: var(--ink);
}

.stApp, [data-testid="stAppViewContainer"] {
  background:
    radial-gradient(1200px 600px at 90% -15%, #c5ddef 0%, transparent 55%),
    linear-gradient(155deg, var(--bg-top) 0%, var(--bg-bot) 100%);
}

[data-testid="stMainBlockContainer"], .main .block-container {
  max-width: 1360px;
  padding: 1.25rem 1.5rem 2rem;
}

#MainMenu, header, footer {
  visibility: hidden;
}

section[data-testid="stSidebar"] > div:first-child {
  background: linear-gradient(180deg, #d9e8f4 0%, #cde0f1 100%);
  border-right: 1px solid #a6c2d7;
}

/* Keep filters static while the main page scrolls */
@media (min-width: 769px) {
  section[data-testid="stSidebar"] {
    position: sticky;
    top: 0;
    height: 100vh;
  }

  section[data-testid="stSidebar"] > div:first-child {
    height: 100vh;
    overflow-y: auto;
  }

  [data-testid="stMain"] {
    overflow-y: auto;
  }
}

section[data-testid="stSidebar"] .stMarkdown,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
  color: var(--ink) !important;
}

.hero {
  background: linear-gradient(120deg, #1c5074 0%, #0e8b82 100%);
  border-radius: 18px;
  padding: 1.15rem 1.25rem;
  margin-bottom: 1rem;
  box-shadow: 0 10px 26px rgba(16, 37, 58, 0.2);
}

.hero-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
}

.hero h1 {
  margin: 0;
  color: #f6fbff;
  font-size: 1.45rem;
  font-weight: 800;
}

.hero p {
  margin: 0.25rem 0 0;
  color: rgba(246, 251, 255, 0.92);
  font-size: 0.88rem;
}

.badge {
  background: rgba(255, 255, 255, 0.22);
  color: #f6fbff;
  border-radius: 999px;
  padding: 0.28rem 0.72rem;
  font-size: 0.72rem;
  font-weight: 800;
  letter-spacing: 0.03em;
  white-space: nowrap;
}

.kpi-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 0.7rem;
  margin: 0 0 1rem;
}

.kpi {
  background: var(--panel);
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: 0.78rem 0.9rem;
  box-shadow: 0 4px 14px rgba(16, 37, 58, 0.08);
}

.kpi .label {
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--muted);
  font-size: 0.66rem;
  font-weight: 700;
}

.kpi .value {
  color: var(--ink);
  font-size: 1.35rem;
  font-weight: 800;
  margin: 0.1rem 0;
}

.kpi .note {
  font-size: 0.76rem;
  font-weight: 600;
  color: var(--blue);
}

.panel {
  background: var(--panel);
  border: 1px solid var(--line);
  border-radius: 15px;
  padding: 0.82rem;
  box-shadow: 0 6px 16px rgba(16, 37, 58, 0.08);
}

.section-tag {
  color: var(--muted);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  font-size: 0.67rem;
  font-weight: 700;
  margin: 0 0 0.45rem;
}

.analysis {
  margin-top: 0.72rem;
  border-radius: 12px;
  padding: 0.74rem 0.85rem;
  color: var(--ink);
  font-size: 0.84rem;
  line-height: 1.55;
}

.analysis strong {
  display: block;
  margin-bottom: 0.3rem;
}

.analysis.good { background: #d7efdd; border-left: 4px solid var(--green); }
.analysis.warn { background: #f5e7ce; border-left: 4px solid var(--amber); }
.analysis.info { background: #d8e8f6; border-left: 4px solid var(--blue); }

.tile {
  background: var(--panel);
  border: 1px solid var(--line);
  border-radius: 13px;
  padding: 0.8rem;
  color: var(--ink);
  font-size: 0.84rem;
  line-height: 1.56;
}

.tile strong {
  display: block;
  margin-bottom: 0.32rem;
}

.tile.a { border-left: 4px solid var(--blue); }
.tile.b { border-left: 4px solid var(--green); }
.tile.c { border-left: 4px solid var(--amber); }

.side-card {
  background: #e7f1fb;
  border: 1px solid #b8cee0;
  border-radius: 12px;
  padding: 0.68rem;
  margin-top: 0.62rem;
}

.side-row {
  display: flex;
  justify-content: space-between;
  border-bottom: 1px dashed #bfd2e2;
  font-size: 0.8rem;
  padding: 0.24rem 0;
}

.side-row:last-child {
  border-bottom: 0;
}

.side-val {
  font-family: 'JetBrains Mono', monospace;
  color: var(--ink);
}

.sla-pill {
  display: inline-block;
  margin-top: 0.55rem;
  border-radius: 999px;
  padding: 0.25rem 0.65rem;
  font-size: 0.74rem;
  font-weight: 800;
}

.sla-pass { background: #d7efdd; color: #14552a; }
.sla-fail { background: #f5d8d8; color: #7f1717; }

.footer {
  margin-top: 1rem;
  border-top: 1px solid var(--line);
  padding-top: 0.7rem;
  text-align: center;
  color: var(--muted);
  font-size: 0.74rem;
}

@media (max-width: 1024px) {
  .kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}

@media (max-width: 680px) {
  .kpi-grid { grid-template-columns: 1fr; }
  .hero-row { flex-direction: column; align-items: flex-start; }
}
</style>
"""

st.markdown(CSS, unsafe_allow_html=True)

CONFIGS = {
    "Single Region": {
        "descriptions": [
            "Single instance with no failover",
            "Active-passive failover in one AZ",
            "Active-active in one AZ",
            "Multi-AZ with auto-scaling",
            "Multi-AZ plus cross-region replication",
        ],
        "uptime": [99.0, 99.5, 99.9, 99.95, 99.99],
        "cost": [5000, 9000, 15000, 23000, 42000],
        "color": "#1f62a9",
        "fill": "rgba(31,98,169,0.14)",
    },
    "Multi-Region": {
        "descriptions": [
            "Single region HA cluster",
            "Two regions active-passive",
            "Two regions active-active",
            "Three regions full mesh",
            "Global edge with CDN tier",
        ],
        "uptime": [99.5, 99.9, 99.95, 99.99, 99.999],
        "cost": [10000, 18000, 28000, 45000, 80000],
        "color": "#0e8b82",
        "fill": "rgba(14,139,130,0.14)",
    },
}

LEVELS = ["Level 1", "Level 2", "Level 3", "Level 4", "Level 5"]


def annual_downtime(uptime_pct: float) -> float:
    return (1 - uptime_pct / 100) * 8760


def fmt_downtime(hours: float) -> str:
    return f"{hours:.2f} hrs" if hours >= 1 else f"{hours * 60:.1f} min"


with st.sidebar:
    st.markdown("### Simulator Controls")
    st.caption("Adjust redundancy and compare resilience trade-offs")

    region_mode = st.radio("Deployment Mode", ["Single Region", "Multi-Region"], index=0)
    level = st.slider("Redundancy Level", 1, 5, 4)

    cfg_s = CONFIGS[region_mode]
    idx_s = level - 1
    uptime_s = cfg_s["uptime"][idx_s]
    cost_s = cfg_s["cost"][idx_s]

    pill_cols = st.columns(5)
    for i, col in enumerate(pill_cols):
        active = i == idx_s
        bg = "#f2ca77" if active else "#c6d9e9"
        fg = "#173248" if active else "#35536a"
        col.markdown(
            f"<div style='text-align:center;border-radius:8px;padding:.23rem 0;background:{bg};"
            f"color:{fg};font-size:.71rem;font-weight:800;'>L{i+1}</div>",
            unsafe_allow_html=True,
        )

    st.markdown(
        f"""
        <div class="side-card">
          <div style="font-size:.82rem;font-weight:700;margin-bottom:.28rem;">{cfg_s['descriptions'][idx_s]}</div>
          <div class="side-row"><span>Uptime</span><span class="side-val">{uptime_s}%</span></div>
          <div class="side-row"><span>Monthly Cost</span><span class="side-val">${cost_s:,}</span></div>
          <div class="side-row"><span>Annual Downtime</span><span class="side-val">{fmt_downtime(annual_downtime(uptime_s))}</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if uptime_s >= 99.9:
        st.markdown("<span class='sla-pill sla-pass'>SLA target met</span>", unsafe_allow_html=True)
    else:
        st.markdown("<span class='sla-pill sla-fail'>Below 99.9% SLA</span>", unsafe_allow_html=True)

cfg = CONFIGS[region_mode]
idx = level - 1
selected_uptime = cfg["uptime"][idx]
selected_cost = cfg["cost"][idx]
selected_dt = annual_downtime(selected_uptime)
sla_met = selected_uptime >= 99.9
ref_mode = "Multi-Region" if region_mode == "Single Region" else "Single Region"
ref_cfg = CONFIGS[ref_mode]

st.markdown(
    """
    <div class="hero">
      <div class="hero-row">
        <div>
          <h1>Performance and Resilience Design Studio</h1>
          <p>Real-time simulator for uptime, redundancy, and cloud cost trade-offs.</p>
        </div>
        <div class="badge">PANEL 6 | WEEK 10</div>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

uptime_delta = selected_uptime - cfg["uptime"][0]
cost_delta = selected_cost - cfg["cost"][0]

st.markdown(
    f"""
    <div class="kpi-grid">
      <div class="kpi">
        <div class="label">Redundancy Level</div>
        <div class="value">Level {level}</div>
        <div class="note">{region_mode}</div>
      </div>
      <div class="kpi">
        <div class="label">Uptime</div>
        <div class="value">{selected_uptime}%</div>
        <div class="note">+{uptime_delta:.2f}% vs Level 1</div>
      </div>
      <div class="kpi">
        <div class="label">Monthly Cost</div>
        <div class="value">${selected_cost:,}</div>
        <div class="note">+${cost_delta:,} vs Level 1</div>
      </div>
      <div class="kpi">
        <div class="label">Annual Downtime</div>
        <div class="value">{fmt_downtime(selected_dt)}</div>
        <div class="note" style="color:{'#2e8b4d' if sla_met else '#b53a3a'};">{'SLA met' if sla_met else 'SLA risk'}</div>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

left, right = st.columns([3, 2], gap="medium")

with left:
    st.markdown("<div class='panel'><div class='section-tag'>Uptime vs Monthly Cost</div>", unsafe_allow_html=True)

    fig = go.Figure()

    fill_x = cfg["cost"] + cfg["cost"][::-1]
    fill_y = cfg["uptime"] + [min(cfg["uptime"])] * len(cfg["uptime"])
    fig.add_trace(
        go.Scatter(
            x=fill_x,
            y=fill_y,
            fill="toself",
            fillcolor=cfg["fill"],
            line=dict(color="rgba(0,0,0,0)"),
            hoverinfo="skip",
            showlegend=False,
        )
    )

    fig.add_trace(
        go.Scatter(
            x=ref_cfg["cost"],
            y=ref_cfg["uptime"],
            mode="lines+markers",
            name=ref_mode,
            line=dict(color="#6f889e", width=2, dash="dot"),
            marker=dict(size=7, color="#6f889e"),
            opacity=0.72,
            text=LEVELS,
            hovertemplate="<b>%{text}</b><br>$%{x:,.0f}/mo | %{y}%<extra>" + ref_mode + "</extra>",
        )
    )

    marker_colors = ["#d18823" if i == idx else cfg["color"] for i in range(5)]
    marker_sizes = [14 if i == idx else 9 for i in range(5)]

    fig.add_trace(
        go.Scatter(
            x=cfg["cost"],
            y=cfg["uptime"],
            mode="lines+markers",
            name=region_mode,
            line=dict(color=cfg["color"], width=3),
            marker=dict(size=marker_sizes, color=marker_colors, line=dict(color="#edf5fb", width=2)),
            text=LEVELS,
            hovertemplate="<b>%{text}</b><br>$%{x:,.0f}/mo | %{y}%<extra>" + region_mode + "</extra>",
        )
    )

    fig.add_trace(
        go.Scatter(
            x=[cfg["cost"][3]],
            y=[cfg["uptime"][3]],
            mode="markers+text",
            name="Optimal (L4)",
            marker=dict(size=19, symbol="star", color="#2e8b4d", line=dict(color="#edf5fb", width=2)),
            text=["Optimal"],
            textposition="middle right",
            textfont=dict(size=11, color="#1f5d35"),
        )
    )

    fig.add_hline(
        y=99.9,
        line_dash="dash",
        line_color="#2e8b4d",
        line_width=1.4,
        annotation_text="99.9% SLA floor",
        annotation_position="bottom right",
        annotation_font=dict(color="#204a2f", size=11),
    )

    fig.update_layout(
        height=410,
        paper_bgcolor="#eaf2fa",
        plot_bgcolor="#edf5fb",
        font=dict(color="#11253a"),
        margin=dict(l=58, r=18, t=12, b=68),
        legend=dict(
            orientation="h",
            y=-0.22,
            x=0,
            bgcolor="#ddebf7",
            bordercolor="#b7ccdd",
            borderwidth=1,
            font=dict(color="#11253a"),
        ),
        xaxis=dict(
          title=dict(text="Monthly Cost (USD)", font=dict(color="#11253a")),
            tickformat="$,.0f",
            gridcolor="#c8ddef",
            linecolor="#9bb7cd",
            tickfont=dict(color="#11253a"),
            zeroline=False,
        ),
        yaxis=dict(
          title=dict(text="Uptime (%)", font=dict(color="#11253a")),
            range=[98.75, 100.06],
            gridcolor="#c8ddef",
            linecolor="#9bb7cd",
            tickfont=dict(color="#11253a"),
            zeroline=False,
        ),
    )

    st.plotly_chart(fig, width="stretch")
    st.markdown("</div>", unsafe_allow_html=True)

with right:
    st.markdown("<div class='panel'><div class='section-tag'>Redundancy Profile</div>", unsafe_allow_html=True)

    rows_html = ""
    for i in range(5):
        is_opt = i == 3
        is_sel = i == idx and not is_opt
        bg = "#d7efdd" if is_opt else ("#f5e7ce" if is_sel else "#edf5fb")
        fw = "700" if is_opt or is_sel else "500"
        tag = "*" if is_opt else ("<" if is_sel else "")
        rows_html += (
            f"<tr style='background:{bg};'>"
            f"<td style='padding:.42rem .5rem;font-weight:{fw};'>L{i+1}{tag}</td>"
            f"<td style='padding:.42rem .5rem;'>{cfg['descriptions'][i]}</td>"
            f"<td style='padding:.42rem .5rem;font-weight:{fw};'>{cfg['uptime'][i]}%</td>"
            f"<td style='padding:.42rem .5rem;font-weight:{fw};'>${cfg['cost'][i]:,}</td>"
            f"<td style='padding:.42rem .5rem;'>{fmt_downtime(annual_downtime(cfg['uptime'][i]))}</td>"
            "</tr>"
        )

    st.markdown(
        f"""
        <div style="border:1px solid #b7ccdd;border-radius:12px;overflow:hidden;background:#edf5fb;">
          <table style="width:100%;border-collapse:collapse;font-size:.8rem;color:#11253a;">
            <thead>
              <tr style="background:#dbe9f6;">
                <th style="text-align:left;padding:.42rem .5rem;">Lvl</th>
                <th style="text-align:left;padding:.42rem .5rem;">Architecture</th>
                <th style="text-align:left;padding:.42rem .5rem;">Uptime</th>
                <th style="text-align:left;padding:.42rem .5rem;">Cost/mo</th>
                <th style="text-align:left;padding:.42rem .5rem;">Down/yr</th>
              </tr>
            </thead>
            <tbody>{rows_html}</tbody>
          </table>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if idx == 3:
        st.markdown(
            f"""
            <div class="analysis good">
              <strong>Optimal configuration selected</strong>
              Level 4 balances reliability and spend.<br>
              Uptime: <b>{selected_uptime}%</b> | Cost: <b>${selected_cost:,}/mo</b>
            </div>
            """,
            unsafe_allow_html=True,
        )
    elif idx < 3:
        up_gain = cfg["uptime"][3] - selected_uptime
        cost_up = cfg["cost"][3] - selected_cost
        st.markdown(
            f"""
            <div class="analysis warn">
              <strong>Below optimal resilience</strong>
              Move to Level 4 for +{up_gain:.2f}% uptime at +${cost_up:,}/mo.
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        premium = selected_cost - cfg["cost"][3]
        gain = selected_uptime - cfg["uptime"][3]
        st.markdown(
            f"""
            <div class="analysis info">
              <strong>Diminishing returns above Level 4</strong>
              Additional spend +${premium:,}/mo for only +{gain:.3f}% uptime.
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<div class='panel' style='margin-top:.9rem;'><div class='section-tag'>Marginal Cost vs Marginal Uptime</div>", unsafe_allow_html=True)

costs = cfg["cost"]
uptimes = cfg["uptime"]
delta_cost = [0] + [(costs[i] - costs[i - 1]) / 1000 for i in range(1, 5)]
delta_uptime = [0] + [uptimes[i] - uptimes[i - 1] for i in range(1, 5)]

marginal = go.Figure()
marginal.add_trace(
    go.Bar(
        x=LEVELS,
        y=delta_cost,
        name="Extra Cost ($K/mo)",
        marker_color=["#2e8b4d" if i == 3 else ("#d18823" if i == idx else "#6da6d8") for i in range(5)],
    )
)
marginal.add_trace(
    go.Scatter(
        x=LEVELS,
        y=delta_uptime,
        name="Extra Uptime (%)",
        mode="lines+markers",
        line=dict(color="#1f62a9", width=2.4),
        marker=dict(size=8, color="#edf5fb", line=dict(color="#1f62a9", width=2)),
        yaxis="y2",
    )
)

marginal.update_layout(
    height=300,
    paper_bgcolor="#eaf2fa",
    plot_bgcolor="#edf5fb",
    font=dict(color="#11253a"),
    margin=dict(l=58, r=64, t=8, b=56),
    legend=dict(
        orientation="h",
        y=-0.24,
        x=0,
        bgcolor="#ddebf7",
        bordercolor="#b7ccdd",
        borderwidth=1,
        font=dict(color="#11253a"),
    ),
    xaxis=dict(gridcolor="#c8ddef", linecolor="#9bb7cd", tickfont=dict(color="#11253a")),
    yaxis=dict(
      title=dict(text="Extra Cost ($K/mo)", font=dict(color="#11253a")),
        gridcolor="#c8ddef",
        linecolor="#9bb7cd",
        tickfont=dict(color="#11253a"),
        zeroline=False,
    ),
    yaxis2=dict(
      title=dict(text="Extra Uptime (%)", font=dict(color="#11253a")),
        overlaying="y",
        side="right",
        tickfont=dict(color="#11253a"),
        zeroline=False,
    ),
)

st.plotly_chart(marginal, width="stretch")
st.markdown("</div>", unsafe_allow_html=True)

a, b, c = st.columns(3, gap="medium")
with a:
    st.markdown(
        """
        <div class="tile a">
          <strong>Cost growth is nonlinear</strong>
          Each redundancy step increases spend faster than availability gains.
        </div>
        """,
        unsafe_allow_html=True,
    )
with b:
    st.markdown(
        f"""
        <div class="tile b">
          <strong>Level 4 is the best balance</strong>
          It clears the SLA while keeping cost practical at ${cfg['cost'][3]:,}/month.
        </div>
        """,
        unsafe_allow_html=True,
    )
with c:
    premium_ratio = CONFIGS["Multi-Region"]["cost"][3] / CONFIGS["Single Region"]["cost"][3]
    st.markdown(
        f"""
        <div class="tile c">
          <strong>Multi-region premium is material</strong>
          At Level 4, multi-region is about {premium_ratio:.1f}x single-region cost.
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <div class="footer">
      Performance and Resilience Design | Cloud Management Capstone | Ghazanfar Ali | Week 10
    </div>
    """,
    unsafe_allow_html=True,
)
