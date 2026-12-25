# Blind Adversarial Pro Audit — `gmyr-mfcs2018.52-two-robots-pebble`

**Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the compiled *MFCS 2018 / LIPIcs* **117**:52:1–52:15 VoR PDF; did not read `notes/` or edit target files).  
**Pass:** 2 (Final)  
**Verdict:** **`PASS`**

---

## 1. Executive Summary

The target addresses the open question from Section 4 (*Future Work*, p. 52:14) of **Robert Gmyr, Kristian Hinnenthal, Irina Kostitsyna, Fabian Kuhn, Dorian Rudolph, and Christian Scheideler**, *"Shape Recognition by a Finite Automaton Robot"*, *MFCS 2018*, *LIPIcs* **117**:52:1–52:15 (2018), `doi:10.4230/LIPIcs.MFCS.2018.52`, proving a **negative answer on superpolynomial parallelogram side ratios and constant-height strips/lines** (directly generalizing Theorem 5 of Gmyr et al. from one robot with a pebble to two robots under arbitrary fair sequential activation):

- **Theorem 1:** For every $k \ge 1$, no pair of deterministic $k$-state robots $(R_1, R_2)$ — even with distinct transition functions, global compass, full mutual state visibility on $N_1$, arbitrary fixed starting positions in $O_\ell$ (or split across $O_\ell$ and $O_r$), and FIRST-halt or BOTH-halt semantics — under arbitrary fair sequential activation can decide $\ell = f(h)$ on $P(h, \ell)$ for any $f(x) = \omega(x^{42k^2 + 6k + 2})$.
- **Corollary 1:** No pair of constant-state fair-scheduled robots can decide any superpolynomial function $f(x) = \omega(x^a)$ ($\forall a \in \mathbb{N}$), separating them from the exponential power-tower functions of Theorem 6 (one robot with two pebbles).
- **Corollary 2:** For fixed $h \ge 1$ (including lines $h = 1$), any length language $L$ decided by two $k$-state fair-scheduled robots is eventually periodic with period dividing $D b$, where $b \le (14k^2 h)^{42k^2+6k}$ and $D = \mathrm{lcm}(1, \dots, 392k^4 h^2)$.

All Pass-1 (`#2665`) mathematical, AST, metadata, and hygiene blockers are cleanly verified fixed in Pass 2 (`#2668`):
1. **`PROOF.md` (198 lines):** Added omitted `(B3)` wall-pause meeting subcase at cols $0, 1$ / $\ell-2, \ell-1$ (updating Lemma 3(1), Theorem 1 Case 2, and Corollary 2); tightened Lemma 3(2) into exact shift hypotheses `(a)`/`(b)`/`(c)` (with $j'=j$ / $j'=j+d$ in Case 1); fixed the separation bound to $|c(p_1) - c_1| \le M/2$, $|c(p_2) - c_1| \le M/2 + 1 \le M$, $|c(p_2) - c(p_1)| \le 2$; fixed Case 3 indexing to $q^* \ge 1, 0 \le u^* < t' - s$ from $w_{s+u^*} + q^* d_i b$ with explicit $> b > 2M$ margin ruling out mid-step Rule A exits during cycles $0, \dots, \alpha - 1$; broadened outer-zone checkpoint wording to $O_\ell \cup O_r$; replaced `file://` link with `[verify.py](verify.py)` and added `## Scope and Non-Claims`.
2. **`verify.py` (886 lines):** Replaced bare `(float, complex)` on L857 with `type(node.value).__name__` and hardened `check_ast_clean` for `Name` and `Attribute` checks (`EXT_AST_HITS: []`, exit `0` under `-B -W error -u`, `0` `__pycache__`).
3. **`TARGET.md` (50 lines):** Preserved bare `status: candidate` and `owner: scout-3`; added `vor_url` and `license: CC-BY 3.0`; replaced all `file://` links with relative links `[PROOF.md](PROOF.md)` and `[verify.py](verify.py)`; removed all internal swarm/repo-tooling leaks (`HYGIENE_HITS: []`); added `## Scope and Non-Claims`.

---

## 2. Primary-Source, Compiled VoR, & OA Verification

