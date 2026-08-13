"""Operational planning helpers for turning the forecast into a usable product."""

from __future__ import annotations

import csv
import io
from dataclasses import dataclass

from .models import ForecastRecord, ForecastSnapshot


@dataclass(frozen=True)
class OperationalAlert:
    """One actionable state alert for planners and distributors."""

    rank: int
    state_code: str
    state_name: str
    risk_band: str
    risk_score: float
    urgency: str
    monitoring_cadence: str
    allocation_units: int
    allocation_share_pct: float
    primary_driver: str
    secondary_driver: str
    recommended_actions: tuple[str, ...]
    shortage_exposure: str


@dataclass(frozen=True)
class OperationalPlan:
    """Planner-facing action pack derived from a forecast snapshot."""

    generated_from_week_end: object
    forecast_for_week_end: object
    threshold: float
    total_buffer_units: int
    medication_focus: str
    alerts: tuple[OperationalAlert, ...]


def _urgency(record: ForecastRecord) -> str:
    if record.risk_band == "Critical":
        return "Immediate"
    if record.risk_band == "High":
        return "24-48 hours"
    if record.risk_band == "Elevated":
        return "This week"
    if record.risk_band == "Watch":
        return "Monitor closely"
    return "Routine"


def _monitoring_cadence(record: ForecastRecord) -> str:
    if record.risk_band == "Critical":
        return "Twice daily"
    if record.risk_band == "High":
        return "Daily"
    if record.risk_band == "Elevated":
        return "Every 48 hours"
    if record.risk_band == "Watch":
        return "Twice weekly"
    return "Weekly"


def _shortage_exposure(record: ForecastRecord) -> str:
    if not record.active_shortage_products:
        return "No active respiratory shortage overlay"
    return ", ".join(record.active_shortage_products[:2])


def _action_lines(record: ForecastRecord, medication_focus: str) -> tuple[str, ...]:
    actions: list[str] = []

    if record.risk_band == "Critical":
        actions.append(f"Move emergency buffer stock for {medication_focus} into {record.state_name} within 24 hours.")
        actions.append("Escalate distributor and health-system watchlists immediately.")
    elif record.risk_band == "High":
        actions.append(f"Pre-position additional {medication_focus} safety stock within 48 hours.")
        actions.append("Notify regional supply and customer success teams to watch refill acceleration.")
    elif record.risk_band == "Elevated":
        actions.append("Prepare a contingency transfer plan and pre-approve substitute SKUs.")
        actions.append("Increase planner review cadence for the next refresh cycle.")
    elif record.risk_band == "Watch":
        actions.append("Keep the state on the active watchlist and review on the next data refresh.")
    else:
        actions.append("No intervention needed beyond routine monitoring.")

    if record.respiratory_trend_index >= 3.0:
        actions.append("Respiratory activity is rising; monitor urgent-care and outpatient refill signals for confirmation.")

    if record.forecast_temperature_stress >= 45.0 or record.temperature_anomaly_f >= 8.0:
        actions.append("Weather stress is elevated; prioritize rescue therapy availability for heat- and humidity-sensitive patients.")

    if record.humidity_pct >= 65.0 or record.forecast_temperature_stress >= 50.0:
        actions.append("Brief field teams on likely asthma/COPD symptom burden increases tied to humid conditions.")

    if record.active_shortage_count > 0:
        actions.append("Protect shortage-exposed respiratory SKUs first when allocating limited buffer inventory.")

    deduped: list[str] = []
    seen: set[str] = set()
    for action in actions:
        if action not in seen:
            deduped.append(action)
            seen.add(action)
    return tuple(deduped[:4])


def _pick_records(
    snapshot: ForecastSnapshot,
    threshold: float,
    max_states: int,
) -> tuple[ForecastRecord, ...]:
    qualifying = [record for record in snapshot.records if record.risk_score >= threshold]
    if not qualifying:
        qualifying = list(snapshot.records[:max_states])
    return tuple(qualifying[:max_states])


def _allocation_weights(records: tuple[ForecastRecord, ...]) -> tuple[float, ...]:
    weights: list[float] = []
    for record in records:
        positive_trend = max(record.respiratory_trend_index, 0.0)
        weight = (
            max(record.risk_score, 20.0)
            * (1.0 + (record.baseline_rx_index / 140.0))
            * (1.0 + (positive_trend / 20.0))
        )
        weights.append(weight)
    return tuple(weights)


