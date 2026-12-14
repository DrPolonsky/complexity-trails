#!/usr/bin/env python3
"""Audit K-22, third audit (run 331): print, as text, the lines of the saved Lean files
(github.com/openai/math at 0a7d702ba75db81ba09de7600adeefcd637588c1, lean/OAI/Hierarchy/)
at every file and line that the column of Lean counterparts (sheet K-22, section 5.3,
third run) names, so that each can be set beside the sheet's account.

Read as text only; nothing built, run or imported. For each (file, line) the script
prints the docstring just above (if any) and the lines from the named line to the end of
the statement (the first line that contains ":=" or "where", or at most 14 lines).

Usage: python3 -I audit_K-22_third_decls.py <lean/OAI/Hierarchy directory>
"""
import os
import sys

PLACES = [
    # row 1
    ("Models.lean", 26), ("Models.lean", 30), ("Models.lean", 82), ("Models.lean", 88),
    ("CircuitBorderExtension.lean", 16), ("GridCircuitTransfer.lean", 14),
    ("PathFormulaTransfer.lean", 14), ("FixedGraphABP.lean", 18),
    # row 2
    ("DegreeBorder.lean", 20), ("DegreeBorder.lean", 26), ("FixedWitnessTransfer.lean", 22),
    # row 3
    ("HereditaryWitnesses.lean", 15), ("GridCircuitTransfer.lean", 16),
    ("PathFormulaTransfer.lean", 16), ("TreeABPSeparation.lean", 15),
    ("FormulaHomogeneous.lean", 63), ("ABPHomogeneousComponent.lean", 15),
    ("FormulaProjection.lean", 37), ("DegreeBorderProjection.lean", 49),
    ("DegreeBorderProjection.lean", 67),
    # row 4a, 4b, 4c
    ("FlatPrices.lean", 13), ("FlatPrices.lean", 17), ("FlatPrices.lean", 29),
    ("PrimeFlats.lean", 15), ("BallWidth.lean", 19), ("GraphWirePrice.lean", 16),
    ("BallWidth.lean", 52),
    # row 5a, 5b
    ("GraphWirePrice.lean", 23), ("FixedCutFamilyForcing.lean", 56),
    # row 6
    ("FixedCutFamilyForcing.lean", 25), ("ForcedRankSums.lean", 18),
    ("ForceCutRank.lean", 77), ("ForceCutRank.lean", 102),
    # row 7
    ("CircuitBalancedFactors.lean", 11), ("CircuitGenerators.lean", 13),
    ("CircuitSlotBorder.lean", 29),
    # row 8a
    ("GridCircuitTransfer.lean", 24), ("FixedGridCircuit.lean", 16),
    ("GridCircuitTransfer.lean", 28), ("GridSeparation.lean", 15),
    # row 9
    ("ABPFirstCut.lean", 132), ("ABPFirstCutAvoid.lean", 22),
    # row 10a, 10b
    ("TreeABPSeparation.lean", 23), ("TreeABPSeparation.lean", 43),
    ("BinaryTreeCutwidth.lean", 133), ("TreeABPSeparation.lean", 28),
    # row 11, 12
    ("FormulaPartitions.lean", 24), ("ConnectedFormulaForcing.lean", 19),
    ("ConnectedFormulaForcing.lean", 23), ("ConnectedFormulaForcing.lean", 29),
    # row 13a, 13b
    ("FixedPathFormula.lean", 18), ("FixedPathFormula.lean", 32), ("FixedPathFormula.lean", 58),
    ("FormulaDepth.lean", 13), ("FormulaBalance.lean", 80),
    # row 14a, 14b, 14c
    ("GraphClassification.lean", 64), ("GraphClassification.lean", 74),
    ("GraphClassification.lean", 83), ("GraphClassification.lean", 25),
    ("GraphProjection.lean", 20), ("GraphProjection.lean", 50),
]


def main(root):
    cache = {}
    for f, ln in PLACES:
        p = os.path.join(root, f)
        if f not in cache:
            if not os.path.isfile(p):
                print("=== %s:%d  FILE MISSING" % (f, ln))
                continue
            with open(p, encoding="utf-8", errors="replace") as fh:
                cache[f] = fh.read().split("\n")
        lines = cache[f]
        print("=== %s:%d  (file has %d lines)" % (f, ln, len(lines)))
        i = ln - 1
        # docstring above
        j = i - 1
        doc = []
        if 0 <= j < len(lines) and lines[j].rstrip().endswith("-/"):
            while j >= 0:
                doc.insert(0, (j + 1, lines[j]))
                if "/--" in lines[j]:
                    break
                j -= 1
        for k, t in doc[-6:]:
            print("  %4d| %s" % (k, t[:200]))
        for k in range(i, min(i + 14, len(lines))):
            print("  %4d| %s" % (k + 1, lines[k][:220]))
            if ":=" in lines[k] or lines[k].rstrip().endswith(" where"):
                break


if __name__ == "__main__":
    main(sys.argv[1])
