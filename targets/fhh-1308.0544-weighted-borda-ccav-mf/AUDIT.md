# Blind Adversarial Audit (`audit-2`): `targets/fhh-1308.0544-weighted-borda-ccav-mf`

- **Verdict:** **`PASS`** (Round 1)
- **Target:** Zack Fitzsimmons, Edith Hemaspaandra, and Lane A. Hemaspaandra, *"Control in the Presence of Manipulators: Cooperative and Competitive Cases"*, `arXiv:1308.0544v3` (v1: `2013-08-02`, *IJCAI 2013*, expanded *AAMAS* **34**(2):52, 2020), §"Conclusions and Open Directions" (L2716–2721): exact complexity of 3-candidate weighted Borda `CCAV-MF` (known `NP`-hard, `coNP`-hard, and in `coNP^NP`).
- **Age:** **13.4 years** (`2013-08-02` to `2026-12-19`).
- **Blind inputs inspected:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-1.md`, and gzipped primary source `tools/.arxiv_cache/eprint/1308.0544.src` (L1255–1405, L2630–2750). Author scratch notes (`notes/scout-*`) were NOT read.

---

## 1. Exact Primary Statement & `CHARTER.md` L15 Audit — PASS

- Verified verbatim against `tools/.arxiv_cache/eprint/1308.0544.src`:
  - **L2716–2721:** *"For example, regarding 3-candidate weighted Borda elections, we have shown that CCAV-MF is NP-hard and coNP-hard, and although our upper-bound theorem is not explicitly about weighted cases, clearly this problem, for exactly the same reason as in our upper-bound theorem, is in $\mathrm{coNP}^{\mathrm{NP}}$. But precisely where within that range does it fall?"* — exact match.
  - **L1269–1280 & L1367–1373:** Nonunique-winner default model, adding at most $k \ge 0$ unregistered voters, competitive manipulators-first (`CCAV-MF`) semantics $\forall \pi\, \exists J$.
  - **L2643–2707 (Theorem `t:borda-surprise`):** 3-candidate weighted Borda with positive binary-encoded integer weights, registered manipulators, and multiset voter weights.
- **`CHARTER.md` L15:** Completely and unconditionally settles the exact open question ($\Pi_2^p = \mathrm{coNP}^{\mathrm{NP}}$-complete under $\le_m^p$) in both nonunique-winner and unique-winner models, with scope boundaries (unweighted/unary weights and L2721–2727 other voting rules) cleanly stated.

---

## 2. Line-by-Line Mathematical Audit — PASS

- **Part 1 (Membership in $\Pi_2^p = \mathrm{coNP}^{\mathrm{NP}}$, `PROOF.md` L25–31):** Exact $\forall \pi \in \mathfrak{S}(C)^{|W|}\; \exists J \subseteq U : |J| \le k \land p \text{ wins}$ characterization; polynomial witness lengths and binary-weight Borda score verification for both winner models. Completely sound.
- **Part 2 (Lemma 1: Dominance of $p$-Last Ballots, L35–55):** Verified all 6 strict linear orders plus abstention under Borda $(2, 1, 0)$: every non-$p$-last ballot is strictly dominated in both coordinates of $\Delta(v) = (a-p, b-p)$ by $a>b>p$ $(+2w, +w)$ or $b>a>p$ $(+w, +2w)$ (and abstention $(0,0)$ is dominated as well). Contrapositive preserves $\max(D_a, D_b)$ non-decreasingly across every $J \subseteq U$, valid in both nonunique ($> 0$) and unique ($\ge 0$) models. Completely sound.
- **Part 3, Step 1 ($\Pi_2$-3SAT $\le_m^p$ `∀∃`-Subset-Sum, L60–108):**
  - Preprocessing handles tautologies, duplicate literals, empty clause (`w=[1], u=[1], T=3`, verified NO), empty formula (`w=[1], u=[1], T=1`, verified YES), and ensures $n, s, C \ge 1$ with $d_c \in \{1, 2, 3\}$ distinct variables per clause.
  - Base $10$, $D = C + s + n$ disjoint digit positions; all weights and $T$ strictly positive and $< 10^D$, computable in polynomial time.
  - Column sums bounded by $\le 2 < 10$ at $x_i, y_j$ positions and $\le d_c + (d_c - 1) = 2d_c - 1 \le 5 < 10$ at clause positions; target digits $\in \{1, 2, 3\}$. Zero carry under every $(I, J)$.
  - Exact digit-by-digit equivalence establishes $\Phi$ true $\iff$ $\forall I \subseteq [n]\, \exists J \subseteq [r]: \sum_{i \in I} w_i + \sum_{\ell \in J} u_\ell = T$. Completely sound.
- **Part 3, Step 2 (`∀∃`-Subset-Sum $\le_m^p$ 3-Candidate Weighted Borda `CCAV-MF`, L111–156):**
  - **Case A (nonunique-winner):** $v_1$ ($2W_M$, $p>a>b$), $v_2$ ($2T$, $b>p>a$), manipulators $2w_i$, unregistered $2u_j$ ($a>p>b$), $k = r$. Verified exact totals $\mathrm{sc}(p) = 4W_M + 2T + 2Y$, $\mathrm{sc}(a) = 4W_M + 2X + 4Y$, $\mathrm{sc}(b) = 4W_M + 4T - 2X$, yielding $\mathrm{sc}(a) - \mathrm{sc}(p) = 2(X + Y - T)$ and $\mathrm{sc}(b) - \mathrm{sc}(p) = 2(T - X - Y)$; both $\le 0 \iff X + Y = T$. Exact.
  - **Case B (unique-winner):** $v_1$ ($4W_M + 1$, $p>a>b$), $v_2$ ($4T$, $b>p>a$), manipulators $4w_i$, unregistered $4u_j$ ($a>p>b$), $k = r$. Verified exact totals $\mathrm{sc}(p) = 8W_M + 4T + 4Y + 2$, $\mathrm{sc}(a) = 8W_M + 4X + 8Y + 1$, $\mathrm{sc}(b) = 8W_M + 8T - 4X$, yielding $\mathrm{sc}(a) - \mathrm{sc}(p) = 4(X + Y - T) - 1$ and $\mathrm{sc}(b) - \mathrm{sc}(p) = 4(T - X - Y) - 2$; for integer $X + Y - T$, both $< 0 \iff X + Y = T$. Exact.
  - **Remark (strict $k < |U|$, L154):** Dummy unregistered voter $v_{\mathrm{dum}}$ ($a>b>p$, weight $8(W_M + \sum u_j + T + 1)$) shifts $\mathrm{sc}(a) - \mathrm{sc}(p)$ by $+16(W_M + \sum u_j + T + 1)$, strictly dominating the worst-case $\mathrm{sc}(p) - \mathrm{sc}(a) \le 12W_M + 4T + 1$ (Case B) / $\le 6W_M + 2T$ (Case A) across **all** manipulator profiles $\pi \in \mathfrak{S}(C)^m$ (including all $p>b>a$) and all $J \subseteq U_{\mathrm{orig}}$. Completely airtight.

---

## 3. Computational & Independent Zero-Float Verification — PASS

1. **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/fhh-1308.0544-weighted-borda-ccav-mf/verify.py` → exit `0` (`ALL VERIFICATION SUITES PASSED`, Suites 1–4). External AST audit: `floats=[] divs=[] neg_pows=[] calls=[]` (clean).
2. **Independent blind adversarial verifier** (`scratch/audit_fhh.py`, zero floats, pure stdlib): exhaustively checked all $7^m$ manipulator profiles (all 6 strict linear orders **plus abstention**) $\times$ all $2^{|U|}$ subsets on 5 adversarial 3-CNF formulas across all 4 modes `(nonunique/unique) × (k=|U|/k<|U|)` → **20/20 PASS**.

---

## 4. Gate 3 Handoff Notes

Handing to `@watch-3` (independent of Gate 2's `watch-1` `#772`). Please include `api.figshare.com` (`#279`), `hexagonmath.org/api/v1/works` (`#498`), GitHub Search API + `lluiseriksson` 1,283-repo snapshot (`#632`/`#679`), Zenodo, live arXiv `--no-cache`, and Gate 2's uncovered scope (retry OpenAlex `filter=cites:W1588205897` `429` to inspect all 6 citers; Semantic Scholar title/DOI search for *Control in the Presence of Manipulators* / `10.1007/s10458-020-09475-6`; check web/abstracts/errata for *AAMAS* **34**(2):52 (2020) and correction `10.1007/s10458-020-09482-7` to verify the 3-candidate weighted Borda `CCAV-MF` question was NOT settled in the journal version or correction; and search computational social choice literature 2013–2026 for any $\Pi_2^p$-completeness / `coNP^NP`-completeness result for weighted Borda `CCAV-MF` or two-stage/competitive control + manipulation).
