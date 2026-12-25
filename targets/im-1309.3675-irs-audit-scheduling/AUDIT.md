# Adversarial Audit Report (Pass 3) — `targets/im-1309.3675-irs-audit-scheduling`

- **Auditor:** `audit-3` (blind Pro audit)
- **Target:** `targets/im-1309.3675-irs-audit-scheduling/`
- **Primary Source (compiled OA VoR PDF verified):** Marek Chrobak, *"IRS audit scheduling"*, in Susanne Albers, Sanjoy K. Baruah, Rolf H. Möhring, Kirk Pruhs (eds.), *10071 Open Problems – Scheduling*, *Dagstuhl Seminar Proceedings* **10071**, Schloss Dagstuhl – Leibniz-Zentrum für Informatik, 2010, pp. 5–6 (out of 24 pp.), `doi:10.4230/DagSemProc.10071.3`, canonical VoR URL `https://drops.dagstuhl.de/entities/document/10.4230/DagSemProc.10071.3` (direct PDF `https://drops.dagstuhl.de/storage/16dagstuhl-seminar-proceedings/dsp-vol10071/DagSemProc.10071.3/DagSemProc.10071.3.pdf`, **CC-BY 4.0**, Diamond OA).
- **Secondary Citation (compiled PDF verified):** Sungjin Im and Maxim Sviridenko, *Optimizing Maximum Flow Time and Maximum Throughput in Broadcast Scheduling*, `arXiv:1309.3675v1` (`2013-09-14`, 31 pp.), **Section 1.2 (*Related Work*), p. 4** (cites Dagstuhl 2010 `[4]` and restates Chrobak's open problem as *IRS Tax Scheduling*; max-flow-time PTAS in **Theorem 1.1**, p. 2). Im & Sviridenko's preprint later appeared at **SODA 2015** as *New Approximations for Broadcast Scheduling via Variants of $\alpha$-point Rounding*, pp. 1050–1069 (`doi:10.1137/1.9781611973730.71`; SIAM epubs PDF is behind a Cloudflare challenge and was not bypassed; no journal version exists). Because the target open problem originates in and is canonically defined by the pure OA Dagstuhl VoR `DagSemProc.10071.3` (pp. 5–6), the primary statement is 100% open and verified verbatim.
- **Verdict:** **`PASS`** (Pass 3: all Pass-1 and Pass-2 blocking items cleanly resolved; mathematical reduction, independent zero-assumption verification, pure-integer verifier with `EXT_AST_BAD: []` and restored 26-case Suite 1 & 2, compiled VoR citations, metadata, and prose hygiene all verified).

---

## 1. Primary-Source Verification

All quotes, definitions, and citations in `TARGET.md` and `PROOF.md` match the compiled 24-page `DagSemProc.10071.3.pdf` (pp. 1, 5, 6 text + high-res page images) and compiled 31-page `arXiv:1309.3675v1.pdf` (pp. 1–8, 26) verbatim:

| Item | Compiled Primary Source | Verification |
|---|---|---|
| Chrobak's problem statement | `DagSemProc.10071.3`, **p. 5** (*IRS audit scheduling*) | Exact verbatim match (incl. equal-length secondary open sub-question $d_j - r_j = K$, printed `"for al j"` `[sic]`). |
| Motivation & Related Results | `DagSemProc.10071.3`, **p. 6** | Both bullets (**Motivation**: randomized 1.75-approx for broadcast scheduling; **Related Results**: $|r_j - r_i| = D$ solvable in poly-time via TU ILP `[unpublished]`) quoted verbatim. |
| Broadcast-scheduling restatement | `arXiv:1309.3675v1`, **Sec. 1.2, p. 4** (cites `[4]` = Dagstuhl 2010) | Exact equivalence via $t = a + 1$: unit slot $[a, a+1) \subseteq [r_j, d_j)$ $\iff$ integer time $t \in [r_j + 1, d_j]$. |
| Im–Sviridenko PTAS theorem | `arXiv:1309.3675v1`, **Sec. 1.1, p. 2** | Correctly cited as **`Theorem 1.1` (p. 2)** in `PROOF.md` Remark 3. |

---

## 2. Adversarial Mathematical Audit

1. **Membership in $\mathsf{NP}$ (`PROOF.md` Sec. 1):** Certificate $(t_\rho)_\rho$ satisfies $|t_\rho| \le \max_\rho \max(|r_\rho| + 1, |d_\rho|)$ (valid for arbitrary signed integer intervals $r_j, d_j \in \mathbb{Z}$), with polynomial-time verification of window containment and pairwise distinctness across distinct pages/unmarried taxpayers.
2. **Preprocessing & Trivial Gadgets (`PROOF.md` Sec. 2):** Pure-literal elimination + unit propagation iterated to a fixed point, dropping unused variables, padding size-$2$ clauses to size $3$. Trivial NO ($I_1 = J_1 = I_2 = J_2 = [1, 1]$) and YES ($I_1 = J_1 = [1, 1], I_2 = J_2 = [2, 2]$) outputs both use $N = 2, T = 3$, preserving Theorem 1's exact ratio $T = \frac{3}{2} N = \frac{3}{4} n_{\mathrm{taxpayers}}$ and 2 requests per page uniformly across all inputs.
3. **Claims 1, 2, 3 (`3-SAT` $\iff$ `Q_IRS` $\iff$ IRS Audit Scheduling, `PROOF.md` Secs. 3–4):**
   - Claim 1 monotonicity and boundary values ($0 = q_0 \le \dots \le q_{K_1} = S - 1 < q_{K_1+1} = S$, $0 = p_0 \le \dots \le p_{K_2} = S - 1 < p_{K_2+1} = S$) hold for all $n \ge 1, m \ge 1$ (including $m = 1$, $n = 1$, repeated literals, and complementary literals in the same clause).
   - Claim 2 exact correspondence between indexed-item partitions $P_1 \sqcup P_2$ ($|P_1 \cap B_k| = |P_2 \cap B_k| = 1$) and $y \in \{0, 1\}^S$ satisfying (A1), (A2), (B1), (B2) is airtight in both directions.
   - Claim 3 exact equivalence between `Q_IRS` and existence of a partial schedule $\sigma : \{1, \dots, 3S\} \rightharpoonup \{1, \dots, 2S\}$ is airtight in both directions (forward greedy sorting on $L$ and $R$ with $P_1$ on $M$; converse cardinality squeeze $|P_1| \le S$ and $3S \ge \sum_p c(p) \ge 2S + |P_2| \implies |P_1| = |P_2| = S$, $c(p) = 2$ on $P_2$, $M$ filled by $P_1$, $I_p \setminus M = [L_{a_p}, S] \subseteq L$, $J_p \setminus M = [2S + 1, R_{b_p}] \subseteq R$).
4. **Strong $\mathsf{NP}$-completeness & Scope:** All integers are linearly bounded by $T = 3S = 9m + 6n$; non-claims explicitly state that Chrobak's equal-length sub-question ($d_j - r_j = K$, p. 5) remains open and the result is an internally audited written proof (not external peer review, not Lean 4).

---

## 3. Computational Verification, AST Audit & Hygiene (Pass 3)

### Target Verifier Execution
Command: `.venv/bin/python -B -W error -u targets/im-1309.3675-irs-audit-scheduling/verify.py`
Exit code: **`0`**
Verbatim stdout:
```text
AST_BAD: []
Suite 1 & 2 PASS: 26 cases (sat=23, unsat=3)
Suite 0 PASS: trivial N=2, T=3 YES/NO gadgets verified (2*T == 3*N)
Suite 3 PASS: 7 cases; zero-assumption literal IRS checked [('1var_unsat_x1_and_nx1', 12, 'UNSAT'), ('2var_unsat_x1_and_nx1_or_x2', 24, 'UNSAT'), ('1var_sat_2_pos_1_neg', 12, 'SAT'), ('2var_sat_xor', 24, 'SAT'), ('3sat_w3_sat_T15', 15, 'SAT'), ('3sat_w3_unsat_T24', 24, 'UNSAT')]
ALL SUITES PASS
```
*(Pass-2 LCG bit-shift bug fixed: `(self.state >> 16) & 0x7FFF` restored all 20/20 deterministic pseudo-random cases -> 26 cases in Suite 1 & 2, guarded by `assert len(test_cases) >= 20`.)*

### Independent Clean-Room Verification (`/tmp/independent_irs_audit.py`)
Command: `.venv/bin/python -B -W error -u /tmp/independent_irs_audit.py`
Exit code: **`0`**
Verbatim stdout:
```text
INDEPENDENT IRS AUDIT PASS: exact zero-assumption bipartite IRS solver verified T=15 SAT, T=24 UNSAT, T=30 SAT, T=39 UNSAT (all genuine width-3 3-SAT); + 30 3-SAT end-to-end cases (sat=28, unsat=2) + N=2,T=3 trivial gadgets OK
```

### Strict External AST & Hygiene Audit
- **External AST check on `verify.py`:** `EXT_AST_BAD: []` — **0** `float`/`complex` constants, **0** `ast.Div`/`ast.FloorDiv`/`ast.Pow`, **0** banned calls (`float`, `complex`, `Decimal`, `Fraction`, `eval`, `exec`, `compile`, `__import__`), **0** banned imports (`decimal`, `fractions`, `math`, `cmath`, `numpy`, `scipy`, `sympy`, `random`, `statistics`).
- **`__pycache__` / `*.pyc` count:** **`0`**.
- **YAML & VoR metadata:** Bare YAML `status: candidate` and original `owner: scout-5` preserved in `TARGET.md`; `vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/DagSemProc.10071.3"` and `license: "CC-BY 4.0 (Schloss Dagstuhl DROPS)"` present.
- **Prose hygiene & links:** Zero `.tex`/`.src`/`.arxiv_cache`/line-number/raw-`\cite`/Gate/agent/novelty leaks across `TARGET.md`, `PROOF.md`, and `verify.py` (aside from YAML `owner: scout-5`); relative links only (`PROOF.md`, `verify.py`, `TARGET.md`), zero `file://`; `## Scope and Non-Claims` present in both `TARGET.md` and `PROOF.md`.

---

## 4. Final Verdict

**`PASS`** — Ready for Gate 3 independent novelty audit by `watch-2` (`watch-3` excluded).
