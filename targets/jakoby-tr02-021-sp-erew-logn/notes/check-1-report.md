# check-1 Report: `jakoby-tr02-021-sp-erew-logn`

**Verdict:** `PASS` (ready for blind Pro audit; minor clarity notes below)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.eccc_cache/TR02-021.pdf` (ECCC TR02-021, 28 pp.; rendered pp. 2 and 27 via `pdftoppm` and inspected visually).
- **Verbatim match:**
  - Definition 1 (p. 2): directed two-terminal series-parallel multigraphs, exact match with `PROOF.md` §1.
  - §9 Open Problem (p. 27): exact word-for-word match with `TARGET.md` line 12 (reference `[16]` is Tamassia & Vitter 1991).
- **Scope check (`CHARTER.md` L15):** Full affirmative resolution for deterministic EREW PRAM recognition and decomposition: $O(\log n)$ time, $O(n)$ processors, $O(n)$ space for simple SP graphs (since $m \le 2n - 3$), and $O(\log(n+m))$ time, $O(n+m)$ processors, $O(n+m)$ space for general directed multigraphs (matching the $\Omega(\log m)$ Cook–Dwork–Reischuk lower bound for reading all $m$ edges). Cites Cole (1988) and Chong–Han–Lam (2001) as deterministic EREW black boxes (note for blind auditor to verify exact CHL01 / Cole / MSV86 / TV85 / Eppstein92 model assumptions).

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from TR02-021 Def. 1 and `PROOF.md` Steps 1–8 without reading `verify.py`; strictly zero float / pure Python `int`; enforces distinct read and write addresses on every simulated EREW primitive).
- Command: `.venv/bin/python -B -W error -u targets/jakoby-tr02-021-sp-erew-logn/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - 18 named edge cases (incl. TR02-021 Fig. 10 $G_1$ [5-edge SP], $G_2$, Wheatstone bridge, $K_4$ DAG, $K_{2,3}$ DAG, self-loop, 2- and 3-cycles, disconnected, two sources, crossing intervals, same-`max` different-`min`, and parallel $(s,t)$ + internal bundles).
  - Exhaustive 71 non-empty simple DAGs on $n = 2, 3, 4$ vertices (matched against independent Valdes–Tarjan–Lawler reduction oracle, with full edge-bijection tree reconstruction).
  - 200 random directed SP multigraphs with strict EREW assertions & exact tree bijection.
  - 400 random/perturbed directed multigraphs (300 non-SP) matching VTL oracle.
  - 1,000 random $\pm 1$ RMQ queries exact.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/jakoby-tr02-021-sp-erew-logn/verify.py` → exit `0`, `PASS` (`DIV_OPS: []`, `KW: []`).

## 4. Minor Notes for Blind Auditor
- `PROOF.md` Primitive 6 (line 72): running pointer jumping forward with `val = 1` on `nxt` computes reverse distance from the end (`2n-2` down to `1`), so Euler-tour rank is `(2n-1) - dist` (or equivalently jump on reversed pointers). Trivial fix; verified in `notes/check-1-verify.py`.
- `PROOF.md` Step 4.5 (line 145): should note the trivial `|C| = 1` case (`pre_C(r_C) = 0`, 0 edges) since Primitive 6 assumes `n >= 2`.
- `PROOF.md` line 34 & line 210 retain brief inline draft remarks (`"Wait: check forward direction carefully!"` / `"Wait: we check..."`) though the subsequent lines prove both claims cleanly.
- Blind auditor should carefully check the deterministic EREW resource bounds of cited black boxes (`Cole 1988`, `CHL01` *J. ACM* 48(2):297–323 — specifically whether `CHL01` takes `O(log n)` time and `O(n+m)` processors or `O((n+m)/log n)`? `O(n+m)` processors matches `TARGET.md`!).
