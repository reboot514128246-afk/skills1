import pytest
import json
from pathlib import Path
from fill_fillable_fields import validation_error_for_field_value

def test_validation_checkbox():
    field_info = {
        "type": "checkbox",
        "field_id": "check1",
        "checked_value": "/Yes",
        "unchecked_value": "/Off"
    }
    assert validation_error_for_field_value(field_info, "/Yes") is None
    assert validation_error_for_field_value(field_info, "/Off") is None
    err = validation_error_for_field_value(field_info, "random")
    assert "Invalid value" in err

def test_validation_radio():
    field_info = {
        "type": "radio_group",
        "field_id": "radio1",
        "radio_options": [{"value": "/Opt1"}, {"value": "/Opt2"}]
    }
    assert validation_error_for_field_value(field_info, "/Opt1") is None
    err = validation_error_for_field_value(field_info, "/Invalid")
    assert "Valid values are: ['/Opt1', '/Opt2']" in err

def test_validation_choice():
    field_info = {
        "type": "choice",
        "field_id": "choice1",
        "choice_options": [{"value": "A"}, {"value": "B"}]
    }
    assert validation_error_for_field_value(field_info, "A") is None
    err = validation_error_for_field_value(field_info, "C")
    assert "Valid values are: ['A', 'B']" in err
