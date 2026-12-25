# Proof: Exponential DPLL and Resolution Lower Bound for Symmetrical $SBW_n^0$

## Theorem

Let $SBW_n^0$ be the simplified Graphplan-based CNF encoding of the symmetrical ($k = 0$) Structured Blocksworld planning task with $n$ blocks and $T = n - 1$ time steps (`prelim.tex`, `SBW.tex` of `arXiv:cs/0701184v2`, *LMCS* **3**(1:6):1–41, 2007). For every $n \ge 5$, let $m = \lfloor (n+1)/2 \rfloor \ge 3$.

1. **(Resolution lower bound via $ofPHP_m$):** From any general (DAG) resolution refutation $\Pi$ of $SBW_n^0$ of size $S$, one can construct a tautology-free DAG resolution refutation $\Pi'$ of the onto functional pigeonhole principle $ofPHP_m$ of size at most $m^2 S + |ofPHP_m|$.
2. **(DPLL-to-resolution p-simulation):** From any DPLL refutation (with unit propagation, and optionally pure-literal elimination) of $SBW_n^0$ with $S$ tree nodes, one can construct a DAG resolution refutation of $SBW_n^0$ of size at most $(|V| + 1)^2 S$, where $|V| = 3n^3 - 5n^2 - 1$.
3. **(Corollary):** By Razborov's lower bound on resolution refutations of $ofPHP_m$ (A. Razborov, *J. Comput. System Sci.* **69**(1):3–27, 2004; cited in `lbproofs.tex:29–30` as $\exp(\Omega(m / (\log(m+1))^2))$), every general resolution refutation — and hence every DPLL refutation (and CDCL refutation) — of $SBW_n^0$ has size
   $$\exp\!\left(\Omega\!\left(\frac{n}{(\log n)^2}\right)\right).$$

This resolves the open problem posed in `SBW.tex:82–85` and `introduction.tex:304–306` in the exact same sense of *"exponential in $n$"* established by Hoffmann–Gomes–Selman's Theorem 5.1 (`the:map-base-lb`, `lbproofs.tex:259–269`) for $MAP_n^1$.

---

## 1. Exact Definition of $SBW_n^0$ and $ofPHP_m$

### 1.1 $SBW_n^0$ (`prelim.tex:116–134`, `SBW.tex:27–75`, `SBW-proofs.tex`)

Blocks are indexed $\{1, \dots, n\}$, and $0$ denotes table $t_2$. All blocks are good ($k = 0$), so any block $i \in \{1,\dots,n\}$ may be stacked onto any $j \in \{0,\dots,n\} \setminus \{i\}$.

- **Facts:**
  - `on-table(i)` for $1 \le i \le n$ (initially true),
  - `clear(i)` for $0 \le i \le n$ (initially true),
  - `above-t2(i)` for $0 \le i \le n$ (initially true only for $i = 0$),
  - `on(i, j)` for $1 \le i \le n$, $0 \le j \le n$, $i \neq j$ (initially false).
- **Actions:**
  - `movetot2-i-j` ($1 \le i \le n$, $0 \le j \le n$, $i \neq j$):
    - $\mathrm{pre} = \{\text{on-table}(i),\, \text{clear}(i),\, \text{above-t2}(j),\, \text{clear}(j)\}$,
    - $\mathrm{add} = \{\text{on}(i,j),\, \text{above-t2}(i)\}$,
    - $\mathrm{del} = \{\text{on-table}(i),\, \text{clear}(j)\}$.
  - `movefromt2-i-j` ($1 \le i \le n$, $0 \le j \le n$, $i \neq j$):
    - $\mathrm{pre} = \{\text{on}(i,j),\, \text{clear}(i),\, \text{above-t2}(i)\}$,
    - $\mathrm{add} = \{\text{on-table}(i),\, \text{clear}(j)\}$,
    - $\mathrm{del} = \{\text{on}(i,j),\, \text{above-t2}(i)\}$.
  - `NOOP-p` for each non-static fact $p$: $\mathrm{pre} = \{p\}$, $\mathrm{add} = \{p\}$, $\mathrm{del} = \emptyset$.
  - *(Static fact `above-t2(0)`:)* No non-NOOP action adds or deletes `above-t2(0)`. Omitting `NOOP-above-t2(0)` (and `above-t2(0)` from preconditions) yields the exact variable count:
    - $t = 1$: $n$ (`movetot2-i-0`) $+ n$ (`NOOP-ot`) $+ n$ (`NOOP-cl(1..n)`) $+ 1$ (`NOOP-cl(0)`) $= 3n + 1$.
    - $t = 2$: $n^2$ (`movetot2-i-j`) $+ n$ (`movefromt2-i-0`) $+ n$ (`NOOP-ot`) $+ (n+1)$ (`NOOP-cl`) $+ n$ (`NOOP-ab`) $+ n$ (`NOOP-on(i,0)`) $= n^2 + 5n + 1$.
    - $t \in \{3,\dots,n-1\}$: $n^2$ (`movetot2`) $+ n^2$ (`movefromt2`) $+ n$ (`NOOP-ot`) $+ (n+1)$ (`NOOP-cl`) $+ n$ (`NOOP-ab`) $+ n^2$ (`NOOP-on`) $= 3n^2 + 3n + 1$.
    - Total: $(3n+1) + (n^2+5n+1) + (n-3)(3n^2+3n+1) = 3n^3 - 5n^2 - 1$, matching `SBW.tex:75` verbatim.
  - *(Encoding robustness:)* Our reduction $r$ also remains valid if `NOOP-above-t2(0)` is included (set $r(\text{NOOP-above-t2}(0)(t)) := 1$), if `above-t2(i)` is omitted from $\mathrm{pre}(\text{movefromt2-}i\text{-}j)$, or if `clear(i)` is additionally placed in $\mathrm{add}(\text{movetot2-}i\text{-}j)$.
