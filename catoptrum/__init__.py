"""Catoptrum Archipelago World (A2, #1968).

Reads every location, item, and configurable option directly from `data.json`
and `options.json` exported by Catoptrum's Lua ledger so the Python APWorld
never drifts from the game.

Designed to live in its own public APWorld repository at release, while staged
here so contract and balance tests run locally alongside Catoptrum.
"""

from __future__ import annotations

import json
import pkgutil
from dataclasses import dataclass
from pathlib import Path
from typing import Any

WORLD_DIR = Path(__file__).resolve().parent


def _read_world_json(filename: str) -> dict[str, Any]:
    raw = pkgutil.get_data(__name__, filename)
    if raw is not None:
        return json.loads(raw.decode("utf-8"))
    with (WORLD_DIR / filename).open("r", encoding="utf-8") as fh:
        return json.load(fh)


def load_data_package() -> dict[str, Any]:
    return _read_world_json("data.json")


def load_options_schema() -> dict[str, Any]:
    return _read_world_json("options.json")


def default_option_values() -> dict[str, Any]:
    schema = load_options_schema()
    return {opt["id"]: opt["default"] for opt in schema["options"]}


def enabled_locations(options: dict[str, Any], data: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    """Filter data.json locations by the slot's modular check category options."""
    data = data or load_data_package()
    opts = {**default_option_values(), **(options or {})}
    out: list[dict[str, Any]] = []
    for loc in data["locations"]:
        cat = loc["category"]
        key = loc["key"]
        var = loc.get("variant")
        if key == "victory":
            continue
        if cat == "readings" and not opts["reading_checks"]:
            continue
        if cat == "stars":
            mode = opts["star_checks"]
            if mode == "none":
                continue
            if var == 3 and mode != "three":
                continue
        if cat == "chapters" and not opts["chapter_checks"]:
            continue
        if cat in ("trials", "trial_prizes") and not opts["trial_checks"]:
            continue
        if cat == "shop":
            mode = opts["shop_checks"]
            if mode == "off":
                continue
            if var is not None and mode != "all":
                continue
        if cat == "divination":
            mode = opts["divination_checks"]
            if mode == "off":
                continue
            if var is not None and mode != "all":
                continue
        if cat == "milestones" and not opts["milestone_checks"]:
            continue
        out.append(loc)
    return out


def build_item_pool(options: dict[str, Any], data: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    """Build the core non-filler item pool (unlocks, grants, Chapter Keys)."""
    data = data or load_data_package()
    opts = {**default_option_values(), **(options or {})}
    pool: list[dict[str, Any]] = []
    keys_mode = opts["chapter_keys"]
    starting_keys = int(opts.get("starting_chapter_keys", 0))
    keys_skipped = 0

    for item in data["items"]:
        kind = item["kind"]
        if kind in ("filler", "trap"):
            continue
        if kind == "chapter_key":
            if keys_mode == "off":
                continue
            # Chapter 1 is always open; starting_chapter_keys go to starting inventory
            if item["key"] == "chapter_key:first_readings":
                continue
            if keys_skipped < starting_keys:
                keys_skipped += 1
                continue
        pool.append(item)
    return pool


@dataclass(frozen=True)
class PoolSummary:
    location_count: int
    core_item_count: int
    filler_slots: int
    trap_count: int
    valid: bool
    reason: str = ""


def evaluate_pool(options: dict[str, Any], data: dict[str, Any] | None = None) -> PoolSummary:
    """Validate that enabled locations can hold all required progression/useful items."""
    data = data or load_data_package()
    opts = {**default_option_values(), **(options or {})}
    locs = enabled_locations(opts, data)
    core = build_item_pool(opts, data)
    if len(locs) < len(core):
        return PoolSummary(
            location_count=len(locs),
            core_item_count=len(core),
            filler_slots=0,
            trap_count=0,
            valid=False,
            reason=f"Not enough enabled checks ({len(locs)}) for core items ({len(core)}).",
        )
    filler = len(locs) - len(core)
    trap_pct = max(0, min(50, int(opts.get("trap_chance", 0))))
    traps = (filler * trap_pct) // 100
    return PoolSummary(
        location_count=len(locs),
        core_item_count=len(core),
        filler_slots=filler - traps,
        trap_count=traps,
        valid=True,
    )


def build_slot_data(options: dict[str, Any]) -> dict[str, Any]:
    """Return the slot_data payload sent to the Catoptrum Lua client on Connected."""
    opts = {**default_option_values(), **(options or {})}
    return {
        "world_version": "0.1.0",
        "logic_version": 1,
        "goal": opts["goal"],
        "trials_required": int(opts["trials_required"]),
        "chapter_keys": opts["chapter_keys"],
        "death_link": bool(opts["death_link"]),
        "death_link_mode": opts["death_link_mode"],
        "checks": {
            "readings": bool(opts["reading_checks"]),
            "starTiers": opts["star_checks"],
            "chapters": bool(opts["chapter_checks"]),
            "trials": bool(opts["trial_checks"]),
            "shop": opts["shop_checks"],
            "divination": opts["divination_checks"],
            "milestones": bool(opts["milestone_checks"]),
        },
        "local_shuffles": {
            "paysShuffle": bool(opts["pays_shuffle"]),
            "contractShuffle": bool(opts["contract_shuffle"]),
            "guideByFate": bool(opts["guide_by_fate"]),
        },
    }


# ---------------------------------------------------------------------------
# Archipelago 0.6.x World subclass (active when dropped into custom_worlds/)
# ---------------------------------------------------------------------------
try:
    from BaseClasses import Item, ItemClassification, Location, Region  # ty: ignore[import-not-found]
    from worlds.AutoWorld import WebWorld, World  # ty: ignore[import-not-found]

    from .options import CatoptrumOptions

    _DATA = load_data_package()
    _ITEM_BY_NAME = {it["name"]: it for it in _DATA["items"]}
    _LOC_BY_NAME = {loc["name"]: loc for loc in _DATA["locations"] if loc["key"] != "victory"}

    class CatoptrumItem(Item):
        game = "Catoptrum"

    class CatoptrumLocation(Location):
        game = "Catoptrum"

    class CatoptrumWebWorld(WebWorld):
        theme = "partyTime"

    class CatoptrumWorld(World):
        """Catoptrum — Occult Card-Divination Multiworld Integration."""

        game = "Catoptrum"
        web = CatoptrumWebWorld()
        options_dataclass = CatoptrumOptions
        options: CatoptrumOptions

        item_name_to_id = {it["name"]: it["id"] for it in _DATA["items"]}
        location_name_to_id = {loc["name"]: loc["id"] for loc in _DATA["locations"] if loc["key"] != "victory"}

        def _opts_dict(self) -> dict[str, Any]:
            o = self.options
            return {
                "goal": o.goal.current_key,
                "trials_required": int(o.trials_required.value),
                "reading_checks": bool(o.reading_checks.value),
                "star_checks": o.star_checks.current_key,
                "chapter_checks": bool(o.chapter_checks.value),
                "trial_checks": bool(o.trial_checks.value),
                "shop_checks": o.shop_checks.current_key,
                "divination_checks": o.divination_checks.current_key,
                "milestone_checks": bool(o.milestone_checks.value),
                "chapter_keys": o.chapter_keys.current_key,
                "starting_chapter_keys": int(o.starting_chapter_keys.value),
                "death_link": bool(o.death_link.value),
                "death_link_mode": o.death_link_mode.current_key,
                "trap_chance": int(o.trap_chance.value),
                "trap_weight_shroud": int(o.trap_weight_shroud.value),
                "trap_weight_tithe": int(o.trap_weight_tithe.value),
                "trap_weight_curse": int(o.trap_weight_curse.value),
                "pays_shuffle": bool(o.pays_shuffle.value),
                "contract_shuffle": bool(o.contract_shuffle.value),
                "guide_by_fate": bool(o.guide_by_fate.value),
            }

        def create_item(self, name: str) -> CatoptrumItem:
            info = _ITEM_BY_NAME[name]
            kind = info["kind"]
            if kind == "chapter_key":
                cls = ItemClassification.progression
            elif kind in ("unlock", "grant"):
                cls = ItemClassification.useful
            elif kind == "trap":
                cls = ItemClassification.trap
            else:
                cls = ItemClassification.filler
            return CatoptrumItem(name, cls, info["id"], self.player)

        def get_filler_item_name(self) -> str:
            return "Gold Purse (25)"

        def create_regions(self) -> None:
            opts = self._opts_dict()
            menu = Region("Menu", self.player, self.multiworld)
            self.multiworld.regions.append(menu)

            chapter_keys = [it for it in _DATA["items"] if it["kind"] == "chapter_key"]
            chapter_regions: list[Region] = []
            for idx, key_item in enumerate(chapter_keys, start=1):
                reg = Region(f"Chapter {idx}", self.player, self.multiworld)
                self.multiworld.regions.append(reg)
                chapter_regions.append(reg)
                if idx == 1 or opts["chapter_keys"] == "off":
                    menu.connect(reg)
                else:
                    key_name = key_item["name"]
                    menu.connect(reg, f"Unlock Chapter {idx}", lambda state, kn=key_name: state.has(kn, self.player))

            active_locs = enabled_locations(opts, _DATA)
            for i, loc in enumerate(active_locs):
                target = chapter_regions[i % len(chapter_regions)] if chapter_regions else menu
                target.locations.append(CatoptrumLocation(self.player, loc["name"], loc["id"], target))

            # Victory event in the final region
            final_reg = chapter_regions[-1] if chapter_regions else menu
            victory_loc = CatoptrumLocation(self.player, "Victory", None, final_reg)
            victory_loc.place_locked_item(CatoptrumItem("Victory", ItemClassification.progression, None, self.player))
            final_reg.locations.append(victory_loc)

        def create_items(self) -> None:
            opts = self._opts_dict()
            summary = evaluate_pool(opts, _DATA)
            if not summary.valid:
                raise ValueError(summary.reason)

            # Precollect starting Chapter Keys
            if opts["chapter_keys"] != "off" and opts["starting_chapter_keys"] > 0:
                keys = [
                    it
                    for it in _DATA["items"]
                    if it["kind"] == "chapter_key" and it["key"] != "chapter_key:first_readings"
                ]
                for key_item in keys[: opts["starting_chapter_keys"]]:
                    self.multiworld.push_precollected(self.create_item(key_item["name"]))

            pool = [self.create_item(it["name"]) for it in build_item_pool(opts, _DATA)]

            # Weighted traps
            trap_names = ["Shroud Trap", "Tithe Trap", "Curse Trap"]
            trap_weights = [
                max(0, opts["trap_weight_shroud"]),
                max(0, opts["trap_weight_tithe"]),
                max(0, opts["trap_weight_curse"]),
            ]
            if sum(trap_weights) == 0:
                trap_weights = [1, 1, 1]
            for _ in range(summary.trap_count):
                chosen = self.random.choices(trap_names, weights=trap_weights, k=1)[0]
                pool.append(self.create_item(chosen))

            filler_names = ["Gold Purse (25)", "Gold Purse (60)", "Insight Bundle"]
            for i in range(summary.filler_slots):
                pool.append(self.create_item(filler_names[i % len(filler_names)]))

            self.multiworld.itempool += pool

        def set_rules(self) -> None:
            self.multiworld.completion_condition[self.player] = lambda state: state.has("Victory", self.player)

        def fill_slot_data(self) -> dict[str, Any]:
            return build_slot_data(self._opts_dict())

except ImportError:  # pragma: no cover - running outside Archipelago checkout
    pass
