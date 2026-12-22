"""Starter tests for the weather module.

These tests deliberately cover only ordinary examples. They show how pytest works,
but they are not a sufficient test suite for the specification in SPECIFICATION.md.
"""
import pytest

from weather import (
    average_temperature,
    filter_by_temperature,
    hottest_measurement,
    parse_measurement,
    parse_time,
)

@pytest.mark.parametrize("zahl, erwartet",[
                             ("14:21", 861),
                             ("0:0", 0),
                             ("23:59", 1439), 
                             ("24:60", pytest.raises(ValueError)),
                             ("12:13:14", pytest.raises(ValueError)), 
                             ("", pytest.raises(ValueError)),
                             ("Six:Seven", pytest.raises(ValueError)),
                             ("69", pytest.raises(ValueError)),
                             ("Skibidi", pytest.raises(ValueError)),
                             (80, pytest.raises(AttributeError))
                             ]
)
def test_parse_time_regular_time(zahl, erwartet):
    if isinstance(erwartet, int):
        assert parse_time(zahl) == erwartet
    else:
        with erwartet:
            parse_time(zahl)
        

@pytest.mark.parametrize("zahl, erwartet",[
                         ("Köln;14:21;21.7", ("Köln", 861, 21.7)),
                         (30, pytest.raises(ValueError)),
                         ("  Trier  ; 00:00  ; 3", ("Trier", 0, 3)),
                         ("  ;   ;   ", pytest.raises(ValueError)),
                         ("   ;00:00;2", pytest.raises(ValueError)),
                         ("Köln;00:00;  ", pytest.raises(ValueError)),
                         ("1;2:00;3;4", pytest.raises(ValueError)),
                         ("Eins;3:00", pytest.raises(ValueError)),
                         ("1;0:00;LMAO", pytest.raises(ValueError))
                         ]
)
def test_parse_measurement_regular_line(zahl, erwartet):
    if isinstance(erwartet, tuple):
        assert parse_measurement(zahl) == erwartet
    else:
        with erwartet:
            parse_measurement(zahl)


def test_filter_by_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 18.5),
        ("Köln", 500, 15.0),
        ("Düsseldorf", 720, 18.5),
        ("Bonn", 800, 17.0),
        ("Bonn", 100, 18.0),
        ("Bonn", 0, 16.0),
        ("Köln", 600, 20.0),
        ("Düsseldorf", 723, 18.5),
        ("Bonn", 900, 25.0)
    ]

    assert filter_by_temperature(measurements, 15.0, 20.0) == [
        ("Düsseldorf", 720, 18.5),
        ("Köln", 500, 15.0),
        ("Düsseldorf", 720, 18.5),
        ("Bonn", 800, 17.0),
        ("Bonn", 100, 18.0),
        ("Bonn", 0, 16.0),
        ("Köln", 600, 20.0),
        ("Düsseldorf", 723, 18.5)
    ]
    
    assert measurements == [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 18.5),
        ("Köln", 500, 15.0),
        ("Düsseldorf", 720, 18.5),
        ("Bonn", 800, 17.0),
        ("Bonn", 100, 18.0),
        ("Bonn", 0, 16.0),
        ("Köln", 600, 20.0),
        ("Düsseldorf", 723, 18.5),
        ("Bonn", 900, 25.0)
    ]

    with pytest.raises(ValueError):
        filter_by_temperature(measurements, 20.0, 15.0)



def test_average_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Köln", 720, 20.0),
        ("Koln", 720, 20.0),
        ("köln", 720, 20.0),
        ("city", 720, 20.0),
        ("Köln", 720, 15.0),
        ("Köln", 720, 20.0),
        ("Dortmund", 720, 20.0)
    ]

    assert average_temperature(measurements, "Köln") == 16.25
    assert average_temperature(measurements, "Dortmund") == 20.0

    with pytest.raises(ValueError):
        average_temperature(measurements, "Düsseldorf")

    with pytest.raises(TypeError):
        average_temperature()

    assert measurements == [
        ("Köln", 600, 10.0),
        ("Köln", 720, 20.0),
        ("Koln", 720, 20.0),
        ("köln", 720, 20.0),
        ("city", 720, 20.0),
        ("Köln", 720, 15.0),
        ("Köln", 720, 20.0),
        ("Dortmund", 720, 20.0)
    ]


def test_hottest_measurement_with_unique_maximum():
    measurements = [
        ("Köln", 600, 10.0),
        ("München", 800, 25.0),
        ("Düsseldorf", 720, 25.0),
        ("Bonn", 900, 20.0),
        ("Dortmund", 1000, 25.0),
        ("Nürnberg", 720, 25.0)
    ]

    assert hottest_measurement(measurements) == ("Düsseldorf", 720, 25.0)

    with pytest.raises(TypeError):
        hottest_measurement()
    
    assert hottest_measurement(" ") == (" ")


    assert measurements == [
        ("Köln", 600, 10.0),
        ("München", 800, 25.0),
        ("Düsseldorf", 720, 25.0),
        ("Bonn", 900, 20.0),
        ("Dortmund", 1000, 25.0),
        ("Nürnberg", 720, 25.0)
    ]