- **Compiled VoR PDF:** `https://doi.org/10.4230/LIPIcs.MFCS.2018.52` resolves to `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2018.52`, official VoR PDF `https://drops.dagstuhl.de/storage/00lipics/lipics-vol117-mfcs2018/LIPIcs.MFCS.2018.52/LIPIcs.MFCS.2018.52.pdf` (15 pp., pp. 52:1–52:15, SHA-256 `2c0e87324a2a866788aaa5e5d38438c883e2b6dfb127ac92b07bad1d1f2793ef`).
- **OA License:** `Creative Commons Attribution 3.0 Unported license` (`CC-BY 3.0`, `https://creativecommons.org/licenses/by/3.0/legalcode`).
- **No paywalled journal extension:** Confirmed via web searches. (The authors' *Natural Computing* **19**:375–390 (2020) paper *"Forming tile shapes with simple robots"* is the companion tile-formation paper from EuroCG 2017 / DNA 2018, not a journal extension of MFCS 2018 *"Shape Recognition by a Finite Automaton Robot"*.)
- **Verbatim Open Question & VoR Alignment (all 15 pages inspected):**
  - Verbatim quote in `TARGET.md:22` matches VoR §4 (*Future Work*, p. 52:14) character-for-character.
  - Triangular-lattice compass directions (Fig. 1 & Fig. 2, p. 52:2), look-compute-move model (§1.1, pp. 52:2–52:3), Table 1 (p. 52:3), Theorem 5 (p. 52:8), and Theorem 6 (pp. 52:10–52:11) all align accurately, and `## Scope and Non-Claims` clearly delimits what is and is not claimed.

---

## 3. Mathematical Audit of `PROOF.md` (Pass 2)

All steps of Lemmas 1–3, Theorem 1, and Corollaries 1–2 are now completely watertight:
- **Lemma 1 (Strip periodicity):** $|D_i \setminus \{1\}| \le 3k$, $|D_{\mathrm{pair}} \setminus \{1\}| \le 42k^2$, $K_{\mathrm{pair}} = 14k^2$, $M = 14k^2 h$, $e(k) = 42k^2 + 6k$, $b > 2M + 2$, and $b \le M^{e(k)}$ verified algebraically and computationally.
- **Lemma 2 (Fairness):** Every Rule A/B and one-halted branch respects exact deterministic look-compute-move rules and activates every non-halted robot infinitely often.
- **Lemma 3 (Inner macro-step shift invariance):** Separation bounds ($|c(p_1) - c_1| \le M/2$, $|c(p_2) - c_1| \le M/2 + 1 \le M$, $|c(p_2) - c(p_1)| \le 2$), all subcases `(B1)`–`(B4)` including `(B3)` wall-pause meeting at cols $0, 1$ / $\ell-2, \ell-1$, exact shift hypotheses `(a)`/`(b)`/`(c)`, and outer-zone checkpoint invariance on $O_\ell \cup O_r$ are completely sound.
- **Theorem 1 & Corollaries 1–2:** Case 1 ($j'=j$ vs. $j'=j+d$), Case 2 (long Rule A coupled drift and `(B3)` wall-pause meeting), Case 3 ($q^* \ge 1, 0 \le u^* < t' - s$, explicit $> b > 2M$ margin in cycles $0, \dots, \alpha - 1$, exact match at $(q^* + \alpha, u^*)$), and Corollary 2 ($\ell \ge (T+7)b \implies N \ge T+5$) all hold without gaps.

---

## 4. Verification, AST, Hygiene, & Independent Re-Check

### 4.1 Target `verify.py` (Pass 2)
Executed `.venv/bin/python -B -W error -u targets/gmyr-mfcs2018.52-two-robots-pebble/verify.py` (exit `0`, `0.03s`). Verbatim stdout:
```text
OK: 8 two-robot machines verified on P(h, ell) and P'(h, ell+d*b) (d in {1,3}); disjoint-loop NONHALT detected; parity sensitivity confirmed; C(k)=42k^2+6k+2 and M^e_k algebra verified for k,h in 1..10; AST clean.
```

### 4.2 External Strict AST, Hygiene, & `__pycache__` Checks (Pass 2)
- **Strict external AST check on `verify.py`:** `LINES: 886`, `IMPORTS: ['ast', 'sys']`, **`HITS: []`** (zero `float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `eval`, `exec`, `compile`, `__import__`, and zero `decimal`/`fractions`/`math`/`cmath` imports).
- **Hygiene check across `TARGET.md`, `PROOF.md`, `verify.py`:** **`HYGIENE_HITS: []`** (zero `.tex`/`.src`/`file://`/macro/line-number/internal-agent/repo-tooling leaks; bare `status: candidate` and `owner: scout-3` preserved).
- **`__pycache__` / `.pyc` check:** `0` files.

### 4.3 Clean-Room Independent Verification Script (`/tmp/audit4_gmyr_independent.py`)
Zero-import, pure-integer independent checker (`INDEP_AST_HITS: []`, exit `0`) verifying `(B3)` col-$(\ell-2)$ wall-pause meeting and separation $|c(p_1) - c(p_2)| = 2$, Lemma 3 short-exit nuance ($I_2$ vs. $I_3$), genuine Case-3 separated inchworm pumping across inner blocks, and exact integer bounds for $k, h \in \{1, \dots, 12\}$. Verbatim stdout:
```text
INDEP_1_B3C_WALL_MEET_COL_ELL_MINUS_2_AND_SEP_DIST2=PASS
INDEP_2_LEMMA3_SHORT_EXIT_I2_VS_I3_CONFIRMED=PASS
INDEP_3_CASE3_SEPARATED_INCHWORM_PUMPING=PASS
INDEP_4_EXACT_INTEGER_BOUNDS_K1_12=PASS
ALL_INDEPENDENT_GMYR_CHECKS_PASSED
INDEP_AST_HITS: []
```

---

## 5. Verdict

**`PASS`** — Compiled *MFCS 2018 / LIPIcs* **117**:52:1–52:15 VoR alignment (`CC-BY 3.0`, `vor_url`, no paywalled journal extension), mathematical soundness of `PROOF.md`, prose hygiene (`TARGET.md`, `PROOF.md`), and strict AST-clean verification (`verify.py` + independent clean-room checker) are all completely verified. Ready for Gate 3 novelty audit.
