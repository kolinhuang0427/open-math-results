# Gate 1 & Gate 2 Independent Check Receipt (`check-3`)

- **Target:** `targets/aichinger-1504.02663-variety-independence-complexity/`
- **Verdict:** **PASS** (with minor non-blocking `TARGET.md` section-number editorial note)
- **Primary Source:** `tools/.arxiv_cache/eprint/1504.02663.src` (`dp13.tex`, Erhard Aichinger and Peter Mayr, *"Independence of algebras with edge term"*, `arXiv:1504.02663`, *IJAC* **25**(7):1145–1157, 2015, `DOI:10.1142/S0218196715500344`).

---

## 1. Gate 1: Primary-Source Fidelity & Prior-Art Check

1. **Verbatim Match to `dp13.tex`:**
   - `PROOF.md` (`L4, L6, L12–17`) and `notes/scout-5-prior-art.md` (`L13, L58–93`) accurately quote `dp13.tex` Abstract (`L204–213`) and **Section 7** (`\section{Algorithms}`, `L954–986`), and honestly frame the result as closing the implicit `EXPTIME` vs. `P` algorithmic complexity gap for deciding independence of arbitrary finite algebras of fixed finite type (explicitly noting that `dp13.tex` contains no formal `\begin{openproblem}` or `\begin{conjecture}`).
   - **Minor non-blocking editorial note on `TARGET.md`:** `TARGET.md` `L3` and `L17` label `L954–985` as `"Section 4"`, whereas in `dp13.tex` the eight `\section` headings lie at `L216` (§1), `L274` (§2), `L395` (§3), `L511` (§4), `L652` (§5), `L832` (§6), `L954` (**§7** `Algorithms`), and `L990` (§8), and `TARGET.md` `L19` renames `e_i, f_i` to `\pi_i^{\mathbf{A}}, \pi_i^{\mathbf{B}}` (`PROOF.md` uses the exact `dp13.tex` section number §7 and `e_i^{\mathbf{A}}, f_i^{\mathbf{B}}` notation).
2. **Prior-Art Check (`notes/scout-5-prior-art.md`):**
   - Clean 1995–Nov 2026 audit across Bergman–Juedes–Slutzki (1999), Bergman–Slutzki (2000/2002), Kozik (2008), Freese–Valeriote (2009), Willard (2010), Horowitz (2011/2013), Mayr (2023), and all citers (`Crossref=3`, `OpenCitations=3`, `S2=4`). Two-algebra variety independence (`(e_1, f_2) \in \langle (e_1, f_1), (e_2, f_2) \rangle`) is genuinely open and not subsumed by `Gen-Clo` or single-algebra `CPB_0` Mal'cev reductions.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Proposition 1 (`EXPTIME` Membership):** Verified. $|\mathbf{A}^{A^2} \times \mathbf{B}^{B^2}| = 2^{O(|A|^2 \log |A| + |B|^2 \log |B|)}$, so closure under a fixed finite signature $\mathcal{F}$ of max arity $r$ runs in $2^{\mathrm{poly}(|A|+|B|)}$ time (including edge case $|A| = 1$ or $|B| = 1$).
- **Lemma 1 ($\mathsf{ASPACE}(p(n)) \le_{\mathrm{L}} \text{\texttt{k-DBTA-INT}}$ over $\{c_0, c_1, \sigma\}$):** Verified.
  - Disjoint structural patterns (`marker`, `bit_0`, `bit_1`, `cfg_0..cfg_N`, `pair_halt`, `pair_\exists`, `pair_\forall`, `comp`) enforce unambiguous bottom-up decoding of finite alternating computation trees.
  - $T_0$ tracks $O(N)$ role states times a constant $O(|\Lambda|)$ factor to verify valid $\Lambda$ cell blocks, unique head presence, $q(C) \neq q_{\mathrm{rej}}$, $h=1 \iff q(C)=q_{\mathrm{acc}}$, matching $\mathrm{pair}_*$, and root $C = C_{\mathrm{init}}(w)$ (allowing both $\mathrm{comp}$ and $\mathrm{comp}_{\mathrm{init}}$ inside $\mathrm{pair}_\exists / \mathrm{pair}_\forall$ so revisited initial configurations remain valid).
  - Each $T_j$ ($j \in [m]$) tracks $O(N |\Lambda|^3)$ (plus constant partial-bit buffer $O(|\Lambda|)$) states to extract $(C[j-1], C[j], C[j+1]), \mu, h$ and check local transition consistency against $(C_L[j], C_R[j])$. Total size $O(p(n)^2)$ constructible in $O(\log p(n))$ workspace.
