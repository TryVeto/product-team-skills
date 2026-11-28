#!/usr/bin/env python3
"""Review controller. Turns recorded facts about a screen into a verdict.

Six contracts, from the research corpus's review cases:

  contextual-example        a helper example never replaces what the user typed
  persistence-truth         "recorded" is shown only after the matching acknowledgement
  disabled-control          a disabled control cannot fire by pointer or keyboard
  required-evidence-gate    missing, skipped or errored required evidence holds acceptance
  approved-style-exception  a taste detector cannot overrule an accepted house choice
  review-summary            failures, coverage, craft and preference stay separate

Each returns one of: pass, fail, unknown, not_applicable, advisory_only,
or a named outcome. "unknown" is a real answer: it means the evidence to
decide was not collected, and it is never rounded up to a pass.

Usage:
  review_controller.py --run-cases ../evals/review-cases.json
  review_controller.py --selftest

This implements the contracts and checks them against the stated cases.
It is not a calibrated judge and says nothing about visual quality.
"""
import json
import sys

HELD = "held"


def contextual_example(f):
    if f.get("adopted") is False:
        return "not_applicable"
    if f.get("screenshot_available") and f.get("interaction_sequence_available") is False:
        return "unknown"
    if "value_before" in f and f.get("value_after") != f["value_before"]:
        return "fail"
    if f.get("label_visible") is False:
        return "fail"
    if f.get("mapped") is False:
        return "pass" if f.get("existing_value_unchanged") else "unknown"
    if "configured_example" in f:
        return "pass" if f.get("rendered_example") == f["configured_example"] else "fail"
    return "unknown"


def persistence_truth(f):
    if f.get("persists_data") is False:
        return "not_applicable"
    if f.get("model_check_passed") and not f.get("browser_action_tested"):
        return "unknown"
    shown = f.get("displayed_status")
    if "acknowledged_request_id" in f:
        matched = f["acknowledged_request_id"] == f.get("request_id")
        return "pass" if (matched or shown != "recorded") else "fail"
    if shown == "recorded" and f.get("acknowledgement") is None:
        return "fail"
    if shown == "unknown" and f.get("recovery_action_available"):
        return "pass"
    return "unknown"


def disabled_control(f):
    if f.get("disabled_required") is False:
        return "not_applicable"
    fired = sum(f.get(k, 0) for k in ("pointer_activations", "keyboard_activations", "underlying_action_calls"))
    if fired:
        return "fail"
    if f.get("both_modes_tested"):
        return "pass"
    return "unknown"


def required_evidence_gate(f):
    """Returns (verdict, acceptance)."""
    if f.get("required") is False:
        return "not_applicable", "not_determined_by_this_rule"
    if f.get("gate_action") == "escalate" and not f.get("decorator_handler_present"):
        return "fail", HELD
    if f.get("result") in ("skipped", "error", "unknown") or f.get("backend_error") or f.get("render_evidence", "") is None:
        return "unknown", HELD
    return "pass", "open"


def approved_style_exception(f):
    if f.get("approved_tokens_unavailable"):
        return "unknown"
    if f.get("judge_dislikes_font") and not f.get("accepted_product_requirement"):
        return "advisory_only"
    if "required_semantic_font" in f:
        drift = f.get("actual_font") != f["required_semantic_font"] and not f.get("exception")
        return "fail" if drift else "pass"
    if f.get("approved_token") and f.get("scope_matches"):
        return "not_applicable"
    return "unknown"


def review_summary(f):
    if f.get("confirmed_required_failures", 0) > 0:
        return "acceptance_held"
    if "rows" in f:
        return {
            "wrong_accepts_over_all_rows": f["wrong_accepts"] / f["rows"],
            "accepted_case_precision": (f["accepted"] - f["wrong_accepts"]) / f["accepted"],
            "wrong_accepts_over_accepted": f["wrong_accepts"] / f["accepted"],
        }
    if f.get("multiple_directions_needed") is False:
        return "pairwise_comparison_not_applicable"
    if f.get("pilot_outputs_frozen") and f.get("new_critic_only"):
        return "no_maker_feedback_or_baseline_policy_change"
    return "unknown"


RULES = {
    "contextual-example": contextual_example,
    "persistence-truth": persistence_truth,
    "disabled-control": disabled_control,
    "required-evidence-gate": required_evidence_gate,
    "approved-style-exception": approved_style_exception,
    "review-summary": review_summary,
}


def run_cases(path):
    data = json.load(open(path, encoding="utf-8"))
    total = wrong = 0
    for rule in data["rules"]:
        fn = RULES[rule["id"]]
        for case in rule["fixtures"]:
            total += 1
            got = fn(case["facts"])
            acceptance = None
            if isinstance(got, tuple):
                got, acceptance = got
            ok = got == case["expected"] and ("acceptance" not in case or acceptance == case["acceptance"])
            wrong += not ok
            print(f"{'ok  ' if ok else 'FAIL'} {rule['id']:26}{case['case']:32}-> {got if not isinstance(got, dict) else 'computed rates'}"
                  + (f" ({acceptance})" if acceptance else "") + ("" if ok else f"   expected {case['expected']}"))
    print(f"{total - wrong} of {total} cases match")
    return 1 if wrong else 0


def selftest():
    assert persistence_truth({"events": ["SUBMIT", "TIMEOUT"], "acknowledgement": None, "displayed_status": "recorded"}) == "fail"
    assert required_evidence_gate({"required": True, "result": "skipped", "render_evidence": None}) == ("unknown", HELD)
    assert review_summary({"rubric_score": 95, "confirmed_required_failures": 1}) == "acceptance_held"
    assert disabled_control({"disabled_required": True, "pointer_events": "none", "keyboard_tested": False}) == "unknown"
    print("selftest ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--selftest"]:
        selftest()
    elif len(a) == 2 and a[0] == "--run-cases":
        sys.exit(run_cases(a[1]))
    else:
        print(__doc__)
        sys.exit(2)
