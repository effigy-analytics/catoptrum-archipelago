"""Archipelago 0.6.x Options for Catoptrum (#1968).

Mirrors `options.json` 1:1. Imports Archipelago's `Options` module when loaded
inside Archipelago 0.6.x; degrades cleanly when imported standalone for
contract tests outside an Archipelago checkout.
"""

from __future__ import annotations

from dataclasses import dataclass

try:
    from Options import Choice, DeathLink, DefaultOnToggle, PerGameCommonOptions, Range, Toggle  # ty: ignore[import-not-found]

    HAS_AP_OPTIONS = True
except ImportError:  # pragma: no cover - standalone repo test environment
    HAS_AP_OPTIONS = False

if HAS_AP_OPTIONS:

    class Goal(Choice):
        """Victory condition for the Catoptrum slot."""

        display_name = "Victory Goal"
        option_ending = 0
        option_trials_n = 1
        option_final_52 = 2
        default = 0

    class TrialsRequired(Range):
        """Number of Trials required when goal is trials_n."""

        display_name = "Trials Required"
        range_start = 1
        range_end = 6
        default = 6

    class ReadingChecks(DefaultOnToggle):
        """Send a check on first tracked clear of each Reading deck."""

        display_name = "Reading First-Clear Checks"

    class StarChecks(Choice):
        """Star threshold checks (none, two-tier, or two-tier and three-tier)."""

        display_name = "Star Threshold Checks"
        option_none = 0
        option_two = 1
        option_three = 2
        default = 1

    class ChapterChecks(DefaultOnToggle):
        """Send a check when completing each chapter."""

        display_name = "Chapter Completion Checks"

    class TrialChecks(DefaultOnToggle):
        """Send checks for defeating chapter Trials and claiming Trial prizes."""

        display_name = "Trial & Trial Prize Checks"

    class ShopChecks(Choice):
        """Shop purchase checks: off, first purchase per item, or every tier."""

        display_name = "Shop Purchase Checks"
        option_off = 0
        option_first = 1
        option_all = 2
        default = 1

    class DivinationChecks(Choice):
        """Divination node checks: off, first level per node, or every level."""

        display_name = "Divination Node Checks"
        option_off = 0
        option_first = 1
        option_all = 2
        default = 1

    class MilestoneChecks(DefaultOnToggle):
        """Send a check for each in-game milestone triggered."""

        display_name = "Milestone Checks"

    class ChapterKeys(Choice):
        """How Chapter Keys gate chapters 2-6."""

        display_name = "Chapter Keys"
        option_off = 0
        option_added = 1
        option_replaces_vanilla = 2
        default = 2

    class StartingChapterKeys(Range):
        """Extra Chapter Keys placed in starting inventory."""

        display_name = "Starting Chapter Keys"
        range_start = 0
        range_end = 5
        default = 0

    class DeathLinkMode(Choice):
        """Effect of an incoming DeathLink during a Reading."""

        display_name = "Incoming DeathLink Effect"
        option_end_reading = 0
        option_lose_life = 1
        default = 0

    class TrapChance(Range):
        """Percentage of filler items replaced with Traps (0 = traps disabled)."""

        display_name = "Trap Percentage"
        range_start = 0
        range_end = 50
        default = 0

    class TrapWeightShroud(Range):
        """Relative weight of Shroud traps."""

        display_name = "Shroud Trap Weight"
        range_start = 0
        range_end = 100
        default = 34

    class TrapWeightTithe(Range):
        """Relative weight of Tithe traps."""

        display_name = "Tithe Trap Weight"
        range_start = 0
        range_end = 100
        default = 33

    class TrapWeightCurse(Range):
        """Relative weight of Curse traps."""

        display_name = "Curse Trap Weight"
        range_start = 0
        range_end = 100
        default = 33

    class PaysShuffle(Toggle):
        """Permute which partial-credit property each chapter pays."""

        display_name = "Shuffle Paid Properties"

    class ContractShuffle(Toggle):
        """Permute chapter Contracts (Glass Cannon kept at Chapter 4 or later)."""

        display_name = "Shuffle Chapter Contracts"

    class GuideByFate(Toggle):
        """Assign a deterministic seeded Guide at save creation."""

        display_name = "Guide by Fate"

    @dataclass
    class CatoptrumOptions(PerGameCommonOptions):
        goal: Goal
        trials_required: TrialsRequired
        reading_checks: ReadingChecks
        star_checks: StarChecks
        chapter_checks: ChapterChecks
        trial_checks: TrialChecks
        shop_checks: ShopChecks
        divination_checks: DivinationChecks
        milestone_checks: MilestoneChecks
        chapter_keys: ChapterKeys
        starting_chapter_keys: StartingChapterKeys
        death_link: DeathLink
        death_link_mode: DeathLinkMode
        trap_chance: TrapChance
        trap_weight_shroud: TrapWeightShroud
        trap_weight_tithe: TrapWeightTithe
        trap_weight_curse: TrapWeightCurse
        pays_shuffle: PaysShuffle
        contract_shuffle: ContractShuffle
        guide_by_fate: GuideByFate
