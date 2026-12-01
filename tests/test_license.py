"""The code is MIT; the bundled catalogs are source-available and say so wherever they ship."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_LICENSE = ROOT / "interneto_install" / "data" / "LICENSE"


def test_catalogs_carry_their_own_license():
    text = DATA_LICENSE.read_text(encoding="utf-8")
    assert "PolyForm Strict License 1.0.0" in text
    assert "including at work" in text


def test_the_data_license_is_packaged():
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    packaged = re.search(r"^interneto_install = \[(.*)\]$", pyproject, re.M).group(1)
    assert '"data/LICENSE"' in packaged


def test_metadata_does_not_claim_everything_is_mit():
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert 'license = { text = "MIT" }' not in pyproject
    assert "OSI Approved" not in pyproject


def test_the_code_stays_mit():
    assert (ROOT / "LICENSE").read_text(encoding="utf-8").startswith("MIT License")
