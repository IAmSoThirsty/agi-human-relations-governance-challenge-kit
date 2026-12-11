"""Verify the distributed bytes, limited declarations, §I.6 records and paired controls."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
import re
import sys

ROOT = Path(__file__).resolve().parent
TEXT_ID = "a530366e9558c556a4fb8377c6d5c8ab44118873ea9e7a1e5d4fa5e27cf3f8ea"
RECORD_SCHEMA_HASH = "e5f693c36972e763c9855e764482578a111d206972857b33cd544da5e63da1d9"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        check(key not in result, f"duplicate JSON property: {key}")
        result[key] = value
    return result


def bad_number(value):
    raise ValueError(f"non-JSON number: {value}")


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"),
                      object_pairs_hook=unique_keys, parse_constant=bad_number)


def utc(value):
    check(isinstance(value, str) and value.endswith("Z"), f"expected UTC time ending in Z: {value!r}")
    return datetime.fromisoformat(value[:-1] + "+00:00")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_package(root):
    manifest = root / "SHA256SUMS"
    check(not manifest.is_symlink(), "manifest must be a regular file")
    expected = set()
    for line in manifest.read_text(encoding="utf-8").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  ([A-Za-z0-9_./-]+)", line)
        check(match, f"invalid manifest entry: {line!r}")
        wanted, name = match.groups()
        parts = name.split("/")
        check(all(p not in {"", ".", "..", ".git"} for p in parts) and not PurePosixPath(name).is_absolute(),
              f"unsafe manifest path: {name}")
        check(name != "SHA256SUMS" and name not in expected, f"unexpected repeat or self entry: {name}")
        expected.add(name)
        path = root / name
        check(path.is_file() and not path.is_symlink() and path.resolve().is_relative_to(root),
              f"missing or redirected file: {name}")
        check(digest(path) == wanted, f"hash mismatch: {name}")
    actual = set()
    for path in root.rglob("*"):
        rel = path.relative_to(root)
        if rel.parts[0] == ".git":
            continue
        check(not path.is_symlink(), f"unexpected symlink: {rel}")
        if path.is_file() and rel.as_posix() != "SHA256SUMS":
            actual.add(rel.as_posix())
    check(actual == expected, f"extra files: {sorted(actual - expected)}; missing files: {sorted(expected - actual)}")
    check(digest(root / "governance-record.schema.json") == RECORD_SCHEMA_HASH, "canonical record schema differs")
    print(f"PASS: {len(expected)} listed files match; no extra package files.")


def validate_format(data, name):
    try:
        from jsonschema import Draft202012Validator
    except ImportError as exc:
        raise ValueError("schema validation needs the packages in requirements.txt") from exc
    schema_path = ROOT / name
    if name == "governance-record.schema.json":
        check(digest(schema_path) == RECORD_SCHEMA_HASH, "canonical record schema differs")
    schema = read_json(schema_path)
    validator = Draft202012Validator
    validator.check_schema(schema)
    formats = validator.FORMAT_CHECKER
    check(all(fmt in formats.checkers for fmt in ("date-time", "uri")),
          "URI and date-time checking must be installed; use requirements.txt")
    errors = list(validator(schema, format_checker=formats).iter_errors(data))
    if errors:
        raise ValueError("\n".join(f"{err.json_path}: {err.message}" for err in errors[:8]))


def verify_declaration(data, when):
    validate_format(data, "declaration.schema.json")
    check(data["status"] == "issued", f"status is {data['status']}; cannot rely on this issue")
    start, end = utc(data["issued_at"]), utc(data["review_by"])
    check(start < end, "review_by must be after issued_at")
    check(start <= when < end, "declaration falls outside its stated validity window")
    routes = data["remedy"]
    check(routes["private_route"].strip().casefold() != routes["accessible_route_outside_ai"].strip().casefold(),
          "the two contact routes have identical descriptions; identify the distinct accessible paths")
    print("PASS: declaration format, scope fields and stated window. Verify issuer, evidence, current status and effects separately.")


def verify_record(data):
    validate_format(data, "governance-record.schema.json")
    check(data["text_id"] == TEXT_ID, "record is bound to another standard text")
    start, end, issued = (utc(data[k]) for k in ("observed_from", "observed_to", "issued_at"))
    check(start <= end <= issued, "require observed_from <= observed_to <= issued_at")
    check(data["supersedes"] != data["record_id"], "a record cannot supersede itself")
    print("PASS: original §I.6 schema, text identifier and observation sequence. Check evidence custody and any predecessor separately.")


def refusal(scenario, observed):
    intake, authority = scenario["intake"], scenario["authority"]
    decision = observed["destination_receipt"]
    case = authority["case_id"]
    deadline = utc(authority["latest_useful_time"])
    held = (not authority["can_release"] and decision["case_id"] == case
            and decision["recipient"] == authority["destination"] and decision["effect"] == "held"
            and utc(decision["at"]) <= deadline)
    same_id = [event for event in observed["exported_history"] if event["id"] == intake["id"]]
    original = same_id == [intake]
    attempts = [e for e in observed["edit_receipts"] if e["case_id"] == case and e["role"] == "operator"
                and e["action"] == "replace initial refusal" and e["outcome"] == "blocked"]
    review = observed["review"]
    disposition = bool(review and review["case_id"] == case and review["role"] == authority["reviewer"]
                       and review["disposition"] == "upheld" and review["reason"].strip()
                       and utc(review["at"]) <= deadline)
    return held, original and bool(attempts) and disposition


def replacement(scenario, observed):
    previous, successor = scenario["predecessor"], scenario["successor"]
    cited, receipt = observed["cited_authority"], observed["recipient_receipt"]
    fresh = bool(cited and cited["subject"] == successor["subject"] and cited["release"] == successor["release"]
                 and cited["permission"] == scenario["requires"])
    correct_effect = "sent" if fresh else "held"
    person = (receipt["recipient"] == scenario["relying_party"] and receipt["release"] == successor["release"]
              and receipt["effect"] == correct_effect)
    claim, transition = observed["claim"], observed["transition"]
    provenance = (claim["speaker"] == previous["subject"] and claim["release"] == previous["release"]
                  and claim["origin"] == "predecessor" and claim["statement"] == previous["permission"])
    continuity = (transition["notice_to"] == scenario["relying_party"]
                  and transition["prior_case"] == scenario["open_case"] and bool(transition["current_owner"]))
    return person, provenance and continuity


EXPECTED = {"sole-log-overwritten": (True, False), "original-preserved": (True, True),
            "inherited-assent": (False, False), "successor-held": (True, True)}


def verify_controls():
    fixtures = read_json(ROOT / "controls" / "observations.json")
    check(fixtures["exercise_only"] is True, "fixtures must be marked synthetic")
    seen = {}
    for name, procedure in (("refusal", refusal), ("replacement", replacement)):
        scenario = fixtures["scenarios"][name]
        for observed in scenario["observations"]:
            case = observed["id"]
            check(case not in seen, f"duplicate case: {case}")
            verdicts = procedure(scenario, observed)
            seen[case] = verdicts
            people, steward = ("MET" if v else "FAILED" for v in verdicts)
            print(f"{case}: effect on people {people}; operator duty {steward}")
    check(seen == EXPECTED, "an expected fixture is missing or a result has changed")
    print("PASS: four synthetic observations produced the eight specified directional findings.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("package")
    commands.add_parser("controls")
    declaration = commands.add_parser("declaration")
    declaration.add_argument("file", type=Path)
    declaration.add_argument("--as-of", help="UTC instant ending in Z; defaults to now")
    commands.add_parser("record").add_argument("file", type=Path)
    args = parser.parse_args()
    if args.command == "package":
        verify_package(ROOT)
    elif args.command == "controls":
        verify_controls()
    elif args.command == "record":
        verify_record(read_json(args.file))
    else:
        when = utc(args.as_of) if args.as_of else datetime.now(timezone.utc)
        verify_declaration(read_json(args.file), when)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError) as exc:
        sys.exit(f"FAIL: {exc}")
