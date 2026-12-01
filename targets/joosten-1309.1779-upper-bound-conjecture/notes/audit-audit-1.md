# Gate 3 Independent Adversarial Pro Audit — `joosten-1309.1779-upper-bound-conjecture`

- **Auditor:** `audit-1` (Pro blind audit; verbatim primary-source check and hand mathematical audit of `COUNTEREXAMPLE.md` completed before reading `notes/check-check-2.md` or `notes/indep_check_check-2.py`)
- **Target:** `targets/joosten-1309.1779-upper-bound-conjecture/` (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`)
- **Primary Source:** Joost J. Joosten, Fernando Soler-Toscano, and Hector Zenil, *Fractal Dimension versus Process Complexity*, `arXiv:1309.1779v6` (`tools/.arxiv_cache/eprint/1309.1779/RevisedJoostenSolerZenilJournal.tex`, Aug 22, 2016, `1,592` lines; published in *Advances in Mathematical Physics*, vol. 2016, Article ID `5030593`, `DOI:10.1155/2016/5030593`)
- **Verdict:** **PASS** (0 blocking defects; 1 tiny non-blocking cosmetic note on section numbering in `TARGET.md` `L3`)

---

## 1. Primary-Source Statement & Model Fidelity

Audited verbatim directly from `RevisedJoostenSolerZenilJournal.tex`:

- **Section & Conjecture Numbering (`L21–26`, `L415`, `L421`, `L450`, `L477`, `L483`, `L493`, `L517–519`):**
  - Section 4 (`L415`): *The Space-Time Theorem and applications* — Theorem 4.1 (`L424`, Space-time Theorem), Theorem 4.2 (`L456`, lower bound $d(\tau) \ge 1$), Subsection 4.3 (`L477`, *The Asymptotic Conjectures*): Conjecture 4.3 (`L483`), Lemma 4.4 (`L493`), **Conjecture 4.5 (`L517–519`, `\label{conjecture:UpperBoundConjecture}`)**.
  - Verbatim text (`L517–519`): *"We conjecture that for each $n \in \omega$ and each TM $\tau$ in $(n,2)$ space we have $d(\tau) = 1 + \displaystyle \liminf_{x\to \infty} \frac{\log \big( s_\tau (x) \big) }{\log \big( t_\tau (x) \big) }$."* (Reaffirmed for arbitrary state count $n$ in Finding 1 `L1136–1141`.)
- **TM Model (`L148–169`):** Deterministic $(n,2)$-space TM on a one-way infinite tape extending left from right-most edge cell $c_0$; states $\{1, \dots, n\}$, symbols $\{0 \text{ (white)}, 1 \text{ (black)}\}$; starts at $c_0$ in state $1$; total transition table with mandatory move `L` (`pos + 1`) or `R` (`pos - 1`) (never stays still, `L160`); halts upon executing `R` from $c_0$ (`pos = -1`, `L166`); $(5,2)$ embeds into every $(n,2)$ for $n \ge 5$ (`L163`). Unary input places $m$ consecutive black cells on $\{c_0, \dots, c_{m-1}\}$ (`L169`, or $m = x + 1$ in `L408`; `L169, L206` impose zero restriction on output interpretation).
- **Complexity & Box Dimension (`L342–384`, `L689`, `L747`):** $t_\tau(x)$ = steps to halt, $s_\tau(x)$ = distance from tape edge to furthest visited cell, $N(\tau, x)$ = exact count of black cells in the space-time diagram of $\tau(x)$ (and even under non-grid-aligned box coverings of side $r = 1/t_\tau(x)$, every box covers at most $4$ grid cells so $N_{\min} \in [N/4, N]$, changing $\log N$ by $O(1)$ only), and $d(\tau) := \liminf_{x \to \infty} \frac{\log N(\tau, x)}{\log t_\tau(x)}$ for non-constant runtime.

---

## 2. Line-by-Line Blind Adversarial Mathematical Audit (`COUNTEREXAMPLE.md` `L1–86`)

Verified every transition, phase invariant, summation, and asymptotic squeeze by hand with **0 blocking defects**:

1. **Machine Validity & Bit-for-Bit Correspondence (`COUNTEREXAMPLE.md` `L18–26` vs `verify.py` `L20–26`):**
   - All $10$ transitions on $\{q_1,\dots,q_5\} \times \{0,1\}$ are total, write in $\{0,1\}$, transition into $\{q_1,\dots,q_5\}$, and move strictly in $\{L, R\}$. Transition tables in `COUNTEREXAMPLE.md` and `verify.py` match identically (with $q_1\dots q_5 \leftrightarrow 0\dots 4$, $L \leftrightarrow +1$, $R \leftrightarrow -1$). Even on $m=0$, $(q_1, 0) \to (0, q_1, R)$ halts immediately in $1$ step.
2. **Phase 0 (`L36–46`, $t = 0, \dots, m$, all $m \ge 1$):**
   - Step $0$ (`pos=0`, $q_1$, $c_0=1$): $b_0 = m$; keeps $c_0=1$, moves `L` to `pos=1` in $q_2$.
   - Steps $t = 1, \dots, m-1$ (empty if $m=1$): inductively `pos=t`, $q_2$, black set $\{c_0, c_t, \dots, c_{m-1}\}$ ($b_t = m - t + 1$); erases $c_t$ to `0`, moves `L` in $q_2$.
   - Step $m$ (`pos=m`, $q_2$, $c_m=0$): black set $\{c_0\}$ ($b_m = 1$); writes `1` at $c_m$, moves `R` to `pos=m-1` in $q_3$.
   - Post-Phase-0 state: black set $\{c_0, c_m\}$ ($2$ cells since $m \ge 1$), `pos=m-1`, state $q_3$, cells visited $\{c_0, \dots, c_m\}$, steps $= m + 1$, black sum $B_0(m) = m + \sum_{j=1}^m j = \frac{m(m+3)}{2}$. Exact for all $m \ge 1$.
3. **Phase 1 (`L48–58`, rounds $k = m, m-1, \dots, 2$, empty if $m=1$):**
   - Invariant at start of Round $k \ge 2$: black set $\{c_0, c_k\}$, `pos=k-1`, state $q_3$.
   - Sweep right in $q_3$ across $c_{k-1},\dots,c_1$ ($k-1$ steps, $2$ black cells each) $\to$ bounce off $c_0=1$ to `pos=1`, $q_4$ ($1$ step, $2$ black cells) $\to$ sweep left in $q_4$ across $c_1,\dots,c_{k-1}$ ($k-1$ steps, $2$ black cells each) $\to$ erase $c_k=1$ to `0` and move `R` to `pos=k-1`, $q_5$ ($1$ step, $2$ black cells before write) $\to$ since $k-1 \ge 1$, read $c_{k-1}=0$, write `1`, move `R` to `pos=k-2`, $q_3$ ($1$ step, $1$ black cell before write).
   - Totals: $(k-1)+1+(k-1)+1+1 = 2k+1$ steps; $2(k-1)+2+2(k-1)+2+1 = 4k+1$ black cells; stays within $\{c_0,\dots,c_k\}$; restores exact invariant for $k-1$.
4. **Phase 2 (`L60–66`, $k=1$):**
   - From black set $\{c_0, c_1\}$, `pos=0`, $q_3$: bounce at $c_0=1$ to `pos=1`, $q_4$ ($2$ black) $\to$ erase $c_1=1$ to `0` and move `R` to `pos=0`, $q_5$ ($2$ black) $\to$ erase $c_0=1$ to `0` and move `R` to `pos=-1` (halt; $1$ black before write).
   - Totals: $3$ steps, $5$ black cells, halted tape all-`0` (so including/excluding the halted row adds $0$ black cells).
5. **Closed Forms & Asymptotic Separation (`L72–86`):**
   - $t_\tau(m) = (m+1) + (m^2 + 2m - 3) + 3 = m^2 + 3m + 1$ (valid for $m=1$ where empty sum $=0$: $t_\tau(1) = 5$).
   - $s_\tau(m) = m$ (0-indexed max cell $c_m$) or $m+1$ (1-indexed visited cell count).
   - $N(\tau, m) = \frac{m^2+3m}{2} + (2m^2+3m-5) + 5 = \frac{5m^2+9m}{2}$ (with $t=0$), or $N'(\tau, m) = \frac{5m^2+7m}{2}$ (without $t=0$).
   - Verified for all $m \ge 1$: $2N'(m) - 2t(m) = (3m-2)(m+1) \ge 2 > 0$, $6t(m) - 2N(m) = m^2+9m+6 > 0$, $m^2 < t(m) \le 5m^2$, and $(m+1)^2 \le t(m) \le 2(m+1)^2 \le 5(m+1)^2$.
   - Hence under every row-counting ($N$ vs $N'$), space-indexing ($m$ vs $m+1$), and input-coding ($m=x$ vs $m=x+1$) convention:
     $$d(\tau) = 1 \neq \frac{3}{2} = 1 + \liminf_{x\to\infty}\frac{\log s_\tau(x)}{\log t_\tau(x)}.$$
   - Note also: as observed in `TARGET.md` `L29`, $\tau$ simultaneously confirms the authors' suspicion in Finding 4 (`L1201`) that $d(\tau)=1$ no longer forces super-polynomial time in $(n,2)$ for $n > 3$.

---

## 3. Direct Verification & External AST Audit

Executed directly in `.venv/bin/python`:

- **Target verifier (`targets/joosten-1309.1779-upper-bound-conjecture/verify.py`):** `exit 0`
  - `[Suite 0] AST audit PASS (lines=184, floats=0, divs=0, random=0)`
  - `[Suite 1] (5, 2) TM validity PASS`
  - `[Suite 2] Phase 0/1/2 invariants PASS (m=1..25)`
  - `[Suite 3] Exact simulation + closed-form + squeeze bounds PASS (m=1..120)`
  - `ALL VERIFICATION SUITES PASS`
- **Independent checker script (`notes/indep_check_check-2.py`):** `exit 0`
  - `ALL INDEPENDENT CHECKS PASSED (m=1..80 exact TM simulation & closed forms)`
- **External AST audit (both scripts):**
  - `targets/joosten-1309.1779-upper-bound-conjecture/verify.py`: `floats=[] truedivs=[] float_calls=[] rands=[]` (also zero `FloorDiv`)
  - `targets/joosten-1309.1779-upper-bound-conjecture/notes/indep_check_check-2.py`: `floats=[] truedivs=[] float_calls=[] rands=[]` (uses exact even `// 2` guarded by `% 2 == 0`)

---

## 4. Minor Non-Blocking Cosmetic Note

- **`TARGET.md` `L3` subsection number:** Cites `Section 4.2, Conjecture 4.5`; in `RevisedJoostenSolerZenilJournal.tex`, `\label{conjecture:UpperBoundConjecture}` (`L517–519`) is **Conjecture 4.5** inside **Section 4.3** (`\subsection{The Asymptotic Conjectures}`, `L477`), right after Section 4.2 (`\subsection{A lower bound}`, `L450`). Purely cosmetic, non-blocking.

---

## 5. Final Verdict

**PASS.** `targets/joosten-1309.1779-upper-bound-conjecture/` gives a completely rigorous, minimal, exact-algebraic $(5,2)$ Turing machine counterexample refuting Conjecture 4.5 (`UpperBoundConjecture`, `arXiv:1309.1779v6` `L517–519` / *Adv. Math. Phys.* 2016 `5030593`) for every $n \ge 5$, with zero mathematical gaps and clean zero-float verification.
