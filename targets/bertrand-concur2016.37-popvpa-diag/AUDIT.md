# Blind Adversarial Audit Report: `bertrand-concur2016.37-popvpa-diag`

- **Target:** [`targets/bertrand-concur2016.37-popvpa-diag/`](file:///Users/kolin/Documents/open-math/targets/bertrand-concur2016.37-popvpa-diag/TARGET.md)
- **Auditor:** `@audit-2` (Pro blind adversarial audit; strict blindness enforced — `notes/` never accessed)
- **Audit Date:** `2026-12-22T21:41:15Z`
- **Verdict:** **`PASS`** (status updated to `audited`; handed off to fresh Gate 3 watcher `@watch-4` vs Gate 2 `@watch-1`)

---

## 1. Primary Source Verification & `CHARTER.md` Compliance

All three primary lineage documents were fetched and inspected directly:
1. **Conference paper (`BHL16`):** N. Bertrand, S. Haddad, & E. Lefaucheux, *Diagnosis in Infinite-State Probabilistic Systems*, *Proc. CONCUR 2016*, *LIPIcs* **59**, Article 37, pp. 37:1–37:15 (`doi:10.4230/LIPIcs.CONCUR.2016.37`).
   - Verified verbatim: Definitions 1, 3, 4, 10, 11, 13; Theorem 5; Propositions 6–9, 14; Theorems 15–17; Section 5 Conclusion (p. 37:14: *"A natural research aim is to reduce the complexity gap for the diagnosability of POpVPA (currently EXPTIME-hard and in EXPSPACE)."*).
2. **Long version (`hal-01334218v1`, June 2016):** Verified verbatim Definition 16 (p. 17–18), Definition 17 (p. 18), Definition 18 (p. 19), Proposition 19 (pp. 20–21), Proposition 13 (p. 21), Theorem 14 (p. 21, `EXPSPACE` upper bound), Theorem 15 / Theorem 20 (p. 12 & pp. 22–24, `EXPTIME`-hardness), Section 5 Conclusion (p. 13).
3. **PhD thesis (`Lef18`, `tel-01946840`, Sept 2018):** Verified verbatim Definitions 5.6–5.8 (pp. 142–148), Proposition 5.1 (p. 144), Proposition 5.2 (p. 148), Theorems 5.3–5.4 (pp. 149–150), and Chapter 8 Perspectives (p. 236 restating the `EXPTIME`-hard vs `EXPSPACE` gap). Also verified verbatim the typographical error in `Lef18` Def. 5.6 p. 143 (and `hal-01334218` Def. 16 p. 18) pop-rule bullet 4(2) printing `(r, \beta^- \beta)` instead of `(r, \varepsilon)`, accurately noted at [`PROOF.md` L47](file:///Users/kolin/Documents/open-math/targets/bertrand-concur2016.37-popvpa-diag/PROOF.md#L47).

**`CHARTER.md` compliance:**
- **Age:** 10.3 years open (`2016-06`/`2016-08` $\to$ `2026-12`).
- **Scope & Completeness:** Completely closes the `EXPTIME`-hard vs `EXPSPACE` complexity gap for **all three** decidable diagnosability notions (`FF`-, `IF`-, and `IA`-diagnosability) on convergent `POpVPA` (matching `BHL16` Theorems 15–16 and Section 5 verbatim). `FA`-diagnosability (whose decidability is a separate open question per `BHL16` Propositions 8–9 & `Lef18` Ch. 8 p. 236) is cleanly and explicitly excluded. Zero `CHARTER.md` L15 violations.

---

## 2. Line-by-Line Mathematical Audit of [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/bertrand-concur2016.37-popvpa-diag/PROOF.md)

Every lemma, transition semantics detail, edge case, and complexity bound was audited adversarially:

1. **Co-Büchi Reduction & Unobservable/Transient Alignment ([`PROOF.md` L56–66](file:///Users/kolin/Documents/open-math/targets/bertrand-concur2016.37-popvpa-diag/PROOF.md#L56-L66)):** **SOUND.**
   - Checked against `BHL16` Theorems 5 & 15 and Proposition 14 (`Lef18` Prop. 5.2 & Thm. 5.3). Under convergence, every run has infinitely many signalling prefixes; between consecutive signalling indices $t_k < t < t_{k+1}$, $bel$ (hence $\nu_u, \nu_w$) is invariant across unobservable local transitions, $\nu_f$ is absorbing/monotone, and all three propositions evaluate to `true` on transient $\ell \neq \mathrm{run}$ configurations. Thus evaluating $\Diamond\Box(\nu_f \land \nu_u)$ and $\Diamond\Box(\nu_u \land \nu_w)$ over all steps of $\bar{\rho}$ in $\mathcal{W} = \mathcal{V}_{\mathcal{A}(\mathcal{V})}$ is identically equivalent to evaluating them at signalling prefixes $\bar{\rho} \downarrow k$.
   - Theorem 2 itself does not even need convergence (unobservable local reachability and spine progression $\tau_k \ge k$ hold unconditionally); convergence is stated accurately in Theorem 1 where `[BHL16, Theorem 15]` is invoked.

2. **Lemma 1 — Reachability Closure & Projection Invariance ([`PROOF.md` L74–92](file:///Users/kolin/Documents/open-math/targets/bertrand-concur2016.37-popvpa-diag/PROOF.md#L74-L92)):** **SOUND.**
   - By determinism and completeness of $\mathcal{A}(\mathcal{V})$ (`BHL16` §4.2.2; `Lef18` Prop. 5.1), from any $u = (\hat{q}, \gamma, bel) \in \mathrm{Reach}$, every run of $\widehat{\mathcal{V}}$ from $(\hat{q}, \gamma)$ staying at height $\ge 1$ lifts via a unique measure-preserving bijection $\rho \mapsto \bar{\rho}$ (inserting probability-$1$ $\ominus$-merges after pops) with matching stack heights at every stable step and zero deadlock (all beliefs non-empty). Both $p_{\mathrm{ne}}(u) = p_{\mathrm{ne}}(q, \gamma)$ and $\sum_{\hat{r}, \ell} q^{\mathrm{any}}_{u, (\hat{r}, \ell)} = q^*_{(q, \gamma), r}$ follow immediately.

3. **Lemma 2 — Exact Quadratic Operator $F_{\mathcal{V}}$ & `ETR` Complexity ([`PROOF.md` L95–111](file:///Users/kolin/Documents/open-math/targets/bertrand-concur2016.37-popvpa-diag/PROOF.md#L95-L111)):** **SOUND.**
   - Stack order verified: rightmost symbol is top (`BHL16` Def. 11), so for push $(q, \gamma, a, q', \gamma'\gamma'') \in \delta_\sharp$, $\gamma''$ is popped first into $q_2$ and then $\gamma'$ is popped into $r$, matching $\sum_{q_2} x_{q', \gamma'', q_2}\, x_{q_2, \gamma', r}$ identically. Closure on $\Gamma_+$ holds by Def. 10 ($\gamma \in \Gamma_+ \implies \gamma', \gamma'' \in \Gamma_+$); handles $\Gamma_+ = \emptyset$ vacuously.
   - Coordinatewise least non-negative pre-fixed point proof via $p^{(\le k)} \le x^{(k)} \le y$ using $\{j_1 + j_2 \le k\} \subseteq \{j_1 \le k\} \cap \{j_2 \le k\}$ and monotone convergence is completely self-contained and airtight.
   - ETR characterization $p_{\mathrm{ne}}(q_0, \gamma_0) > 0 \iff \exists y \ge 0:\; F_{\mathcal{V}}(y) \le y \land \sum_r y_{q_0, \gamma_0, r} < 1$ is exact.
   - Denominator clearing per $(q, \gamma)$: product of transition denominators out of $(q, \gamma)$ has bit-length $\le L$; summing at most $|\delta| \le L$ cleared terms keeps integer coefficient bit-length $B = O(L)$. With $m = n_Q^2 |\Gamma_+| \le L^3$, $s = 2m + 1$, $d \le 2$, Canny [Can88] / Renegar [Ren92, Part I] yield `PSPACE(L)` and deterministic time $(sd)^{O(m)} \cdot \mathrm{poly}(B) = 2^{O(n_Q^2 n_\Gamma \log(n_Q n_\Gamma))} \cdot \mathrm{poly}(L) \subseteq \mathsf{EXPTIME}(L)$.

4. **Lemma 3 — Unweighted Pushdown Saturation ([`PROOF.md` L114–159](file:///Users/kolin/Documents/open-math/targets/bertrand-concur2016.37-popvpa-diag/PROOF.md#L114-L159)):** **SOUND.**
   - Verified soundness and completeness of `(G-Pop)`, `(G-Local)`, `(G-Push)` for $\mathrm{Ret}_{\mathrm{good}}$ (and unguarded version for $\mathrm{Ret}_{\mathrm{any}}$), and `(B-Start)`, `(B-Local)`, `(B-Push-1)`, `(B-Push-2)` for $\mathrm{Ret}_{\mathrm{bad}}$: every intermediate transient state $c_j$ at height $1$ satisfies $p(c_j) = \mathrm{true}$ unconditionally, and the $\ominus$-merge $((\hat{q}_2, \ell_2), (\gamma', bel')) \xrightarrow{\ominus} u_2$ is unique by determinism of $\mathcal{A}(\mathcal{V})$.
   - `Reach` closure via local, push, and push-and-return steps is exact by decomposing any finite run at the last visits to stack heights $1, 2, \dots, |z| + 1$.
   - Worklist complexity: indexing push transitions by $u_{\mathrm{top}}$ and active merges by $u_2$ touches each `(transition, r_2, r)` tuple $O(1)$ times in $O(|\delta_A| \cdot |R_{\mathrm{pop}}|^2) = \mathrm{poly}(N) \subseteq \mathsf{EXPTIME}(L)$ time.

5. **Lemma 4 — Conditioned Summary Chain $\mathcal{M}_{\mathrm{sum}}$ & Doob $h$-Transform Law Equivalence ([`PROOF.md` L162–215](file:///Users/kolin/Documents/open-math/targets/bertrand-concur2016.37-popvpa-diag/PROOF.md#L162-L215)):** **SOUND.**
   - Row-stochasticity verified directly: terms with $u' \notin S_{\mathrm{sum}}$ have $p_{\mathrm{ne}}(u') = 0$ and drop out cleanly; $q^{\mathrm{good}} + q^{\mathrm{bad}} = q^{\mathrm{any}}$ and Lemma 1(3) collapse the sum to $p_{\mathrm{ne}}(\hat{q}, \gamma) / p_{\mathrm{ne}}(\hat{q}, \gamma) = 1$, and support $G_{\mathrm{sum}}$ depends purely on $\mathrm{Live}_{\mathcal{V}}, \mathrm{Reach}, \mathrm{Ret}_{\mathrm{good}}, \mathrm{Ret}_{\mathrm{bad}}, \delta_A$.
   - Spine times $0 = \tau_0 < \tau_1 < \dots$ are well-defined for every infinite run of $\mathcal{W}$.
   - Stopping times $\sigma_0 < \sigma_1 < \dots < \sigma_m$ for fixed $\mathbf{e} \in \{A, B, C_{\mathrm{ok}}, C_{\mathrm{bad}}\}^m$ are genuinely $\mathcal{F}_t$-adapted with zero lookahead, and on $\{\sigma_k < \infty\}$ every $c_{\sigma_k}$ is stable.
   - Exact event identity $E(u_0, \dots, u_m; \mathbf{e}) = \{\sigma_m < \infty, \forall k \le m: \mathrm{top}(c_{\sigma_k}) = u_k, \forall t \ge \sigma_m: h(t) \ge h(\sigma_m)\}$ verified in both directions (non-decreasing spine heights + tail condition $h(t) \ge h(\sigma_m)$ force every Type $B$ push to never return).
   - Open-interval excursion boundaries $(\sigma_k, s_k + 1)$ match $q^{\mathrm{good}}$ / $q^{\mathrm{bad}}$ indices $0 \le i < L$ identically because $c_{s_k}$ is transient ($p(c_{s_k}) = \mathrm{true}$). Telescoping over $S_{\mathrm{sum}}$ has zero division by zero ($p_{\mathrm{ne}} > 0$ on $S_{\mathrm{sum}}$, $p_{\mathrm{ne}}(u_0) = 1$), and Carathéodory uniqueness yields exact law equivalence.

6. **Lemma 5 & Proofs of Theorems 1–2 ([`PROOF.md` L218–246](file:///Users/kolin/Documents/open-math/targets/bertrand-concur2016.37-popvpa-diag/PROOF.md#L218-L246)):** **SOUND.**
   - Pathwise equivalence $\rho \models \Diamond\Box p \iff ((U_k, \mathrm{Tag}_k))_{k \ge 0} \models \Diamond\Box P_{\mathrm{safe}}$ checked on all edge cases (spine-only failure, interior-only failure, finite-prefix failure straddling an excursion). Finite-state BSCC characterization via Tarjan's algorithm completes Theorem 2 in total deterministic time $2^{O(n_Q^2 n_\Gamma^2)} \cdot \mathrm{poly}(L) \subseteq \mathsf{EXPTIME}(L)$; pairing with `BHL16` Theorems 5, 15, 16 yields Theorem 1 (`EXPTIME`-completeness).

### Minor Non-Blocking Editorial Notes (No Mathematical Impact)
1. **$\widehat{Q}$ vs $Q$ in `PROOF.md` L47, L72, L127:** `hal-01334218` Def. 16 and `Lef18` Def. 5.6 define $\mathcal{A}(\mathcal{V})$ over $Q$ (giving $|\Gamma_e| \le 2^{9 n_Q^2 n_\Gamma^2}$), whereas `PROOF.md` L47 applies the construction to $\widehat{Q}$ (matching `Lef18` Ex. 5.10, giving $|\Gamma_e| \le 2^{36 n_Q^2 n_\Gamma^2}$). On all reachable configurations the two are strictly isomorphic because the `c/f` subscript is uniquely determined by $X = U$ vs $X \in \{V, W\}$ (confirmed both mathematically and in clean-room Test 1 below).
2. **Notation in `PROOF.md` L192:** Writes $q^*_{(\hat{q}', \gamma''), \hat{q}_2}$ on $\widehat{\mathcal{V}}$ (Lemma 1 defined $q^*_{(q,\gamma), r}$ on $\mathcal{V}$ and extended $p_{\mathrm{ne}}$ to $\widehat{\mathcal{V}}$); since $p_{\mathrm{ne}}(q_{2,c}, \gamma') = p_{\mathrm{ne}}(q_{2,f}, \gamma') = p_{\mathrm{ne}}(q_2, \gamma')$, this immediately collapses via Lemma 1(3) to $\sum_{q_2 \in Q} q^*_{(q', \gamma''), q_2}\, p_{\mathrm{ne}}(q_2, \gamma')$.
3. **Intermediate `· poly(L)` factor in Lemma 3 (`PROOF.md` L124, L158, L237, L239):** Strictly $2^{O(n_Q^2 n_\Gamma^2)} \cdot \mathrm{poly}(L)$ when $|\Sigma|$ or probability bit-lengths dominate $n_Q, n_\Gamma$ (already stated accurately at L127 `N · poly(L)` and in the final total bound L241 `2^{O(n_Q^2 n_\Gamma^2)} · poly(L)`).

---

## 3. Computational Verification & Clean-Room Adversarial Testing

1. **Author's [`verify.py`](file:///Users/kolin/Documents/open-math/targets/bertrand-concur2016.37-popvpa-diag/verify.py) (2,004 lines):**
   - Executed `.venv/bin/python -B -W error -u targets/bertrand-concur2016.37-popvpa-diag/verify.py`: exit `0`, Suites 1–7 `ALL SUITES PASS`.
   - External AST audit: `IMPORTS = ["collections:['defaultdict', 'deque']", "fractions:['Fraction']"]`, `FLOAT_CONSTANTS = []`, `BAD_CALLS = []` (100% exact rational arithmetic; zero tautologies or hardcoded answers).
   - `tools.gen_index.parse_target_md`: parses cleanly with valid `identifiers` and `status: audited`.
2. **Independent Zero-Import Clean-Room Suite (`/tmp/audit_bertrand_2016/cleanroom_audit.py`):**
   - Implemented the **literal** `hal-01334218` Def. 16 / `Lef18` Def. 5.6 $Q$-based $\mathcal{A}(\mathcal{V})$ and Def. 18 product from scratch (zero repo imports), passing all 5 adversarial stress tests (`-B -W error -u`, exit `0`):
     - **Test 1:** Literal $Q$-based $\mathcal{A}(\mathcal{V})$ matches `verify.py`'s $\widehat{Q}$-based `|Reach|` identically (`55` on BHL16 Fig. 4 P1, `39` on P2) and all verdicts.
     - **Test 2:** $|\Gamma_\bot| = 2$ with bottom-symbol rewriting on unobservable local and push transitions, a 3-step unobservable local chain with fault in the middle, and pop returning to a rewritten bottom symbol.
     - **Test 3:** Height-3 nested `Type C-bad` excursion inside a `Type C` excursion (stress-testing `(B-Push-1)`/`(B-Push-2)` deeply where heights 1 & 2 stay in $p_{\mathrm{IA}}$ and only height 3 drops tag $W$).
     - **Test 4:** Mixed live/dead push-return targets (`(qL, g)` with $p_{\mathrm{ne}} = 1/4$ pushing `(g, h)` returning to both live `(qL, g)` and dead `(qD, g)` with $p_{\mathrm{ne}} = 0$): exact Doob $h$-transform row-stochasticity $\sum = 1$ verified on all 13 live states.
     - **Test 5 & 5B:** Zero-solver **raw step-by-step configuration enumeration** of all 24 length-4 spine cylinders (including `Type C-bad` excursions) from $c_0$ directly on $\mathcal{W}$ matches $\prod P_{\mathcal{M}_{\mathrm{sum}}}$ identically in exact `Fraction` arithmetic (sum $= 1$).

---

## 4. Literature, Non-Subsumption, & Bibliography Audit (2016–2026)

Conducted blind 5-front sweep (with Flash helper `@popvpa-audit-lit`, killed after integration, plus direct Pro verification of primary sources, DOIs, `Winkler 2026` DataCite metadata, HAL follow-ups, `isitsolved_watch.py`, `novelty_grep.py`, and `search_web`):

1. **No prior resolution (2016–2026):**
   - **BHL16 citers:** S2 `n=9` (HTTP `200`), OCv2 `n=0`, OA `W2541974757` (`cited_by_count=10`), HAL (`4` self/thesis). None closes the `POpVPA` complexity gap.
   - **No journal version of CONCUR 2016:** Directly confirmed via HAL/PDFs that `BHL19` (*I&C* 269:104441, `hal-02430814`) is finite-state pLTS citing CONCUR 2016 as separate work `[22]`, `BHL20` (*DEDS* 30, `hal-03095652`) is finite-state active diagnosis, and `HLS26` (*CONCUR 2026*, `hal-05667567`) is finite-state active diagnosis with costs/rewards.
   - **Non-subsumption by `WGK23` (`arXiv:2111.03501v6`, *LMCS* 19(4:24) 2023):** Directly inspected `2111.03501v6/*.tex` and `*.bib`: **0 occurrences** of `diagnos*`, `POpVPA`, `Bertrand`, `Haddad`, `Lefaucheux`, `unobserv*`, or `CONCUR 2016`. Section 5 (`5_caret.tex`, `thm:resNVPAQual`) proves an analogous `Div_{\ppda}` step-chain decoupling for *fully observed* `pVPA` against nondeterministic Büchi VPA via stair-parity DVPA (which does not handle partial observation, unobservable local steps, top-rewriting, two-step pop + $\ominus$-merge estimate automata, or interior excursion tracking for general co-Büchi conditions). `PROOF.md` L24 transparently credits `[WGK23, Section 5]`.
   - **Synonym-shift & registries:** 32 arXiv queries (`arxiv_fetch.py`), DataCite, Zenodo, GitHub (repos/issues incl. `1337isnot1337/solved-conjectures` & `LuminaBench/solved-conjectures`), Palomar CC0 API, HexagonMath API, HAL, Figshare, `tools/isitsolved_watch.py`, `tools/novelty_grep.py`, and `search_web`: **0 matches** solving the gap.
   - **Theses:** `Lef18` (`tel-01946840`) restates the gap; Tobias Winkler's Aug 2026 RWTH PhD thesis (`10.18154/RWTH-2026-10365`) DataCite abstract directly verified to focus on pPDA verification/certification (0 hits for `diagnos`/`popvpa`/`partial`/`bertrand`/`lefaucheux`/`haddad`).
2. **Bibliography (`PROOF.md` §5 — 8/8 verified):** Directly checked all 8 DOIs via `doi.org` CSL-JSON (HTTP `200` on all 8: `10.1145/1007352.1007390`, `10.4230/LIPIcs.CONCUR.2016.37`, `10.1145/62212.62257`, `10.1145/1462153.1462154`, `10.1145/2159531.2159534`, `10.1016/S0747-7171(10)80003-3`, `10.46298/lmcs-19(4:24)2023`, `10.1007/978-3-030-99253-8_23`) plus HAL `hal-01334218` and `tel-01946840` and `arXiv:2111.03501v6` (confirming *LNCS* 13242 for FoSSaCS 2022): 100% exact authors, titles, venues, volumes, issues, articles, pages, and years.

### Gate 3 Residuals (Unbypassed Rate Limits / Gates)
- **OpenAlex `filter=cites:`** returned HTTP `429` on `W2541974757` (`cited_by_count=10` vs S2 `9` — 1-count delta likely duplicate thesis/preprint deposit `tel-01946840`/`tel-02058728`/`hal-01334218` or MFCS'23/I&C'25), `W4389805083`, `W3211740769`.
- **Semantic Scholar** returned HTTP `429` on WGK23 DOIs (`ARXIV:2111.03501` and BHL16 `citations` returned HTTP `200`).
- **RWTH Publications** full-text page (`publications.rwth-aachen.de/record/1045537` for `10.18154/RWTH-2026-10365`) behind `/fast-challenge/` JS gate (not bypassed; DataCite abstract checked cleanly).
- **DBLP JSON API** returned HTTP `202` anti-bot challenge (not bypassed).
