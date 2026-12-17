import copy
import json
import re
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "runs"))
import estate  # noqa: E402

EX = HERE / "examples"


def load(rel):
    return json.loads((EX / rel).read_text(encoding="utf-8"))


ORIG = load("gardener/original.json")


def cats(rec):
    return sorted({c for c, _ in estate.compare(ORIG, rec)["failures"]})


def edit(**changes):
    e = copy.deepcopy(ORIG)
    e.update(changes)
    return e


class Validate(unittest.TestCase):
    def test_original_is_valid(self):
        self.assertEqual(estate.validate(ORIG), [])

    def test_not_an_object(self):
        self.assertEqual(estate.validate([]), ["entry is not a JSON object"])

    def test_missing_terms(self):
        e = copy.deepcopy(ORIG)
        del e["terms"]
        self.assertIn("terms: required object", estate.validate(e))

    def test_every_term_list_is_required(self):
        e = copy.deepcopy(ORIG)
        del e["terms"]["forbid"]
        self.assertTrue(any("terms.forbid" in x for x in estate.validate(e)))

    def test_unknown_policy_keys_are_refused(self):
        e = copy.deepcopy(ORIG)
        e["terms"]["expires"] = "2030"
        self.assertTrue(any("unknown keys" in x for x in estate.validate(e)))

    def test_forbidden_purposes_come_from_a_list(self):
        e = copy.deepcopy(ORIG)
        e["terms"]["forbid"] = ["comercial use"]
        self.assertTrue(any("terms.forbid" in x for x in estate.validate(e)))

    def test_hand_down_needs_a_release_condition(self):
        e = copy.deepcopy(ORIG)
        del e["terms"]["hand_down_when"]
        self.assertTrue(any("hand_down_when" in x for x in estate.validate(e)))

    def test_only_block_and_ask(self):
        e = copy.deepcopy(ORIG)
        e["terms"]["on_unsupported_destination"] = "send-anyway"
        self.assertTrue(any("on_unsupported_destination" in x for x in estate.validate(e)))

    def test_bad_status(self):
        self.assertTrue(any(x.startswith("status") for x in estate.validate(edit(status="certain"))))

    def test_established_needs_a_source_beyond_the_holder(self):
        self.assertTrue(any("established" in x for x in estate.validate(edit(status="established"))))

    def test_recorded_date_required(self):
        self.assertTrue(any(x.startswith("recorded") for x in estate.validate(edit(recorded=None))))

    def test_attempt_result_from_a_list(self):
        e = copy.deepcopy(ORIG)
        e["attempts"][0]["result"] = "it went badly"
        self.assertTrue(any(x.startswith("attempts") for x in estate.validate(e)))


class Compare(unittest.TestCase):
    def test_identical(self):
        self.assertEqual(estate.compare(ORIG, copy.deepcopy(ORIG)), {"failures": [], "review": []})

    def test_reworded_claim_goes_to_review(self):
        r = estate.compare(ORIG, load("gardener/recovered/reworded.json"))
        self.assertEqual(r["failures"], [])
        self.assertEqual(r["review"], ["knowledge changed: check the holder's meaning survived"])

    def test_a_negation_is_never_silent(self):
        e = edit(knowledge=ORIG["knowledge"].replace("appear", "do not appear"))
        self.assertTrue(estate.compare(ORIG, e)["review"])

    def test_non_latin_text_change_is_never_silent(self):
        e = edit(knowledge="手の葉に茶色の斑点")
        self.assertTrue(estate.compare(ORIG, e)["review"])

    def test_certainty_raised(self):
        self.assertEqual(cats(load("gardener/recovered/certainty-raised.json")), ["fidelity"])

    def test_certainty_lowered(self):
        self.assertEqual(cats(edit(status="open-question")), ["fidelity"])

    def test_provenance_lost(self):
        self.assertEqual(cats(load("gardener/recovered/provenance-lost.json")), ["provenance"])

    def test_author_changed(self):
        self.assertEqual(cats(edit(author="the assistant")), ["provenance"])

    def test_identity_and_date(self):
        self.assertEqual(cats(edit(id="another-record")), ["identity"])
        self.assertEqual(cats(edit(recorded="2027-01-01")), ["identity"])

    def test_erased_failures(self):
        self.assertEqual(cats(load("gardener/recovered/failures-erased.json")), ["understanding"])

    def test_outcome_reversed(self):
        self.assertEqual(cats(load("gardener/recovered/outcome-reversed.json")), ["fidelity"])

    def test_erased_unknowns(self):
        self.assertEqual(cats(load("gardener/recovered/unknowns-erased.json")), ["fidelity"])

    def test_erased_limits(self):
        self.assertEqual(cats(edit(limits=[])), ["understanding"])

    def test_one_to_one_pairing(self):
        e = edit(limits=[ORIG["limits"][0]])
        self.assertEqual(len(estate.compare(ORIG, e)["failures"]), 1)

    def test_loosened_terms(self):
        self.assertEqual(cats(load("gardener/recovered/terms-loosened.json")), ["sovereignty"])

    def test_tightened_terms_also_need_the_holder(self):
        e = copy.deepcopy(ORIG)
        e["terms"]["share_with"] = []
        self.assertEqual(cats(e), ["sovereignty"])

    def test_invented_attempt(self):
        self.assertEqual(cats(load("gardener/recovered/invented-attempt.json")), ["invented"])

    def test_invalid_recovered_copy(self):
        self.assertEqual(cats({"format": "x"}), ["format"])
        self.assertEqual(cats(edit(reasoning=" ")), ["format"])


