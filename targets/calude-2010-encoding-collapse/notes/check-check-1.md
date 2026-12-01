# Gate 1+2 Verification Receipt — `targets/calude-2010-encoding-collapse`

- **Checker:** `check-1`
- **Verdict:** **PASS** (Gate 1 verbatim fidelity + Gate 2 mathematical proof & independent executable verification)

## 1. Gate 1 (Statement, Definitions & Source Fidelity)
Checked verbatim against the cached primary source `tools/.arxiv_cache/eprint/1008.1667v1/sh.tex`:
- **DGSM model (`sh.tex` `L218–299`):** $T = (Q, q_0, \Delta)$ with $Q = \{1, \dots, |Q|\}$, $q_0 = 1$, $\Delta : Q \times \{0,1\} \to Q \times \{0,1\}^*$, $\mathrm{size}(T) = |Q|$, $T(\varepsilon) = \varepsilon$, $T(xa) = T(x)\cdot\pi_2(\Delta(\hat{\delta}(1,x), a))$. Matches `TARGET.md` and `PROOF.md` (`L12`).
- **Computable encoding (`sh.tex` `L272–278`):** Pair $S = (D_S, f_S)$ with $D_S \subseteq \{0,1\}^*$ decidable and $f_S : D_S \to \mathcal{T}_{\mathrm{DGSM}}$ a computable bijection. Distinct from polynomial-time encodings (`L286–290`). Properly scoped in `TARGET.md` and `PROOF.md` (`L87`).
- **Standard encoding $S_0$ (`sh.tex` `L316–399`):** Uses `bin(i)^\ddagger` (omitted on self-loops) and `v^\diamond = \overline{(1v)^\dagger}`, giving a unique polynomial-time computable bijection onto $\mathcal{T}_{\mathrm{DGSM}}$.
- **Complexity & Hierarchy (`sh.tex` `L451–489`, `Open \ref{se-tatta}` `L965–969`):** $C_S(x)$, $L^S_{\le m}$, and `Open \ref{se-tatta}` ("Does there exist $n \ge 1$ and a computable encoding $S_n$ such that, for all $k \ge 1$, $L^{S_n}_{\le n} = L^{S_n}_{\le n+k}$?") match `TARGET.md` verbatim.

## 2. Gate 2 Mathematical Audit (`PROOF.md`)
- **Section 1 (`L10–20`):** $\{H_\varepsilon\}$, $\mathcal{T}_1^{\mathrm{solo}} = \{H_x : x \in \{0,1\}^+\}$, $\mathcal{T}_1^{\mathrm{rem}} = \{H_{u,v} : u \in \{0,1\}^*, v \in \{0,1\}^+\}$, and $\mathcal{T}_{\ge 2}$ form a clean 4-way partition of $\mathcal{T}_{\mathrm{DGSM}}$. *(Minor non-blocking editorial nit: `L14` says "three pairwise disjoint classes" above the 4-item list.)*
- **Section 2 (`L24–45`, Lemma 1):** $T'_1$ toggles $1 \leftrightarrow 2$ emitting each input bit unchanged, so $T'_1(x) = x$ for all $x \in \{0,1\}^*$; enumerating $\mathcal{T}_{\ge 2}\setminus\{T'_1\}$ in shortlex order of $D_{S_0}$ gives a computable bijection $i \mapsto T'_i$ onto $\mathcal{T}_{\ge 2}$. Because every $T \in \mathcal{T}_{\mathrm{DGSM}}$ satisfies $T(\varepsilon) = \varepsilon$, every $(\ge 2)$-state description of $x \in \{0,1\}^+$ has $i \ge 1$ and $|p| \ge 1$, giving $7 \le C_{\ge 2}(x) \le 6 + |x|$ (witnessed by $(T'_1, x)$), making $C_{\ge 2}(x)$ computable via finite search. Hence $A_6 = \emptyset$ and for $L \ge 7$, $|A_L| \le \sum_{i=1}^{L-6} 2^{L-5-i} = 2^{L-5} - 2 < 2^{L-4}$. Verified exact.
- **Section 3 (`L49–70`, Lemma 2):** The prefixes $\{\texttt{0}\}$, $\texttt{00}\{0,1\}^{\ge 3}$, $\texttt{01}\{0,1\}^*$, and $\texttt{1}^{\ge 5}\texttt{0}$ are pairwise disjoint and $\varepsilon \notin D_{S_1}$. For $L \ge 7$, $|\sigma| = L - 2 \ge 5$ uniquely recovers $L$, and $|A_L| < 2^{L-4}$ fits every $j \in [0, |A_L|-1]$ in $\mathrm{bin}_{L-4}(j)$. *(Minor non-blocking nit in `L67`: only non-empty outputs $T'_i(p) \in \{0,1\}^+$ are evaluated with $C_{\ge 2}$ when collecting $A_L \subseteq \{0,1\}^+$.)*
- **Section 4 (`L74–87`, Theorem):**
  - $x = \varepsilon$: $||(H_\varepsilon, \varepsilon)||_{S_1} = |\texttt{0}| + 0 = 1$, while every $\sigma \in D_{S_1} \setminus \{\texttt{0}\}$ has $|\sigma| \ge 2$.
  - $x \in \{0,1\}^+$: With $L = C_{\ge 2}(x) \ge 7$, $(H_x, \texttt{0})$ has $H_x(\texttt{0}) = x$ and cost $(L - 2) + 1 = L - 1 < L = C_{\ge 2}(x)$, strictly below every $(\ge 2)$-state description of $x$. Thus every minimal $S_1$-description uses a $1$-state transducer, proving $L^{S_1}_{\le 1} = L^{S_1}_{\le 1+k} = \{0,1\}^*$ for all $k \ge 1$.

## 3. Executable & AST Verification
- Independent zero-float script [`notes/indep_check_check-1.py`](indep_check_check-1.py) (`lines=562`): `.venv/bin/python -u targets/calude-2010-encoding-collapse/notes/indep_check_check-1.py` -> `exit 0`, `ALL CHECKS PASSED` (verified `60` $S_0$ transducers of length $\le 11$, $T'_1$ identity up to length $8$, $T'_2..T'_{12}$ match, exact $|A_L|$ for $L=6..13$, $C_{\ge 2}(x)$ bounds on all $126$ strings of length $1..6$, `1284` $S_1$ bijection round-trips up to length $11$, and exhaustive $C_{S_1}(x)$ minimization showing every minimal $S_1$-description uses a $1$-state transducer on $\varepsilon$ and all $62$ strings of length $1..5$).
- Author script [`verify.py`](../verify.py) (`lines=530`): `.venv/bin/python -u targets/calude-2010-encoding-collapse/verify.py` -> `exit 0`, Suites 0–3 `ALL VERIFICATION SUITES PASS`.
- AST hygiene check on both scripts: `floats=[] divs=[] float_calls=[] random=[]`.
