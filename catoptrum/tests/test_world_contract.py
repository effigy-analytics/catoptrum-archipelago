"""Contract tests for archipelago/catoptrum APWorld against data.json & options.json."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from catoptrum import (  # noqa: E402
    build_item_pool,
    build_slot_data,
    default_option_values,
    enabled_locations,
    evaluate_pool,
    load_data_package,
    load_options_schema,
)


class CatoptrumAPWorldContractTest(unittest.TestCase):
    def test_defaults_and_presets_produce_valid_pools(self):
        schema = load_options_schema()
        defaults = default_option_values()
        self.assertEqual(defaults["death_link_mode"], "end_reading")
        self.assertFalse(defaults["death_link"])
        self.assertEqual(defaults["trap_chance"], 0)
        self.assertEqual(defaults["chapter_keys"], "replaces_vanilla")

        base = evaluate_pool(defaults)
        self.assertTrue(base.valid, base.reason)
        self.assertGreater(base.location_count, 150)
        self.assertEqual(base.trap_count, 0)

        for preset in schema["presets"]:
            merged = {**defaults, **preset["values"]}
            summary = evaluate_pool(merged)
            self.assertTrue(summary.valid, f"Preset {preset['id']} invalid: {summary.reason}")

    def test_all_categories_toggle_cleanly_and_insufficient_locations_fails(self):
        data = load_data_package()
        all_off = {
            "reading_checks": False,
            "star_checks": "none",
            "chapter_checks": False,
            "trial_checks": False,
            "shop_checks": "off",
            "divination_checks": "off",
            "milestone_checks": False,
        }
        summary = evaluate_pool(all_off, data)
        self.assertFalse(summary.valid)
        self.assertIn("Not enough enabled checks", summary.reason)

        all_on = {
            "star_checks": "three",
            "shop_checks": "all",
            "divination_checks": "all",
            "trap_chance": 25,
        }
        full = evaluate_pool(all_on, data)
        self.assertTrue(full.valid)
        self.assertGreater(full.trap_count, 0)
        self.assertGreater(len(enabled_locations(all_on, data)), len(enabled_locations({}, data)))

    def test_slot_data_matches_lua_client_contract(self):
        sd = build_slot_data({"death_link": True, "pays_shuffle": True})
        self.assertEqual(sd["death_link_mode"], "end_reading")
        self.assertTrue(sd["death_link"])
        self.assertTrue(sd["local_shuffles"]["paysShuffle"])
        self.assertIn("readings", sd["checks"])
        self.assertGreater(len(build_item_pool({})), 10)


if __name__ == "__main__":
    unittest.main()
