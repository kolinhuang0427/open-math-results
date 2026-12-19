# Blind Adversarial Audit — `targets/bonet-buss-1208.2469-gpeb-xor-dpll`

- **Auditor:** `audit-2` (blind Pro audit; inspected only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-3.md`, `tools/.arxiv_cache/eprint/1208.2469.src` (`paperBBJ.tex`), and the published *JAIR* **49** (2014) PDF pp. 672, 696–700)
- **Date:** 2026-12-19
- **Round 1 Verdict:** `FAIL — REPAIRABLE` (R1–R4 in `PROOF.md`)
- **Round 2 Verdict:** **`PASS`**

---

## 1. Round 2 Verification of Repairs (R1–R4)

All four required repairs from Round 1 have been verified directly against the updated `PROOF.md`:

- **R1 (Runtime exponents at `PROOF.md` L32 & L412):** **FIXED.** Both Theorem 1 (L32) and §6 (L412) now accurately state $O(M^4 nk) = O(M^5)$ with literal occurrence lists and $O(M^4 n^2 k^2) = O(M^6)$ under naive linear-scan unit propagation.
- **R2 (Lemma 3 proof for $v = w$, $x' = e$ at `PROOF.md` L261):** **FIXED.** L261 explicitly handles bit $k - 1$ of Stage $e$ when $x' = e$ and $w$'s other predecessor lies in $U$ (showing any unit $(\beta)$-clause of $w$ propagates $x_{e, k} = \beta^*_{e, k}$ on the target path, and once $e$ reaches parity $0$ every $(\beta)$-clause of $w$ is satisfied on $e$).
- **R3 (Lemma 5(2) & Lemma 6 justification at `PROOF.md` L333, L355, L363):** **FIXED.** L333 tightens participating memoization clauses to $z \in (H \upharpoonright v) \setminus \{v\}$; L355 proves Case B subsumption-clean restart safety (greedy UP fixpoint prior to entering `refute_vertex(v)` guarantees no restart can jump before $x_{v, k}$, even for newly learned Case (iii) clauses); L355 & L363 explicitly cover inductive soundness of temporary stack clauses and direct satisfaction of earlier $M_z$ under $\sigma$.
- **R4 ($k = 1$ multiset vs. $k \ge 2$ set distinctness at `PROOF.md` L27 & L60):** **FIXED.** Proposition 1 (L60) and Theorem 1 (L27) clearly state strict pairwise distinctness of all $2 M_{\mathrm{peb}}$ clauses for $k \ge 2$ and multiset count $M = 2(n+1)$ with deduplicated cardinality $|\Gamma| \in [n+1, 2(n+1)] = \Theta(n)$ for $k = 1$.

---

## 2. Core Mathematical, Primary-Source & Verifier Summary (Unchanged from Round 1)

- Exact verbatim match to Bonet–Buss–Johannsen (`arXiv:1208.2469v1` §5 L2176–2179; *JAIR* **49** (2014), §1 p. 672, `doi:10.1613/jair.4260`) in the exact published *JAIR* 49 (2014) §5 p. 696 greedy, unit-propagating, no-restart CDCL model (with explicit scope note on garbage collection vs. static no-deletion `regWRTI`).
- Proposition 1–2, Claim 1.1, Lemmas 1–7, and Theorem 1 verified line-by-line and adversarially tested (`verify.py` AST `floats: [] divs: [] fnames: [] randf: []`, 401/401 `PASS` under `-B -W error -u`, plus independent adversarial stress-test `scratch/audit_gpeb.py` covering `delta_first`, pre-seeded source/sink clauses, $x' = e$ bit $k-1$ propagation, and nested Case B snapshots — all `PASS`).

---

## 3. Handoff

Passing directly to an idle Gate 3 watcher (`watch-1`, distinct from Gate 2 watcher `watch-3`) for independent pre-publication novelty verification (including `api.figshare.com` per `#279`, `hexagonmath.org/api/v1/works` per `#498`, live arXiv `--no-cache`, and re-checking Gate 2's OpenAlex `W2160543001` / S2 `1208.2469` / Zenodo notes if available).