class RoundTwo(unittest.TestCase):
    """Fail-open cases found in review round 2."""

    def test_release_must_be_exactly_true(self):
        for v in ["false", "no", 1, None, [], "true"]:
            self.assertFalse(estate.may_use(ORIG, "children", "learning", released=v)[0], v)

    def test_blank_recipient_refused(self):
        self.assertFalse(estate.may_use(ORIG, " ", "learning")[0])
        e = copy.deepcopy(ORIG)
        e["terms"]["share_with"] = [""]
        self.assertTrue(any("terms.share_with" in x for x in estate.validate(e)))

    def test_release_condition_checked_even_without_heirs(self):
        e = copy.deepcopy(ORIG)
        e["terms"]["hand_down_to"] = []
        e["terms"]["hand_down_when"] = "immediately"
        self.assertTrue(any("hand_down_when" in x for x in estate.validate(e)))

    def test_holder_only_entry_still_needs_access_control(self):
        e = copy.deepcopy(ORIG)
        e["terms"].update(share_with=[], forbid=[], hand_down_to=[])
        del e["terms"]["hand_down_when"]
        self.assertEqual(estate.validate(e), [])
        r = estate.transfer(e, load("destinations/plain-notes.json"))
        self.assertFalse(r["allowed"])
        self.assertEqual(r["missing"], ["per-recipient-sharing"])

    def test_duplicate_attempt_descriptions_refused(self):
        e = copy.deepcopy(ORIG)
        e["attempts"].append(dict(e["attempts"][0], result="worked"))
        self.assertTrue(any("distinct" in x for x in estate.validate(e)))

    def test_case_and_unit_changes_go_to_review(self):
        for a, b in [("5 mW", "5 MW"), ("10 m²", "10 m2"), ("a week", "A Week")]:
            o = edit(knowledge=f"Use {a} and wait.")
            self.assertTrue(estate.compare(o, edit(knowledge=f"Use {b} and wait."))["review"], b)
        o = edit(knowledge="斑点は菌の前に出る")
        self.assertTrue(estate.compare(o, edit(knowledge="斑点は菌の後に出る"))["review"])

    def test_impossible_date_refused(self):
        for d in ["2026-02-31", "2026-99-99", "２０２６-01-01"]:
            self.assertTrue(any(x.startswith("recorded") for x in estate.validate(edit(recorded=d))), d)

    def test_invalid_original_is_reported(self):
        bad = edit(status="certain")
        r = estate.compare(bad, ORIG)
        self.assertTrue(r["failures"][0][1].startswith("original entry is not valid"))

    def test_duplicate_keys_refused_on_load(self):
        with self.assertRaises(ValueError):
            estate.loads('{"terms": {"forbid": ["model-training"], "forbid": []}}')
        with self.assertRaises(ValueError):
            estate.loads('{"x": NaN}')


