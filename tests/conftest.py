"""Test-suite defaults for the admission search budgets.

The admission gates are held to wall-clock budgets (`hee.review.BASELINE_BUDGET_S`,
`hee.optimize.REFERENCE_GATE_BUDGET_S`) so that CI buys comparable search effort on any
machine. The suite checks the wiring, not the search strength, and paying those budgets in
every review test costs minutes for no added coverage, so they default to off here. Tests
that do exercise a gate set their own budget with `mock.patch`.

These are set before `hee` is imported because both modules read their budget from the
environment at import time.
"""

import os

os.environ.setdefault("HEE_BASELINE_BUDGET_S", "0")
os.environ.setdefault("HEE_REFERENCE_GATE_BUDGET_S", "0")