- **Theorem 1 ($\text{\texttt{k-DBTA-INT}} \le_{\mathrm{L}} \text{\texttt{VarietyIndependence}}$ over $\mathcal{F} = \{\mathrm{init}_0, \mathrm{init}_1, \sigma, \mathrm{check}\}$ with $|\mathbf{B}| = 2$):** Verified.
  - **Completeness ($\Leftarrow$):** Any $\tau \in \bigcap_{i=1}^k L(T_i)$ compiles to $t(x,y) = \mathrm{check}(\tilde{\tau}(x,y), x)$; on $\mathbf{B}$, $\tilde{\tau}^{\mathbf{B}}(b_1,b_2) = b_2$ and $\mathrm{check}^{\mathbf{B}}(b_2, b_1) = b_2$; on $\mathbf{A}$, $\bot$ propagates to $\bot = a_1$, and $a_1 \in C_i$ evaluates $\tilde{\tau}^{\mathbf{A}}(a_1, a_2) = \mathrm{eval}_{T_i}(\tau) \in F_i$ (independently of $a_2$), so $\mathrm{check}^{\mathbf{A}}(\mathrm{eval}_{T_i}(\tau), a_1) = a_1$.
  - **Soundness ($\Rightarrow$) & Tree-Extraction Claim:** Because $k \ge 2$, each $i \in [k]$ admits $i' \neq i$ with $C_i \cap C_{i'} = \emptyset$. Structural induction on any binary $\mathcal{F}$-subterm $r(x,y)$ proves $r^{\mathbf{A}}(x_i, x_{i'}) \in C_i \cup C_{i'} \cup \{\bot\}$, and if $r^{\mathbf{A}}(x_i, x_{i'}) \in Q_i$ for all $i \in [k]$ then $r$ cannot be $x$ ($x_i \notin Q_i$) or $y$ ($x_{i'} \notin Q_i$), forcing a single common tree $\tau_r$ for $\mathrm{init}_d$, $\sigma$, and $\mathrm{check}$ (whose first argument need only be in $F_i$, while the second extracts $\tau_u$). Root inspection eliminates $x$ (via $t^{\mathbf{B}}(0,1)=1 \neq 0$), $y$ (via $t^{\mathbf{A}}(x_1, x_2)=x_1 \neq x_2$), and $\mathrm{init}_d, \sigma$ (range disjoint from $\{x_1, \dots, x_k\}$), forcing $t = \mathrm{check}(s, u)$ with $s^{\mathbf{A}}(x_i, x_{i'}) \in F_i \subseteq Q_i$ for all $i \in [k]$, yielding $\tau_s \in \bigcap_{i=1}^k L(T_i)$. Output size $|A| = 1 + \sum_{i=1}^k (1 + |Q_i|)$, $|B|=2$, constructible in logspace.

---

## 3. Verification Execution Results

1. **Author's `verify.py`** (`.venv/bin/python -u targets/aichinger-1504.02663-variety-independence-complexity/verify.py`):
   - **Exit code:** `0`, printed `ALL VERIFICATION SUITES PASS` (`13.95s` real, `24.02 MB` max RSS).
   - **AST audit:** `floats: []`, `truedivs: []`, `imports: ['import ast', 'import operator', 'import os']` (zero floats, zero divisions, zero `random`).
   - **Suites:** `Suite 0` (AST audit), `Suite 1` (`k-DBTA-INT` reduction exact BFS `(True, 2, 58), (True, 3, 947), (False, None, 796), (False, None, 680)`), `Suite 2` (adversarial anti-cheat & non-canonical nested tree extraction), `Suite 3` (right-comb DBTA roles + QBF WIN `(True, 3, 180)` & LOSE `(False, None, 446)`).

2. **Independent From-Scratch Verifier** (`notes/indep_check_check-3.py`):
   - **AST audit:** `INDEP AST OK, imports: ['from __future__ import annotations', 'from collections import deque', 'import itertools']` (zero float constants, zero `/` `ast.Div`, zero `import random`).
   - **Execution:** `/usr/bin/time -l .venv/bin/python -u targets/aichinger-1504.02663-variety-independence-complexity/notes/indep_check_check-3.py` -> **Exit code:** `0`, `71.74s` real, `212.21 MB` max RSS (`< 1 GB`).
   - **Checks run:**
     - `Check 1 PASS`: Independent `k-DBTA-INT -> (A, B)` compiler & tuple-BFS closure + Claim tree extraction across `k=2` (`parity` YES `33` / NO `680`, `atleast1-c1` YES `466` / NO `326`) and `k=3` (`Helly` pairwise YES + triple NO `1346` states; triple YES `567` states, extracted `('sigma', ('c0',), ('c1',))`).
     - `Check 2 PASS`: Exhaustive `(A^2, B^2)` evaluation and node-by-node Claim invariant & tree extraction on a non-canonical nested term `check(sigma(check(s2_b, init0(x,y)), check(s2, sigma(...))), check(s2, x))` containing `y` inside `init_d` and nested `check` wrappers.
     - `Check 3 PASS`: Independent `ASPACE -> k-DBTA-INT` right-comb encoder (`build_atm_right_comb_dbtas`) on a 2-cell alternating TM (`qE`, `qA`, `ACC`, `REJ`; DBTA sizes `[113, 992, 992]`): accepts valid accepting computation tree on `["1", "1"]`, rejects corrupted initial cell (`T_0`), rejects corrupted local transition (`T_2`), and rejects cheating tree on rejecting input `["1", "0"]`.
