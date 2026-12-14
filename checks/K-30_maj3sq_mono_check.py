"""Second implementation (numpy) of the exhaustive check in maj3sq_mono_depth.c.

Monotone formulas for F = MAJ3<>MAJ3 are represented by their values on the 27 minimal ones
and the 27 maximal zeros of F (a 54-bit signature).  Prints the same counts as the C program
and the exact maximum number of minimal ones that a depth-4 function below F can accept.
Needs numpy >= 2.0 (bitwise_count).  Run: python maj3sq_mono_check.py
"""
import itertools, json, time
import numpy as np

t0 = time.time()
def maj(b): return bin(b).count("1") >= 2
def F(x): return maj(maj(x & 7) | (maj((x >> 3) & 7) << 1) | (maj((x >> 6) & 7) << 2))
ones = [x for x in range(512) if F(x) and all(not F(x & ~(1 << v)) for v in range(9) if (x >> v) & 1)]
zeros = [x for x in range(512) if not F(x) and all(F(x | (1 << v)) for v in range(9) if not (x >> v) & 1)]
assert len(ones) == 27 and len(zeros) == 27
pts = ones + zeros                                   # bit k of a signature = value at pts[k]
base = np.array([sum(((p >> v) & 1) << k for k, p in enumerate(pts)) for v in range(9)], dtype=np.uint64)

def closure(S):
    a, b = np.meshgrid(S, S, indexing="ij")
    return np.unique(np.concatenate([S, (a & b).ravel(), (a | b).ravel()]))

S1 = closure(base); S2 = closure(S1); S3 = closure(S2)
A27 = np.uint64((1 << 27) - 1)
al = S3 & A27; be = S3 >> np.uint64(27)
ca = np.bitwise_count(al).astype(np.int64); cb = np.bitwise_count(be).astype(np.int64)
print("signatures: depth<=1: %d  depth<=2: %d  depth<=3: %d  (%.1f s)" % (len(S1), len(S2), len(S3), time.time() - t0))
Z = al[be == 0]
mz = int(np.bitwise_count(Z).max())
mor = int(np.bitwise_count(Z[:, None] | Z[None, :]).max())
print("depth<=3 below F: %d functions, best accepts %d;  top-OR depth<=4 below F: best accepts %d" % (len(Z), mz, mor))

def best_and(T):
    """max over p, q in S3 with disjoint error sets and both accepting >= T ones of |alpha_p & alpha_q|"""
    q = ca >= T
    p = q & (cb <= 13)
    PA, PB, QA, QB = al[p], be[p], al[q], be[q]
    best = 0; reach = 0
    for i in range(len(PA)):
        ok = (QB & PB[i]) == 0
        if ok.any():
            c = np.bitwise_count(QA[ok] & PA[i])
            m = int(c.max()); best = max(best, m); reach += int((c >= T).sum())
    return len(PA), len(QA), best, reach

out = {"S1": len(S1), "S2": len(S2), "S3": len(S3), "below_F_depth3": len(Z), "best_depth3": mz, "best_top_or_depth4": mor, "and": {}}
for T in (14, 13, 12):
    npp, nq, best, reach = best_and(T)
    out["and"][T] = {"candidates_few_errors": npp, "candidates": nq, "best": best, "pairs_reaching_T": reach}
    print("top-AND, both parts accept >= %d ones: %d x %d candidates, best %d, pairs reaching %d: %d  (%.1f s)" % (T, npp, nq, best, T, reach, time.time() - t0))
    if reach: break
mand = max(T for T, r in out["and"].items() if r["pairs_reaching_T"]) if any(r["pairs_reaching_T"] for r in out["and"].values()) else None
out["max_top_and_depth4"] = mand
verdict = (mand is not None and 2 * mand < 27 and mand + mor < 27 and 2 * mor < 27)
out["no_monotone_depth5"] = bool(verdict)
print("exact maximum for a top-AND depth<=4 function below F:", mand)
print("RESULT:", "no monotone formula of depth 5 (two parts accept at most %d < 27)" % max(2 * mand, mand + mor, 2 * mor) if verdict else "not settled by this script")
json.dump(out, open("maj3sq_mono_check.json", "w"), indent=1)
