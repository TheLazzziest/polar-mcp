"""Stable public models generated from the Polar AccessLink OpenAPI contract.

The spec distinguishes the non-transaction payload (hash ids, full samples) from
the transaction payload (integer ids, reduced summary). The public API keeps the
domain names:

- :class:`Exercise` is the non-transaction payload (``exerciseHashId`` upstream).
- :class:`ExerciseTransaction` is the transaction payload (``exercise`` upstream).

Import from this package, never from ``models`` directly, so a generated-name
change is caught at import time.
"""

from .models import (
    Activity,
    ActivitySummary,
    Alertness,
    BodyTemperaturePeriod,
    CardioLoad,
    CircadianBedtime,
    ContinuousHeartrate,
    EcgTestResult,
    Exercise,
    ExerciseTransaction,
    HeartRate,
    NightlyRecharge,
    PhysicalInfo,
    Sample,
    SkinTemperature,
    Sleep,
    Spo2TestResult,
    User,
    WebhookInfo,
)

__all__ = [
    "Activity",
    "ActivitySummary",
    "Alertness",
    "BodyTemperaturePeriod",
    "CardioLoad",
    "CircadianBedtime",
    "ContinuousHeartrate",
    "EcgTestResult",
    "Exercise",
    "ExerciseTransaction",
    "HeartRate",
    "NightlyRecharge",
    "PhysicalInfo",
    "Sample",
    "SkinTemperature",
    "Sleep",
    "Spo2TestResult",
    "User",
    "WebhookInfo",
]