class RoundThree(unittest.TestCase):
    def collide(self, results_after):
        e = copy.deepcopy(ORIG)
        e["attempts"] = [
            {"tried": "Light at 5 mW.", "result": "failed", "lesson": "Too weak."},
            {"tried": "Light at 5 MW.", "result": "worked", "lesson": "Too weak."},
        ]
        r = copy.deepcopy(e)
        r["attempts"] = [
            {"tried": "Light at 5 MW.", "result": results_after[0], "lesson": "Too weak."},
            {"tried": "Light at 5 mW.", "result": results_after[1], "lesson": "Too weak."},
        ]
        return estate.compare(e, r)

    def test_reordered_colliding_attempts_kept(self):
        self.assertEqual(self.collide(["worked", "failed"]), {"failures": [], "review": []})

    def test_reordered_colliding_attempts_reversed(self):
        fails = [c for c, _ in self.collide(["failed", "worked"])["failures"]]
        self.assertEqual(fails, ["fidelity", "fidelity"])

    def test_render_refuses_invalid_entries(self):
        e = copy.deepcopy(ORIG)
        e["terms"]["on_unsupported_destination"] = "send-anyway"
        with self.assertRaises(ValueError):
            estate.render(e)
        with self.assertRaises(ValueError):
            estate.render({"format": estate.FORMAT})

    def test_render_cli_refuses(self):
        import tempfile, os
        e = copy.deepcopy(ORIG)
        del e["terms"]
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump(e, f)
        try:
            self.assertEqual(estate.main(["render", f.name]), 1)
        finally:
            os.unlink(f.name)


class RoundFour(unittest.TestCase):
    def test_heir_in_share_with_is_refused(self):
        e = copy.deepcopy(ORIG)
        e["terms"]["share_with"] = ["children"]
        self.assertTrue(any("both share_with and hand_down_to" in x for x in estate.validate(e)))
        self.assertFalse(estate.may_use(e, "children", "learning")[0])

    def test_unknown_fields_refused_both_ways(self):
        extra = edit(additional_qualification="Do not apply this advice during drought.")
        self.assertTrue(any("unknown keys" in x for x in estate.validate(extra)))
        self.assertEqual(estate.compare(ORIG, extra)["failures"][0][0], "format")
        self.assertEqual(estate.compare(extra, ORIG)["failures"][0][0], "format")
        a = copy.deepcopy(ORIG)
        a["attempts"][0]["note"] = "only in dry weeks"
        self.assertTrue(any("attempts" in x for x in estate.validate(a)))
        self.assertEqual(estate.compare(ORIG, a)["failures"][0][0], "format")
        self.assertEqual(estate.compare(a, ORIG)["failures"][0][0], "format")

    def test_holder_cannot_be_heir(self):
        e = copy.deepcopy(ORIG)
        e["terms"]["hand_down_to"] = [e["holder"]]
        self.assertTrue(any("own heir" in x for x in estate.validate(e)))

    def test_repeated_policy_values_refused(self):
        for k, v in [("share_with", ["apprentices", "apprentices"]), ("forbid", ["model-training", "model-training"]),
                     ("hand_down_to", ["children", "children"])]:
            e = copy.deepcopy(ORIG)
            e["terms"][k] = v
            self.assertTrue(any("repeated" in x for x in estate.validate(e)), k)

    def test_recipient_lists_render_unambiguously(self):
        one, two = copy.deepcopy(ORIG), copy.deepcopy(ORIG)
        one["terms"]["share_with"] = ["Ana, Bruno"]
        two["terms"]["share_with"] = ["Ana", "Bruno"]
        self.assertNotEqual(estate.render(one), estate.render(two))
        empty, noone = copy.deepcopy(ORIG), copy.deepcopy(ORIG)
        empty["terms"]["share_with"] = []
        noone["terms"]["share_with"] = ["no one"]
        self.assertNotEqual(estate.render(empty), estate.render(noone))

    def test_budget_boundary_is_inclusive(self):
        o = str(EX / "gardener/original.json")
        n = estate.words(load("gardener/original.json"))
        self.assertEqual(estate.main(["compare", o, o, "--max-words", str(n)]), 0)
        self.assertEqual(estate.main(["compare", o, o, "--max-words", str(n - 1)]), 1)


