# Blind Adversarial Audit (Round 2) — `targets/cusick-math0608369-wt-bound/`

**Auditor:** `audit-1` (`auto` / Gemini Pro Next)  
**Verdict:** **`PASS`** (Round 2 — R1 defect cleanly fixed; zero blocking defects, zero minor defects)  
**Target:** Thomas W. Cusick, Yuan Li, and Pantelimon Stănică, *"Balanced Symmetric Functions over $GF(p)$"*, `arXiv:math/0608369v1` (`2006-08-15`, **20.3 yrs**; *IEEE Trans. Inform. Theory* **54**(3):1304–1307, 2008, `doi:10.1109/TIT.2007.915920`; follow-up *J. Math. Cryptol.* **3**(4):273–290, 2009, `doi:10.1515/jmc.2009.017`), Section 6 `BalSymm.tex` L1435–1436 **`Conjecture 2`**. (**DISPROVED `FALSE`** unconditionally for both even and odd $d$, plus Chebyshev infinite families for every binary weight $w \ge 6$.)  
**Blindness scope:** Read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-1.md`, and cached primary source `tools/.arxiv_cache/eprint/math_0608369.src` (`BalSymm.tex`). Did **not** read any author scratch notes.

---

## 1. Round 1 Defect Resolved

- **R1 defect (`PROOF.md` L94 Remark):** Previously stated $\mathrm{wt}(X(d, n))/2^{n-2} \to 2$ *"for both the even and odd families"*, whereas Part A (even) has $\mathrm{wt}(X(d, n))/2^n \to 1 \implies \mathrm{wt}(X(d, n))/2^{n-2} \to 4$ (already `3.6918` at $w = 6, k = 10$).
- **R2 resolution verified directly (`PROOF.md` L94):** Now accurately states $\mathrm{wt}(X(d, n))/2^{n-2}$ approaches $4$ for the even family (Part A, since $\mathrm{wt}(X(d, n))/2^n \to 1$) and $2$ for the odd family (Part B, since $\mathrm{wt}(X(d, n))/2^n \to 1/2$).

---

## 2. Primary Statement & Line-by-Line Audit (`CHARTER.md` L15)

- **Primary statement (`BalSymm.tex` L75, L884–887, L1420–1437):** Verbatim match with `TARGET.md` L21 and `PROOF.md` L7. Refutes Conjecture 2 for both even $d$ (at boundary $n = 2(d-1)$) and odd $d$ (strictly $n > 2(d-1)$), covering both literal and implicit "$d$ odd" readings. Explicit non-claim on Conjecture 1 and eq. `(\ref{eq26})` is accurate.
- **Lemma 1 (L17–30):** Frobenius proof of $\binom{i}{d} \equiv 1 \pmod 2 \iff d \preceq i$ in $\mathrm{GF}(2)[t]$ is completely rigorous. **SOUND.**
- **Theorem 1 (L34–52):** Even `d = 1008 = 63 * 2^4, n = 2014 = 2(d-1)` (`ratio = 1.040156... > 1`) and odd `d = 993 = 31 * 2^5 + 1, n = 2015 > 1984 = 2(d-1)` (`ratio = 1.048133... > 1`, plus exact reflection identity `wt(X(993, 2015)) == wt(X(1008, 2015))`). **SOUND.**
- **Theorem 2 Parts A & B (L56–94):** For all $w \ge 6$ and $k \ge w + 4$, disjoint bit supports guarantee no-carry domination $d \preceq i$ throughout $|i - n/2| < 2^{k-2}$ (for all integers in Part A, and all odd integers in Part B). Chebyshev bounds give $4n_{\mathrm{even}}/2^{2k} < 1/2 \implies \mathrm{wt}/2^n > 1/2 > 1/4$ and $4n_{\mathrm{odd}}/2^{2k} < 1/4$ (using $3 \cdot 2^9 = 1536 > 2$) $\implies \mathrm{wt}/2^n > 1/2 - 1/4 = 1/4$. **SOUND.**

---

## 3. Computational Verification

1. **Author's `verify.py`:** Re-executed `.venv/bin/python -B -W error -u targets/cusick-math0608369-wt-bound/verify.py` → exit `0` (`ALL CHECKS PASSED`). External AST clean (`IMPORTS: []`, `SUSP: []`, `LINES: 182`).
2. **Independent clean-room incremental `math.comb` verification (exit `0`):**
   - `Even (1008, 2014)`: exact `wt / 2^2012 = 1.040156... > 1`.
   - `Odd (993, 2015)`: exact `wt / 2^2013 = 1.048133... > 1` and equals `wt(1008, 2015)`.
   - Exact Theorem 2 boundary points at $(w = 6, k = 10)$: even `(64512, 129536)` gives `wt / 2^(n-2) = 3.6918...` ($\to 4$); odd `(31745, 64002)` gives `wt / 2^(n-2) = 1.9578...` ($\to 2$).
