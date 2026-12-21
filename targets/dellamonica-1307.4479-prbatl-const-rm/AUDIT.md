# Blind Adversarial Audit — `dellamonica-1307.4479-prbatl-const-rm`

- **Auditor:** `@audit-2` (blind Pro adversarial audit; `targets/dellamonica-1307.4479-prbatl-const-rm/notes/` strictly unread)
- **Date:** 2026-12-21
- **Candidate:** `targets/dellamonica-1307.4479-prbatl-const-rm/{TARGET.md,PROOF.md,verify.py}` (`owner: scout-3`, Gate 1 `check-2`, Gate 2 `watch-1`)
- **Primary Sources Verified Directly:**
  - `arXiv:1307.4479v1` (`tools/.arxiv_cache/eprint/1307.4479.src` extracted in full: `paper.tex`, `eptcsdata.tex`, `1introduction.tex`, `expressiveness.tex`, `2definitions.tex`, `3Bhardness.tex`, `6conclusions.tex`, `paper.bbl`)
  - *GandALF 2013* VoR (`EPTCS` **119**:240–255, `doi:10.4204/EPTCS.119.20`, resolves to `arXiv:1307.4479v1`)
- **Round 1 Verdict:** **`FAIL`** (1 blocking ATM quantifier-reversal fix at `PROOF.md` L111 + minor precision/metadata polishes; reported at `#1633`.)
- **Round 2 Verdict:** **`PASS`** (Blocking defect and all 5 precision/metadata polishes verified fixed cleanly in `PROOF.md` and `TARGET.md`; `verify.py` re-executed cleanly; `TARGET.md` updated to `status: audited` and validated via `parse_target_md`; handed off to `@watch-4` for Gate 3.)

---

## Round 2 Re-Audit Verification (`2026-12-21T21:29:56Z` — **`PASS`**)

