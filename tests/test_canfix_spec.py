"""
Structural validation tests for canfix.json.

Run from the repo root:
    python -m pytest tests/ -v
"""
import json
import os
import pytest

SPEC_PATH = os.path.join(os.path.dirname(__file__), "..", "src", "canfix.json")

# Base types per the CAN-FIX spec; compound types (e.g. INT[2],BYTE) are split on ','
# and array suffixes (e.g. CHAR[2]) are stripped before lookup.
VALID_BASE_TYPES = {"BYTE", "WORD", "SHORT", "USHORT", "FLOAT", "DOUBLE", "CHAR", "BOOL",
                    "INT", "UINT", "LONG", "ULONG", "DINT", ""}


@pytest.fixture(scope="module")
def spec():
    with open(SPEC_PATH, encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture(scope="module")
def parameters(spec):
    return spec["parameters"]


@pytest.fixture(scope="module")
def groups(spec):
    return spec["groups"]


@pytest.fixture(scope="module")
def status(spec):
    return spec["status"]


# ── Top-level structure ────────────────────────────────────────────────────────

class TestTopLevelStructure:
    def test_has_parameters_key(self, spec):
        assert "parameters" in spec

    def test_has_groups_key(self, spec):
        assert "groups" in spec

    def test_has_status_key(self, spec):
        assert "status" in spec

    def test_parameter_count(self, parameters):
        assert len(parameters) == 235, (
            f"Expected 235 parameters, got {len(parameters)}"
        )

    def test_group_count(self, groups):
        assert len(groups) == 17

    def test_status_count(self, status):
        assert len(status) == 10


# ── Parameter required fields ─────────────────────────────────────────────────

class TestParameterRequiredFields:
    def test_all_have_id(self, parameters):
        missing = [p.get("name", "?") for p in parameters if "id" not in p]
        assert not missing, f"Parameters missing 'id': {missing}"

    def test_all_have_name(self, parameters):
        missing = [p.get("id", "?") for p in parameters if "name" not in p or not p["name"]]
        assert not missing, f"Parameters missing 'name': {missing}"

    def test_all_have_count(self, parameters):
        missing = [p.get("id", "?") for p in parameters if "count" not in p]
        assert not missing, f"Parameters missing 'count': {missing}"

    def test_all_have_type(self, parameters):
        missing = [p.get("id", "?") for p in parameters if "type" not in p]
        assert not missing, f"Parameters missing 'type': {missing}"

    def test_all_have_index_key(self, parameters):
        missing = [p.get("id", "?") for p in parameters if "index" not in p]
        assert not missing, f"Parameters missing 'index' key (may be null): {missing}"

    def test_all_have_metadata_key(self, parameters):
        missing = [p.get("id", "?") for p in parameters if "metadata" not in p]
        assert not missing, f"Parameters missing 'metadata' key: {missing}"


# ── Parameter ID constraints ──────────────────────────────────────────────────

class TestParameterIds:
    def test_ids_are_integers(self, parameters):
        non_int = [p["name"] for p in parameters if not isinstance(p["id"], int)]
        assert not non_int, f"Non-integer IDs: {non_int}"

    def test_ids_are_unique(self, parameters):
        ids = [p["id"] for p in parameters]
        seen = set()
        dupes = []
        for i in ids:
            if i in seen:
                dupes.append(i)
            seen.add(i)
        assert not dupes, f"Duplicate parameter IDs: {dupes}"

    def test_ids_in_parameter_range(self, parameters):
        # Parameters live in IDs 256–1759 per the CAN-FIX spec
        out_of_range = [p["id"] for p in parameters if not (256 <= p["id"] <= 1759)]
        assert not out_of_range, f"Parameter IDs outside 256–1759: {out_of_range}"

    def test_ids_sorted_ascending(self, parameters):
        ids = [p["id"] for p in parameters]
        assert ids == sorted(ids), "Parameter list is not sorted by ID"


# ── Parameter type constraints ────────────────────────────────────────────────

class TestParameterTypes:
    def test_types_are_strings(self, parameters):
        non_str = [p["id"] for p in parameters if not isinstance(p["type"], str)]
        assert not non_str, f"Non-string types: {non_str}"

    def test_types_are_valid(self, parameters):
        import re
        def base_types(type_str):
            # Split compound types on ',' then strip array notation e.g. CHAR[2] → CHAR
            parts = [t.strip() for t in type_str.split(",")]
            return [re.sub(r"\[\d+\]$", "", p) for p in parts]

        invalid = []
        for p in parameters:
            for bt in base_types(p["type"]):
                if bt not in VALID_BASE_TYPES:
                    invalid.append((p["id"], p["type"], bt))
        assert not invalid, f"Unrecognized base types: {invalid}"

    def test_count_is_positive_integer(self, parameters):
        bad = [p["id"] for p in parameters
               if not isinstance(p["count"], int) or p["count"] < 1]
        assert not bad, f"Parameters with invalid count: {bad}"


# ── Min/max constraints ───────────────────────────────────────────────────────

class TestMinMax:
    @staticmethod
    def _parse_number(s):
        # Some values use comma-formatted numbers e.g. "60,000" → 60000
        return float(str(s).replace(",", ""))

    def test_min_max_parseable_as_float(self, parameters):
        bad = []
        for p in parameters:
            for key in ("min", "max"):
                if key in p and p[key] is not None:
                    try:
                        self._parse_number(p[key])
                    except (TypeError, ValueError):
                        bad.append((p["id"], key, p[key]))
        assert not bad, f"Non-numeric min/max values: {bad}"

    def test_min_less_than_max_where_present(self, parameters):
        violations = []
        for p in parameters:
            if "min" in p and "max" in p and p["min"] is not None and p["max"] is not None:
                try:
                    mn = self._parse_number(p["min"])
                    mx = self._parse_number(p["max"])
                    if mn >= mx:
                        violations.append((p["id"], p["name"], mn, mx))
                except (TypeError, ValueError):
                    violations.append((p["id"], p["name"], p["min"], p["max"]))
        assert not violations, f"min >= max: {violations}"

    def test_multiplier_parseable_as_float(self, parameters):
        bad = []
        for p in parameters:
            if "multiplier" in p and p["multiplier"] is not None:
                try:
                    float(p["multiplier"])
                except (TypeError, ValueError):
                    bad.append((p["id"], p["multiplier"]))
        assert not bad, f"Non-numeric multipliers: {bad}"


# ── Group constraints ─────────────────────────────────────────────────────────

class TestGroups:
    def test_groups_have_required_fields(self, groups):
        for g in groups:
            assert "name" in g, f"Group missing 'name': {g}"
            assert "startid" in g, f"Group missing 'startid': {g}"
            assert "endid" in g, f"Group missing 'endid': {g}"

    def test_group_startid_lte_endid(self, groups):
        violations = [
            (g["name"], g["startid"], g["endid"])
            for g in groups
            if g["startid"] > g["endid"]
        ]
        assert not violations, f"Groups with startid > endid: {violations}"

    def test_group_ids_cover_0_to_2047(self, groups):
        covered = set()
        for g in groups:
            for i in range(g["startid"], g["endid"] + 1):
                covered.add(i)
        assert 0 in covered
        assert 2047 in covered

    def test_every_parameter_id_falls_in_a_group(self, parameters, groups):
        def in_any_group(pid):
            return any(g["startid"] <= pid <= g["endid"] for g in groups)

        orphans = [p["id"] for p in parameters if not in_any_group(p["id"])]
        assert not orphans, f"Parameter IDs not covered by any group: {orphans}"


# ── Status entries ────────────────────────────────────────────────────────────

class TestStatus:
    def test_status_have_required_fields(self, status):
        for s in status:
            assert "type" in s, f"Status entry missing 'type': {s}"
            assert "description" in s, f"Status entry missing 'description': {s}"
            assert "datatype" in s, f"Status entry missing 'datatype': {s}"

    def test_status_descriptions_are_nonempty(self, status):
        empty = [s.get("type") for s in status if not s.get("description")]
        assert not empty, f"Status entries with empty description: {empty}"


# ── Spot-check well-known parameters ─────────────────────────────────────────

class TestKnownParameters:
    def _get(self, parameters, pid):
        return next((p for p in parameters if p["id"] == pid), None)

    def test_flap_control_switches_id_256(self, parameters):
        p = self._get(parameters, 256)
        assert p is not None
        assert p["name"] == "Flap Control Switches"
        assert p["type"] == "BYTE"

    def test_trim_switches_id_258(self, parameters):
        p = self._get(parameters, 258)
        assert p is not None
        assert p["name"] == "Trim Switches"
        assert p["type"] == "WORD"


# -- Navigation deviation ------------------------------------------------------

class TestNavDeviation:
    """482/483 carry needle deflection, signed, as a fraction of full scale.

    448 is unsigned and in degrees, and 449 is in degrees; neither can drive a
    CDI or glideslope needle without receiver knowledge the display lacks.
    """

    @pytest.mark.parametrize("pid", [482, 483])
    def test_normalized_deviation_is_signed_percent_of_full_scale(self, parameters, pid):
        p = next(x for x in parameters if x["id"] == pid)
        assert p["type"] == "INT"
        assert (p["min"], p["max"]) == ("-100", "100")
        assert (p["multiplier"], p["units"]) == ("0.1", "%FS")
        assert p["index"].startswith("Receiver")

    @pytest.mark.parametrize("old, new", [(448, 482), (449, 483)])
    def test_degree_deviation_points_at_its_replacement(self, parameters, old, new):
        p = next(x for x in parameters if x["id"] == old)
        assert p["remarks"][0].startswith(f"Deprecated: use {new}")


# -- Fuel Quantity tank numbering -----------------------------------------------

def fuel_tank_frame(n):
    """Identifier and index for tank n (1-based), per the 550-553 remarks."""
    return 550 + (n - 1) % 4, (n - 1) // 4


class TestFuelTankNumbering:
    """550-553 reach any tank count through the index byte.

    Upstream names the index ("Aux Tank") but gives no rule for combining it
    with the identifier, so a fifth tank had no defined place on the bus.
    """

    def _fuelq(self, parameters):
        return next(x for x in parameters if x["id"] == 550)

    def test_remarks_state_the_rule(self, parameters):
        p = self._fuelq(parameters)
        assert (p["count"], p["index"]) == (4, "Aux Tank")
        assert p["remarks"][0] == (
            "Tank n, counting from 1, is sent on identifier "
            "550 + ((n-1) mod 4) with index floor((n-1)/4)"
        )

    def test_remarks_require_one_node_per_identifier(self, parameters):
        remarks = self._fuelq(parameters)["remarks"]
        assert any("must be sent by the same node" in r for r in remarks)

    def test_remarks_record_the_divergence(self, parameters):
        remarks = self._fuelq(parameters)["remarks"]
        assert any(r.startswith("Divergence from upstream") for r in remarks)

    def test_tanks_one_to_four_are_unchanged(self):
        assert [fuel_tank_frame(n) for n in range(1, 5)] == [
            (550, 0), (551, 0), (552, 0), (553, 0)]

    def test_tank_five_is_index_one(self):
        assert fuel_tank_frame(5) == (550, 1)
        assert fuel_tank_frame(8) == (553, 1)

    def test_every_tank_fits_one_identifier_and_index_byte(self, parameters):
        p = self._fuelq(parameters)
        frames = [fuel_tank_frame(n) for n in range(1, 1025)]
        assert len(set(frames)) == 1024
        assert all(p["id"] <= i < p["id"] + p["count"] and 0 <= x <= 255
                   for i, x in frames)
        assert fuel_tank_frame(1025)[1] == 256


# -- Autopilot and flight director ---------------------------------------------

# The mode names fix-gateway's autopilot keys carry (APLAT, APVERT), copied
# verbatim from fix-gateway src/fixgw/autopilot_names.py on dev. 1240's value
# tables are these lists numbered from 1, with 0 for none.
LATERAL_MODES = ("ROL", "HDG", "TRK", "GPS", "VOR", "LOC", "BC", "LVL")
VERTICAL_MODES = ("PIT", "ALT", "VS", "IAS", "VNAV", "GS", "GP", "LVL")

UPSTREAM_268 = [
    "b0 = Engage",
    "b1 = Disconnect",
    "b2 = VS Mode",
    "b3 = Alt Hold Mode",
    "b4 = Alt Select Mode",
    "b5 = Heading Increment",
    "b6 = Heading Decrement",
]


def _param(parameters, pid):
    return next(x for x in parameters if x["id"] == pid)


def _mode_table(remarks, label):
    line = next(r for r in remarks if r.startswith(label + ": "))
    pairs = [x.split(" = ") for x in line[len(label) + 2:].split(", ")]
    return {int(n): name for n, name in pairs}


class TestAutopilot:
    """268, 1240, 402, 403 and 484 carry fix-gateway's autopilot keys.

    Upstream has seven command bits on 268, indexes with no values on 1240,
    and no selected heading or flight director command at all.
    """

    def test_268_keeps_upstream_bits(self, parameters):
        assert _param(parameters, 268)["remarks"][:7] == UPSTREAM_268

    def test_268_fills_the_word(self, parameters):
        remarks = _param(parameters, 268)["remarks"]
        bits = [r.split(" = ")[0] for r in remarks if r.startswith("b") and " = " in r[:6]]
        assert bits == [f"b{n}" for n in range(16)]

    def test_268_is_one_press_per_frame(self, parameters):
        remarks = _param(parameters, 268)["remarks"]
        assert any(r.startswith("One frame is one button press") for r in remarks)

    @pytest.mark.parametrize("label, names", [
        ("Lateral modes", LATERAL_MODES), ("Vertical modes", VERTICAL_MODES)])
    def test_1240_modes_are_the_fix_names(self, parameters, label, names):
        table = _mode_table(_param(parameters, 1240)["remarks"], label)
        assert table == {0: "none", **{n + 1: m for n, m in enumerate(names)}}

    @pytest.mark.parametrize("names", [LATERAL_MODES, VERTICAL_MODES])
    def test_1240_armed_bits_cover_every_mode(self, names):
        # armed mode n is bit 7 + n, so mode 8 is b15, the last bit of a WORD
        assert 7 + len(names) == 15

    def test_1240_index_unchanged(self, parameters):
        p = _param(parameters, 1240)
        assert (p["type"], p["index"]) == (
            "WORD", "0=AP Mode, 1=Horizontal Mode, 2=Vertical Mode, 255=Status")

    @pytest.mark.parametrize("fd, att", [(402, 384), (403, 385)])
    def test_fd_command_matches_attitude(self, parameters, fd, att):
        a, b = _param(parameters, fd), _param(parameters, att)
        for k in ("type", "min", "max", "multiplier", "units"):
            assert a[k] == b[k], k
        assert b["remarks"][0] in a["remarks"]

    def test_selected_heading_matches_selected_course(self, parameters):
        a, b = _param(parameters, 484), _param(parameters, 457)
        assert a["name"] == "Selected Heading"
        for k in ("type", "min", "max", "multiplier", "units"):
            assert a[k] == b[k], k

    @pytest.mark.parametrize("pid", [268, 1240, 402, 403, 484])
    def test_remarks_record_the_divergence(self, parameters, pid):
        assert _param(parameters, pid)["remarks"][-1].startswith(
            "Divergence from upstream")
