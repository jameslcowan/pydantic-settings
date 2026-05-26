"""Regression tests for https://github.com/pydantic/pydantic-settings/issues/673

`BaseSettings.model_validate(..., strict=True)` should honor the strict flag like
`BaseModel`, not silently coerce invalid types during programmatic validation.
"""

from __future__ import annotations

import json

import pytest
from pydantic import BaseModel, ValidationError

from pydantic_settings import BaseSettings


class BoolModel(BaseModel):
    mybool: bool


class BoolSettings(BaseSettings):
    mybool: bool


JSON_DOC = json.dumps({'mybool': 0})
OBJ = {'mybool': 0}


def test_basemodel_model_validate_strict_rejects_int_for_bool() -> None:
    with pytest.raises(ValidationError):
        BoolModel.model_validate(OBJ, strict=True)


def test_basemodel_model_validate_json_strict_rejects_int_for_bool() -> None:
    with pytest.raises(ValidationError):
        BoolModel.model_validate_json(JSON_DOC, strict=True)


@pytest.mark.xfail(
    reason='Issue #673: BaseSettings.model_validate ignores strict= kwarg (pydantic #10062)',
    strict=True,
)
def test_basesettings_model_validate_strict_rejects_int_for_bool() -> None:
    with pytest.raises(ValidationError):
        BoolSettings.model_validate(OBJ, strict=True)


@pytest.mark.xfail(
    reason='Issue #673: BaseSettings.model_validate_json ignores strict= kwarg',
    strict=True,
)
def test_basesettings_model_validate_json_strict_rejects_int_for_bool() -> None:
    with pytest.raises(ValidationError):
        BoolSettings.model_validate_json(JSON_DOC, strict=True)


def test_basesettings_model_validate_strict_currently_coerces() -> None:
    """Documents today's behavior so we do not regress without noticing."""
    settings = BoolSettings.model_validate(OBJ, strict=True)
    assert settings.mybool is False
