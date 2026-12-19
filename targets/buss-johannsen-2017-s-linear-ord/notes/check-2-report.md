# Independent Verification Report (`check-2`) — `buss-johannsen-2017-s-linear-ord`

- **Verifier:** `check-2` (independent; did NOT read author's `verify.py` or scratch notes)
- **UTC:** `2026-12-12T22:28Z`
- **Verdict:** **PASS** (exact verification green across all 3 theorems; 1 minor page-number citation typo in `PROOF.md` L137 flagged below)

## 1. Verbatim Statement Fidelity Check

Primary sources fetched directly and inspected (including rendered PNG pages for overbars):
- Buss & Johannsen, *On Linear Resolution*, JSAT 10(1):23–35 (2016/2017; `DOI:10.3233/SAT190112`), `linres.pdf` (13 pp.):
  - **Non-tautology convention (`linres.pdf`, p. 2):** clauses contain no complementary literal pair — matches `PROOF.md`.
  - **Definition 2 (`linres.pdf`, p. 3):** s-linear derivation `(a) C_1 ∈ Γ`, `(b) C_m = C`, `(c)` input step or backarc to `C_k` with `k < i` and `C_{i+1} ⊆ C_i` — **exact verbatim match** in `TARGET.md` L22–26.
  - **Definition 4 (`linres.pdf`, p. 4):** simulation & remark on refutations — **exact verbatim match** in `TARGET.md` L28.
  - **Definition 13 (`linres.pdf`, p. 8):** `Ord_n` with `x_{j,i} ≡ x̄_{i,j}` — **exact verbatim match** in `TARGET.md` L29–31 and `PROOF.md` L21–23.
  - **Guarded ordering principle (`linres.pdf`, p. 10):** distinct `r(i,j,k), s(i,j,k)` disjoint from `{i,j,k}` with cyclic invariance, replacing `T_{i,j,k}` by `T_{i,j,k} ∨ x_{r,s}` and `T_{i,j,k} ∨ x̄_{r,s}` — **exact verbatim match** in `TARGET.md` L33.
  - **Open problems (`linres.pdf`, §3, p. 10):** *"Does tree-like resolution simulate s-linear resolution? Do either of regular resolution or s-linear resolution simulate the other system?"* — **exact verbatim match** in `TARGET.md` L36. Scope properly disclosed: only "tree-like simulates s-linear?" and "regular simulates s-linear?" are resolved (negatively); converse ("s-linear simulates regular?") stays open.
- Alekhnovich, Johannsen, Pitassi & Urquhart (`AJPU07`), *Theory of Computing* 3(5):81–102 (2007), `v003a005.pdf`:
  - **Definition 3.3 (p. 85):** `GT'_{n,ρ}` with `n(n-1)` separate variables `x_{i,j}`, `x_{ij} ↔ ¬x_{ji}`, `⋁_{k≠j} x_{kj}`, and `T_{i1,i2,i3} ∨ ρ(i1,i2,i3)` / `T_{i1,i2,i3} ∨ ¬ρ(i1,i2,i3)` (note `AJPU07` p. 84 specifies two transitivity axioms per 3-element subset despite writing `|T| = C(n,3)` on p. 85; `PROOF.md` handles every directed 3-cycle independently for any `ρ : T → X`). Matches `TARGET.md` L34 & `PROOF.md` L111–114.
  - **Minor citation typo (non-blocking):** `PROOF.md` L137 cites `AJPU07` Theorem 3.10 as **"p. 89"**. In `v003a005.pdf`, **Theorem 3.10 is on journal p. 87** (PDF page 7; p. 89 contains Lemma 4.1 / Def 4.2). The stated lower bound `> 2^{n/200}` matches Theorem 3.10 verbatim.

## 2. Independent Zero-Float Verification

Script: `targets/buss-johannsen-2017-s-linear-ord/notes/check-2-verify.py`
Command: `.venv/bin/python -B -W error -u targets/buss-johannsen-2017-s-linear-ord/notes/check-2-verify.py` (exit 0, prints `PASS`).

Checks enforced on every single step of every refutation: non-tautological parents and resolvents, unique complementary pivot variable, `C_0 ∈ Γ`, `C_L = ∅`, `0 ≤ k < i` on every backarc, and **strict** subsumption `C_{i+1} ⊊ C_i` on every backarc. Exact integer / `Fraction` arithmetic only.

- **Theorem 1 (`Ord_n`, `n = 4..20`):** All 17 instances `PASS`, matching `(4n^3 - 18n^2 + 29n + 3)/3` exactly (`Ord_4`: 29, 3/3 strict backarcs; `Ord_5`: 66, 10/10; `Ord_10`: 831, 65/65; `Ord_15`: 3,296, 170/170; `Ord_20`: 8,461, 325/325). `Ord_4` verified UNSAT over all `2^6` assignments.
- **Theorem 2 (`GGT_n`, `n = 5..15`, 55 instances, det + det_rev + 3 random seeds per `n`):** All 55 instances `PASS`, 100% strict backarcs, max ratio vs `Ord_n` = `4747/1648` (`≤ 3`). `GGT_5` verified UNSAT over all `2^{10}` assignments. (Observation: in Theorem 1's clauses, disjoint guards never occur in `C`, so all `59,345` T-steps take the 3-step gadget; the 1-step `g ∈ C` and `ḡ ∈ C` rules were unit-tested separately and hold.)
- **Theorem 3 (`AJPU07 GT'_{n,ρ}`, `n = 4..10, 12`, 113 instances):** Checked in raw `AJPU07` `x_{i,j}` variables (with `P_{u,v}, N_{u,v}` equivalence axioms and tautological `T ∨ g` omitted) across all 12 constant `ρ` at `n = 4`, plus `edge1/2/3`, `rev1/2/3`, `const_1_2`, `const_2_1`, `ajpu_arith` (p. 88 style), `disjoint` (`n ≥ 5`), and random `ρ`. All 113 instances `PASS`, 100% strict backarcs, all 15 subcases/branches exercised (including reverse-pivot `case2_rev_pivot`, reverse-non-pivot `sub_rev_nonpivot_*`, and `M_IN`/`T` pivot flips). Max canonicalization flips after Step 4 = `3` (confirms `PROOF.md` L133). Max inferences / `n^3` = `3377/864` at `n = 12`. `GT'_{4,ρ}` verified UNSAT over all `2^{12}` assignments for `const_1_2`, `const_2_1`, and random `ρ`.
- **Algebraic identities (`PROOF.md` L71, L87):** Verified exactly for `m, n = 4..20`.

## 3. Notes for Blind Auditor

- Check the `AJPU07` Theorem 3.10 page typo (`p. 89` → `p. 87`), the `Ord_n` vs Bonet–Galesi `GT_n` variable-identification step in Corollary 1 (`linres.pdf` p. 8 explicitly states Bonet–Galesi applies to `Ord_n`), and whether `GT'_{n,ρ}`'s omitted tautological clause `T^{raw} ∨ g` (when `g` matches a literal of `T^{raw}`) is harmless (it is never used in Theorem 3, and `T^{raw} ∨ ¬g = T^{raw}` as a set of literals).
- Note on `Theorem 2`: because `PROOF.md` explicitly relies on `Theorem 3` (`GT'_{n,ρ}`) for Corollary 2 (since `AJPU07` Theorem 3.10 allows non-disjoint `ρ`), verify Corollary 2 uses `GT'_{n,ρ}` cleanly.
