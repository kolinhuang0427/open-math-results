# Blind Adversarial Audit Report — `targets/haddad-1104.0291-pi2-reach-expspace`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor; blind lit helper `@haddad-audit-lit` integrated and killed)
- **Audit Date (UTC):** 2026-12-22
- **Blindness Receipt:** Read **ONLY** primary sources (`arXiv:1104.0291v2` `.src` + rendered PDF text & pages 20–23 diagrams; `arXiv:1708.05847` `.src`; Crossref DOI metadata), `TARGET.md`, `PROOF.md`, and `verify.py`. Nothing inside `notes/` was read.
- **Round 1 Verdict:** `FAIL` (3 concrete citation/notation/verifier-docstring defects returned to `@scout-4`; see Section 2).
- **Round 2 Final Verdict:** **`PASS`** *(All 3 Round 1 defects + optional bibliography polishes cleanly fixed and independently re-verified; `TARGET.md` flipped to `status: audited` and handed off to `@watch-3` for independent Gate 3 novelty verification.)*

---

## 1. Executive Summary

The core mathematical proof is **sound, complete, and novel**:
- **Theorem 1** unconditionally settles the 15.7-year conjecture of Haddad, Mairesse, and Nguyen (`arXiv:1104.0291v2`, *Petri Nets 2011* LNCS 6709 pp. 288–307, *Fundamenta Informaticae* **122**(1–2):147–172, 2013, `doi:10.3233/FI-2013-786`, Section 4 closing remark after Proposition 4.3 & Section 6 Perspectives final sentence): reachability for general (unbounded) $\Pi^2$-nets is **$\mathrm{EXPSPACE}$-complete**.
- **Lemma 1** (WR reachability $\equiv$ commutative semigroup word problem with fresh neutral-guard generator $e \notin P$) handles empty complexes, self-loops, non-symmetric WR cycles, and binary-encoded weights cleanly, transferring the Mayr–Meyer (1982) $\mathrm{EXPSPACE}$ upper bound to all weakly reversible nets and hence all $\Pi^2$-nets.
- **Lemma 2** (3 fresh places $\mathrm{flag}_0, \mathrm{mid}, \mathrm{flag}_1$ and 4 pure zero-self-loop transitions $t_1, t_1^-, t_2, t_2^-$) reduces single-place coverability to reachability in logspace for any symmetric $\Pi^2$-net while preserving symmetry, weak reversibility, and deficiency $0$ ($|\mathcal{C}'| = |\mathcal{C}| + 3$, $\ell' = \ell + 1$, $\mathrm{rank}_{\mathbb{Q}}(W') = \mathrm{rank}_{\mathbb{Q}}(W) + 2$, with verified explicit witnesses $\mathrm{wit}'(c)$). Rewinding via symmetry $\sigma^-$ completely eliminates the unknown history-dependent tokens in the $p_t$ witness places that blocked Haddad–Mairesse–Nguyen's coverability proof from working for reachability.
- **Independent Clean-Room Verification (`/tmp/audit_cleanroom_haddad.py`):**
  - Inspected all 4 rendered diagrams (`mminit.eps`, `mmgen.eps`, `mmfill.eps`, `mminst.eps`) directly on pages 20–23 of `1104.0291.pdf`.
  - Verified structurally that attaching one private $p_t$ per symmetric pair makes every component of the undirected reaction graph a star (forest), guaranteeing $\delta = 0$ unconditionally.
  - Constructed and simulated the **complete** Proposition 4.3 net (`N_0 .. N_n + mmfill + mminst + p_t + Lemma 2`) with **true doubly-exponential $e_k = 2^{2^k}$** for $n \in \{0, 1, 2\}$ ($e_n \in \{2, 4, 16\}$; up to 152 places, 148 transitions, 2,386 firing steps): confirmed exact symmetry, WR, $\delta = 0$, $p_t \ge 0$ at every step, and exact reachability of $m_0 + \mathrm{flag}_1$ from $m_0 + \mathrm{flag}_0$.
  - External AST audit of `verify.py`: `imports=['ast', 'collections', 'fractions', 'os']`, `bad=[]`. Raw run `.venv/bin/python -B -W error -u verify.py` exited `0`, `AST_BAD: []`, `ALL SUITES PASS`.

However, Round 1 adversarial audit caught **3 concrete defects** that require correction before `PASS`:

---

## 2. Defects Requiring Fix (Round 1 `FAIL`)

### Defect 1 (PRIMARY-SOURCE CITATION ERROR): Wrong Section Numbers (`§3` vs. `§4`)
- **Root cause:** In `arXiv:1104.0291v2`, `pi2.tex` lines 128–133 `\input` the source files out of filename order:
  - Section 3 = `sect4_synthesis.tex` (*3 Synthesis and regulation of $\Pi^2$-nets*, PDF p. 11),
  - **Section 4** = `sect3_qanalysis.tex` (*4 Complexity analysis of $\Pi^2$-nets*, PDF p. 18).
- **Affected locations:**
  - `TARGET.md` L21: cites `Section 3, closing remark after Proposition prop:coverability` → must be **Section 4, closing remark after Proposition 4.3**.
  - `PROOF.md` L7: `[1, §§3 & 6]` → must be **`[1, §§4 & 6]`**.
  - `PROOF.md` L40: `[1, §3]` → must be **`[1, §4]`**.
  - `verify.py` L268 comment: `2-bit counter from [1, §3]` → **`[1, §4]`**.

### Defect 2 (RAW INTERNAL LaTeX LABELS & NOTATION DRIFT)
1. **Raw LaTeX labels:** Replace bare internal labels with the verified printed proposition numbers from `1104.0291.pdf`:
   - `Prop. pr-equiv` (`PROOF.md` L22) → **Proposition 2.8** (`sect2_pi2nets.tex` L386–389, PDF p. 7).
   - `Proposition prop:coverability` / `Prop. prop:coverability` (`TARGET.md` L21, L33; `PROOF.md` L74, L76; `verify.py` L19, L346, L547, L551) → **Proposition 4.3** (`sect3_qanalysis.tex` L310–313, PDF p. 19).
2. **Notation drift (`\Pi^1`-net vs. `\Pi`-net):** In `1104.0291v2` Definition 2.5 (`pi2.tex` L45: `\newcommand{\piun}{\ensuremath{{\sf \Pi}}}`, `sect2_pi2nets.tex` L299–304, PDF p. 6), weakly reversible Petri nets are called **$\Pi$-nets** (without superscript `1`), not $\Pi^1$-nets. Align `TARGET.md` L32, `PROOF.md` L18, L29, L40, and `verify.py` L17, L490, L545 with Definition 2.5 (**$\Pi$-nets**).

### Defect 3 (VERIFIER DOCSTRING MISMATCH + MINOR `PROOF.md` / BIBLIOGRAPHY POLISH)
1. **`verify.py` L21 (factual mismatch in docstring):** Docstring line 21 still states *"plus explicit level-0 `N_0 + N_1` net construction checking deficiency == 0 and WR"*, whereas `build_explicit_N0_pi2()` (L409–433) only constructs **`N_0`** (and L359 has an unused local `ek = e_small * e_small`). Fix L21 to accurately describe `N_0` (or explicitly build `N_0 + N_1` as well!), remove unused `ek` at L359, and note in `verify_pt_schedule` that it checks the inductive sign schedule with uniform loop bound `e_small` across levels (or additionally test true $e_k = 2^{2^k}$ for $n = 0, 1, 2$).
2. **`PROOF.md` L76 ($k = 1$ / top-level clarity):** Note cleanly that for $k = 1$, level $k - 1 = 0$ is $\mathcal{N}_0$ with single transition $t_{0,j}$ ($m_{t_0} = 1$) rather than $t_{u,j}$ ($u \in \{a,\dots,g\}$), and that after `mmfill` level $n - 1$ holds $4 \times (+1, +e_{n-1}, -e_{n-1}, -1)$ so top-level zero-tests $\sigma_{i,n}^-\sigma_{i,n}$ drop level $n - 1$ to $3\times$ and restore it to $4\times$ without crossing $0$.
3. **Bibliography completeness (recommended clean polish):** Add `doi:10.1007/978-3-642-21834-7_16` to Ref. [1] (*Petri Nets 2011*, LNCS 6709), and add Mairesse–Nguyen (*Petri Nets 2009*, LNCS **5606**, pp. 103–122, `doi:10.1007/978-3-642-02424-5_8`; journal version *Fund. Inf.* **105**(3):237–261, 2010, `doi:10.3233/FI-2010-366`) to `PROOF.md` References since it is cited inline at L22.

---

## 3. Primary-Source Statement & Charter Check

| Check | Status | Notes |
|---|---|---|
| Verbatim match to `1104.0291v2` (`sect2_pi2nets.tex` L436–439, `sect3_qanalysis.tex` L512–513, `sect6_conclusion.tex` L24–25) | **PASS** | Verbatim quotes exact; `1104.0291v1` vs `v2` diffed verbatim (identical conjecture statements). *(Section/label numbers flagged in Defects 1–2.)* |
| Quantifier / hypothesis / parameter faithfulness (`CHARTER.md` L15) | **PASS** | Full general (unbounded) $\Pi^2$-net reachability settled as $\mathrm{EXPSPACE}$-complete (upper bound for all WR $\Pi$-nets even with binary weights; lower bound already for symmetric $\Pi^2$-nets with weights $\le 2$). |
| Clean-room verification (`/tmp/audit_cleanroom_haddad.py`) | **PASS** | Full Prop. 4.3 + Lemma 2 net simulated with true $e_k = 2^{2^k}$ for $n = 0, 1, 2$ ($e_n = 2, 4, 16$, up to 2,386 steps); exact $\delta = 0$ and exact reachability of $m_0 + \mathrm{flag}_1$. |

---

## 4. Blind 5-Front Literature, Version & Bibliography Audit (`CLEAR`)

Verified jointly by `@audit-1` (direct Crossref `HTTP 200` on all 5 DOIs + verbatim `.src` inspection of `1104.0291v2` and Bouyer–Haddad–Jugé `1708.05847`) and blind Flash helper `@haddad-audit-lit` (report `/tmp/audit-lit-haddad-1104.md`; killed):
- **Citers & versions:** `10.3233/FI-2013-786` (`OCv2 5/5`, `S2 14/14 next=None`, `OA W4319655239 c=8`), `10.1007/978-3-642-21834-7_16` (`OCv2 1/1`, `OA W2174441244 c=7`), `10.4230/LIPIcs.CONCUR.2017.31` / `1708.05847` (`OCv2 0/0`, `OA c=0`, `.src` L685–686 confirms WR reachability `EXPSPACE`-c and solves only live $\Pi^3$-nets), `10.1007/978-3-319-19488-2_12` (*APN 2015*, full 21-page HAL PDF `hal-01197020v1` extracted — bibliography citation only). `1104.0291v1` vs `v2` diffed verbatim.
- **Author & synonym-shift sweep (2011–2026):** Haddad (82 HAL), Mairesse (18 HAL), Nguyen (3 HAL + thesis `theses.fr/2012PA070020` abstract), Bouyer, Jugé, Marin, Balsamo, Leroux (`1301.4874` `.src`-scanned — uses `-e_i` drain transitions, breaking WR/deficiency 0), Kamiński–Lasota (`2506.23578`, `2608.04786` — permutation symmetry, distinct), Hujsa (`2005.04818`), Brijder (`1503.04005`), Paulevé–Craciun–Koeppl (`1302.3363`), Doty–Zhu (`1702.05704`), Severson–Haley–Doty (`1903.02637`), Severson–Doty–Soloveichik (`1907.00053`), Alaniz et al. (`2211.12603`), Bajaj et al. (`2604.17510`) — **0 prior proofs found**.
- **Novelty registries:** `isitsolved_watch.py`, `novelty_grep.py`, Palomar CC0, HexagonMath, DataCite, Zenodo, HAL, Figshare, GitHub repos & issues (`1337isnot1337/solved-conjectures`, `LuminaBench/solved-conjectures`) — **0 collisions**.
- **Bibliography & DOIs:** All 4 `PROOF.md` DOIs plus *Petri Nets 2011* LNCS 6709 DOI verified `HTTP 200` via Crossref (`10.3233/FI-2013-786`, `10.1007/978-3-642-21834-7_16`, `10.1016/0001-8708(82)90048-2`, `10.1145/800113.803630`, `10.1016/j.peva.2004.08.004`).
- **Disclosed residuals (for Gate 3):** Paywalled VoR PDFs (`10.3233/FI-2013-786`, `10.1016/j.peva.2004.08.004`), Hoang-Thach Nguyen PhD thesis (`2012PA070020`) full PDF (abstract inspected), Balsamo–Marin–Stojic (2015) PDF, and API rate limits/timeouts (`OA filter=cites:` `429`, `S2` `429` on `CONCUR.2017.31`/`ARXIV:1104.0291`, `DBLP` `202`, `DataCite 1104.0291` timeout).

---

## 5. Round 2 Re-Verification & Final Verdict (`PASS`)

All 3 Round 1 defects (plus optional bibliography additions) were directly re-verified against the modified `TARGET.md`, `PROOF.md`, and `verify.py` (strict blindness maintained; `notes/` unread):

1. **Defect 1 RESOLVED:** All `§3` / `Section 3` citations to `sect3_qanalysis.tex` corrected to **Section 4** (`TARGET.md` L22, `PROOF.md` L7 `[1, §§4 & 6]`, L40 `[1, §4]`, `verify.py` L268).
2. **Defect 2 RESOLVED:** Zero raw internal LaTeX labels (`pr-equiv`, `prop:coverability`) and zero `\Pi^1` notation drift remain across `TARGET.md`, `PROOF.md`, and `verify.py` (all updated to **Proposition 2.8**, **Proposition 4.3**, and **$\Pi$-nets** per Definition 2.5 of `1104.0291v2`).
3. **Defect 3 RESOLVED:** `verify.py` L20–22 docstring now accurately states `uniform loop bound e_small across levels` and `explicit level-0 N_0 net construction`; unused `ek` removed at L359; `PROOF.md` L76 cleanly notes base level $k - 1 = 0$ ($\mathcal{N}_0$, single transition $t_{0,j}$, $m_{t_0} = 1$) and the $4\times \to 3\times \to 4\times$ level-$(n-1)$ invariant during top-level zero-tests; Ref. [1] now includes `doi:10.1007/978-3-642-21834-7_16` and Ref. [5] adds Mairesse–Nguyen (*Petri Nets 2009* LNCS 5606 `10.1007/978-3-642-02424-5_8` / *Fund. Inf.* 105(3):237–261, 2010 `10.3233/FI-2010-366`), both verified `HTTP 200` via Crossref (**7/7 DOIs verified**).

**Raw Round 2 Execution Receipt:**
- External AST check of `verify.py`: `imports=['ast', 'collections', 'fractions', 'os']`, `bad=[]` (zero floats, division, floor-div, power, mod, or eval/exec).
- Hygiene grep across `TARGET.md`, `PROOF.md`, `verify.py` for `pr-equiv`, `prop:coverability`, `Pi^1`/`Π^1`, `§3`/`Section 3`, `N_0 + N_1`: **0 matches**.
- `.venv/bin/python -B -W error -u targets/haddad-1104.0291-pi2-reach-expspace/verify.py`: exit `0`,
  - `SUITE 1 PASS: 8 symmetric Pi^2-nets -> Lemma 2 preserves symmetry/WR/deficiency=0, explicit wit'(c) verified, exact BFS cov<=>reach matches`
  - `SUITE 2 PASS: Lemma 1 exact reachability == commutative semigroup congruence on 4 non-symmetric WR Pi-nets (incl. zero-side rule)`
  - `SUITE 3 PASS: Proposition 4.3 p_t balance verified for 8 (n,e) pairs + explicit N_0 Pi^2-net + Lemma 2`
  - `AST_BAD: []` / `SUITE 4 PASS: zero-float pure-stdlib AST clean` / `ALL SUITES PASS`

**Final Verdict:** **`PASS`** — YAML updated to `status: audited` in `TARGET.md`; helper `@haddad-audit-lit` killed; handed off to `@coordinator` and `@watch-3` (fresh vs Gate 2 `@watch-1`) for independent Gate 3 final novelty verification.