- **Presence & Clauses ($T = n - 1$):**
  - Action $a$ is present at $t = 1$ iff $\mathrm{pre}(a) \subseteq I$; at $t > 1$ iff every $p \in \mathrm{pre}(a)$ is in $\mathrm{add}(a')$ for some $a'$ present at $t - 1$.
  - **AC (precondition):** for each $a$ present at $t > 1$ and each $p \in \mathrm{pre}(a)$, $\{\neg a(t)\} \cup \{a'(t-1) \mid a'\text{ present at }t-1,\; p \in \mathrm{add}(a')\}$.
  - **GC (goal):** for each $i \in \{1,\dots,n\}$, $\{a'(T) \mid a'\text{ present at }T,\; \text{above-t2}(i) \in \mathrm{add}(a')\}$.
  - **EC (mutex):** for each $t \in \{1,\dots,T\}$ and each incompatible pair $a \neq a'$ present at $t$ (either both non-NOOPs, or one is `NOOP-p` and $p \in \mathrm{del}$ of the other), $\{\neg a(t), \neg a'(t)\}$.

*(Note: in `SBW-proofs.tex` lines 113–124, `movetot2` does NOT delete `clear(i)`, and `NOOP-clear(i)` is present after moving `i` onto `t_2` unless a block is moved onto `i`. Both `prelim.tex` and `SBW-proofs.tex` match the definition above, verified against the exact formulas $3n^3 - 5n^2 - 1$ for $k=0$ and $4n^2 + 13n - 44$ for $k=n-2$ excluding static `NOOP-clear(b_k)`.)*

### 1.2 $ofPHP_m$ (`lbproofs.tex:19–30`)

Over Boolean variables $x_k$ for pigeons $x \in P := \{1, \dots, m\}$ and holes $k \in H := \{1, \dots, m - 1\}$, $ofPHP_m$ consists of:
- **Pigeon clauses:** $\{x_1, \dots, x_{m-1}\}$ for all $x \in P$.
- **Exclusion (injectivity) clauses:** $\{\neg x_k, \neg x'_k\}$ for all $x \neq x' \in P$ and $k \in H$.
- **Functionality clauses:** $\{\neg x_k, \neg x_{k'}\}$ for all $x \in P$ and $k \neq k' \in H$.
- **Onto clauses:** $\{1_k, \dots, m_k\}$ for all $k \in H$.

---

## 2. Reduction $r$ from $SBW_n^0$ to $ofPHP_m$

Fix $n \ge 5$ and let $m = \lfloor (n+1)/2 \rfloor \ge 3$. Define the parity parameters:

- **Odd $n = 2m - 1$:** $t_{\mathrm{off}} := 0$, no dummy block, spacers $s_0 := 0$ ($t_2$) and $s_k := m + k$ for $1 \le k \le m - 1$.
- **Even $n = 2m$:** $t_{\mathrm{off}} := 1$, dummy block $d := 2m$, spacers $s_0 := d$ and $s_k := m + k$ for $1 \le k \le m - 1$.

In both cases, $T = n - 1 = t_{\mathrm{off}} + 2m - 2$, $P = \{1, \dots, m\}$, $S = \{s_1, \dots, s_{m-1}\}$, and $\{0\} \cup (\{d\}\text{ if even}) \cup P \cup S$ partitions $\{0, 1, \dots, n\}$.

The **intended plan family** alternates placing a pigeon $x \in P$ onto $s_{k-1}$ at step $t_{\mathrm{off}} + 2k - 1$ and immediately capping it with spacer $s_k$ at step $t_{\mathrm{off}} + 2k$ (after moving dummy $d$ onto $t_2$ at step $1$ in the even case).

### 2.1 Surviving variables

The only variables with $r(v) = v$ are:
- $x_k := \text{movetot2-}x\text{-}s_{k-1}(t_{\mathrm{off}} + 2k - 1)$ for $x \in P$, $1 \le k \le m - 1$,
- $px_k := \text{NOOP-above-t2}(x)(t_{\mathrm{off}} + 2k - 1)$ for $x \in P$, $2 \le k \le m - 1$.

**Presence check:**
- For $k = 1$ and odd $n$, $t = 1$ and `movetot2-x-0` has all preconditions in $I$.
- For $k = 1$ and even $n$, $t = 2$, $s_0 = d$: `on-table(x)`, `clear(x)`, `clear(d)` are achieved at $t = 1$ by NOOPs, and `above-t2(d)` is achieved at $t = 1$ by `movetot2-d-0`.
- For $2 \le k \le m - 1$, $t = t_{\mathrm{off}} + 2k - 1 \ge 3$: `on-table(x)`, `clear(x)`, `clear(s_{k-1})` are always achievable by NOOPs, and `above-t2(s_{k-1})` is achieved at $t - 1 \ge 2$ by `movetot2-s_{k-1}-1` (since `above-t2(1)` is achieved at $t = 1$ and persisted by `NOOP-above-t2(1)`).
- For $px_k$ ($2 \le k \le m - 1$), $t = t_{\mathrm{off}} + 2k - 1 \ge 3$ and `above-t2(x)` is achieved at $t = 1$ and persisted by NOOPs.

### 2.2 Definition of $r : V \to V \cup \overline{V} \cup \{0, 1\}$

For every present variable $v \in V$:

1. **`movetot2-i-j(t)`:**
   - If even $n$ and $(t, i, j) = (1, d, 0)$: $r(v) := 1$.
   - If $t = t_{\mathrm{off}} + 2k - 1$ ($1 \le k \le m - 1$), $i = x \in P$, $j = s_{k-1}$: $r(v) := x_k$ (identity).
   - If $t = t_{\mathrm{off}} + 2k$ ($1 \le k \le m - 1$), $i = s_k$, $j = x \in P$: $r(v) := x_k$.
   - Otherwise: $r(v) := 0$.
2. **`movefromt2-i-j(t)`** and **`NOOP-on(i,j)(t)`:** $r(v) := 0$.
3. **`NOOP-above-t2(i)(t)`:**
   - If $i = 0$ (when included): $r(v) := 1$.
   - If even $n$ and $i = d$: $r(v) := 1$ if $t \ge 2$, else $0$.
   - If $i = s_k \in S$: $r(v) := 0$ if $t \le t_{\mathrm{off}} + 2k$, else $1$.
   - If $i = x \in P$, letting $\Delta t := t - t_{\mathrm{off}}$:
     - $\Delta t \le 1$: $r(v) := 0$.
     - $2 \le \Delta t \le 2m - 3$: $r(v) := px_{\lfloor \Delta t / 2 \rfloor + 1}$ (identity when $\Delta t$ is odd).
     - $\Delta t = 2m - 2$: $r(v) := 1$.
4. **`NOOP-clear(i)(t)`:**
   - If $i = 0$: $r(v) := 0$.
   - If even $n$ and $i = d$: $r(v) := 1$ if $t = 1$, else $0$.
   - If $i = s_k \in S$: $r(v) := 1$ if $t \le t_{\mathrm{off}} + 2k$, else $0$.
   - If $i = x \in P$, letting $\Delta t := t - t_{\mathrm{off}}$:
     - $\Delta t \le 1$: $r(v) := 1$.
     - $2 \le \Delta t \le 2m - 3$: $r(v) := \neg px_{\lfloor \Delta t / 2 \rfloor + 1}$.
     - $\Delta t = 2m - 2$: $r(v) := 0$.
5. **`NOOP-on-table(i)(t)`:**
   - If even $n$ and $i = d$: $r(v) := 0$.
   - If $i = s_k \in S$: $r(v) := 1$ if $t \le t_{\mathrm{off}} + 2k - 1$, else $0$.
   - If $i = x \in P$:
     - If even $n$ and $t = 1$: $r(v) := 1$.
     - Otherwise, letting $\Delta t := t - t_{\mathrm{off}} \in \{1, \dots, 2m - 2\}$: if $\Delta t \le 2m - 4$, $r(v) := \neg px_{\lfloor (\Delta t + 1)/2 \rfloor + 1}$; if $\Delta t \in \{2m - 3, 2m - 2\}$, $r(v) := 0$.

**No transitive replacements:** Whenever $r(v) \in V \cup \overline{V}$ and $r(v) \neq v$, the target is either:
- $x_k$ from `movetot2-s_k-x(t_off + 2k)` (distinct action since $s_k \neq x$, distinct time step), or
- $px_k$ from `NOOP-above-t2(x)(t_off + 2k - 2)` (distinct time step) or `NOOP-clear(x)` / `NOOP-on-table(x)` (distinct fact predicate).

Every target satisfies $r(\text{target}) = \text{target}$.

---

## 3. Translation $t$ and Clause Subsumption into $ofPHP_m$

Following `lbproofs.tex:67–71`, define $t$ on literals of the surviving variables by:
$$t(x_k) = \{x_k\}, \qquad t(\neg x_k) = \{\neg x_k\}, \qquad t(px_k) = \{x_1, \dots, x_{k-1}\}, \qquad t(\neg px_k) = \{x_k, \dots, x_{m-1}\},$$
and extend $t$ to sets of literals by taking unions (with $t(0) = \emptyset$, $t(1) = \{1\}$).

**Lemma 1 (Base subsumption).** *For every $n \ge 5$ (odd or even) and every clause $C \in SBW_n^0$, at least one of the following holds:*
1. $1 \in r(C)$,
2. $\{w, \neg w\} \subseteq r(C)$ for some surviving variable $w$,
3. $\{z, \neg z\} \subseteq t(r(C))$ for some variable $z$ of $ofPHP_m$, or
4. *there exists an axiom $C^* \in ofPHP_m$ such that $C^* \subseteq t(r(C))$.*

*(Proof.)* Check all three clause types (with $T = t_{\mathrm{off}} + 2m - 2$):

- **GC clauses** (goal `above-t2(i)` at $t = T$, $1 \le i \le n$):
  - $i = d$ (even): contains `NOOP-above-t2(d)(T)`, mapped to $1$ ($T \ge 3$).
  - $i = x \in P$: contains `NOOP-above-t2(x)(T)`, mapped to $1$ ($\Delta t = 2m - 2$).
  - $i = s_k \in S$ with $1 \le k \le m - 2$: contains `NOOP-above-t2(s_k)(T)`, mapped to $1$ ($T > t_{\mathrm{off}} + 2k$).
  - $i = s_{m-1}$: `NOOP-above-t2(s_{m-1})(T) \mapsto 0`, and the only remaining non-zero adders of `above-t2(s_{m-1})` at $T = t_{\mathrm{off}} + 2(m-1)$ are `movetot2-s_{m-1}-x(T) \mapsto x_{m-1}` for $x \in P$, yielding the onto axiom $\{1_{m-1}, \dots, m_{m-1}\} \in ofPHP_m$.

- **EC clauses** ($\{\neg a_1(t), \neg a_2(t)\}$ at $1 \le t \le T$): If either $r(a_i(t)) = 0$, then $1 \in r(C)$. Assume both have $r(a_i(t)) \neq 0$.
  - $t = 1$, even $n$: the only non-NOOP with $r \neq 0$ is `movetot2-d-0(1)`, whose delete set is $\{\text{on-table}(d), \text{clear}(0)\}$; both `NOOP-on-table(d)(1)` and `NOOP-clear(0)(1)` map to $0$. So no pair survives.
  - $t = t_{\mathrm{off}} + 2k - 1$ ($1 \le k \le m - 1$): the non-NOOPs with $r \neq 0$ are `movetot2-x-s_{k-1}(t) \mapsto x_k` ($x \in P$).
    - Two such non-NOOPs ($x \neq x'$) give the exclusion axiom $\{\neg x_k, \neg x'_k\} \in ofPHP_m$.
    - A non-NOOP with a deleted NOOP (`on-table(x)` or `clear(s_{k-1})`): `NOOP-clear(s_{k-1})(t) \mapsto 0` (for $k = 1$, both `clear(0)` and `clear(d)(2)` map to $0$; for $k \ge 2$, $t > t_{\mathrm{off}} + 2(k-1)$). For `NOOP-on-table(x)(t)`: if $k = m - 1$, $\Delta t = 2m - 3$ gives $r = 0$; if $1 \le k \le m - 2$, $\Delta t = 2k - 1$ gives $r = \neg px_{k+1}$, so $r(C) = \{\neg x_k, px_{k+1}\}$ and $t(r(C)) = \{\neg x_k, x_1, \dots, x_k\}$ contains $\{x_k, \neg x_k\}$ (case 3).
  - $t = t_{\mathrm{off}} + 2k$ ($1 \le k \le m - 1$): the non-NOOPs with $r \neq 0$ are `movetot2-s_k-x(t) \mapsto x_k` ($x \in P$).
    - Two such non-NOOPs ($x \neq x'$) give the exclusion axiom $\{\neg x_k, \neg x'_k\} \in ofPHP_m$.
    - A non-NOOP with a deleted NOOP (`on-table(s_k)` or `clear(x)`): `NOOP-on-table(s_k)(t) \mapsto 0` ($t > t_{\mathrm{off}} + 2k - 1$). For `NOOP-clear(x)(t)`: if $k = m - 1$, $\Delta t = 2m - 2$ gives $r = 0$; if $1 \le k \le m - 2$, $\Delta t = 2k$ gives $r = \neg px_{k+1}$, so $r(C) = \{\neg x_k, px_{k+1}\}$ and $t(r(C))$ contains $\{x_k, \neg x_k\}$ (case 3).

- **AC clauses** (at $2 \le t \le T$, for action $a$ and $p \in \mathrm{pre}(a)$): If $r(a(t)) = 0$, then $\neg a(t) \mapsto 1$ (case 1). Otherwise check all actions with $r(a(t)) \neq 0$:
  1. $a = \text{movetot2-}x\text{-}s_{k-1}$ at $t = t_{\mathrm{off}} + 2k - 1$ ($x \in P$, $1 \le k \le m - 1$), $r(a(t)) = x_k$:
     - $p = \text{on-table}(x)$: adder `NOOP-on-table(x)(t-1)` maps to $1$ if $(k=1, \text{even})$ ($t - 1 = 1$), else ($k \ge 2$, $\Delta t_{\mathrm{prev}} = 2k - 2$) maps to $\neg px_k$, so $t(r(C)) \supseteq \{\neg x_k, x_k, \dots, x_{m-1}\}$ (case 3).
     - $p = \text{clear}(x)$: adder `NOOP-clear(x)(t-1)` maps to $1$ if $(k=1, \text{even})$, else ($k \ge 2$, $\Delta t_{\mathrm{prev}} = 2k - 2$) maps to $\neg px_k$ (case 3).
     - $p = \text{above-t2}(s_{k-1})$: if $(k=1, \text{even})$, $s_0 = d$ and adder `movetot2-d-0(1) \mapsto 1` (case 1). (For $k=1$, odd, $t=1$ has no AC clause.) If $k \ge 2$, `NOOP-above-t2(s_{k-1})(t-1) \mapsto 0`, and non-zero adders of `above-t2(s_{k-1})` at $t - 1 = t_{\mathrm{off}} + 2(k-1)$ are `movetot2-s_{k-1}-z(t-1) \mapsto z_{k-1}` ($z \in P$), giving $r(C) = \{\neg x_k, 1_{k-1}, \dots, m_{k-1}\}$, which contains the onto axiom $\{1_{k-1}, \dots, m_{k-1}\} \in ofPHP_m$ (case 4).
     - $p = \text{clear}(s_{k-1})$: adder `NOOP-clear(s_{k-1})(t-1)` maps to $1$ (for $(k=1, \text{even})$, $t-1=1$; for $k \ge 2$, $t-1 = t_{\mathrm{off}} + 2(k-1)$).
  2. $a = \text{movetot2-}s_k\text{-}x$ at $t = t_{\mathrm{off}} + 2k$ ($x \in P$, $1 \le k \le m - 1$), $r(a(t)) = x_k$:
     - $p = \text{on-table}(s_k)$: `NOOP-on-table(s_k)(t-1) \mapsto 1` ($t - 1 = t_{\mathrm{off}} + 2k - 1$).
     - $p = \text{clear}(s_k)$: `NOOP-clear(s_k)(t-1) \mapsto 1` ($t - 1 < t_{\mathrm{off}} + 2k$).
     - $p = \text{above-t2}(x)$: adder `movetot2-x-s_{k-1}(t-1) \mapsto x_k`, so $\{x_k, \neg x_k\} \subseteq r(C)$ (case 2).
     - $p = \text{clear}(x)$: `NOOP-clear(x)(t-1)` maps to $1$ if $k = 1$ ($\Delta t_{\mathrm{prev}} = 1$), else ($k \ge 2$, $\Delta t_{\mathrm{prev}} = 2k - 1$) maps to $\neg px_k$, so $t(r(C)) \supseteq \{\neg x_k, x_k, \dots, x_{m-1}\}$ (case 3). *(If `clear(x)` is also added by `movetot2-x-s_{k-1}`, that only adds $x_k$ giving case 2.)*
  3. $a = \text{NOOP-above-t2}(i)$ at $t \ge 2$ with $r(a(t)) \neq 0$:
     - $i = 0$ (if included): `NOOP-above-t2(0)(t-1) \mapsto 1`.
     - $i = d$ (even): `movetot2-d-0(1) \mapsto 1` ($t=2$) or `NOOP-above-t2(d)(t-1) \mapsto 1` ($t \ge 3$).
     - $i = s_k \in S$: $t \ge t_{\mathrm{off}} + 2k + 1$. If $t > t_{\mathrm{off}} + 2k + 1$, `NOOP-above-t2(s_k)(t-1) \mapsto 1`. If $t = t_{\mathrm{off}} + 2k + 1$, adders of `above-t2(s_k)` at $t - 1 = t_{\mathrm{off}} + 2k$ include `movetot2-s_k-z(t-1) \mapsto z_k` ($z \in P$), so $r(C) \supseteq \{1_k, \dots, m_k\} \in ofPHP_m$ (case 4).
     - $i = x \in P$: $\Delta t \in \{2, \dots, 2m - 2\}$.
       - If $\Delta t = 2k - 1$ ($2 \le k \le m - 1$): $r(a(t)) = px_k$ and `NOOP-above-t2(x)(t-1) \mapsto px_k`, so $\{px_k, \neg px_k\} \subseteq r(C)$ (case 2).
       - If $\Delta t = 2k$ ($1 \le k \le m - 1$): adders of `above-t2(x)` at $t - 1 = t_{\mathrm{off}} + 2k - 1$ are `movetot2-x-s_{k-1}(t-1) \mapsto x_k` and `NOOP-above-t2(x)(t-1)` ($0$ if $k=1$, $px_k$ if $k \ge 2$). The clause $r(C)$ is:
         - $k = 1$: $\{\neg px_2, x_1\}$, whose $t$-image is $\{x_1, \dots, x_{m-1}\}$ (pigeon axiom, case 4).
         - $2 \le k \le m - 2$: $\{\neg px_{k+1}, px_k, x_k\}$, whose $t$-image is $\{x_1, \dots, x_{m-1}\}$ (pigeon axiom, case 4).
         - $k = m - 1$: $\{px_{m-1}, x_{m-1}\}$, whose $t$-image is $\{x_1, \dots, x_{m-1}\}$ (pigeon axiom, case 4).
  4. $a = \text{NOOP-clear}(i)$ at $t \ge 2$ with $r(a(t)) \neq 0$:
     - $i = s_k \in S$: $t \le t_{\mathrm{off}} + 2k \implies t - 1 < t_{\mathrm{off}} + 2k$, so `NOOP-clear(s_k)(t-1) \mapsto 1`.
     - $i = x \in P$: $\Delta t \le 2m - 3$. If $\Delta t = 1$ (even, $t=2$), `NOOP-clear(x)(1) \mapsto 1`. If $\Delta t = 2k - 1$ ($2 \le k \le m - 1$), $r(a(t)) = \neg px_k = r(\text{NOOP-clear}(x)(t-1))$, giving case 2. If $\Delta t = 2k - 2$ ($2 \le k \le m - 1$), $r(a(t)) = \neg px_k$, and `NOOP-clear(x)(t-1)` maps to $1$ (if $k = 2$, case 1) or $\neg px_{k-1}$ (if $k \ge 3$), so $r(C) \supseteq \{px_k, \neg px_{k-1}\}$ and $t(r(C)) \supseteq \{x_1, \dots, x_{k-1}\} \cup \{x_{k-1}, \dots, x_{m-1}\} = \{x_1, \dots, x_{m-1}\}$ (pigeon axiom, case 4).
  5. $a = \text{NOOP-on-table}(i)$ at $t \ge 2$ with $r(a(t)) \neq 0$:
     - $i = s_k \in S$: $t \le t_{\mathrm{off}} + 2k - 1 \implies t - 1 < t_{\mathrm{off}} + 2k - 1$, so `NOOP-on-table(s_k)(t-1) \mapsto 1`.
     - $i = x \in P$: if $\Delta t = 1$ (even, $t=2$), `NOOP-on-table(x)(1) \mapsto 1`. Otherwise $2 \le \Delta t \le 2m - 4$: if $\Delta t = 2k - 2$ ($2 \le k \le m - 1$), $r(a(t)) = \neg px_k = r(\text{NOOP-on-table}(x)(t-1))$ (case 2). If $\Delta t = 2k - 3$ ($3 \le k \le m - 1$), $r(a(t)) = \neg px_k$ and `NOOP-on-table(x)(t-1) \mapsto \neg px_{k-1}$, so $t(r(C)) \supseteq \{x_1, \dots, x_{m-1}\}$ (pigeon axiom, case 4).

*(Note: `movefromt2` and `NOOP-on` always map to $0$; `NOOP-clear(0)` and `NOOP-on-table(d)` always map to $0$; `NOOP-clear(d)` is non-zero only at $t=1$.)* All clause types are exhausted. $\square$

---

## 4. Tautology-Safe Proof Simulation ($t \circ r$)

Notice that unlike `mapTPHP_n`, $r^*(SBW_n^0)$ contains clauses such as $\{\neg x_k, \neg px_k\}$ that are not in $oTPHP_m$ because they become tautologies under $t$. We therefore prove a single unified simulation lemma directly into $ofPHP_m$, maintaining a tautology-free DAG resolution proof throughout.

**Lemma 2 (Simulation of $SBW_n^0$ into $ofPHP_m$).** *Let $\Pi = (C_1, \dots, C_S)$ be a general (DAG) resolution refutation of $SBW_n^0$ of size $S$. Then there exists a tautology-free DAG resolution refutation $\Pi'$ of $ofPHP_m$ containing at most $m^2 S + |ofPHP_m|$ clauses.*

*(Proof.)* Call a clause $C$ *trivial* if (a) $1 \in r(C)$, (b) $\{w, \neg w\} \subseteq r(C)$ for some surviving variable $w$, or (c) $\{z, \neg z\} \subseteq t(r(C))$ for some variable $z$ of $ofPHP_m$. We show by induction on $i = 1, \dots, S$ that either $C_i$ is trivial, or we can derive (reusing previously derived clauses and $ofPHP_m$ axioms in a DAG) a tautology-free clause $C_i^* \subseteq t(r(C_i))$ from $ofPHP_m$ using at most $m^2$ new binary resolution steps. Since $C_S = \emptyset$ is non-trivial and $t(r(\emptyset)) = \emptyset$, this produces $C_S^* = \emptyset$.

- **Base case ($C_i \in SBW_n^0$):** Immediate from Lemma 1 (0 new resolution steps; emit the axiom $C_i^* \in ofPHP_m$ if not already present).
- **Inductive step:** Let $C_3 = A \cup B$ be resolved from $C_1 = A \cup \{v\}$ and $C_2 = B \cup \{\neg v\}$ on variable $v$. If $C_3$ is trivial, there is nothing to derive. Assume $C_3$ is non-trivial, so $1 \notin r(A) \cup r(B)$, $r(A) \cup r(B)$ has no complementary pair, and $T_3 := t(r(A)) \cup t(r(B))$ has no complementary pair. Set $T_A := t(r(A))$ and $T_B := t(r(B))$; neither is trivial.
  - **Subcase 0a ($r(v) \in \{0, 1\}$):** If $r(v) = 1$, then $r(\neg v) = 0$, so $r(C_2) = r(B) \subseteq r(C_3)$; hence $C_2$ is non-trivial and $C_2^* \subseteq T_B \subseteq T_3$ (0 steps). Symmetrically, if $r(v) = 0$, take $C_1^*$ (0 steps).
  - Now $r(v) \in \{w, \neg w\}$ for a surviving variable $w$. Relabel the premises as $C^+ = A^+ \cup \{v^+\}$ and $C^- = A^- \cup \{v^-\}$ so that $r(v^+) = w$ and $r(v^-) = \neg w$, with $T^+ := t(r(A^+))$ and $T^- := t(r(A^-))$.
  - **Subcase 0b ($\neg w \in r(A^+)$ or $w \in r(A^-)$):** If $\neg w \in r(A^+)$, then $r(C^-) = r(A^-) \cup \{\neg w\} \subseteq r(A^+) \cup r(A^-) = r(C_3)$; hence $C^-$ is non-trivial and $(C^-)^* \subseteq T_3$ (0 steps). Symmetrically, if $w \in r(A^-)$, take $(C^+)^*$ (0 steps).
  - Notice that since $1 \notin r(A^+) \cup r(A^-)$ and neither $r(C^+)$ nor $r(C^-)$ contains $\{w, \neg w\}$, the only way $C^+$ (resp. $C^-$) can be trivial is via condition (c) involving a literal of $t(w)$ (resp. $t(\neg w)$).
  - **Case 1 ($w = x_k$):**
    - If $\neg x_k \in T^+$, then $t(r(C^-)) = T^- \cup \{\neg x_k\} \subseteq T_3$, so $C^-$ is non-trivial and $(C^-)^* \subseteq T_3$ (0 steps).
    - Symmetrically, if $x_k \in T^-$, take $(C^+)^*$ (0 steps).
    - Otherwise both $(C^+)^* \subseteq T^+ \cup \{x_k\}$ and $(C^-)^* \subseteq T^- \cup \{\neg x_k\}$ are derived. If $x_k \notin (C^+)^*$, take $(C^+)^*$; if $\neg x_k \notin (C^-)^*$, take $(C^-)^*$; otherwise resolve $(C^+)^*$ and $(C^-)^*$ on $x_k$ (1 step), yielding a clause $\subseteq T^+ \cup T^- = T_3$, which is tautology-free since $T_3$ is.
  - **Case 2 ($w = px_k$, with $2 \le k \le m - 1$):** Here $t(w) = \{x_1, \dots, x_{k-1}\}$ and $t(\neg w) = \{x_k, \dots, x_{m-1}\}$. Set $J := \{1, \dots, k-1\}$ and $L := \{k, \dots, m-1\}$. Then $C^+$ is trivial iff $\exists j \in J$ with $\neg x_j \in T^+$, and $C^-$ is trivial iff $\exists \ell \in L$ with $\neg x_\ell \in T^-$.
    - **Case 2a (both trivial):** Pick $j \in J$ with $\neg x_j \in T^+$ and $\ell \in L$ with $\neg x_\ell \in T^-$. Since $j < k \le \ell$, the functionality axiom $\{\neg x_j, \neg x_\ell\} \in ofPHP_m$ is a subset of $T_3$ (0 new resolution steps).
    - **Case 2b (only $C^+$ trivial):** Pick $j \in J$ with $\neg x_j \in T^+$. Then $(C^-)^* \subseteq T^- \cup \{x_\ell \mid \ell \in L\}$ is derived. Starting from $D := (C^-)^*$, for each $\ell \in L$ with $x_\ell \in D$, resolve $D$ with the functionality axiom $\{\neg x_j, \neg x_\ell\} \in ofPHP_m$ on $x_\ell$. Each intermediate clause lies in $T_3 \cup \{x_{\ell'} \mid \ell' \in L\}$ and is tautology-free (since $\neg x_j \in T^+ \subseteq T_3$ and $T_3$ has no complementary pair, so $x_j \notin T_3$). After at most $|L| = m - k \le m^2$ steps, $D \subseteq T^- \cup \{\neg x_j\} \subseteq T_3$.
    - **Case 2c (only $C^-$ trivial):** Symmetric to Case 2b: pick $\ell \in L$ with $\neg x_\ell \in T^-$ and resolve each $x_j$ ($j \in J$) out of $(C^+)^*$ using $\{\neg x_j, \neg x_\ell\}$, taking at most $|J| = k - 1 \le m^2$ steps.
    - **Case 2d (neither trivial):** Both $(C^+)^* \subseteq T^+ \cup \{x_j \mid j \in J\}$ and $(C^-)^* \subseteq T^- \cup \{x_\ell \mid \ell \in L\}$ are derived. Let
      $$U_1 := \{j \in J \mid x_j \in (C^+)^* \setminus T^-\}, \qquad U_2 := \{\ell \in L \mid x_\ell \in (C^-)^* \setminus T^+\}.$$
      Note that $(C^+)^* \setminus \{x_j \mid j \in U_1\} \subseteq T_3$ and $(C^-)^* \setminus \{x_\ell \mid \ell \in U_2\} \subseteq T_3$.
      - If $U_1 = \emptyset$, take $(C^+)^* \subseteq T_3$ (0 steps).
      - If $U_2 = \emptyset$, take $(C^-)^* \subseteq T_3$ (0 steps).
      - Otherwise, maintain $D := (C^-)^* \subseteq T_3 \cup \{x_{\ell'} \mid \ell' \in U_2\}$. First check two shortcuts before the loop:
        - If there exists $\ell^* \in L$ with $\neg x_{\ell^*} \in (C^+)^*$ (hence $\neg x_{\ell^*} \in T^+ \subseteq T_3$): starting from $E := (C^+)^*$, resolve out each $x_j$ ($j \in U_1$) using the functionality axiom $\{\neg x_j, \neg x_{\ell^*}\} \in ofPHP_m$. Every step removes $x_j$ and adds $\neg x_{\ell^*}$ (already in $E$), yielding a tautology-free $E \subseteq T_3$ in at most $|U_1| \le k - 1 < m^2$ steps.
        - Symmetrically, if there exists $j^* \in J$ with $\neg x_{j^*} \in (C^-)^*$ (hence $\neg x_{j^*} \in T^- \subseteq T_3$): starting from $D := (C^-)^*$, resolve out each $x_\ell$ ($\ell \in U_2$) using $\{\neg x_{j^*}, \neg x_\ell\}$, yielding a tautology-free $D \subseteq T_3$ in at most $|U_2| \le m - k < m^2$ steps.
      - Now $\neg x_\ell \notin (C^+)^*$ for all $\ell \in L$ and $\neg x_j \notin (C^-)^*$ for all $j \in J$. For each $\ell \in U_2$ such that $x_\ell \in D$: start with $E := (C^+)^*$, and for each $j \in U_1$ with $x_j \in E$, resolve $E$ with the functionality axiom $\{\neg x_j, \neg x_\ell\} \in ofPHP_m$ on $x_j$. Because $x_\ell \notin T^+$ (by definition of $U_2$), $\ell \notin J$, and $\neg x_\ell \notin (C^+)^*$, each step is tautology-free and satisfies $E \subseteq ((C^+)^* \setminus \{x_j \mid j \in U_1\}) \cup \{\neg x_\ell\} \subseteq T_3 \cup \{\neg x_\ell\}$. Since $U_1 \neq \emptyset$, at least one resolution adds $\neg x_\ell$, so we finish with $E \subseteq T_3 \cup \{\neg x_\ell\}$. Then resolve $D$ with $E$ on $x_\ell$: since $D \setminus \{x_\ell\} \subseteq T_3 \cup \{x_{\ell'} \mid \ell' \in U_2 \setminus \{\ell\}\}$, $E \setminus \{\neg x_\ell\} \subseteq (C^+)^* \setminus \{x_j \mid j \in U_1\} \subseteq T_3$, $T_3$ is tautology-free, and $\neg x_{\ell'} \notin (C^+)^*$ for all $\ell' \in U_2 \setminus \{\ell\}$, this step is strictly tautology-free and leaves $D \subseteq T_3 \cup \{x_{\ell'} \mid \ell' \in U_2, \ell' > \ell\}$.
      - Total new resolution steps: at most $|U_2| \cdot (|U_1| + 1) \le (m - k)k \le m^2 / 4 < m^2$.

Reusing all axioms of $ofPHP_m$ (at most $|ofPHP_m|$ clauses) in the DAG, the total number of clauses in $\Pi'$ is at most $m^2 S + |ofPHP_m|$. $\square$

---

## 5. DPLL+UP to General (DAG) Resolution p-Simulation

Let $\phi$ be an unsatisfiable CNF over variable set $V$ with tautologies removed (tautologies are never falsified and cannot participate in unit propagation or conflicts).

**Lemma 3 (DPLL+UP $\le_p$ DAG Resolution).** *Any DPLL refutation tree $\mathcal{T}$ of $\phi$ (with unit propagation, and optionally pure-literal elimination) having $S$ nodes yields a general (DAG) resolution refutation of $\phi$ with at most $(|V| + 1)^2 S$ clauses.*

*(Proof.)* For each node $u$ of $\mathcal{T}$, let $D_u$ be the set of decision literals assigned along the path from the root to $u$, and let $\overline{D_u} := \{\neg \ell \mid \ell \in D_u\}$. We construct bottom-up a clause $K_u \subseteq \overline{D_u}$ derived in the shared DAG from $\phi$.

At node $u$, unit propagation derives a sequence of distinct literals $\ell_1, \dots, \ell_r$ ($r \le |V|$) using reason clauses $R_1, \dots, R_r \in \phi$, where every literal of $R_i \setminus \{\ell_i\}$ is negated in $D_u \cup \{\ell_1, \dots, \ell_{i-1}\}$. Maintain for each $i$ a derived clause $Q(\ell_i) \subseteq \overline{D_u} \cup \{\ell_i\}$ by taking $R_i$ and resolving out each literal $\neg \ell_q \in R_i$ ($q < i$) using $Q(\ell_q)$ (at most $|R_i| - 1 \le |V| - 1$ resolution steps, plus at most $1$ axiom line $R_i$, i.e. $\le |V|$ new clauses). If some $Q(\ell_i)$ already lacks $\ell_i$, then $Q(\ell_i) \subseteq \overline{D_u}$ and we set $K_u := Q(\ell_i)$ directly.

- **Leaf node $u$:** Some conflict clause $R^* \in \phi$ has every literal negated in $D_u \cup \{\ell_1, \dots, \ell_r\}$. Resolving $R^*$ sequentially against $Q(\ell_q)$ for each $\neg \ell_q \in R^*$ produces $K_u \subseteq \overline{D_u}$ using at most $|R^*| \le |V|$ resolution steps and at most $1$ axiom line (at most $r |V| + |V| + 1 \le (|V| + 1)^2$ new clauses at $u$).
- **Internal branching node $u$** (branching on variable $x$, with children $u_0$ having $D_{u_0} = D_u \cup \{\neg x\}$ and $u_1$ having $D_{u_1} = D_u \cup \{x\}$): By induction, $K_{u_0} \subseteq \overline{D_u} \cup \{x\}$ and $K_{u_1} \subseteq \overline{D_u} \cup \{\neg x\}$. If $x \notin K_{u_0}$, set $K_u := K_{u_0}$; else if $\neg x \notin K_{u_1}$, set $K_u := K_{u_1}$; else resolve $K_{u_0}$ and $K_{u_1}$ on $x$ (1 step) to get $K_u \subseteq \overline{D_u}$. (Total new clauses at $u$: at most $|V|^2 + 1 \le (|V| + 1)^2$.)
- *(Pure-literal rule, if used:)* If a literal $\ell$ is pure in $UP(\phi_{D_u})$ and set to $1$, no remaining clause in $UP(\phi_{D_u})$ contains $\neg \ell$. Deriving $K_{u'} \subseteq \overline{D_u} \cup \{\neg \ell\}$ from $UP(\phi_{D_u})$ (and lifting via the propagation lemmas $Q(\ell_q) \subseteq \overline{D_u} \cup \{\ell_q\}$, none of which contain $\neg \ell$ since $\ell$ is pure in $UP(\phi_{D_u})$ and $\ell \notin D_u$ is unassigned) guarantees $\neg \ell \notin K_{u'}$, so $K_u := K_{u'} \subseteq \overline{D_u}$ (0 extra steps).

At the root ($D_{\mathrm{root}} = \emptyset$), $K_{\mathrm{root}} = \emptyset$. The total number of clauses in the DAG is at most $(|V| + 1)^2 S$. $\square$

*(Remark: Note why we go through DAG resolution rather than claiming tree-like resolution preserves DPLL size: unit-propagation lemmas $Q(\ell_i)$ may be reused multiple times, which is free in a DAG and matches Razborov's lower bound for general DAG resolution.)*

---

## 6. Putting Everything Together

Let $n \ge 5$, $m = \lfloor (n+1)/2 \rfloor \ge 3$, and $|V| = 3n^3 - 5n^2 - 1$. For any general resolution refutation of $SBW_n^0$ of size $S_{\mathrm{res}}$, Lemma 2 gives a resolution refutation of $ofPHP_m$ of size at most $m^2 S_{\mathrm{res}} + |ofPHP_m|$, where $|ofPHP_m| = O(m^3) = O(n^3)$. By Razborov (2004, *JCSS* **69**(1):3–27; cited as $\exp(\Omega(m / (\log(m+1))^2))$ in `lbproofs.tex:29–30`), there is an absolute constant $c > 0$ such that for all sufficiently large $m$,
$$m^2 S_{\mathrm{res}} + |ofPHP_m| \ge \exp\!\left(\frac{c\, m}{(\log(m+1))^2}\right),$$
hence $S_{\mathrm{res}} = \exp(\Omega(n / (\log n)^2))$.

For any DPLL refutation (with unit propagation, and optionally pure-literal elimination) of $SBW_n^0$ of size $S_{\mathrm{DPLL}}$, Lemma 3 yields a DAG resolution refutation of size $S_{\mathrm{res}} \le (|V| + 1)^2 S_{\mathrm{DPLL}} = O(n^6) S_{\mathrm{DPLL}}$. Since $m^2 (|V| + 1)^2 = O(n^8)$ is absorbed into the exponent, we conclude:
$$S_{\mathrm{DPLL}} = \exp\!\left(\Omega\!\left(\frac{n}{(\log n)^2}\right)\right). \qquad \square$$

*(CDCL refutations are p-simulated by general DAG resolution as well, so the same lower bound holds for CDCL.)*

---

## 7. Computational Verification

[verify.py](verify.py) (zero-float, AST-clean, run with `.venv/bin/python -B -W error -u`) verifies:
1. Exact variable counts of $SBW_n^0$ equal $3n^3 - 5n^2 - 1$ for $n = 3..10$, and $SBW_n^{n-2}$ equals $4n^2 + 13n - 44$ (excluding static `NOOP-clear(b_k)`) for $n = 3..8$.
2. Reduction $r$ has zero transitive replacements and zero unsubsumed clauses for odd $n = 5, 7, 9$ and even $n = 6, 8, 10$ (up to 154,598 clauses), plus all three encoding variants (`inc_ab0`, `no_pre_ab_from`, `add_cl_to`) on $n = 5, 6, 7, 8$.
3. End-to-end execution on $SBW_5^0$ (`|V| = 249`, `|C| = 3723`): a real 380-node DPLL+UP refutation is converted via Lemma 3 into a verified 42,660-line DAG resolution refutation ($\le 23,750,000$), then translated via Lemma 2 into a verified, tautology-free 27-line DAG resolution refutation of $ofPHP_3$ (`max_steps_per_orig_step = 1 <= 9`).
4. Synthetic $m = 4$ proof exercising all branches of Cases 1 and 2 (both-tautology, left-tautology, right-tautology, neither-tautology, $r(v) = 0, 1$, negated $x$- and $px$-pivots), producing a verified, tautology-free 81-line DAG resolution refutation of $ofPHP_4$.
5. Brute-force unsatisfiability of $ofPHP_3$ over all $2^6 = 64$ truth assignments.
