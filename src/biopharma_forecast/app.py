"""Streamlit app for the respiratory medication demand-risk MVP."""

from __future__ import annotations

import json
from html import escape

import streamlit as st

from .constants import DEFAULT_LOCAL_DATA_DIR
from .data_catalog import default_blueprint
from .data_loaders import DataLoadError, load_dataset, load_uploaded_dataset
from .models import DriverContribution, ForecastRecord, ScenarioConfig, ShortageWatchItem
from .ops_planner import build_operational_plan, operational_briefing, operational_plan_to_csv
from .pipeline import build_forecast_package, state_history, top_hotspots


APP_STYLES = """
<style>
    .intro-note {
        background: linear-gradient(135deg, #fff7ed 0%, #ecfeff 100%);
        border: 1px solid rgba(180, 83, 9, 0.18);
        border-radius: 18px;
        padding: 1rem 1.1rem;
        margin-bottom: 1rem;
    }
    .hotspot-row {
        border: 1px solid rgba(15, 23, 42, 0.08);
        border-radius: 16px;
        padding: 0.8rem 0.9rem;
        margin-bottom: 0.75rem;
        background: rgba(255, 255, 255, 0.82);
    }
    .hotspot-head, .watch-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.75rem;
    }
    .hotspot-state {
        font-weight: 700;
        font-size: 1rem;
        color: #102a43;
    }
    .hotspot-score {
        font-weight: 700;
        color: #102a43;
    }
    .risk-pill {
        display: inline-block;
        padding: 0.18rem 0.55rem;
        border-radius: 999px;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.03em;
        text-transform: uppercase;
    }
    .bar-track {
        width: 100%;
        background: #e2e8f0;
        border-radius: 999px;
        height: 10px;
        margin: 0.65rem 0 0.4rem;
        overflow: hidden;
    }
    .bar-fill {
        height: 10px;
        border-radius: 999px;
    }
    .driver-line {
        color: #486581;
        font-size: 0.82rem;
    }
    .state-card {
        border: 1px solid rgba(15, 23, 42, 0.08);
        border-radius: 18px;
        padding: 1rem;
        background: linear-gradient(180deg, rgba(255,255,255,0.95), rgba(241,245,249,0.9));
        margin-bottom: 0.9rem;
    }
    .state-card h4 {
        margin: 0 0 0.35rem 0;
        color: #102a43;
    }
    .state-meta {
        display: flex;
        flex-wrap: wrap;
        gap: 0.6rem;
        margin-top: 0.7rem;
    }
    .state-meta span {
        background: rgba(226, 232, 240, 0.72);
        border-radius: 999px;
        padding: 0.24rem 0.6rem;
        color: #334e68;
        font-size: 0.8rem;
    }
    .driver-card {
        border: 1px solid rgba(15, 23, 42, 0.08);
        border-radius: 14px;
        padding: 0.7rem 0.8rem;
        margin-bottom: 0.55rem;
        background: rgba(255, 255, 255, 0.78);
    }
    .watchlist-item {
        border: 1px solid rgba(15, 23, 42, 0.08);
        border-radius: 14px;
        padding: 0.8rem 0.9rem;
        margin-bottom: 0.6rem;
        background: rgba(255, 255, 255, 0.82);
    }
    .watchlist-item strong {
        color: #102a43;
    }
    .watchlist-item small {
        display: block;
        color: #486581;
        margin-top: 0.35rem;
    }
    .ops-card {
        border: 1px solid rgba(15, 23, 42, 0.08);
        border-radius: 16px;
        padding: 0.9rem 1rem;
        margin-bottom: 0.75rem;
        background: linear-gradient(180deg, rgba(255,255,255,0.95), rgba(248,250,252,0.9));
    }
    .ops-card h4 {
        margin: 0 0 0.45rem 0;
        color: #102a43;
    }
    .ops-meta {
        display: flex;
        flex-wrap: wrap;
        gap: 0.55rem;
        margin: 0.4rem 0 0.6rem;
    }
    .ops-meta span {
        background: rgba(226, 232, 240, 0.72);
        border-radius: 999px;
        padding: 0.2rem 0.55rem;
        color: #334e68;
        font-size: 0.78rem;
    }
    .ops-actions {
        margin: 0;
        padding-left: 1rem;
        color: #334e68;
    }
</style>
"""


