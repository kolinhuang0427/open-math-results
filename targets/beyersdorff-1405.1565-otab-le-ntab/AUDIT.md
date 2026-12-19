# Blind Adversarial Audit (`audit-2`) — `beyersdorff-1405.1565-otab-le-ntab`

**Verdict: `PASS`** (Round 2; Round 1 was `FAIL — REPAIRABLE`)

- **Auditor:** `audit-2` (blind audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-4.md`, and primary sources `tools/.arxiv_cache/eprint/1405.1565.src` [`circumscription-OTAB-final-version.tex`] and Beyersdorff–Chew *IJCAR 2014* LNCS 8562 pp. 403–417; did not read `notes/scout-*`)
- **Date (UTC):** `2026-12-19`
- **Round 2 Verification Runs:**
  - Author's `verify.py` (post-repair): `.venv/bin/python targets/beyersdorff-1405.1565-otab-le-ntab/verify.py` → exit `0`, `PASS`, AST zero-float check clean (`floats=[]`, `divs=[]`, `calls=[]`).
  - Independent zero-float DP check allowing all clauses on the branch (including initial negative unit clause $Z_k = \{\neg c_k\}$ in `(N1)`'s negative-unit premise pool and derived positive unit clauses) confirmed exact minimum leaf count $= 2^k$ for all $k = 1, 2, 3, 4, 5$.

---

## 1. Statement & Calculus Fidelity (`CHARTER.md` L15)

- **Verbatim match:** `TARGET.md` L26 matches `circumscription-OTAB-final-version.tex` §5 (L778) verbatim (*"Likewise, the relationship between the two tableau systems `OTAB` and `NTAB` is not clear."*).
- **Exact calculus definitions:** Verified directly against `1405.1565v1` §2 (L268–328, Fig. `fig_contype`) for `OTAB` and *IJCAR 2014* §6 (pp. 13–15, Fig. 6, Thm. 17–19) for `NTAB`.
- **Scope (`CHARTER.md` L15):** Complete unconditional exponential separation `OTAB ≰ NTAB` on the common clausal domain (3-CNF $\Gamma_k \vdash_M \bot$, all $k \ge 1$), settling the remaining open direction of Open Problem 2 (and establishing full incomparability of `OTAB` and `NTAB` under both $\le$ and $\le_p$ together with Report `#473`, `NTAB ≰ OTAB`).

---

## 2. Verification of Round 1 Repairs (All 3 Verified)

1. **Gap 1 — Derived-only $P(u), N(u)$ and $Z_k = \{\neg c_k\}$ isolation (`PROOF.md` L60–65, L77, L82, L93, L111):**
   - Root $r$ is explicitly fixed at the bottom of initial list $\Gamma_k$, with $P(u)$ and $N(u)$ defined over **derived** unit clauses on the path from $r$ to $u$ (excluding initial $Z_k = \{\neg c_k\}$), so $P(r) = N(r) = \emptyset$ holds literally at L111.
   - L65 rigorously establishes that no clause on any branch contains $c_k$ alongside another positive literal ($c_k$ appears positively only in $L_k, R_k$ with $m = 1$, and all derived clauses are unit), so $Z_k = \{\neg c_k\}$ can never be a negative-unit side premise of `(N1)` or a main premise of `(N1)`/`(N2)`; L77, L82, and L93 consistently apply this observation.
2. **Gap 2 — Previously derived positive unit clause as main premise (`PROOF.md` L79, L82, L88):**
   - L79 explicitly includes derived positive unit clauses $C = \{x\}$ ($x \in P(u)$) alongside $C \in \Gamma_k \setminus \{Z_k\}$; L82 handles $\alpha(x) = 1$ in Case 1 `(N1)` via $(H_i)(1)$; and L88 rules them out of Case 2 via $(H_i)(2)$ ($P(u) \cap V_{\ge i} = \emptyset$).
3. **Minor — `verify.py` L10 & L222:** Updated wording from `nodes` to `rule apps` to match `PROOF.md` L116; re-verified `PASS` with zero floats/divisions.

---

## 3. Summary Audit Verdict

Claims 1–3, the exact `OTAB` $11k$-node / $4k$-leaf construction, the double-induction `NTAB` $\ge 2^k$-leaf lower bound, and the zero-float verifier all pass blind adversarial inspection with zero gaps. **`PASS`** — ready for Gate 3 final novelty check.
