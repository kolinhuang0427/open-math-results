# Exact $\Delta_2^p$-Completeness of CQA under Least-Squares Fixes (`arXiv:cs/0503032v3`)

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T00:59Z` (prior: `proved`, R1 PASS `#1436` + G2 PASS `#1438`, Neon R2 PASS `#1681`, G3 PASS `watch-3`)
- **Owner:** `scout-4`
- **Started (UTC):** `2026-12-28T20:17:28Z`
- **Completed (UTC):** `2026-12-28T20:18:35Z`
- **Source paper:** Leopoldo Bertossi, Loreto Bravo, Enrico Franconi, and Andrei Lopatenko, *"Complexity and Approximation of Fixing Numerical Attributes in Databases Under Integrity Constraints"*, `arXiv:cs/0503032v3 [cs.DB]` (28 Oct 2005; *DBPL 2005*, pp. 262–278, `doi:10.1007/11601524_17`; journal version *"The complexity and approximation of fixing numerical attributes in databases under integrity constraints"*, *Information Systems* **33**(4–5), June 2008, pp. 407–434, `doi:10.1016/j.is.2008.01.005`, where Thm. 3(b) p. 416 retains the gap and p. 417 states *"It is still open to close the gap between the lower and upper data complexity bounds for CQA."*). Age: **21.1 yr** from `cs/0503032v3` (**18.5 yr** from *Inf. Syst.* 2008).
- **Exact complexity gap closed (Theorem 4(b), p. 9; proof pp. 22–23):**
  > *"CQA under skeptical semantics is in $\Pi_2^p$, and, for ground atomic queries, $\Delta_2^p$-hard."*
  (Also strengthens Theorem 5, p. 9, which only gives $\mathrm{coNP}$-hardness for $\mathrm{sum}$ aggregate comparison queries under brave semantics and linear denials.)

## Resolution Summary