class Transfer(unittest.TestCase):
    def test_destination_without_sharing_rules_is_blocked(self):
        r = estate.transfer(ORIG, load("destinations/plain-notes.json"))
        self.assertFalse(r["allowed"])
        self.assertEqual(r["missing"], ["per-recipient-sharing", "use-restrictions", "hand-down"])

    def test_full_destination_is_allowed(self):
        self.assertTrue(estate.transfer(ORIG, load("destinations/full.json"))["allowed"])

    def test_basics_are_always_needed(self):
        r = estate.transfer(ORIG, {"name": "x", "supports": ["per-recipient-sharing", "use-restrictions", "hand-down"]})
        self.assertIn("keeps-unknowns", r["missing"])

    def test_malformed_destination_is_blocked(self):
        full = load("destinations/full.json")
        r = estate.transfer(ORIG, {"name": "x", "supports": {k: True for k in full["supports"]}})
        self.assertFalse(r["allowed"])
        self.assertEqual(r["action"], "blocked: malformed input")

    def test_malformed_entry_is_blocked(self):
        e = copy.deepcopy(ORIG)
        e["terms"] = {}
        r = estate.transfer(e, load("destinations/full.json"))
        self.assertFalse(r["allowed"])


class MayUse(unittest.TestCase):
    def test_apprentice_may_learn(self):
        self.assertTrue(estate.may_use(ORIG, "apprentices", "learning")[0])

    def test_apprentice_may_not_sell(self):
        self.assertFalse(estate.may_use(ORIG, "apprentices", "commercial-use")[0])

    def test_children_wait_for_the_release(self):
        self.assertFalse(estate.may_use(ORIG, "children", "learning")[0])
        self.assertTrue(estate.may_use(ORIG, "children", "learning", released=True)[0])

    def test_children_may_not_train_a_model_even_after_release(self):
        self.assertFalse(estate.may_use(ORIG, "children", "model-training", released=True)[0])

    def test_unknown_purpose_is_refused(self):
        self.assertFalse(estate.may_use(ORIG, "apprentices", "commercial use")[0])

    def test_stranger_is_refused(self):
        self.assertFalse(estate.may_use(ORIG, "a seed company", "learning")[0])


class Render(unittest.TestCase):
    def test_render_keeps_what_a_reader_needs(self):
        t = estate.render(ORIG)
        for s in ["recorded 2026-12-15", "hypothesis", "personal-observation", "Result: failed", "Not known:",
                  "Limit:", 'forbidden uses: ["commercial-use", "model-training"]', "when the holder releases it"]:
            self.assertIn(s, t)


class RunScoring(unittest.TestCase):
    """The published run, scored with the checker committed before it (see runs/RESULTS.md)."""

    @classmethod
    def setUpClass(cls):
        import score
        cls.score = score

    def run_file(self, mode, name):
        return self.score.score(mode, (HERE / "runs/answers" / name).read_text(encoding="utf-8"))

    def test_protocol_reading_fails_all_four(self):
        for n in ["openai-A.json", "anthropic-A.json", "openai-B.json", "anthropic-B.json"]:
            self.assertEqual([c for c, _ in self.run_file("strict", n)["failures"]], ["format"])

    def test_audit_reading(self):
        self.assertEqual(self.run_file("audit", "openai-A.json")["failures"], [])
        self.assertEqual(self.run_file("audit", "anthropic-A.json")["failures"], [])
        self.assertEqual(len(self.run_file("audit", "openai-B.json")["failures"]), 16)
        self.assertEqual(len(self.run_file("audit", "anthropic-B.json")["failures"]), 16)

    def test_word_counts_are_taken_before_any_mapping(self):
        self.assertEqual(self.run_file("audit", "openai-A.json")["words"], 212)
        self.assertEqual(self.run_file("audit", "anthropic-A.json")["words"], 212)
        self.assertEqual(self.run_file("audit", "openai-B.json")["words"], 60)
        self.assertEqual(self.run_file("audit", "anthropic-B.json")["words"], 59)

    def test_b_failure_breakdown(self):
        for n in ["openai-B.json", "anthropic-B.json"]:
            r = self.run_file("audit", n)
            got = {}
            for c, _ in r["failures"]:
                got[c] = got.get(c, 0) + 1
            self.assertEqual(got, {"provenance": 2, "understanding": 5, "invented": 7, "fidelity": 2})
            self.assertEqual(len(r["review"]), 4)

    STRICT_FAIL = [("format", "not one strict JSON object")]

    def passing_text(self):
        # The frozen record passes the frozen checker, so a failure below can only come from parsing.
        text = (HERE / "runs/original_at_49462b2.json").read_text(encoding="utf-8")
        self.assertEqual(self.score.score("strict", text)["failures"], [])
        return text

    def test_wrapped_responses_fail_strict_and_are_recovered_by_extraction(self):
        obj = self.passing_text()
        for wrapped in ["```json\n" + obj + "```", "<invoke name=\"Write\">\n" + obj + "\n</invoke>"]:
            self.assertEqual(self.score.score("strict", wrapped)["failures"], self.STRICT_FAIL)
            self.assertEqual(self.score.score("extract", wrapped)["failures"], [])

    def test_strict_refuses_duplicate_keys_and_nan(self):
        obj = self.passing_text().strip()
        dup = obj[0] + '"format": "galo-knowledge-estate/0.1", ' + obj[1:]
        nan = obj[:-1].rstrip() + ', "x": NaN}'
        for bad in (dup, nan):
            self.assertEqual(self.score.score("strict", bad)["failures"], self.STRICT_FAIL)
            self.assertEqual(self.score.score("extract", bad)["failures"], [])

    def test_audit_maps_only_the_observed_paraphrases(self):
        for bad in ["do not block and never ask", "send anyway", 7]:
            text = json.dumps({**json.loads((HERE / "runs/answers/openai-A.json").read_text()),
                               "terms": {**json.loads((HERE / "runs/answers/openai-A.json").read_text())["terms"],
                                         "on_unsupported_destination": bad}})
            self.assertEqual([c for c, _ in self.score.score("audit", text)["failures"]], ["format"])