def _band_color(band: str) -> str:
    return {
        "Critical": "#b42318",
        "High": "#dd6b20",
        "Elevated": "#b54708",
        "Watch": "#326b9d",
        "Stable": "#027a48",
    }.get(band, "#475467")


def _pill(band: str) -> str:
    color = _band_color(band)
    return (
        f'<span class="risk-pill" style="background:{color}18; color:{color};">'
        f"{escape(band)}</span>"
    )


def _render_hotspots(records: tuple[ForecastRecord, ...]) -> str:
    rows: list[str] = []
    for record in records:
        color = _band_color(record.risk_band)
        drivers = ", ".join(driver.label for driver in record.driver_contributions[:3])
        rows.append(
            """
            <div class="hotspot-row">
                <div class="hotspot-head">
                    <div>
                        <div class="hotspot-state">{state}</div>
                        <div class="driver-line">{region}</div>
                    </div>
                    <div>
                        {pill}
                        <span class="hotspot-score">{score}</span>
                    </div>
                </div>
                <div class="bar-track">
                    <div class="bar-fill" style="width:{width}%; background:{color};"></div>
                </div>
                <div class="driver-line">{drivers}</div>
            </div>
            """.format(
                state=escape(record.state_name),
                region=escape(record.region),
                pill=_pill(record.risk_band),
                score=f"{record.risk_score:.1f}",
                width=max(6, min(100, int(round(record.risk_score)))),
                color=color,
                drivers=escape(drivers),
            )
        )
    return "".join(rows)


def _render_state_card(record: ForecastRecord) -> str:
    return """
    <div class="state-card">
        <h4>{state} {pill}</h4>
        <div>{rationale}</div>
        <div class="state-meta">
            <span>Risk score: {score:.1f}</span>
            <span>AQI: {aqi:.0f}</span>
            <span>PM2.5: {pm25:.1f}</span>
            <span>Temp anomaly: {temp:+.1f}F</span>
            <span>Humidity: {humidity:.0f}%</span>
            <span>Shortage watch items: {shortage_count}</span>
        </div>
    </div>
    """.format(
        state=escape(record.state_name),
        pill=_pill(record.risk_band),
        rationale=escape(record.rationale),
        score=record.risk_score,
        aqi=record.current_aqi,
        pm25=record.current_pm25,
        temp=record.temperature_anomaly_f,
        humidity=record.humidity_pct,
        shortage_count=record.active_shortage_count,
    )


def _render_driver_cards(drivers: tuple[DriverContribution, ...]) -> str:
    max_points = max((driver.weighted_points for driver in drivers), default=1.0)
    parts: list[str] = []
    for driver in drivers:
        color = "#0f766e" if driver.weighted_points < 8 else "#b45309"
        width = max(8, min(100, int((driver.weighted_points / max_points) * 100)))
        parts.append(
            """
            <div class="driver-card">
                <div class="watch-row">
                    <strong>{label}</strong>
                    <span>{points:.1f} pts</span>
                </div>
                <div class="bar-track">
                    <div class="bar-fill" style="width:{width}%; background:{color};"></div>
                </div>
                <div class="driver-line">Raw input: {raw:.1f}</div>
            </div>
            """.format(
                label=escape(driver.label),
                points=driver.weighted_points,
                width=width,
                color=color,
                raw=driver.raw_value,
            )
        )
    return "".join(parts)


def _render_watchlist(items: tuple[ShortageWatchItem, ...]) -> str:
    if not items:
        return (
            '<div class="watchlist-item"><strong>No shortage overlay loaded.</strong>'
            "<small>Add shortage_watch.csv to show product urgency context.</small></div>"
        )

    parts: list[str] = []
    for item in items:
        parts.append(
            """
            <div class="watchlist-item">
                <div class="watch-row">
                    <strong>{product}</strong>
                    <span>{status}</span>
                </div>
                <small>{notes}</small>
            </div>
            """.format(
                product=escape(item.product_label),
                status=escape(item.status),
                notes=escape(item.notes),
            )
        )
    return "".join(parts)