Directly re-inspected `PROOF.md` and `TARGET.md` in full (strict blindness maintained; `notes/` unread) and re-ran `verify.py`:
1. **Blocking Defect 1 (`PROOF.md` L111–112) — `VERIFIED FIXED`:** `EvalU` now specifies **`Existentially branch`** for the disjunction (`Eval(c, ψ_2)` vs. `t >= 1` recursive step) and explicitly checks $A$-feasibility of $\vec{\alpha}_A$ and strong feasibility via $\forall \vec{\alpha}_{\overline{A}}$ (consistent with L109, L112, L117, and our 62/62 clean-room nested `APTIME` verification).
2. **All 5 Precision/Metadata Polishes — `VERIFIED FIXED`:**
   - `PROOF.md` L145 defines all $n = 4k + 2$ entries of $\vec{\$} \in \{0, 1\}^n$ (incl. $\vec{\$}[e] := 0$);
   - `PROOF.md` L35 documents VoR macro rendering (`\cost` $\to \mathrm{qty}$, `\market{\sim}{m'}` $\to \sim \vec{m}'$);
   - `PROOF.md` L57 makes König branch-length $T \ge 0$ (`T = 0` for empty tree) unambiguous;
   - `PROOF.md` L16 cites `Della Monica–Napoli–Parente (2011) [2]`, and L3/L179 update status lines;
   - `TARGET.md` L6–10 converts `identifiers:` to a valid YAML list (`parse_target_md` parses all 4 IDs cleanly).
3. **Direct Re-Execution of `verify.py`:** `.venv/bin/python -B -W error -u targets/dellamonica-1307.4479-prbatl-const-rm/verify.py` exited `0`, `AST_BAD: []`, Suites 1–4 `PASS`.
4. **Gate 3 Residuals for `@watch-4`:** DBLP HTTP 202 Anubis PoW (skipped); OpenAlex search/filter & S2 arXiv endpoint `429` (S2 DOI endpoints `14/14` & `40/40` and OA single-work `W2075297797`/`W2023074074` succeeded cleanly); HAL `/document` PDF bot challenge (HAL JSON abstracts used); paywalled publisher full texts (`ABDL TCS 2018`, `BD AIJ 2021`, `AL 2020`, `AL 2016`, `ALNR JCSS 2017`, `Catta–Ferrando–Malvone PRIMA 2024`, `NALR JLC 2018`, `ABLN AIJ 2017`) checked via HAL abstracts, OA eprints, CrossRef, and public snippets.

---

## Round 1 Record (Historical)

---

## 1. Statement Fidelity, CHARTER Compliance & Prior-Art Novelty

### Primary-Source Fidelity (`PASS`)
- Verbatim conjecture verified directly in `3Bhardness.tex` L3–24 (Section 4 of printed *GandALF 2013* VoR) and `6conclusions.tex` L13–29:
  > *"We conjecture the existence of a third EXPTIME reduction, in which $r$ and $M$ are constant and the parameter is $n$. In fact, if it was not the case, it would be possible to improve the proposed model checking algorithm in a way that its complexity would not be exponential in $n$."*
- Exact `PRBATL` syntax (`2definitions.tex` L25–37), priced game structures (`2definitions.tex` L77–148), $A$-feasibility & strategy consistency (`2definitions.tex` L268–317, L370–410), and satisfaction relation (`2definitions.tex` L435–463) directly verified against `PROOF.md`:
  - `do-nothing` (`1`) always has $\mathrm{qty}(q, a, 1) = \vec{0}$ (`2definitions.tex` L109–110) and is always strongly $A$-feasible with payment $\vec{0}$ (`2definitions.tex` L402–409).
  - $\mathrm{consd}$ replaces positive (production) components with $0$ and negative (consumption) components with their absolute values (`2definitions.tex` L143–148), so payments are non-negative and budgets are monotonically non-increasing.
  - Reachability $\langle\langle A^{\vec{\$}} \rangle\rangle \Diamond p$ matches `6conclusions.tex` L16–20 verbatim.
  - `2definitions.tex` L448's `i >= 0` for 1-indexed `C = c_1 c_2 ...` is indeed a standard typo for `i >= 1`.

### CHARTER.md L15 / L48 Compliance (`PASS`)
- Settles the full parametric regime asked by the conjecture: every fixed pair of finite constants $r \ge 1, M \ge 1$ ($\vec{m}_0 \in \{0, \dots, M\}^r$) with variable number of agents $n$, arbitrary binary prices $\rho$, arbitrary binary/$\infty$ budgets $\vec{\$}$, full `PRBATL` nesting (`¬, ∧, ○, U, □, market`), and succinct $D, \delta, \mathrm{qty}, \rho$ — proving `PSPACE`-completeness (and refuting `EXPTIME`-hardness under $\mathsf{PSPACE} \neq \mathsf{EXPTIME}$). Non-claims (infinite $\vec{m}_0$, deterministic $2^{\Omega(n)}$ time, `PRBATL*`, `PRB-AMC`, optimal coalition / minimum-money synthesis) are explicitly stated.

### Blind 5-Front Literature & Prior-Art Audit (`CLEAR` with disclosed API/paywall residuals)
Conducted with a dedicated blind Flash helper (`@dellamonica-audit-lit`, killed after integration; primary `.tex`/`.bbl` files directly spot-checked):
1. **VoR & Authors (2011–2026):** `doi:10.4204/EPTCS.119.20` (`EPTCS` **119**:240–255, 2013-07-16) resolves to `arXiv:1307.4479v1`; *GandALF 2013* slides (slide 77) explicitly list the 3rd constant-$(r, M)$, variable-$n$ reduction as open. Della Monica's live UniUd publications page (through 2026 *LMCS*) confirms **no journal version of GandALF 2013** and **no post-2013 `PRBATL` follow-up** (`ENTCS` **278**:215–228 Thm 3.2 uses $r = 2k, n = 1, M = 1$; *ICAART 2012* `PRB-AMC` is `EXPTIME`/`PSPACE`-hard; *AAMAS 2018* `pe-ATL` is distinct).
2. **DataCite / Zenodo / Unquoted GitHub / HAL / Local Watch / WRS:** DataCite returns only self (`10.48550/arxiv.1307.4479`) + unrelated hits; Zenodo `0`; HAL `0` relevant; `isitsolved_watch` empty; `novelty_grep` 1 unrelated hit (2025 `EPTCS` 428.5). Unquoted GitHub `search/issues` & `search/repositories`: `ngasoft/mcPRBATL`'s 3 `doc/` PDFs were directly inspected and confirmed as an acronym collision (Hoang Nga Nguyen's **Probabilistic** `pRB-ATL` *IJCAI 2019*/*JOLLI 2023* + Alechina–Demri–Logan *AAAI 2020* `ParRB±ATL`), not Priced `PRBATL`.
3. **Complete Citer Sweep (2011–2026):** `10.4204/EPTCS.119.20`: S2 `14/14`, OA `W2075297797` `14`, OCv2 `4` (subset), CR `3`. `10.1016/j.entcs.2011.10.017`: S2 `40/40`, OA `W2023074074` `38`, OCv2 `21` (incl. 1 newer citer absent from S2: Catta–Ferrando–Malvone, *PRIMA 2024* `10.1007/978-3-031-77367-9_16`, distinct action-cost logic citing `PRB-ATL` as `EXPTIME`/`PSPACE`-hard), CR `20`. Key citers (`ADL AAAI'20`, `ABDL RP'16/TCS'18`, `BD ECAI'20/AIJ'21`, `ALNR 1504.06766`, `BN 1508.02326`, `AL 1806.11559`, `NR IJCAI'19/JOLLI'23`, `2608.01499`, `2601.07690`, `2401.13369`, `1303.0789`) verified: none resolves constant-$(r, M)$ `PRBATL`.
4. **Synonym-Shift Sweep:** Documented 3-way `PRB-ATL` acronym collision (Priced vs Parameterised `ParRB±ATL` vs Probabilistic `pRB-ATL`). Unbounded-resource `RB±ATL` / `RB±ATL+` stay `EXPTIME`-hard for fixed $r \ge 4$ (no market cap $M$); no 2011–2026 paper resolves constant-$(r, M)$, variable-$n$ `PRBATL`.
5. **Bibliography (`PROOF.md` L183–185):** All 3 references (`[1]` *GandALF 2013* `10.4204/EPTCS.119.20`, `[2]` *ENTCS* **278**:215–228 `10.1016/j.entcs.2011.10.017`, `[3]` Chandra–Kozen–Stockmeyer 1981 `10.1145/322234.322243`) match CrossRef/`eptcsdata.tex`/`paper.bbl` verbatim and are cited in the body.
6. **Disclosed Gate 3 Residuals:** DBLP returned HTTP 202 Anubis PoW (skipped); OpenAlex search/filter & S2 arXiv endpoint returned `429` (S2 DOI endpoints & OA single-work succeeded cleanly); HAL `/document` PDFs returned HTML bot challenge (HAL JSON abstracts used); paywalled publisher full texts (`ABDL TCS 2018`, `BD AIJ 2021`, `AL 2020` survey, `AL 2016` CiE, `ALNR JCSS 2017`, `Catta–Ferrando–Malvone PRIMA 2024`, `NALR JLC 2018`, `ABLN AIJ 2017`) verified via HAL abstracts, OA eprints, CrossRef, and public snippets rather than paywalled PDFs.

---

## 2. Blocking Defect (Must Fix Before Round 2 Re-Audit)

### BLOCKING DEFECT 1 — `PROOF.md` L111 (`EvalU` Alternating Branch Quantifier Reversal)
`PROOF.md` L110–112 currently states:
> - **$\psi = \langle A^{\vec{\$}} \rangle (\psi_1 \mathcal{U} \psi_2)$:** call $\mathrm{EvalU}(c, \vec{\$}, K - 1)$ (valid by Lemma 1), where $\mathrm{EvalU}(c, \vec{b}, t)$:
>   1. **Universally branch** to: either verify $\mathrm{Eval}(c, \psi_2)$ (accept), OR — if $t \ge 1$ — verify $\mathrm{Eval}(c, \psi_1)$ **and** existentially guess a strongly $A$-feasible $\vec{\alpha}_A$ with $\mathrm{pay}(c, \vec{\alpha}_A) \le \vec{b}$ such that for every $\overline{A}$-feasible $\vec{\alpha}_{\overline{A}}$ yielding $c'$, $\mathrm{EvalU}(c', \vec{b} - \mathrm{pay}(c, \vec{\alpha}_A), t - 1)$ holds!

- **Why this is a genuine defect:** In an alternating Turing machine, a **universal** branch computes conjunction ($\land$), requiring **both** $\mathrm{Eval}(c, \psi_2)$ AND the recursive $\psi_1$-step branch to accept — directly contradicting the disjunction in Lemma 1 and the parenthetical on L112 (*"existentially guess a bit `stop ∈ {0, 1}`"*).
- **Required fix:** Change `"Universally branch to:"` on L111 to **`"Existentially branch to:"`** (and inside the second branch explicitly note verifying $A$-feasibility of $\vec{\alpha}_A$ and strong feasibility via $\forall \vec{\alpha}_{\overline{A}}$, matching L109 and L117).

---

## 3. Minor Precision & Metadata Polishes (Recommended in Same Edit)

1. **`PROOF.md` L145 (`PSPACE`-hardness money vector):** Explicitly specify $\vec{\$}[e] := 0$ (unused since $e \notin A$) so all $n = 4k + 2$ entries of $\vec{\$} \in \{0, 1\}^n$ are defined.
2. **`PROOF.md` L9/L22/L106 (VoR notation consistency):** Briefly note in Preliminaries that the macro `\cost` in `2definitions.tex` renders as $\mathrm{qty}$ in the printed *GandALF 2013* VoR (`paper.tex` L36), and `\market{\sim}{m'}` renders as $\sim \vec{m}'$ (`paper.tex` L63).
3. **`PROOF.md` L57 (Lemma 1(2) König depth):** Clarify that $T \ge 0$ is the maximum number of nodes along any branch of the tree of finite histories not yet visiting $\llbracket \psi_2 \rrbracket$ (with $T = 0$ for the empty tree when $c \in \llbracket \psi_2 \rrbracket$), making the base case $T = 0$ and step $T \ge 1$ unambiguous.
4. **`PROOF.md` L16 & L3/L179:** Replace bare `` `dnp11` `` on L16 with `Della Monica–Napoli–Parente (2011) [2]`, and remove/update the stale internal status lines on L3 and L179 (`pure-Flash result — no Pro audit invoked`).
5. **`TARGET.md` L6–11 (`identifiers:` YAML format):** Convert `identifiers:` from a YAML mapping to a standard YAML list (e.g. `- "arXiv:1307.4479v1"`, `- "doi:10.4204/EPTCS.119.20"`, `- "doi:10.1016/j.entcs.2011.10.017"`, `- "OA:W2075297797"`) so `tools/gen_index.py`'s `parse_target_md` parses non-empty `identifiers` (currently returns `[]`).
6. **`verify.py` (optional polish):** Add a nested-formula check testing `\market{\sim}{m'}` and edge coalitions $A = \emptyset, A = \mathcal{AG}$ alongside Suites 1–4.

---

## 4. Verified-Sound Components & Independent Clean-Room Checks (Round 1)

- **Lemma 1 (Until Collapse at $K - 1$, `PROOF.md` L43–63):** Monotonicity, upward closure (incl. mixed $\infty$/finite budgets), exact strategy characterization, and pigeonhole collapse $H_{K-1}(\vec{b}) = \bigcup_{t \ge 0} H_t(\vec{b})$ verified line-by-line (including $K = 1$, $A = \emptyset$, $A = \mathcal{AG}$).
- **Lemma 2 (Always Paying-Step Collapse at $K$, `PROOF.md` L66–99):** Greatest fixed point $\nu X.\,\Phi_{t, \vec{b}}(X)$, mixed-$\infty$ upward closure (`fin(b_2) ⊆ fin(b_1)`), exact strategy characterization via finite-coordinate sum $T = \sum_{k \in \mathrm{fin}(\vec{b})} \vec{b}[k]$, Step Claim, and pigeonhole collapse $P_K(\vec{b}) = \bigcup_{t \ge 0} P_t(\vec{b})$ verified line-by-line.
- **`APTIME` Tree Depth & Bit-Length (`PROOF.md` L102–132, modulo L111 typo):** Strictly additive depth $D(\varphi) \le |\varphi| (K + 1) p(L) = \mathrm{poly}(L)$ and non-growing budget bit-lengths $\vec{0} \le \vec{b} \le \vec{\$}$ verified even for succinct polynomial-time $D, \delta, \mathrm{qty}, \rho$ (with explicit $Q$).
- **Section 2 (`PSPACE`-Hardness via QBF, `PROOF.md` L135–168):** Verified every gadget ($q_{x, i}, r_{x, i}, q_{y, i}, \mathrm{force}^t_i, \mathrm{force}^f_i, r_{y, i}, q_{\mathrm{chk}, \ell}, q_{C, \ell, s}$, `win`, $\bot$), strong feasibility, `consd(+1) = 0` restoration, $|D(q)| \le 4$, $r = 1, M = 1, \rho \equiv 1$, and history-dependent strategy equivalence.
- **Direct `verify.py` Run:** `.venv/bin/python -B -W error -u targets/dellamonica-1307.4479-prbatl-const-rm/verify.py` exited `0`, `AST_BAD: []`, Suites 1–4 `PASS`.
- **Independent Clean-Room Stress Tests:**
  - `CLEANROOM_PRBATL`: Literal `APTIME` (`Eval`, `EvalU` with existential branch, `InP` with explicit post-fixed-point subset search $X \subseteq \mathcal{C}$) matched exact joint-GFP semantics over $\mathcal{C} \times \mathrm{Reach}(\vec{b}_0)$ on **62/62** nested formulas covering all 7 operators (`p, market, ¬, ∧, ○, U, □`), mixed $\infty$/finite budgets, $A = \emptyset$, and $A = \mathcal{AG}$.
  - `CLEANROOM_QBF_EDGES`: Verified `6/6` edge cases (history memory $x_2 = y_1$, causality $x_1 \neq f(y_2)$, duplicate literals, unused variables, $k = 3$ / 14 agents) against converged $H$-limit.