def _allocate_units(total_units: int, weights: tuple[float, ...]) -> tuple[int, ...]:
    if not weights:
        return tuple()

    weight_sum = sum(weights)
    if weight_sum <= 0:
        equal = total_units // len(weights)
        allocations = [equal for _ in weights]
        remainder = total_units - sum(allocations)
        for index in range(remainder):
            allocations[index % len(allocations)] += 1
        return tuple(allocations)

    exact = [(weight / weight_sum) * total_units for weight in weights]
    base = [int(value) for value in exact]
    remainder = total_units - sum(base)
    ranked_remainders = sorted(
        enumerate(exact),
        key=lambda item: item[1] - int(item[1]),
        reverse=True,
    )
    for index, _value in ranked_remainders[:remainder]:
        base[index] += 1
    return tuple(base)


def build_operational_plan(
    snapshot: ForecastSnapshot,
    *,
    threshold: float = 40.0,
    max_states: int = 6,
    total_buffer_units: int = 10000,
    medication_focus: str = "respiratory rescue meds",
) -> OperationalPlan:
    """Turns a forecast ranking into a planner-facing action pack."""

    selected_records = _pick_records(snapshot, threshold=threshold, max_states=max_states)
    weights = _allocation_weights(selected_records)
    allocations = _allocate_units(total_buffer_units, weights)

    alerts: list[OperationalAlert] = []
    for rank, (record, allocation_units) in enumerate(zip(selected_records, allocations), start=1):
        weight_sum = sum(weights) or 1.0
        share_pct = round((allocation_units / max(total_buffer_units, 1)) * 100.0, 1)
        primary_driver = record.driver_contributions[0].label if record.driver_contributions else "Risk score"
        secondary_driver = (
            record.driver_contributions[1].label
            if len(record.driver_contributions) > 1
            else "Population vulnerability"
        )
        alerts.append(
            OperationalAlert(
                rank=rank,
                state_code=record.state_code,
                state_name=record.state_name,
                risk_band=record.risk_band,
                risk_score=record.risk_score,
                urgency=_urgency(record),
                monitoring_cadence=_monitoring_cadence(record),
                allocation_units=allocation_units,
                allocation_share_pct=share_pct,
                primary_driver=primary_driver,
                secondary_driver=secondary_driver,
                recommended_actions=_action_lines(record, medication_focus),
                shortage_exposure=_shortage_exposure(record),
            )
        )

    return OperationalPlan(
        generated_from_week_end=snapshot.generated_from_week_end,
        forecast_for_week_end=snapshot.forecast_for_week_end,
        threshold=threshold,
        total_buffer_units=total_buffer_units,
        medication_focus=medication_focus,
        alerts=tuple(alerts),
    )


def operational_plan_to_csv(plan: OperationalPlan) -> str:
    """Serializes the planner watchlist to CSV."""

    buffer = io.StringIO()
    writer = csv.DictWriter(
        buffer,
        fieldnames=[
            "rank",
            "state_code",
            "state_name",
            "risk_band",
            "risk_score",
            "urgency",
            "monitoring_cadence",
            "allocation_units",
            "allocation_share_pct",
            "primary_driver",
            "secondary_driver",
            "shortage_exposure",
            "recommended_actions",
        ],
    )
    writer.writeheader()
    for alert in plan.alerts:
        writer.writerow(
            {
                "rank": alert.rank,
                "state_code": alert.state_code,
                "state_name": alert.state_name,
                "risk_band": alert.risk_band,
                "risk_score": alert.risk_score,
                "urgency": alert.urgency,
                "monitoring_cadence": alert.monitoring_cadence,
                "allocation_units": alert.allocation_units,
                "allocation_share_pct": alert.allocation_share_pct,
                "primary_driver": alert.primary_driver,
                "secondary_driver": alert.secondary_driver,
                "shortage_exposure": alert.shortage_exposure,
                "recommended_actions": " | ".join(alert.recommended_actions),
            }
        )
    return buffer.getvalue()


def operational_briefing(plan: OperationalPlan) -> str:
    """Builds a simple exec-brief text artifact for the demo."""

    lines = [
        "Respiratory Medication Early Warning Brief",
        f"Generated from week ending {plan.generated_from_week_end.isoformat()} "
        f"for forecast week ending {plan.forecast_for_week_end.isoformat()}",
        f"Medication focus: {plan.medication_focus}",
        f"Planning threshold: {plan.threshold:.1f}",
        f"Buffer units modeled: {plan.total_buffer_units}",
        "",
        "Recommended state watchlist:",
    ]
    for alert in plan.alerts:
        lines.append(
            f"{alert.rank}. {alert.state_name} | {alert.risk_band} ({alert.risk_score:.1f}) | "
            f"{alert.allocation_units} units | {alert.primary_driver}, {alert.secondary_driver}"
        )
        for action in alert.recommended_actions:
            lines.append(f"- {action}")
        lines.append(f"- Shortage exposure: {alert.shortage_exposure}")
        lines.append(f"- Monitoring cadence: {alert.monitoring_cadence}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"