def _render_trend_svg(records: tuple[ForecastRecord, ...]) -> str:
    if not records:
        return "<p>No trend data available for the selected state.</p>"

    width = 900
    height = 240
    padding_x = 32
    padding_y = 24
    usable_width = width - (padding_x * 2)
    usable_height = height - (padding_y * 2)
    values = [record.risk_score for record in records]
    min_value = min(values)
    max_value = max(values)
    span = max(max_value - min_value, 1.0)

    points: list[str] = []
    labels: list[str] = []
    for index, record in enumerate(records):
        x = padding_x + (usable_width * index / max(1, len(records) - 1))
        y = padding_y + usable_height - (((record.risk_score - min_value) / span) * usable_height)
        points.append(f"{x:.1f},{y:.1f}")
        if index in {0, len(records) // 2, len(records) - 1}:
            labels.append(
                '<text x="{x:.1f}" y="{y:.1f}" font-size="10" fill="#486581" text-anchor="middle">{label}</text>'.format(
                    x=x,
                    y=height - 6,
                    label=record.forecast_for_week_end.strftime("%m-%d"),
                )
            )

    grid_lines = []
    for marker in (25, 50, 75):
        y = padding_y + usable_height - (((marker - min_value) / span) * usable_height)
        grid_lines.append(
            '<line x1="{x1}" y1="{y:.1f}" x2="{x2}" y2="{y:.1f}" stroke="#d9e2ec" stroke-dasharray="4 4" />'.format(
                x1=padding_x,
                x2=width - padding_x,
                y=y,
            )
        )

    polyline = " ".join(points)
    return """
    <svg viewBox="0 0 {width} {height}" width="100%" height="{height}" role="img" aria-label="Risk trend">
        <rect x="0" y="0" width="{width}" height="{height}" rx="18" fill="#f8fafc" />
        {grid_lines}
        <polyline
            fill="none"
            stroke="#0f766e"
            stroke-width="4"
            points="{polyline}"
        />
        <circle cx="{end_x}" cy="{end_y}" r="5" fill="#0f766e" />
        {labels}
    </svg>
    """.format(
        width=width,
        height=height,
        grid_lines="".join(grid_lines),
        polyline=polyline,
        end_x=points[-1].split(",")[0],
        end_y=points[-1].split(",")[1],
        labels="".join(labels),
    )


def _render_ops_alerts(plan) -> str:
    cards: list[str] = []
    for alert in plan.alerts:
        actions = "".join(f"<li>{escape(action)}</li>" for action in alert.recommended_actions)
        cards.append(
            """
            <div class="ops-card">
                <h4>{rank}. {state} {pill}</h4>
                <div class="ops-meta">
                    <span>{risk:.1f} risk</span>
                    <span>{units} units</span>
                    <span>{share:.1f}% share</span>
                    <span>{cadence}</span>
                    <span>{urgency}</span>
                </div>
                <div class="driver-line">Primary drivers: {primary}, {secondary}</div>
                <div class="driver-line">Shortage exposure: {shortage}</div>
                <ul class="ops-actions">{actions}</ul>
            </div>
            """.format(
                rank=alert.rank,
                state=escape(alert.state_name),
                pill=_pill(alert.risk_band),
                risk=alert.risk_score,
                units=alert.allocation_units,
                share=alert.allocation_share_pct,
                cadence=escape(alert.monitoring_cadence),
                urgency=escape(alert.urgency),
                primary=escape(alert.primary_driver),
                secondary=escape(alert.secondary_driver),
                shortage=escape(alert.shortage_exposure),
                actions=actions,
            )
        )
    return "".join(cards)


def _uploaded_text(uploaded_file) -> str:
    return uploaded_file.getvalue().decode("utf-8")


def main() -> None:
    """Runs the Streamlit application."""

    st.set_page_config(
        page_title="Respiratory Medication Risk Early Warning",
        page_icon=":stethoscope:",
        layout="wide",
    )
    st.markdown(APP_STYLES, unsafe_allow_html=True)

    blueprint = default_blueprint()

    with st.sidebar:
        st.title("Demo Controls")
        data_mode = st.selectbox("Data mode", ("auto", "demo", "local", "upload"), index=0)
        uploaded_profiles = None
        uploaded_signals = None
        uploaded_shortage = None
        if data_mode == "upload":
            st.caption("Upload the same CSV contract used by the local bundle.")
            uploaded_profiles = st.file_uploader(
                "state_profiles.csv",
                type="csv",
                accept_multiple_files=False,
            )
            uploaded_signals = st.file_uploader(
                "weekly_signals.csv",
                type="csv",
                accept_multiple_files=False,
            )
            uploaded_shortage = st.file_uploader(
                "shortage_watch.csv (optional)",
                type="csv",
                accept_multiple_files=False,
            )
        respiratory_multiplier = st.slider("Respiratory surge", 80, 150, 100, 5) / 100.0
        weather_multiplier = st.slider("Weather stress", 80, 150, 100, 5) / 100.0
        air_quality_multiplier = st.slider("Air-quality stress", 80, 180, 100, 5) / 100.0
        shortage_multiplier = st.slider("Shortage urgency", 80, 180, 100, 5) / 100.0
        st.divider()
        st.subheader("Planner Mode")
        medication_focus = st.selectbox(
            "Managed product class",
            (
                "respiratory rescue meds",
                "asthma/COPD maintenance meds",
                "nebulizer solutions",
            ),
            index=0,
        )
        total_buffer_units = st.slider("Available buffer units", 2000, 50000, 12000, 1000)
        alert_threshold = st.slider("Action threshold", 35, 75, 45, 5)
        max_alert_states = st.slider("States in action pack", 3, 10, 6, 1)
        st.caption(f"Local CSV directory: `{DEFAULT_LOCAL_DATA_DIR}`")

    scenario = ScenarioConfig(
        respiratory_multiplier=respiratory_multiplier,
        weather_multiplier=weather_multiplier,
        air_quality_multiplier=air_quality_multiplier,
        shortage_multiplier=shortage_multiplier,
    )

    try:
        if data_mode == "upload":
            if uploaded_profiles is None or uploaded_signals is None:
                st.warning("Upload `state_profiles.csv` and `weekly_signals.csv` to run the forecast.")
                st.stop()
            dataset = load_uploaded_dataset(
                state_profiles_csv=_uploaded_text(uploaded_profiles),
                weekly_signals_csv=_uploaded_text(uploaded_signals),
                shortage_watch_csv=_uploaded_text(uploaded_shortage)
                if uploaded_shortage is not None
                else None,
            )
        else:
            dataset = load_dataset(mode=data_mode)
    except DataLoadError as exc:
        st.error(str(exc))
        st.stop()

    package = build_forecast_package(dataset, scenario=scenario)
    snapshot = package.latest_snapshot
    records = snapshot.records
    selected_default = records[0].state_code if records else ""
    state_options = {record.state_name: record.state_code for record in records}
    operational_plan = build_operational_plan(
        snapshot,
        threshold=float(alert_threshold),
        max_states=max_alert_states,
        total_buffer_units=total_buffer_units,
        medication_focus=medication_focus,
    )

    st.title("Localized Shortage Early Warning for Respiratory Meds")
    st.markdown(
        """
        <div class="intro-note">
            <strong>Forecast target:</strong> next-week respiratory medication demand risk by state.<br />
            <strong>MVP logic:</strong> combine respiratory activity, weather stress, air-quality stress,
            baseline utilization, and a shortage urgency overlay to rank likely hotspots before local teams
            feel the pressure.
        </div>
        """,
        unsafe_allow_html=True,
    )

    if snapshot.source_mode == "demo":
        st.info(
            "Demo mode is using synthetic sample data. Drop CSVs into `data/local/` "
            "to switch the same app over to local hackathon inputs."
        )
    elif snapshot.source_mode == "uploaded_csvs":
        st.success(
            "Upload mode is active. This run is using the CSV bundle provided through the browser, "
            "so the app can work online without server-side file edits."
        )
    elif snapshot.source_mode == "cdc_nrevss_nws_blend":
        st.success(
            "Live blend mode is using CDC respiratory activity plus the latest "
            "National Weather Service forecast. Air-quality values remain neutral "
            "placeholders until AQI is wired."
        )
    elif snapshot.source_mode == "cdc_nrevss_blend":
        st.info(
            "This local bundle has live CDC respiratory activity, but weather is still "
            "scaffolded. Rebuild the bundle to pick up the NWS weather overlay."
        )

    metric_cols = st.columns(4)
    top_record = records[0]
    high_risk_count = sum(record.risk_score >= 68.0 for record in records)
    critical_count = sum(record.risk_score >= 80.0 for record in records)
    metric_cols[0].metric("Top hotspot", top_record.state_name)
    metric_cols[1].metric("Top risk score", f"{top_record.risk_score:.1f}")
    metric_cols[2].metric("High-risk states", str(high_risk_count))
    metric_cols[3].metric("Critical states", str(critical_count))

    left_col, right_col = st.columns((1.25, 0.75))
    with left_col:
        st.subheader("Next-week hotspot ranking")
        st.markdown(_render_hotspots(top_hotspots(snapshot, limit=10)), unsafe_allow_html=True)

    with right_col:
        selected_state_name = st.selectbox(
            "Focus state",
            tuple(state_options.keys()),
            index=0 if selected_default else None,
        )
        selected_state_code = state_options[selected_state_name]
        selected_record = next(
            record for record in records if record.state_code == selected_state_code
        )
        st.subheader("State drilldown")
        st.markdown(_render_state_card(selected_record), unsafe_allow_html=True)
        st.markdown(_render_driver_cards(selected_record.driver_contributions), unsafe_allow_html=True)

    st.subheader("Forecast trend for the selected state")
    st.markdown(
        _render_trend_svg(state_history(package, selected_state_code)),
        unsafe_allow_html=True,
    )

    st.subheader("Planner workflow")
    planner_left, planner_right = st.columns((1.05, 0.95))
    with planner_left:
        st.markdown(
            "\n".join(
                [
                    f"- Product focus: `{operational_plan.medication_focus}`",
                    f"- Buffer inventory modeled: `{operational_plan.total_buffer_units}` units",
                    f"- Action threshold: `{operational_plan.threshold:.0f}+` risk score",
                    "- This turns the forecast into a dispatchable watchlist for planners or distributors.",
                ]
            )
        )
        download_cols = st.columns(2)
        with download_cols[0]:
            st.download_button(
                "Download action CSV",
                data=operational_plan_to_csv(operational_plan),
                file_name="respiratory_ops_watchlist.csv",
                mime="text/csv",
                use_container_width=True,
            )
        with download_cols[1]:
            st.download_button(
                "Download exec brief",
                data=operational_briefing(operational_plan),
                file_name="respiratory_ops_brief.txt",
                mime="text/plain",
                use_container_width=True,
            )
        with st.expander("API-style response preview"):
            st.code(
                json.dumps(
                    {
                        "forecast_for_week_end": operational_plan.forecast_for_week_end.isoformat(),
                        "medication_focus": operational_plan.medication_focus,
                        "alerts": [
                            {
                                "rank": alert.rank,
                                "state": alert.state_name,
                                "risk_band": alert.risk_band,
                                "risk_score": alert.risk_score,
                                "allocation_units": alert.allocation_units,
                                "actions": list(alert.recommended_actions),
                            }
                            for alert in operational_plan.alerts
                        ],
                    },
                    indent=2,
                ),
                language="json",
            )

    with planner_right:
        st.markdown(_render_ops_alerts(operational_plan), unsafe_allow_html=True)

    watch_col, notes_col = st.columns((0.95, 1.05))
    with watch_col:
        st.subheader("Respiratory shortage overlay")
        st.markdown(_render_watchlist(snapshot.shortage_watch), unsafe_allow_html=True)

    with notes_col:
        st.subheader("How to use the demo")
        st.markdown(
            "\n".join(
                [
                    f"- Scope stays locked to `{blueprint.geography}` and `{blueprint.cadence}`.",
                    "- The score is intentionally transparent so judges can follow the causal story.",
                    "- Use the sidebar multipliers to simulate smoke, heat, or respiratory wave scenarios.",
                    "- Treat the shortage watch as an urgency overlay, not the prediction target itself.",
                    "- Use `upload` mode when you want to run the app with a fresh CSV bundle in the browser.",
                ]
            )
        )
        with st.expander("Local CSV contract"):
            st.markdown(
                "\n".join(
                    [
                        "- `state_profiles.csv` for state metadata and baseline context.",
                        "- `weekly_signals.csv` for the state x week respiratory and environmental features.",
                        "- `shortage_watch.csv` for optional product urgency overlays.",
                        "- Use `python3 forecast_snapshot.py --seed-local-bundle data/local` to export a starter bundle.",
                        "- Use `python3 forecast_snapshot.py --build-cdc-bundle data/local` to rebuild the live operational dataset.",
                        "- In the hosted app, switch to `upload` mode to use those same files without touching the server.",
                    ]
                )
            )


if __name__ == "__main__":
    main()
