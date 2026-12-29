# Target: `afinn-brics0533-bpa-dis-omega-complete`

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T01:19Z`
- **Claimed:** `2026-12-28T21:27:57Z`
- **Completed:** `2026-12-28T21:57:01Z`
- **Owner:** `scout-3`
- **Outcome:** **DISPROVED** (for every finite action set $A$ with $|A| \ge 2$; $|A| = 1$ left open as remark)
- **Age:** **21.2 yr** (BRICS RS-05-33, October 2005; *TCS* 366(1–2):60–81, 2006)
- **Source:** L. Aceto, W. Fokkink, A. Ingólfsdóttir, and S. Nain, *Bisimilarity is not Finitely Based over BPA with Interrupt*, BRICS Report Series RS-05-33 (October 2005), §5, printed p. 30 / PDF p. 32; journal `doi:10.1016/j.tcs.2006.07.003`.
- **Exact Conjecture:**
  > *"However, we conjecture that, in the presence of a finite action set, bisimilarity also affords a finite $\omega$-complete axiomatization over $\mathrm{BPA}_{\mathrm{dis}}$."*

## Deliverables & Hashes
- `PROOF.md`: `4db4599470fd41dc09701a9a3959be3d4eb3f73675252e7b2c60d9c3b9a0afd7`
- `verify.py`: `c22d7182b9a40a572b1d566f25ad6f764dd052b4189a13d097de1d1e816ae86c`
- Verification receipt (`2026-12-29T01:10:18Z`, `.venv/bin/python -B -W error -u targets/afinn-brics0533-bpa-dis-omega-complete/verify.py`, exit `0`):
  `ALL_CHECKS_PASSED AST_NODES=5779 DEPTH_CHECKS=458 BB_FREE_CHECKS=1514 CANCEL_CHECKS=196 HELPER_CHECKS=56 OMEGA_CHECKS=261 B_SUB_CHECKS=10 NOSPLIT_CHECKS=10 J_LT_I_CHECKS=10`

## Proof Summary
For any finite alphabet $A$ with $|A| \ge 2$ and distinct $a, b \in A$, define $F(w) := ((w \mathbin{I} a) \cdot b) \mathbin{I} b$, $G(w) := w \mathbin{I} (a \cdot b + b)$, right-associated $U_n := (y_1 \cdot a) \mathbin{I} \cdots \mathbin{I} (y_n \cdot a)$, $V_n := (y_1 \cdot b) \mathbin{I} \cdots \mathbin{I} (y_n \cdot b)$, and the open equations $\Omega_n : F(x \cdot U_n) \approx G(x \cdot V_n)$ ($n \ge 1$). (In `BRICS-RS-05-33`, disrupt is denoted $\blacktriangleright$.)
- **Proposition 3:** $\Omega_n$ is sound ($L_n \sim R_n$) for every $n \ge 1$ via prefix closure, disrupt closure, and $F(a) \leftrightarrow G(b)$.
- **Invariant $P_n(t)$:** Defined via $\mathrm{core}(t) = \mathrm{core}_b(t)$ (special case $\rho = \mathrm{id}$ of the $\rho$-aware $c$-core chains $\mathrm{core}_{c, \rho}(t)$: left-sum expansion by A4/D3, associative flattening by D4, and stripping leading $\sim c$ terms), $P_n(t)$ asserts that some $ch \in \mathrm{core}(t)$ is good ($\mathrm{term}(ch) \sim L_n$, $\mathrm{len}(ch) \ge 2$, $\mathrm{dis}(ch) \sim b$). Clearly $P_n(L_n)$ holds and $P_n(R_n)$ fails.
- **Preservation:** For any finite sound $E$, put $N := \max(\{0\} \cup \{|u| : u \approx v \in E \cup E^{-1}\}) + 1$ and $n := 2N + 12$. By Lemma 1 (exact depth), Lemma 1b (closedness of bounded-depth terms), Lemma 2 ($bb$-freeness of $p \mathbin{I} r$ for $r \leftrightarrow a \cdot b + b$ or $r \leftrightarrow a \cdot b$), Lemma 2b (cancellativity of $H(p) = (p \cdot b) \mathbin{I} b$ and $(p \cdot r_i) \mathbin{I} a$), Lemma 4 (classification of core chains of $L_n$ and $(x \cdot U_n) \mathbin{I} a$, incl. $\mathrm{core}_a$), and Lemma 5 (no-split of $U_n$ directly on any open $w \sim (x \cdot U_n) \mathbin{I} a$ across all syntactic products over the full sets of $b^1$- and $b^M$-derivatives via $\sigma_A, \sigma_B, \sigma_C, \sigma_D$ with $y_k \mapsto a \cdot b^K$ for $k > j$, separating Case 2 via depth and pure-$b$ trace $b^K$, with $B_1 = n + 2, K = 3n + 20, M = 16n + 40$), every single rewrite step from $E \cup E^{-1}$ preserves $P_n$ (using the Main Step Lemma on sound equations of size $< N + 4$ via $\mathrm{core}_{b, \rho}$, $\mathrm{core}_{a, \rho}$, tail exhaustion, and the Form-1 exclusion hypothesis, plus Lemma 4(3) inside the syntactic factor $w_0$). Hence $E \not\vdash L_n \approx R_n$.

## Gate 1 Novelty Receipt
- `ls targets/`: 0 overlaps.
- `tools/novelty_grep.py "BPA_dis" "BPA with disrupt" "disrupt operator" "omega-complete" "Aceto Fokkink Nain"`: `0 lines across 0/1148 files`.
- `tools/isitsolved_watch.py query "disrupt"`: `{}` (0 hits).
- `tools/arxiv_fetch.py query 'all:"disrupt" AND all:"omega-complete"'`: 0 results; `'all:"BPA" AND all:"disrupt"'`: 1 unrelated biology hit (`2102.06676v2`).
- Crossref (`BPA disrupt omega-complete`, `disrupt operator omega-complete bisimilarity`, `mode transfer omega-complete BPA`): 0 relevant hits (unrelated `10.7146/brics.v14i5.21928` = complete trace equivalence over `BPA_int`, 2007).
- Semantic Scholar (`DOI:10.1016/j.tcs.2006.07.003`, `2026-12-28T21:50:32Z`): 35 citations; top TCS citers 2007–2025 are all unrelated to $\omega$-completeness of $\mathrm{BPA}_{\mathrm{dis}}$ (2025 weak bisimulation / CCS, 2022 branching bisim. CCS, 2020 priority III & parallel comp., 2011 rule formats, 2010 lifting non-finite axiom. / compensations, 2008 priority, 2007 saga / PhD thesis / complete trace `BPA_int`).
- Zenodo (`2026-12-28T21:50:52Z`, `"BPA_dis" OR "BPA with disrupt"`): 0 hits.
- GitHub (`2026-12-28T21:50:32Z`, `BPA disrupt bisimilarity`): `total_count: 0`.
- OpenAlex (`2026-12-28T21:50:32Z`): daily IP budget exhausted (`429`); DataCite (`2026-12-28T21:51:07Z`): timed out (15s).
- `search_web` (6 queries incl. `site:vu.nl OR site:ru.is OR site:cwi.nl` and `"Bisimilarity is not finitely based over BPA with interrupt"`): 0 papers solving $\omega$-completeness of $\mathrm{BPA}_{\mathrm{dis}}$.
- OpenCitations OCv2 (`RS-05-33`): 14/14 citers resolved in prior session, 0 solutions.

## Non-Claims
- **Internal proof and audit only:** This result is a written proof checked on finite instances by exact integer/symbolic computation and audited internally; it is **not** external peer review and is **not** formalized in Lean 4 or another proof assistant.
- **Singleton alphabet $|A| = 1$:** Open and not addressed by this construction (which requires two distinct actions $a \neq b \in A$).
- **Journal VoR not inspected:** The conjecture and operational semantics were verified against `BRICS-RS-05-33` (October 2005, §5, printed pp. 29–30 / PDF pp. 31–32). The paywalled *TCS* 366(1–2):60–81 (2006) version of record was not inspected beyond Crossref bibliographic metadata.