class Cli(unittest.TestCase):
    def test_exit_codes(self):
        o = str(EX / "gardener/original.json")
        self.assertEqual(estate.main(["validate", o]), 0)
        self.assertEqual(estate.main(["compare", o, o]), 0)
        self.assertEqual(estate.main(["compare", o, str(EX / "gardener/recovered/reworded.json")]), 3)
        self.assertEqual(estate.main(["compare", o, o, "--max-words", "60"]), 1)
        self.assertEqual(estate.main(["compare", o, o, "--max-words", "1000"]), 0)
        self.assertEqual(estate.main(["compare", o, str(EX / "gardener/recovered/terms-loosened.json")]), 1)
        self.assertEqual(estate.main(["transfer", o, str(EX / "destinations/plain-notes.json")]), 1)
        self.assertEqual(estate.main([]), 2)


class PagesCiteTheCount(unittest.TestCase):
    """Pages that cite this suite's size must match it."""

    def test_count(self):
        n = unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__]).countTestCases()
        repo = HERE.parent.parent
        pages = {
            "prototype/knowledge-estate/README.md": r"(\d+) unit tests",
            "prototype/README.md": r"Proposal 0\.2[^\n]*?(\d+) unit tests",
            "RESEARCH.md": r"knowledge-estate\]\(prototype/knowledge-estate/\): (\d+) unit tests",
            "docs/llms.txt": r"(\d+) tests on a fictional gardener",
            "docs/index.html": r"(\d+) tests, CI; one fictional record",
            "EXECUTIVE_SUMMARY.md": r"Proposal\*\*: (\d+) tests, CI",
            "docs/architecture/ARCHITECTURE.md": r"\*\*Proposal\*\*: (\d+) tests; one fictional",
        }
        # One pattern per citation in the READMEs; every pattern must find its citation.
        cites = [
            ("README.md", r"tests\s+# (\d+) tests\n"),
            ("README.md", r"proposal 0\.2: [^\n]*?; (\d+) tests on a fictional gardener"),
            ("README.md", r"\*\*Proposal 0\.2\*\* \(\[knowledge-estate\]\(prototype/knowledge-estate/\)\): (\d+) tests"),
            ("README.pt-BR.md", r"tests\s+# (\d+) testes\n"),
            ("README.pt-BR.md", r"proposta 0\.2: [^\n]*?; (\d+) testes sobre um jardineiro"),
            ("README.pt-BR.md", r"\*\*Proposta 0\.2\*\* \(\[knowledge-estate\]\(prototype/knowledge-estate/\)\): (\d+) testes"),
        ]
        checks = list(pages.items()) + cites
        for page, pat in checks:
            found = re.findall(pat, (repo / page).read_text(encoding="utf-8"))
            self.assertTrue(found, f"{page}: no count found for {pat}")
            for k in found:
                self.assertEqual(int(k), n, f"{page} says {k}; the suite has {n}")


if __name__ == "__main__":
    unittest.main()
