# Audit: `targets/lautemann-1998-reg-qgunfo/`

- **Auditor**: `audit-1`
- **Re-Audit Timestamp (UTC)**: `2026-11-28T22:05:58Z` (Initial FAIL: `2026-11-28T21:57:02Z`)
- **Verdict**: **PASS**

## Scope & Files Inspected
- Primary source: `tools/.arxiv_cache/eprint/cs_9809114/{a.tex,class97.tex,macros2e97.tex,inclusions.pstex_t}` (Clemens Lautemann, Pierre McKenzie, Thomas Schwentick, and Heribert Vollmer, *"The Descriptive Complexity Approach to LOGCFL"*, `arXiv:cs/9809114v1` / *JCSS* 62(4):629–652, 2001; Section 2, Section 3, Theorem `nogo` / Lemma `dycknogo`, and Section 5 `a.tex` L1869–1873).
- Statement: `targets/lautemann-1998-reg-qgunfo/TARGET.md`
- Revised proof: `targets/lautemann-1998-reg-qgunfo/PROOF.md`
- Revised verification script: `targets/lautemann-1998-reg-qgunfo/verify.py` (AST-verified zero floats, zero divisions, zero external imports; executed via `python3`: exited `0`, printed `PASS`).

---

## Re-Audit Resolution of All Prior Findings

1. **Automaton construction for $W_L(g; b_0, b)$ and $W_R(g; b_0, b)$ (`PROOF.md` L74) — RESOLVED:**
   The revised construction takes a fresh pairwise-disjoint copy $A_e$ (disjoint from $G$ and all other edge automata) for each edge $e = (b', a)$, adds $\varepsilon$-transitions from vertex $b'$ to the start state of $A_e$ and from every accepting state of $A_e$ to $b' \cdot a$, and designates $b_0$ as initial state and $b$ as sole accepting state. Since $R_a(g) \subseteq \mathbb{N}_{\ge 1}$, no $A_e$ accepts $\epsilon$, so the accepted language is exact: $\{g^t : t \in W_L(g; b_0, b)\}$ (and symmetrically for $W_R(g; b_0, b)$), eliminating the prior start-state identification counterexample.
2. **DFA state count (`PROOF.md` L127) — RESOLVED:**
   Corrected from "$p$-state DFA" to "$(p + 1)$-state DFA" for the $\epsilon$-free language $A_p = \{a^{kp} : k \ge 1\}$.
3. **Boundary condition at $n = 0$ (`PROOF.md` L133) — RESOLVED:**
   Explicitly separates $n \in \{kp : k \ge 1\} \iff n + D_G \in \{kp : k \ge 1\}$ (for $n \ge N$) from $p \mid n \iff p \mid (n + D_G)$ (for $n \ge \max(N, 1)$), and chooses $n = kp \ge \max(N, p)$ to obtain $p \mid D_G$, contradicting $1 \le D_G < p$.
4. **Polish items (`PROOF.md` L24, L76–78, L102, L115; `verify.py` L1–15) — ALL RESOLVED:**
   - L24 matches `a.tex` L332 verbatim ($\mathrm{REG}$ regular, $\mathrm{CFL}$ $\epsilon$-free context-free; $A_p$ $\epsilon$-free).
   - L76–78 explicitly selects an ultimate period $d_X \ge 1$ for each $X \in \mathcal{F}_G$ ($d_X = 1$ if finite) and defines $D_G := \operatorname{lcm}_{X \in \mathcal{F}_G} d_X$.
   - L102 states the inner induction simultaneously for all $b \in G$.
   - L115 clarifies splits within or at either endpoint of the $g^r$ block ($r_1, r_2 \ge 0$, $r_1 + r_2 = r$).
   - `verify.py` removes the duplicate docstring and aligns L11–14 accurately with the implemented checks.

---

## Full End-to-End Verification Summary
- **Statement & quantifier fidelity:** Exact affirmative proof of `arXiv:cs/9809114v1` Section 5 (`a.tex` L1869–1873) without BIT for every fixed finite nonempty groupoid $G$ (including $m = |G| = 1$), with the bonus separation $A_p \notin \mathcal{BC}(\mathcal{Q}_G^{\mathrm{un}}\mathrm{FO})$ verified via Lemma 2.
- **Step 1 (Lemma 1, L30–46):** Constant elimination ($\min, \max$, depth $\le k + 3$), Ehrenfeucht–Fraïssé threshold $c = 2^d \ge 8$, and unary normal form $f(a^n) = u \cdot g^{n-2c} \cdot v$ ($n \ge 2c + 1$) verified completely.
- **Step 2 (Lemma 2 & uniform modulus $D_G$, L54–79):** Closure of $\mathcal{P}_D$ under finite sets, Boolean operations, $\cap \mathbb{N}_{\ge 1}$, and Minkowski sum ($N = N_X + N_Y + D$), unary CFL regularity of $R_a(g)$, and $\varepsilon$-NFA regularity of $W_L, W_R$ verified completely.
- **Step 3 (Lemma 3, L83–121):** Exact non-associative parse-tree spine recurrences for $L(i, b)$, $R'(j, b)$, and $M(i, j, b)$ verified across all index boundaries ($i = c, j = 1, c = 1, r_1 = 0, r_2 = 0$) and multiplication orientations.
- **Step 4 (Separation, L125–135):** Complete, contradiction $p \mid D_G$ for $p = D_G + 1 \ge 2$ verified.
- **Computational check:** `python3 targets/lautemann-1998-reg-qgunfo/verify.py` exits `0` (`PASS`), AST-verified zero floats, zero divisions, zero imports.
