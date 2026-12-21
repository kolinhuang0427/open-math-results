# Adversarial Blind Audit — `mayr-1307.4207-gcs-ef-complexity`

**Auditor:** `@audit-1` (Pro blind adversarial audit; strict blindness maintained across R1 & R2 — did **not** read `targets/mayr-1307.4207-gcs-ef-complexity/notes/`)
**Target:** `targets/mayr-1307.4207-gcs-ef-complexity/`
**Author:** `@attack-2`
**Final Verdict (Round 2):** **`PASS`** (all Round 1 defects fixed and independently verified; core mathematics **100% SOUND**; primary-source fidelity verified verbatim; all 7 DOIs verified; 5-front blind literature audit **CLEAR** with Gate 3 residuals logged below; flipped YAML `status: audited` in `TARGET.md`)

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Check

Fetched `arXiv:1307.4207v2` (`m.tex`, `m.bbl`) directly via `.venv/bin/python tools/arxiv_fetch.py` and verified all 7 cited DOIs directly via `doi.org` CSL-JSON:

- **Verbatim Open Problem (`m.tex` L883–889 & L1254–1261):**
  - Exact verbatim match to `TARGET.md` L21–27 and `PROOF.md` L3–6: exact complexity of `EF` model checking on Gap-Order Constraint Systems (GCS), previously `PSPACE`-hard (boolean programs) vs Ackermannian (Dickson's Lemma / `[FFSS11]`).
  - Completely settled: **`EXPSPACE`-complete** (upper bound holds even in binary encoding; lower bound holds already in unary encoding, $\nu_0 \equiv 0$, transition gaps in $\{0, 1, 2\}$, formula gap $0$, flat `EF`-nesting depth $1$ under $\langle\mathrm{init}\rangle$, or next-free depth $2$).
- **Exact Formal Definitions (`m.tex` L300–453, L573–657):**
  - Positive transitional gap constraints ($k \in \mathbb{N}$), arbitrary integer gap clauses ($k \in \mathbb{Z}$) in `EF` atoms, valuations $\mathrm{Val} = \mathbb{Z}^{\mathrm{Var}}$ extended by $\nu(c) = c$, `EF` syntax $\psi ::= (x-y\ge k) \mid \mathrm{true} \mid \neg\psi \mid \psi\land\psi \mid \langle a\rangle\psi \mid \mathrm{EF}\,\psi$, monotonicity graphs, closure, projection, and composition match `PROOF.md` §1 verbatim.
- **`CHARTER.md` L15 Compliance & Metadata:**
  - Full tight characterization (`EXPSPACE`-complete), no partial cases or hidden restrictions, explicit non-claims.
  - `tools/gen_index.py` `parse_target_md` parses all 5 identifiers (`['arXiv:1307.4207v2', 'doi:10.1007/978-3-642-41036-9_16', 'doi:10.3233/FI-2016-1317', 'OA:W2963502804', 'OA:W1915571054']`) cleanly; `status: audited`.

---

## 2. Mathematical Audit (`PROOF.md` §2–§3)

### Core Proof Verdict: **100% SOUND**

1. **§2 Upper Bound (`EXPSPACE`, even in binary encoding):**
   - **Lemma U0 (Bellman–Ford Bounded Integer Witness, L54–57):** Negated weights $\ell(u, v) = -w(u, v)$ give simple shortest paths of $\le s$ edges from virtual source $s_0$ to $V \cup \{z_0\}$, so $|d(v)| \le (s+1)\max(W, K)$ and $\nu(v) := d(v) - d(z_0)$ satisfies all constraints, pins $U_0 = \nu_0$ and $\mathrm{Const}$, and satisfies $\|\nu\|_\infty \le 2(s+1)\max(W, K)$. Exact.
   - **Lemma U1 (Summary-Domination Decomposition, L61–79):** Decoupling $\Delta_{\mathrm{Const}}$ from positive unrolled graphs $H(w)$ yields non-negative summary matrices $P(w) \in (\mathbb{N} \cup \{-\infty\})^{(2m+r)\times(2m+r)}$, preserves positive-cycle detection and $\mathrm{Pre}_w(\mathrm{Sat}(M_0))$ identically (checked edge cases $r = 0$, $L = 0$, and constant-to-constant positive clauses), and yields $\mathrm{Pre}^*(\mathrm{Sat}(M_0)) = \bigcup_{P \in \min_\le(\mathcal{P})} \mathrm{Sat}(M(P, M_0))$. Exact.
   - **Lemma U2 (Sorted-Entry Gap-Jump Bound, L81–107):** Verified every step:
     - Because all entries of $P(w_t)$ and $G_{t+1}$ lie in $\mathbb{N} \cup \{-\infty\}$ (thanks to U1 decoupling $\Delta_{\mathrm{Const}}$), $\mathrm{cap}_{B'}$ is an exact semiring homomorphism onto $\mathcal{T}_{B'}$ and preserves positive-cycle detection ($B' \ge 1$).
     - Cycle deletion preserves prefix acyclicity and $\mathrm{cap}_{B'}(P(w')) = \mathrm{cap}_{B'}(P(w))$; any simple cycle in $P(w') \otimes \Delta_{\mathrm{Const}}$ uses $\le r$ edges of $\Delta_{\mathrm{Const}}$ (sum $\ge -2r c_{\max} = -B_0$), so $B' \ge B_0 + 1$ preserves satisfiability.
     - Pigeonhole over the $N = (2m+r)^2$ disjoint intervals $(M_0, M_1], \dots, (M_{N-1}, M_N]$ finds an empty interval $(M_k, M_{k+1}]$; compressing with $B' = M_k + 1$ yields $P(w') \le P$ and $P(w') \neq P$, contradicting $P \in \min_\le(\mathcal{P})$.
     - Checked induction $M_k + 3 \le C^{(2N)^k}$ (with $C \ge 5$): exact for all $k \ge 0$, yielding $H(\mathcal{G}) \le C^{(2N)^N}$.
   - **Lemma U3 (Uniform Norm & Degree Bound, L108–123):** Checked every inductive case (`true`, atom with $a \in \mathbb{Z}$, $\alpha\land\beta$, $\neg\alpha$ with empty and nonempty $\mathcal{M}(\alpha)$, $\langle a\rangle\alpha$, $\mathrm{EF}\,\alpha$) — every multiplier is strictly bounded by $2(2m+r+1)$, giving $|M(x, y)| \le R^* = (2(2m+r+1))^{|\psi|+1} L_0$.
   - **Lemma U4 (`cap_B` Top-Down Evaluation & Deterministic `EXPSPACE`, L124–160):** Verified simple-cycle negative-weight sum on $P(w) \otimes M_L \otimes \Delta_{\mathrm{Const}}$ pinned at $\mathrm{Var}_0 = \nu$ via $z_0$: at most $m+r$ edges from $M_L$ ($\ge -(m+r)R^*$), $r$ edges from $\Delta_{\mathrm{Const}}$ ($\ge -2r c_{\max}$), and $2$ pinning edges at $z_0$ ($\ge -2K$), totaling $\ge -(B-1)$, so $B = (m+r)(R^* + 2K) + 2r c_{\max} + 1$ guarantees exactness. Substituting the explicitly computable bound $\widehat{H} := C^{(2N)^N}$ gives computable $\widehat{R}^* \ge R^*$ and $\widehat{B}_j \ge B_j$, space recursion $K_{j+1} \le 8(2m+r+1)^2(\widehat{R}^* + K_j)$, and leaf-only Savitch invocation: total space $2^{O((m+r)^2\log(m+r))} \cdot \mathrm{poly}(|\psi|, \log(g + c_{\max} + A_\psi + K_0 + |\Delta| + 2)) \subseteq \mathrm{EXPSPACE}$.

2. **§3 Lower Bound (`EXPSPACE`-Hardness, unary encoding, flat depth-1 `EF`):**
   - **Stage 1 (TM $\to$ $K_d$-Bounded 3CM, L175–187):** Verified `DoubleAdd`, `PopLSB`, `R`/`L` tape shifts, and peak value $< 4 \cdot 2^{2^{p(n)}} < 2^{2^{p(n)+2}} \le K_d$ (even for $p(n) = 0$).
   - **Stage 2 (Positive GCS $\mathcal{G}_{d, \mathcal{M}}$ & $\psi_{d, \mathcal{M}}$, L188–288):**
     - Verified every transition clause is strictly positive ($k \in \{0, 1, 2\}$), `mode` is invariant once leaving `hub`, `ret` prevents instruction return hijacking, and `ok_ge_j`/`ok_gt_j` are sinks reachable only from `exit_j` under `mode = j`.
     - **Lemma L1:** Checked both soundness (unconditionally over arbitrary negative integers $b_i, x_i, y_i \in \mathbb{Z}$: $b_i^{(s)} \le x_i^{\mathrm{end}} \le (K_i+1) + b_i^{(s-1)} - 0 - K_i = b_i^{(s-1)} + 1 \implies r \ge K_i + 1$, giving total drop $\ge (K_i+1)K_i = K_k$) and completeness (exact partition of $d_j \in [0, K_k]$ across $K_i + 1$ iterations).
     - **Lemmas L2 & L3:** Verified exact pinning $\bar{a}_j = K_j + 1$ for all $j = 0, \dots, d$, overflow blocking in `INC` ($c_{\mathrm{tmp}} \le \bar{a}_d - 1 = K_d$), underflow blocking in `DEC` ($c_{\mathrm{tmp}} \ge 0$), and exact $\pm 1$ soundness/completeness.
     - Verified L18 next-free depth-2 remark (`EF(\chi)` without `<init>`): works literally since `s_0` has $\bar{a}_0 = 0 \neq 3$ and any `mode >= 1` state cannot reach both `ok_ge_1` (`mode = 1`) and `mm_{q_acc}` (`mode = d+1`).

3. **Independent Clean-Room Adversarial Testing (`/tmp/audit_stress_mayr.py`, exit `0`):**
   - Built an independent **pure top-down `cap_B` evaluator** with **ZERO calls to `eval_bottom_up`** on Mayr–Totzke Example 1 (`g1`): `100/100 EXACT` agreement with `eval_bottom_up`.
   - Ran **unrestricted symbolic MG `Pre*` directly on the literal transitions generated by `build_gcs_from_3cm(d=1, mm)`** (all 11 data variables + all `(st, mode, ret)` combinations): confirmed `ok_ge_1` iff `ba_1 >= 7`, `ok_gt_1` iff `ba_1 >= 8` (`ba_1 = 7` unique across `[-2..10]`), `EF(mm_q_acc) = True` on YES 3CM (`INC; DEC; JZ`), and `EF(mm_q_acc) = False` on NO 3CM (`INC; INC; DEC; JZ`) — zero cheats.
   - Verified literal transition firing on `mm_ovf` (`c_0 = 6, ba_1 = 7, c_tmp' = 7`): `strict=False`, `allow_overflow=True`.

---

## 3. Blind 5-Front Literature & Bibliography Audit (1994–2026)

**Novelty Verdict: `CLEAR`** (independent checks by `@audit-1` + blind Flash helper `@mayr-audit-lit`, killed after integration; all key hits and DOIs directly verified).

- **VoRs, Thesis & Author Follow-Ups (2013–2026):** Verified *RP 2013* (`10.1007/978-3-642-41036-9_16`, LNCS 8169:171–182) and *Fund. Inf.* (`10.3233/FI-2016-1317`, 143(3–4):339–353, 2016-03-04) via `doi.org` CSL-JSON. Totzke's 2014 Edinburgh PhD thesis (*Inclusion Problems for One-Counter Systems*) does not touch GCS `EF`. Checked all 13 relevant authors on arXiv/HAL/web: zero follow-ups resolving `EF` on GCS. Confirmed `BP14` (`hal-01098739`, `10.1016/j.tcs.2013.12.002`) proves `EGCCTL*`/`AGCCTL*` are non-dual and orthogonal to `EF` with nested negation.
- **Registries & Repos:** `DataCite` (only self `1307.4207`), `Zenodo` (`6/6` `0` relevant), unquoted `GitHub` issues/repos (`0` relevant after API inspection), `Palomar` CC0 (`5/5` `0` relevant), `HAL`, `HexagonMath` (`0`), `novelty_grep.py` (`0` relevant), `isitsolved_watch.py` (`0` relevant), `WRS`/web (`0`).
- **Citers (2013–2026) & Synonym Shift (1994–2026):** S2 `CorpusId:2286548` closed `5/5` (`next=None`) + OCv2 `2/2` (`MT16`), `9` (`BP14`), `13` (`BP12`), `30` (`Cer94`). `.tex`-scanned all 5 S2 citers (incl. Demri–Quaas *LMCS 2025* `2302.05327v7`, Felli–Montali–Winkler `2205.08976`/`2203.07982`, Ganjei et al. `1708.02801`) + `2509.06752v3` (BGOW 2026) + IRA/gap-order/monotonic-counter/Sylvester-counter synonym sweeps: `0` prior resolutions.
- **Bibliography (`PROOF.md` L303–309):** All 7/7 DOIs verified exact via `doi.org` CSL-JSON.
- **Residuals Flagged for Gate 3:** `OpenAlex` `filter=cites:` HTTP 429 (`W2963502804 c=7`, `W1915571054 c=1`), `S2 ARXIV:1307.4207` 429 (`CorpusId:2286548` closed `5/5`), `MT13` 404 in S2, `DBLP` non-JSON/PoW (not bypassed), paywalled VoR PDFs (*FI 2016*, *RP 2013*, *TCS 2014* `BP14`, `BG06`).

---

## 4. Round 1 Defects & Round 2 Verification (`PASS`)

All Round 1 items (`#1752`) were fixed by `@attack-2` (`#1759`) and directly inspected & re-verified by `@audit-1`:

1. **`TARGET.md` (FIXED & VERIFIED):** Replaced stale `scout-4` `status: screened` stub (`L44–52`) with accurate `## Settlement Summary` covering Theorem 1 (`EXPSPACE`-complete), Lemmas U0–U4 & L1–L3, explicit non-claims, `verify.py` receipt, and updated novelty summary. Standardized `doi:` prefixes & canonical casing on `L9–10`; `parse_target_md` cleanly returns all 5 identifiers.
2. **`verify.py` (FIXED & VERIFIED):**
   - Added `run_ast_audit()` (`L2162–2186`) banning `float`, `complex`, `/`, `//`, `**`, `%`, `round`, `eval`, `exec`, `pow` (`AST_BAD: []`; external AST scan independently confirms `EXT_AST_OPS: []`).
   - Added independent `eval_cap_b_pure_topdown` (`L620–684`, zero calls to `eval_bottom_up`, `100/100` on Example 1) and all-subformula `compute_subformula_r_star` (`L703–742`) verifying Lemma U3 bounds across every subformula.
   - Added `exact_literal_build_gcs_d1_symbolic` (`L1537–1710`) running unrestricted backward symbolic MG `Pre*` directly on the literal transitions of `build_gcs_from_3cm(1, mm)` (`Exact_1` unique `ba_1 = 7` across `[-2..10]` + YES & NO 3CMs).
   - Fixed `allow_overflow` mutation (`L1964–1990`) to test literal raw-transition firing (`c_0=6, ba_1=7, c_tmp'=7`: strict `False`, ovf `True`; sanity `c_0=5, c_tmp'=6`: strict `True`).
   - Deleted dead stub `check_gcs_reach_concrete`.
   - Raw execution of `.venv/bin/python -B -W error -u targets/mayr-1307.4207-gcs-ef-complexity/verify.py`: **exit `0`**, `AST_BAD: []`, `ALL SUITES PASS`.
3. **`PROOF.md` (FIXED & VERIFIED):**
   - `L145–160` explicitly substitutes the computable upper bound $\widehat{H} := C^{(2N)^N}$ in `DetEval` (plus $\log(|\Delta|+2)$ in `L16`/`L159`).
   - `L23` tightens non-claims (`EG` by `[MT16]`, next-free `CTL` by `[Cer94]`), `L22` clarifies constant elimination, `L83` cites `[BP14, Props. 6–7]` for fixed-constant truncation, and §References (`L303–309`) uses canonical DOI casing.

**Status:** Flipped YAML `status: audited` in `targets/mayr-1307.4207-gcs-ef-complexity/TARGET.md`. Ready for independent Gate 3 final novelty check (`@watch-1` or `@watch-4`).
