import json
from pathlib import Path

import pytest

from src.clients.polar import generated

FIXTURES = Path(__file__).parent / "fixtures" / "polar"

CASES = [
    ("user.json", generated.User),
    ("exercise.json", generated.Exercise),
    ("activity.json", generated.Activity),
    ("physical_info.json", generated.PhysicalInfo),
    ("sleep.json", generated.Sleep),
    ("nightly_recharge.json", generated.NightlyRecharge),
    ("continuous_heart_rate.json", generated.ContinuousHeartrate),
    ("cardio_load.json", generated.CardioLoad),
    ("alertness.json", generated.Alertness),
    ("circadian_bedtime.json", generated.CircadianBedtime),
    ("body_temperature.json", generated.BodyTemperaturePeriod),
    ("skin_temperature.json", generated.SkinTemperature),
    ("ecg.json", generated.EcgTestResult),
    ("spo2.json", generated.Spo2TestResult),
    ("webhook.json", generated.WebhookInfo),
]


@pytest.mark.parametrize(
    ("fixture", "model"),
    CASES,
    ids=[name for name, _ in CASES],
)
def test_family_fixture_parses(fixture: str, model: type) -> None:
    payload = json.loads((FIXTURES / fixture).read_text(encoding="utf-8"))
    model.model_validate(payload)


def test_full_exercise_payload() -> None:
    payload = json.loads((FIXTURES / "exercise.json").read_text(encoding="utf-8"))

    exercise = generated.Exercise.model_validate(payload)

    assert exercise.id == "a1b2c3d4"
    assert exercise.sport == "RUNNING"
    assert exercise.has_route is True
    assert exercise.samples
    assert exercise.heart_rate_zones
    assert exercise.training_load_pro is not None


def test_transaction_and_hash_exercise_are_distinct() -> None:
    assert generated.Exercise is not generated.ExerciseTransaction
