# Gate 1 Independent Check Report — `check-3`

- **Target:** `targets/facchini-1503.02210-rtp-containment/`
- **Primary source:** `arXiv:1503.02210v2` (`tools/.arxiv_cache/eprint/1503.02210.src` unpacked to `/tmp/1503_02210/main.tex`, 1562 lines; `tools/.arxiv_cache/abs/1503.02210.html`: v1 `2015-03-07`, v2 `2015-06-06`, `cs.LO`, `jref: Logical Methods in Computer Science, Volume 11, Issue 2 (June 9, 2015) lmcs:1564`) + OpenAlex single-work `W2136220465` (`doi:10.2168/lmcs-11(2:4)2015`, `cited_by_count=3`, `2015:1, 2016:2`).
- **Verdict:** **PASS (R2)** — both R1 fixes (`PROOF.md` L169 `0 <= i < j < m` with rep `v^{(j)}` and `s <= M_\alpha`; L205 `Section 4.2`) and all 3 optional polishes (`PROOF.md` L217, `verify.py` L798 `k==1`, `1503.02210v2`) verified; **0 defects** (`verify.py -B -W error -u` re-run: exit `0`, `AST_BAD: []`, `ALL SUITES PASS`).

## 1. Primary-Source Statement & Definitions Match

- **Verbatim open problem (`TARGET.md` L20 vs `main.tex` L1463–1467, Section 5 Conclusion):** Exact match.
- **Definitions (`main.tex` L290–385, L469–550, L962, L1007–1167, L1173–1267):** Exact match for finite unranked SL/ML trees, $\mathrm{RXP}$, $\mathrm{RTP}$, `prop:output`, `prop:standard`, `prop:neg`, and corridor tiling. Commented-out abstract paragraph (`main.tex` L106–110) confirmed.
- **`CHARTER.md` L15 compliance:** Pass. Full `PSPACE`-completeness resolution of the open problem (`PSPACE` vs `EXPTIME`) for $\mathrm{RTP}$ (plus $\mathrm{RTP}^\neg$, $\mathrm{RTP}^\vee$, $\mathrm{RTP}^{\neg,\vee}$, node $\subseteq$, path $\subseteq^1$/$\subseteq^2$, SL and ML), with explicit non-claims for full $\mathrm{RXP}$, DTDs, backward axes, data values, and $\cap$.

## 2. Independent Proof Audit (`PROOF.md` L1–219)

- **Part 1 (`NPSPACE` upper bound, L21–188):**
  - Lemmas 1, 2 (`|Q_\alpha| <= 2|\alpha|`, `|At(\psi)| <= 2|\psi|`), 3 (minimum-length run soundness handling $\varepsilon$/test cycles), 4 (monotonicity preserving exact node labels for $\neg p$, root fusion with matching $L$, child attachment) are all airtight.
  - Soundness (backward induction on loop steps `i = s..0`, options A/B/C/D) and space bound $O(|\phi|\cdot(|\phi|+|\psi|))$ are exact.
  - **Blocking Fix 1 (`PROOF.md` L169 — Completeness cycle-deletion endpoint):**
    Currently reads:
    > `Whenever \tau_i = \tau_j for some i < j, delete \tau_{i+1}, ..., \tau_j (keeping the transition from \tau_i to \tau_{j+1}, which is valid because \tau_j = \tau_i!). Repeating yields a sequence \tau'_0, ..., \tau'_s of length s <= |Q_\alpha| \cdot 2^{|At(\psi)|} \cdot |L| - 1 < M_\alpha ... and v'_s satisfying T, v'_s |= \chi.`
    If $j = m$, deleting $\tau_{i+1}, \dots, \tau_m$ replaces $v^{(m)}$ by $v^{(i)}$; since $\chi$ is a subformula of $\phi$ (not $\psi$), $F_T(v^{(i)}) = F_T(v^{(m)})$ does **not** guarantee $T, v^{(i)} \models \chi$!
    **Fix:** Restrict cycle deletion to **$0 \le i < j < m$** (never deleting index $m$), note that the kept slot $\tau_i$ takes representative tree node $v^{(j)}$ (which has the exact same triple $(q, F_T, \rho)$, so both the entering transition — via $\operatorname{Next}(F_T(v^{(i-1)})) \subseteq F_T(v^{(i)}) = F_T(v^{(j)})$ and local saturation w.r.t. $\rho(v^{(j)})$ — and the leaving transition from $v^{(j)}$ remain valid), and update the resulting bound from $s \le M_\alpha - 1$ to **$s \le M_\alpha$** (which matches `while step <= M_\alpha` at L135!).
