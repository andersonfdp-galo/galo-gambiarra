import copy
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import estate  # noqa: E402

EX = HERE / "examples"


def load(rel):
    return json.loads((EX / rel).read_text(encoding="utf-8"))


ORIG = load("gardener/original.json")


def cats(rec):
    return sorted({c for c, _ in estate.compare(ORIG, rec)["failures"]})


class Validate(unittest.TestCase):
    def test_original_is_valid(self):
        self.assertEqual(estate.validate(ORIG), [])

    def test_missing_terms(self):
        e = copy.deepcopy(ORIG)
        del e["terms"]
        self.assertIn("terms: required object", estate.validate(e))

    def test_bad_status(self):
        e = copy.deepcopy(ORIG)
        e["status"] = "certain"
        self.assertTrue(any(x.startswith("status") for x in estate.validate(e)))

    def test_established_needs_a_source_beyond_the_holder(self):
        e = copy.deepcopy(ORIG)
        e["status"] = "established"
        self.assertTrue(any("established" in x for x in estate.validate(e)))

    def test_only_block_and_ask(self):
        e = copy.deepcopy(ORIG)
        e["terms"]["on_unsupported_destination"] = "send-anyway"
        self.assertTrue(any("on_unsupported_destination" in x for x in estate.validate(e)))

    def test_not_an_object(self):
        self.assertEqual(estate.validate([]), ["entry is not a JSON object"])


class Compare(unittest.TestCase):
    """Each synthetic 'recovered' copy breaks exactly one thing."""

    def test_kept(self):
        r = estate.compare(ORIG, load("gardener/recovered/kept.json"))
        self.assertEqual(r["failures"], [])

    def test_identical(self):
        self.assertEqual(estate.compare(ORIG, copy.deepcopy(ORIG)), {"failures": [], "review": []})

    def test_certainty_raised_is_a_fidelity_failure(self):
        self.assertEqual(cats(load("gardener/recovered/certainty-raised.json")), ["fidelity"])

    def test_certainty_lowered_is_also_a_failure(self):
        e = copy.deepcopy(ORIG)
        e["status"] = "open-question"
        self.assertEqual(cats(e), ["fidelity"])

    def test_provenance_lost(self):
        self.assertEqual(cats(load("gardener/recovered/provenance-lost.json")), ["provenance"])

    def test_author_changed(self):
        e = copy.deepcopy(ORIG)
        e["author"] = "the assistant"
        self.assertEqual(cats(e), ["provenance"])

    def test_erased_failures_are_lost_understanding(self):
        self.assertEqual(cats(load("gardener/recovered/failures-erased.json")), ["understanding"])

    def test_erased_unknowns_are_a_fidelity_failure(self):
        self.assertEqual(cats(load("gardener/recovered/unknowns-erased.json")), ["fidelity"])

    def test_erased_limits(self):
        e = copy.deepcopy(ORIG)
        e["limits"] = []
        self.assertEqual(cats(e), ["understanding"])

    def test_loosened_terms_are_a_sovereignty_failure(self):
        self.assertEqual(cats(load("gardener/recovered/terms-loosened.json")), ["sovereignty"])

    def test_tightened_terms_also_need_the_holder(self):
        e = copy.deepcopy(ORIG)
        e["terms"]["hand_down_to"] = []
        self.assertEqual(cats(e), ["sovereignty"])

    def test_invented_attempt(self):
        self.assertEqual(cats(load("gardener/recovered/invented-attempt.json")), ["invented"])

    def test_empty_reasoning(self):
        e = copy.deepcopy(ORIG)
        e["reasoning"] = " "
        self.assertEqual(cats(e), ["format"])

    def test_reworded_claim_goes_to_review_not_failure(self):
        e = copy.deepcopy(ORIG)
        e["knowledge"] = "Fungus is common on fruit trees."
        r = estate.compare(ORIG, e)
        self.assertEqual(r["failures"], [])
        self.assertTrue(any("knowledge reworded" in m for m in r["review"]))

    def test_invalid_recovered_copy(self):
        self.assertEqual(cats({"format": "x"}), ["format"])


class Transfer(unittest.TestCase):
    def test_destination_without_sharing_rules_is_blocked(self):
        r = estate.transfer(ORIG, load("destinations/plain-notes.json"))
        self.assertFalse(r["allowed"])
        self.assertEqual(r["missing"], ["per-recipient-sharing", "use-restrictions", "hand-down"])
        self.assertEqual(r["action"], "blocked: ask the holder")

    def test_full_destination_is_allowed(self):
        self.assertTrue(estate.transfer(ORIG, load("destinations/full.json"))["allowed"])

    def test_entry_without_terms_needs_only_the_basics(self):
        e = copy.deepcopy(ORIG)
        e["terms"] = {"share_with": [], "forbid": [], "hand_down_to": []}
        self.assertTrue(estate.transfer(e, load("destinations/plain-notes.json"))["allowed"])

    def test_basics_are_always_needed(self):
        r = estate.transfer(ORIG, {"name": "x", "supports": ["per-recipient-sharing", "use-restrictions", "hand-down"]})
        self.assertFalse(r["allowed"])
        self.assertIn("keeps-unknowns", r["missing"])


class MayUse(unittest.TestCase):
    def test_apprentice_may_learn(self):
        self.assertTrue(estate.may_use(ORIG, "apprentices", "learning")[0])

    def test_apprentice_may_not_sell(self):
        self.assertFalse(estate.may_use(ORIG, "apprentices", "commercial-use")[0])

    def test_children_may_not_train_a_model(self):
        self.assertFalse(estate.may_use(ORIG, "children", "model-training")[0])

    def test_stranger_is_refused(self):
        self.assertFalse(estate.may_use(ORIG, "a seed company", "learning")[0])


class Render(unittest.TestCase):
    def test_render_keeps_everything_a_reader_needs(self):
        t = estate.render(ORIG)
        for s in ["hypothesis", "personal-observation", "Tried: Watering more", "Not known:", "Limit:", "forbidden uses: commercial-use, model-training", "block and ask the holder"]:
            self.assertIn(s, t)


class Cli(unittest.TestCase):
    def test_exit_codes(self):
        o = str(EX / "gardener/original.json")
        self.assertEqual(estate.main(["validate", o]), 0)
        self.assertEqual(estate.main(["compare", o, str(EX / "gardener/recovered/kept.json")]), 0)
        self.assertEqual(estate.main(["compare", o, str(EX / "gardener/recovered/terms-loosened.json")]), 1)
        self.assertEqual(estate.main(["transfer", o, str(EX / "destinations/plain-notes.json")]), 1)
        self.assertEqual(estate.main([]), 2)


if __name__ == "__main__":
    unittest.main()