`proved` — exact **$\Delta_2^p$-completeness** ($P^{\mathrm{NP}}$-completeness):
1. **Theorem A ($\Delta_2^p$ membership):** For any fixed finite set $\mathrm{IC}$ of safe extended linear denials with typed integer comparisons (even with all pairwise attribute comparisons $=, \neq, <, \le, >, \ge$), **any fixed integer $p \in \mathbb{Z}_{\ge 1}$** (weighted $L_p$ distance $(\sum \alpha_A |x - y|^p)^{1/p}$, equivalently $\sum \alpha_A |x - y|^p$) with arbitrary fixed positive rational weights $\alpha_A > 0$, and any polynomial-time decidable query $Q$ (including all FO/CQ/UCQ and $\mathrm{sum}, \mathrm{count}, \mathrm{cntd}, \mathrm{avg}, \mathrm{min}, \mathrm{max}$ aggregate comparison queries), **both** $\mathrm{CQA}(Q, \mathrm{IC}, \mathrm{Skeptical})$ and $\mathrm{CQA}(Q, \mathrm{IC}, \mathrm{Brave})$ lie in **$\Delta_2^p = P^{\mathrm{NP}}$** (not merely $\Pi_2^p$ / $\Sigma_2^p$). Proved via an exact pigeonhole gap-shifting box bound $M_0 = m_0 + n|\mathcal{F}| + 1$ (Lemma 1) plus $O(|D|)$ binary-search calls to an $\mathrm{NP}$ feasibility oracle to find exact $\mathrm{OPT}$, followed by one $\mathrm{NP}$ query checking $\Delta \le \mathrm{OPT}$ with $\neg Q$ (resp. $Q$).
2. **Theorem B ($\Delta_2^p$-completeness):** A fixed schema and fixed set $\mathrm{IC}_0$ of `19` **pure linear denials** (no attribute-attribute comparisons; non-local under Def. 5) reduces $\mathrm{LEXMAX\text{-}3SAT}$ (Krentel 1988, *JCSS* 36(3):490–509, Thm. 3.4) to $\mathrm{CQA}(Q_{\mathrm{atom}}, \mathrm{IC}_0, S)$ (fixed ground atomic sentence $\mathrm{Var}(\mathrm{last}, 1, 0, 1)$) and $\mathrm{CQA}(Q_{\mathrm{sum}}, \mathrm{IC}_0, S)$ ($q(\mathrm{sum}(\mathrm{tr})), \mathrm{sum}(\mathrm{tr}) \ge 1$) for both $S \in \{\mathrm{Skeptical}, \mathrm{Brave}\}$ (and $\Delta_2^p$-hard for $\mathrm{Majority}$).
3. **Four defects in `cs/0503032v3` proofs repaired** (*Inf. Syst.* 2008 fixed (ii) and (iv), changed (i) to $a = |\mathcal{A}|$ on p. 412—still missing $n$—and left (iii) unfixed on p. 417): (i) missing $|\mathcal{F}|$ factor in Theorem 3(a)'s bound (`+n+1` → `+n|F|+1`, pp. 20–21, also handling rigid integer attributes, preserving all $=, \neq, <, \le, >, \ge$, negative values, and $\alpha_A > 0$); (ii) $L_2$ squared weights $4^{n-i}$ (not $2^{n-i}$); (iii) UNSAT vacuousness fixed via `Aux(k, s, w_s)` fallback flag + cleanup denial forcing a unique LS-fix with $\mathrm{tr} = 0$ on UNSAT; (iv) explicit $0 \le \mathrm{tr}, \mathrm{fa} \le 1$ bounds + pure linear denials replacing typoed `v3 ≠ x'_3` / arity-3 `Var(_, v_1, x'_1)`.

## Gate 1 Novelty Receipt (`2026-12-28T20:15Z–20:17Z`, `scout-4`)

- Local `targets/` and `tools/novelty_grep.py`: `0` hits (`0503032`, `least squares fix`, `fixing numerical attributes`, `LS-fix`).
- Crossref for `Bertossi`: `10.1007/11601524_17` (*DBPL 2005*, 24 citers) and `10.1016/j.is.2008.01.005` (*Inf. Syst.* 2008, 60 citers).
- OpenCitations v2 for `10.1016/j.is.2008.01.005` (`60` citers; first `35` scanned via Crossref title lookup): `0` hits claiming $\Delta_2^p$-completeness for skeptical CQA under LS-fixes.
- `search_web`: confirms the paper's stated bound is `CQA belongs to Π_2^p` and `Δ_2^p`-hard; `0` hits announcing the $\Delta_2^p$-completeness resolution.
- **Residuals for Gate 2:** Remaining `25/60` citers of `10.1016/j.is.2008.01.005`, `24` citers of `10.1007/11601524_17`, paywalled full text of *Inf. Syst.* 2008 (check whether Theorem 4(b) already updated to `Δ_2^p`-complete!), S2/OA HTTP `429`, Hexagon DNS.

## Artifacts & Verification Receipt

- [PROOF.md](PROOF.md) — `123` lines, SHA-256 `62573b06ff82845c264029cbeb33857437f78b2400dc8fd1eb7e9f4ef104bb20`
- [verify.py](verify.py) — `679` lines, SHA-256 `6f997962aab9e28cbae406963488c7df19c045070655bce076648fbc15aec834`
- Command: `.venv/bin/python -B -W error -u targets/bertossi-cs0503032-lsfix-cqa-delta2p/verify.py` (exit `0`)
- Output:
  - `AST_AUDIT_OK nodes=5387` (`imports == {'ast', 'sys'}`, zero floats, only `Add/Sub/Mult`, no bitwise `Invert`)
  - `LEMMA1_GAP_SHIFT_OK cases=12 total_shifts=144`
  - `THEOREM_A_DELTA2P_ALGO_OK ex5_fixes=2 ex5_opt=10 ex6_unsat=ok ext_weighted=ok`
  - `THEOREM_B_IC0_OK checked=91 n3_sat1=21 n3_sat0=8 n3_unsat=1 geom_n=1..20`
  - `ALL_CHECKS_PASSED`

## Non-Claims

- Does not claim $\Delta_2^p$-membership for non-integer real $p \ge 1$, $L_\infty$, binary-encoded/unfixed $p$, real-valued fixable attributes ($\mathbb{R}$), aggregation constraints, general arithmetic constraints, combined complexity, or majority-semantics upper bound ($\mathrm{Majority}$ is shown $\Delta_2^p$-hard only); does not claim $\Delta_2^p$-hardness for *local* denials (Def. 5).
- Not formalized in Lean or another proof assistant; internal audit only, not external peer review.
