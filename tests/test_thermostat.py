"""Tests for the EcoNet thermostat"""

import pytest

from pyeconet.equipment.thermostat import Thermostat, ThermostatFanSpeed

MEDIUM_LO_HI_FAN_SPEEDS = ["Auto", "Low", "Medium Lo", "Medium", "Medium Hi", "High"]
MED_LO_HI_FAN_SPEEDS = ["Auto", "Low", "Med.Lo", "Medium", "Med.Hi", "High"]
EXPECTED_FAN_SPEEDS = [
    ThermostatFanSpeed.AUTO,
    ThermostatFanSpeed.LOW,
    ThermostatFanSpeed.MEDLO,
    ThermostatFanSpeed.MEDIUM,
    ThermostatFanSpeed.MEDHI,
    ThermostatFanSpeed.HIGH,
]


def _thermostat(enum_text: list, value: int) -> Thermostat:
    return Thermostat(
        {
            "@FANSPEED": {
                "constraints": {
                    "enumText": enum_text,
                    "lowerLimit": 0,
                    "upperLimit": len(enum_text) - 1,
                },
                "status": enum_text[value],
                "value": value,
            }
        },
        None,
    )


@pytest.mark.parametrize("enum_text", [MEDIUM_LO_HI_FAN_SPEEDS, MED_LO_HI_FAN_SPEEDS])
def test_fan_speeds(enum_text):
    assert _thermostat(enum_text, 0).fan_speeds == EXPECTED_FAN_SPEEDS


@pytest.mark.parametrize("enum_text", [MEDIUM_LO_HI_FAN_SPEEDS, MED_LO_HI_FAN_SPEEDS])
@pytest.mark.parametrize("value", range(len(EXPECTED_FAN_SPEEDS)))
def test_fan_speed(enum_text, value):
    assert _thermostat(enum_text, value).fan_speed == EXPECTED_FAN_SPEEDS[value]


def test_fan_speed_after_unknown_speed():
    thermostat = _thermostat(["Auto", "Low", "Turbo", "Medium", "High"], 4)
    assert thermostat.fan_speed == ThermostatFanSpeed.HIGH


def test_fan_speed_unknown():
    thermostat = _thermostat(["Auto", "Low", "Turbo", "Medium", "High"], 2)
    assert thermostat.fan_speed == ThermostatFanSpeed.UNKNOWN
