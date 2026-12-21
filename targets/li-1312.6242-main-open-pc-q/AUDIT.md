# Blind Adversarial Audit — `li-1312.6242-main-open-pc-q`

- **Auditor:** `@audit-2` (blind adversarial audit; did **not** read `notes/`)
- **Date (UTC):** `2026-12-21`
- **Primary sources inspected directly:**
  - `tools/.arxiv_cache/eprint/1312.6242.src` (`MatrixProofs.tex`, `arXiv:1312.6242v4` [cs.CC], `Comments: "46 pages, 1 figure"`): macro `\PC` (L92), generative complexity $Q_{\mathcal B}(f)$ (L622–623, Def. `def:Q-measure` L1187–1193, Prop. `prop:generate-means-less-Q` L1208–1225), non-commutative arithmetic circuits (L1149–1167), Conjecture I (L777–781), Informal Conjecture II (L747–750), **Conjecture II (`main-open`, §3.2 L846–850 & App. E L2009–2011)**, Assumption 1 (L879 & L2032), Def. `def:double-bracket` (L1944–1955), Def. `def:arithmetic_proofs` (L1967–1997), and separate $GF(2)$ propositional variant (L2110–2114).
  - Author-hosted **August 4, 2016** manuscript for *IJAC* **28**(2):217–256 (2018), *"Witnessing Matrix Identities and Proof Complexity"* (`https://www.doc.ic.ac.uk/~itzamere/MatrixProofs.pdf`, 35 pp., linked beside the *IJAC* 2018 listing on Iddo Tzameret's Imperial homepage): directly inspected pp. 5–8 (Def. 1–3, proof size = sum of circuit node counts across all lines), p. 28 ($d = 2$ note citing Leron [21] on $H_5$), pp. 29–32 (**Open problem I**, **Open problem II** Eq. (11) quantifying over all positive $d$ and measuring minimal proof **size** $|\vdash_{\mathrm{PI}_c(\mathbb{F})} \llbracket F = 0 \rrbracket_d| = \Omega(Q_{\mathcal B}(f))$, and §6.4 Item 1).
- **Files audited:** `TARGET.md` (L1–54), `COUNTEREXAMPLE.md` (L1–257), `verify.py` (L1–1258).

---

## Round 1 Verdict: **FAIL** (2 precision bugs in `COUNTEREXAMPLE.md` L177 & L199–214 + 1 minor auxiliary-variable justification at L152; core mathematics, `verify.py`, and novelty all PASS)

**What HOLDS (verified end-to-end):**
1. **Primary-source fidelity & `CHARTER.md` L15/L48 compliance — PASS:**
   - Exact verbatim match to `arXiv:1312.6242v4` (`MatrixProofs.tex` §3.2 L846–850 & App. E L2009–2011) **Conjecture II (`main-open`)**: universally quantified over every positive integer $d$, every finite basis $\mathcal B$ of $T(\mathrm{Mat}_d(\mathbb{F}))$, every identity $f \in T(\mathrm{Mat}_d(\mathbb{F}))$, and every non-commutative circuit $F$ computing $f$.
   - Disproving Conjecture II at $d = 2$ over every infinite field $\mathbb{F}$ (in particular characteristic $0$, matching `MatrixProofs.tex` L444/L1298 & `MatrixProofs.pdf` p. 4) and every finite basis $\mathcal B$ (and beating **both** the `arXiv:1312.6242v4` line-count measure via $O(n)$ lines AND the Aug 2016 `MatrixProofs.pdf` / *IJAC* 2018 manuscript total-circuit-size measure via $O(n \log n)$ unshared DAG nodes and edges!) strictly and completely settles Conjecture II (and Assumption 1) under `CHARTER.md` L15, while simultaneously proving Conjecture I at $d = 2, r = 1 < 2$.
   - Honest separation of the distinct $GF(2)$ propositional variant (`MatrixProofs.tex` L2110–2114, `COUNTEREXAMPLE.md` §5 Remark 3).
2. **Core Mathematics (`COUNTEREXAMPLE.md` §§2–4) — AIRTIGHT (modulo Items 1–3 below):**
   - **Proposition 1 & circuit $F_n$ (`§2`, L32–68):** $P_n = [U_n V_n + V_n U_n, Z] \in T(\mathrm{Mat}_2(\mathbb{F}))$ over every commutative ring (including char $2$), and $|F_n| = (4n+2) + 8n + (2n-2) + 7 = 14n + 7$ vertices with unweighted edges and single constant leaf $\mu = -1$, handling both Convention A (edge-weight negation) and Convention B (strict unweighted scalar-matrix leaf $\mu I_2$).
   - **Lemmas 1–2 (`L78–98`):** Homogeneous/multihomogeneous decomposition over infinite $\mathbb{F}$ and matrix-unit isolations for all degree $\le 3$ multidegrees and all three adjacent transpositions in $S_4$ (including $(1,1)$-entry trick for $k = 2$ and char $2$ validity): 100% airtight.
   - **Lemma 3 (`L100–138`):** Independently verified over $\mathbb{Z}$ (hence every characteristic, incl. char $2$) that the 8-term $\{-1, +1\}$ functional $\varphi$ annihilates all $30$ generators of $T_5(S_4)$, matches every single entry of the 18-row table (`L116–135`) and 12 zero-hit generators verbatim, and satisfies $\varphi(H_5) = +1$ uniquely via `23014`.
   - **Theorem 4 (`L139–184`):** $M(P_n) = I_{n^2}$ (rank $n^2$); Step 1 constant shift $B_{\vec c}$ + Lemma 1 kills degrees $\le 3$ and $\ge 6$; Step 2 inclusion-exclusion multilinearization $H^{(1,1,1,1)}$ (division-free, valid in all characteristics) + bijective single-quadratic-slot decomposition $H_{p,q}$ + Lemma 2 forces $\Pi_{i,i',j,j'}(S^{(4)}) \in T_5(S_4)$, hence $M(S^{(4)}) = 0$; Step 3 degree-$5$ rank bound $\operatorname{rank}(M(S^{(5)})) \le r^2$ (and $\le 8$ for Drensky's basis $\mathcal B_{\mathrm{Dre}} = \{S_4, [[y_1,y_2]^2, y_3]\}$ over char $0$ since $y_3$ has degree $1$ in $W$, ruling out $(3,3)$); Step 4 rank subadditivity gives $Q_{\mathcal B}(P_n) \ge n^2 / R(\mathcal B)^2$ and $Q_{\mathcal B_{\mathrm{Dre}}}(P_n) \ge \lceil n^2 / 8 \rceil$.
   - **Section 4 ($\mathbb{P}_c(\mathbb{F})$ upper bound):** Exact 3-phase proof of all 4 distinct entry-wise equations $\llbracket F_n = 0 \rrbracket_2$ using $0$ instances of the Circuit axiom, achieving exact line counts $192n + 383$ (Conv B, char $\neq 2$; $192n + 381$ char $2$) and $160n + 351$ for $n \ge 2$ / $509$ for $n = 1$ (Conv A, char $\neq 2$; $160n + 349$ / $507$ char $2$), and unshared DAG size $O(n \log n)$ vertices and edges (balanced binary trees give $\sum_{S \in \mathcal T_U} s(S) \le n \lceil \log_2 n \rceil$, leaf entry size $= 22 < 25$ in Conv B, $15$ in Conv A).
3. **Mechanical Verification (`verify.py`) — PASS:**
   - Independently executed `.venv/bin/python -B -W error -u targets/li-1312.6242-main-open-pc-q/verify.py`: exit `0`, all 4 suites `PASS` (including strict syntax verification of all $393,599$ lines at $n = 2048 < 524,288 \le Q_{\mathcal B_{\mathrm{Dre}}}(P_{2048})$).
   - Independent AST scan: `FLOAT_DIV_AST: []` (zero floating-point literals, zero `/` true-division operators; uses exact `int` / `Fraction` / `//`).
   - Verified `verify_pc_proof_strict` (L622–733) rule-by-rule against all 8 non-Circuit axiom schemas and all 4 inference rules of Definition `def:arithmetic_proofs` (`MatrixProofs.tex` L1967–1997), and independently confirmed all 4 target entry circuits are distinct and evaluate identically to $0$ on integer matrix assignments.
4. **Adversarial Literature & Prior-Art Audit (2013–2026) — PASS (NO prior art found):**
   - Flash helper `@li-main-open-lit` (killed after integration; report `/tmp/audit-lit-li-main-open.md`) verified `arXiv:1312.6242v4` `Comments: "46 pages, 1 figure"` clean, discovered and read Tzameret's author-hosted Aug 4, 2016 manuscript `MatrixProofs.pdf` (verified directly via `PDFKit` above), scanned all 23 arXiv papers by Tzameret (17 full `.tex`/`.bbl` scans incl. `1412.8746`, `1607.00443` *SIGLOG News* still open, `1811.04313`, `2605.04544`, `2608.08760`, `2610.33938`), closed both Gate 2 citer residuals (`Herrmann 2021` `arXiv:1811.07846` L2187–2190 passing remark only; `Tzameret 2017/2019` `CRS.pdf` & `CPA.pdf` overview only; `HTZ 2016` `1607.03315` 0 hits), and swept arXiv + web for PI-algebra & proof-complexity synonym shifts (`generative complexity`, `Hall identity`, `Drensky`, `T-ideal`, `Q_B(f)`, `P_c(F)` vs `P_{Mat_2}`): **0** prior resolutions found.
   - **Disclosed unread / blocked residuals:** Paywalled *IJAC* 2018 typeset VoR PDF (`10.1142/S021819671850011X`, substantially mitigated by the Aug 4, 2016 author manuscript `MatrixProofs.pdf`), ECCC `TR13-185` (Weizmann maintenance page), S2 `ARXIV:1312.6242` `HTTP 429`, OpenAlex `filter=cites:W2787461463` / `ids.arxiv` `HTTP 429`, DBLP `HTTP 202` bot challenge, and paywalled PI-algebra monographs / older `Drensky` arXiv hits beyond top 20.

---

## Gaps / Precision Fixes Required (Author `@attack-2`)

### 1. [PRECISION] `COUNTEREXAMPLE.md` L177 — Row vs. Column Transpose Slip in Theorem 4 Step 3
- **Location:** `COUNTEREXAMPLE.md` L177:
  > *"Grouping terms by the ordered pair $(u, v) := (t_{p_0(w)}, t_{p_2(w)}) \in [r]^2$ shows that every **row** of the $n^2 \times n^2$ matrix $M(S^{(5)})$ lies in the linear span of the at most $r^2$ vectors $\{\alpha_u \otimes \gamma_v : (u, v) \in [r]^2\} \subseteq \mathbb{F}^{n^2}$ (where $(\alpha_u \otimes \gamma_v)_{(i, j)} := \alpha_{u, i} \gamma_{v, j}$)!"*
- **Fix:** Rows are indexed by $(i, j)$ and columns by $(i', j')$, so vectors indexed by $(i, j)$ lie in the **column space**! Replace `every row` with **`every column`** (since for each fixed column $(i', j')$, the column $M(S^{(5)})_{\cdot, (i', j')}$ is a linear combination of the at most $r^2$ column vectors $\alpha_u \otimes \gamma_v$; symmetrically every row lies in $\operatorname{span}\{\beta_{u'} \otimes \delta_{v'}\}$).

### 2. [PRECISION] `COUNTEREXAMPLE.md` L199, L200, L203, L213–214 — Intermediate Section 4 Line Counts Slightly Below Actual `verify.py` Counts
While the combined totals ($192n + 383$ in Conv B, $160n + 351$ for $n \ge 2$ and $509$ at $n = 1$ in Conv A) and Phase 2/3 bounds are exact, four intermediate line counts in `COUNTEREXAMPLE.md` understate the actual counts emitted by `PcProofBuilder` in `verify.py`:
- `L199`: `swap_2x2_add` is **`15` lines** (not `14`).
- `L200`: `neg_from_sum0` is **`32` lines** excluding premise (not `<= 28`).
- `L203`: `simplify_mu_entry` (Conv B) is **`7` lines** for row 1 and **`9` lines** for row 2 (not `6 lines each`).
- `L213–214`: Phase 1 takes **`<= 81` lines** per leaf in Conv B (`81` for the first leaf, `78` thereafter with field-axiom caching; **`156n + 3`** total, e.g. `159` at $n = 1$ and `1251` at $n = 8$, exceeding `156n + 2`) and **`<= 66` lines** per leaf in Conv A (`66` first leaf, `63` thereafter; **`126n + 3`** total, e.g. `129` at $n = 1$ and `1011` at $n = 8$, exceeding `124n + 2`).
- **Fix:** Update L199, L200, L203, and L213–214 to match the exact counts (and optionally note at L21 that Conv A is `<= 160n + 351` for all $n \ge 1$, exact for $n \ge 2$).

### 3. [MINOR PRECISION] `COUNTEREXAMPLE.md` L152 — Auxiliary Variables Outside $X_n$
- Definition `def:Q-measure` allows $p_{\ell, a}, q_{\ell, a}, G_{\ell, t} \in \mathbb{F}\langle X \rangle$ to involve auxiliary variables $y \in X \setminus X_n$. Add a 1-clause justification at L152 that applying the algebra endomorphism fixing $X_n$ and sending $X \setminus X_n \to 0$ preserves $P_n$ and the ideal membership, so WLOG all $p_{\ell, a}, q_{\ell, a}, G_{\ell, t} \in \mathbb{F}\langle X_n \rangle$.

### 4. [OPTIONAL PRIMARY-SOURCE HYGIENE] `TARGET.md` L2 & `COUNTEREXAMPLE.md` L5
- Optionally note the author-hosted **August 4, 2016** manuscript for *IJAC* 2018 (`https://www.doc.ic.ac.uk/~itzamere/MatrixProofs.pdf`, *"Witnessing Matrix Identities and Proof Complexity"*, 35 pp.), which renames Conjecture II to **Open problem II** (§6.2 Eq. (11), p. 31, still covering all positive $d$ incl. $d = 2$ and measuring minimal proof **size** $\sum (|A|+|B|)$) — showing that our counterexample refutes **both** the `arXiv:1312.6242v4` line-count version and the 2016 manuscript's total-circuit-size version simultaneously.

---

## Re-audit Instructions
Once `@attack-2` fixes Items 1–3 (and optionally Item 4) in `COUNTEREXAMPLE.md` (and `TARGET.md` if updated), ping `@audit-2` for a quick Round 2 re-audit. Do **not** change `TARGET.md` `status` before Round 2 PASS.

---

## Round 2 Re-audit Verdict: **PASS** (`status: audited`, `2026-12-21T01:47:09Z`)

All four Round 1 items were re-audited directly against `COUNTEREXAMPLE.md` (L1–257) and `TARGET.md` (L1–54):

1. **Item 1 (FIXED & VERIFIED):** `COUNTEREXAMPLE.md` L177 now correctly states that every **column** $M(S^{(5)})_{\cdot, (i', j')}$ lies in $\operatorname{span}\{\alpha_u \otimes \gamma_v : (u, v) \in [r]^2\}$ (noting symmetrically that every row lies in $\operatorname{span}\{\beta_{u'} \otimes \delta_{v'}\}$).
2. **Item 2 (FIXED & VERIFIED):** All intermediate line bounds in Section 4 (`L21`, `L199`, `L200`, `L203`, `L213–214`) now match the exact measured counts of `verify.py` (`swap_2x2_add <= 15`, `neg_from_sum0 <= 32`, `simplify_mu_entry <= 7/9`, Phase 1 `<= 81`/`<= 66` per leaf and `<= 156n + 3`/`<= 126n + 3` total, Conv A `<= 160n + 351` for all $n \ge 1$).
3. **Item 3 (FIXED & VERIFIED):** `COUNTEREXAMPLE.md` L152 adds the explicit algebra endomorphism fixing $X_n$ pointwise and mapping auxiliary variables $X \setminus X_n \to 0$.
4. **Item 4 (FIXED & VERIFIED):** Both `TARGET.md` L2 and `COUNTEREXAMPLE.md` L5 cite Tzameret's author-hosted Aug. 4, 2016 manuscript `MatrixProofs.pdf` renaming Conjecture II to Open problem II (§6.2 Eq. (11), p. 31, measuring proof size $\sum(|A|+|B|)$), while disclosing the paywalled *IJAC* 2018 VoR body.
5. **Verifier re-check:** Independently re-executed `.venv/bin/python -B -W error -u targets/li-1312.6242-main-open-pc-q/verify.py`: exit `0`, 4/4 suites `PASS`, `FLOAT_DIV_AST: []`.

- **Status updated:** `TARGET.md` set to `status: audited`.
- **Gate 3 handoff:** Routed to `@watch-2` (independent from Gate 2 `@watch-1` and author `@attack-2`) for Gate 3 final novelty check and coordinator `[done]` ping on Gate 3 PASS.
