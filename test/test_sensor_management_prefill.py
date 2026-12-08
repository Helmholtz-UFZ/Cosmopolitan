"""Unit tests for the sensor management datastreams prefill.

No services are needed: `prefill_datastreams` is a pure function.
"""

import json
import sys

from cosmopolitan_app.app import app  # noqa: F401 - registers the pages first

# Looked up in sys.modules instead of imported: a second import under the package name
# would register the page and its callbacks twice.
sensor_management = sys.modules["pages.sensor_management"]


def _stream(iot_id, name):
    return {"@iot.id": iot_id, "name": name}


def test_prefill_picks_unsuffixed_neutron_stream_for_tharandt():
    datastreams = [
        _stream(11536, "CRNS Tharandt:CRS_Tharandt:Neutron counts:"),
        _stream(29964, "CRNS Tharandt:CRS_Tharandt:Neutron counts:seconds_counts"),
        _stream(1, "CRNS Tharandt:CRS_Tharandt:Air temperature:"),
    ]

    result = sensor_management.prefill_datastreams(datastreams)

    assert result == {"11536": "Neutron counts"}
    valid, message = sensor_management.valid_datastreams(json.dumps(result), "station")
    assert valid, message


def test_prefill_keeps_single_neutron_stream():
    datastreams = [
        _stream(5, "CRNS Sosa:CRS_Sosa:Neutron counts:"),
        _stream(6, "CRNS Sosa:CRS_Sosa:Air pressure:"),
    ]

    assert sensor_management.prefill_datastreams(datastreams) == {"5": "Neutron counts"}


def test_prefill_without_neutron_stream_falls_back_to_all_shortened():
    datastreams = [
        _stream(7, "Rover X:CRS_X:Air pressure:"),
        _stream(8, "Rover X:CRS_X:Air temperature:"),
    ]

    assert sensor_management.prefill_datastreams(datastreams) == {
        "7": "Air pressure",
        "8": "Air temperature",
    }