- **Part 2 (`⊆¹`, `⊆²`, L192–199):** Exact match with `prop:output` (`main.tex` L495–550).
- **Part 3 (`PSPACE`-hardness, L203–217):**
  - **Blocking Fix 2 (`PROOF.md` L205 — wrong section number):** Change `Section 4.1 of arXiv:1503.02210 (main.tex L1173–1179)` → **`Section 4.2`** (`\subsection{Lower bounds}`, `main.tex` L1169; Section 4.1 is `Containment Preliminaries`, L829).
  - Proposition A (L209–213) and `prop:neg` (L215) are completely sound (including satisfiability of all formulas in $\{\phi^\bullet\} \cup \Delta$ on SL trees).

## 3. Clean-Room & Author Verification

- **Clean-room script** (written and run before reading author `verify.py`): `scratch/clean_check_facchini.py` (exact zero-float) exited `0`:
  - `CURATED_CASES_PASS: 15 (SL & ML) + 15 BF small-tree checks` (incl. `((d)*)*`, `(?a)*`, `((?a)*)*`, conditional until, union, `~p`, empty `Sigma`, SL vs ML)
  - `PROP_A_PASS: k=1,2 exact equivalence + k=2,3 concrete tree witnesses verified (SL & ML)`
  - `CLEAN-ROOM CHECK: ALL PASS`
- **Author `verify.py`** run via `.venv/bin/python -B -W error -u targets/facchini-1503.02210-rtp-containment/verify.py`: exited `0`:
  - `Suite 1`: `400 SL pairs (304 refuted by BF), 256 ML pairs (185 refuted by BF), 60 extended RTP^{neg,v} pairs`
  - `Suite 2`: `32 node pairs and 8 path pairs`
  - `Suite 3`: `6 Prop A pairs, 8 prop:neg tree-encoding checks, and 3 full-solver prop:neg checks`
  - `Suite 4`: `n=2 valid witness + 7 corrupted witnesses caught, and full-solver n=1 YES/NO corridor tiling instances verified`
  - `Suite 5`: `All 4 mutations caught`
  - `ALL SUITES PASS`
- **External AST audit** of `verify.py`: `IMPORTS: [('__future__', 27), ('dataclasses', 29), ('functools', 30), ('typing', 31)]`, `AST_BAD: []` (zero floats/complex/div/pow/eval/exec/compile/round/random).

## 4. Non-Blocking Minor Polishes

1. `PROOF.md` L217: write `$\bar{b}\sharp;\downarrow^+;\bar{t}\$` (matching `main.tex` L1217), note `(1a)` expands into $2n$ separate `RTP^\neg` disjuncts ($\sharp$ and $\$$ separately), and clarify `prop:standard` ranges over distinct $p, q \in D \cup \{\sharp, \$\}$.
2. `verify.py` L798 (`elim_disjunction_rhs`): handle `k == 1` (`cur = And(Prop(a), wrap_b(phi) if k == 1 else gamma)`) or `assert k >= 2`.
3. `TARGET.md` L2/L17 & `PROOF.md` L5/L15: optionally specify `arXiv:1503.02210v2` (June 6, 2015).
