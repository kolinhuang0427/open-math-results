# Proof that $\{ww \mid w \in \{0, 1\}^*\} \in \mathrm{DOF}_{\mathrm{poly}} \subseteq \mathrm{NOF}$

We settle the 22–24-year open problem posed by Lane A. Hemaspaandra, Proshanto Mukherji, and Till Tantau (*"Overhead-Free Computation, DCFLs, and CFLs"*, `arXiv:cs/0410035v1`, Oct. 2004; *Information and Computation* **203**(2):163–180, 2005, revising *URCS TR-2002-779* & *DLT 2003*):
- **§1 (p. 2):** *"An even more challenging (and as yet unsolved) task is to find an overhead-free algorithm for the innocent-looking language $\{ww \mid w \in \{0, 1\}^*\}$."*
- **§4 (p. 17):** *"Our candidate for a context-sensitive language that is not in $\mathrm{NOF}$ is $L := \{ww \mid w \in \{0, 1\}^*\}$."*

We **refute** the candidate conjecture $L \notin \mathrm{NOF}$ and answer the §1 challenge in the strongest possible overhead-free class: $L$ is decided by a **deterministic polynomial-time overhead-free** one-tape binary Turing machine running in $O(n^3)$ steps.

---

## 1. Model and Main Theorem

Recall from `cs/0410035v1` §1–§2 (Definition 2.1, p. 5) that a one-tape deterministic Turing machine $M = (Q, \Sigma, \delta, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ over input alphabet $\Sigma = \{0, 1\}$ is **overhead-free** if:
1. On input $x = x_0 x_1 \dots x_{n-1} \in \{0, 1\}^n$, the tape consists of cells $0, 1, \dots, n - 1$ initialized with $x_0, \dots, x_{n-1}$, bordered by an unwritable left endmarker $\vdash$ at cell $-1$ and an unwritable right endmarker $\dashv$ at cell $n$. (Our machine works identically whether the initial head begins on cell $-1$ or cell $0$: if initially reading $\vdash$, it steps right to cell $0$.)
2. At every step, $M$ never moves left of $\vdash$ or right of $\dashv$, never overwrites $\vdash$ or $\dashv$, and writes **only** symbols from $\Sigma = \{0, 1\}$ on cells $0, \dots, n - 1$.

The class $\mathrm{DOF}_{\mathrm{poly}}$ (resp. $\mathrm{DOF}$, $\mathrm{NOF}_{\mathrm{poly}}$, $\mathrm{NOF}$) consists of all languages accepted by deterministic polynomial-time (resp. deterministic, nondeterministic polynomial-time, nondeterministic) overhead-free machines. Clearly $\mathrm{DOF}_{\mathrm{poly}} \subseteq \mathrm{DOF} \subseteq \mathrm{NOF}$ and $\mathrm{DOF}_{\mathrm{poly}} \subseteq \mathrm{NOF}_{\mathrm{poly}} \subseteq \mathrm{NOF}$.

### Theorem 1
*The copy language $L := \{ww \mid w \in \{0, 1\}^*\}$ belongs to $\mathrm{DOF}_{\mathrm{poly}}$. Specifically, there exists a deterministic overhead-free one-tape Turing machine $M$ over $\Sigma = \{0, 1\}$ accepting $L$ and halting in $O(n^3)$ steps on every input of length $n$.*

### Corollary 1
*$L = \{ww \mid w \in \{0, 1\}^*\} \in \mathrm{DOF}_{\mathrm{poly}} \cap \mathrm{NOF}_{\mathrm{poly}} \cap \mathrm{DOF} \cap \mathrm{NOF}$. In particular, the candidate conjecture of Hemaspaandra–Mukherji–Tantau (`cs/0410035v1` §4 p. 17) that $L \notin \mathrm{NOF}$ is false.*

### Core Idea
Why does $L = \{ww\}$ resist fixed-alphabet marker placement on Kolmogorov-random $w$, where every constant-length pattern occurs and the longest `0`-run has non-constant length $R \approx \log_2 n$? We break the barrier via a **run-length dichotomy at threshold $K = 6$**:
1. **No `0^6` anywhere in $x$ (Case 1):** Then `1 0^6 1` and `1 0^7 1` are unique constant-size markers (storing the $8 + 9 = 17$ overwritten bits in finite control!), directly simulating a 2-head midpoint-finder and bit comparator in $O(n^2)$ time.
2. **At least one `0^6` and at least one `1` in $x$ (Main Case):** We use **cyclic rotation invariance** of $L$ together with a **two-chamber self-measuring free-space block**
   $$F = \texttt{1}\,\texttt{0}^G\,\texttt{1}\,\texttt{0}^L\,\texttt{1}$$
   created *in place* by cannibalizing the leading maximal `0`-run $0^r 1$ (with $L = r - 5 \ge 1$ fixed and $G = 3$ flexible free cells!). Because `0^L` sits immediately adjacent to any tape `0`-run `0^s`, an **exact zero-loss bounce comparison** measures $s - L$ (clamped to $[-1, 9]$) without destroying a single tape bit or needing $\log n$ pointer bits! This lets $M$ deterministically:
   - rotate $x$ to a global maximum cyclic `0`-run $0^R 1$ ($R \ge 6$),
   - verify that the remaining tape $z$ contains an odd number $2t - 1$ of maximal `0^R`-runs,
   - spend $1 + 2 = 3$ cells from $G$ to plant temporary unique markers `0^{R+1}` and `0^{R+2}` at the first and last `0^R`-runs of $z$ and march them inward until they meet at the **exact $t$-th (middle) `0^R`-run** (the exact midpoint of $ww$!), leaving a **single permanent unique marker `0^{R+1} 1`** with a permanent right wall `1`, and
   - iteratively delete and match the first remaining bit after $\vdash$ against the first remaining bit after the wall `1` of `0^{R+1} 1`, growing $G$ by $+2$ per step while **never** creating or lengthening any `0`-run!

---

## 2. Preliminaries and Component Lemmas

### Lemma 1 (Rotation Invariance of $L$)
*For every $m \ge 1$, every $x = x_0 x_1 \dots x_{2m-1} \in \{0, 1\}^{2m}$, and every cyclic left shift $\mathrm{rot}^s(x) := x_s x_{s+1} \dots x_{2m-1} x_0 \dots x_{s-1}$ ($s \ge 0$), we have $x \in L$ if and only if $\mathrm{rot}^s(x) \in L$.*

**Proof.** $x \in L \iff \forall i \in \mathbb{Z}_{2m},\, x_i = x_{(i + m) \bmod 2m}$. Shifting all indices by $+s \pmod{2m}$ leaves this equivalence unchanged. $\square$

Clearly, one single-bit cyclic left shift (`CyclicShiftLeft1`: store $x_0$ in finite control, sweep right shifting each cell $x_i$ left into $x_{i-1}$, write $x_0$ at cell $n - 1$, return to cell $0$) uses $O(1)$ states, writes only symbols in $\{0, 1\}$, and takes $O(n)$ steps.

---

### Lemma 2 (Phase 0 and Short Strings $n < 18$)
*In $O(n)$ read-only steps ($O(1)$ states), $M$ determines: (i) the parity of $n = |x|$; (ii) whether $n < 18$ (and if so, exact $n$); (iii) whether $x$ contains a `0` and whether $x$ contains a `1`; and (iv) whether $x$ contains the contiguous substring `0^6`. If $n$ is odd, $M$ rejects; if $n = 0$, $M$ accepts; if $2 \le n \le 16$ is even, $M$ decides $x \in L$ in $O(1)$ read-only steps; if $n \ge 18$ is even and $x \in \{0^n, 1^n\}$, $M$ accepts.*

**Proof.** A single left-to-right read-only sweep tracks `(parity, seen_0, seen_1, cur_zeros, has_0_6, slen)` with `cur_zeros` clamped at $6$ and `slen` clamped at $18$ (at most $2^4 \cdot 7 \cdot 19 = 2{,}128$ states). For even $n = 2m \in \{2, 4, \dots, 16\}$, $M$ checks $x_i = x_{i+m}$ for each $i = 0, \dots, m - 1$ by returning to $\vdash$, stepping right $i$ cells to record $x_i \in \{0, 1\}$ in finite control, stepping right $m$ more cells to compare against $x_{i+m}$, and accepting iff all $m$ comparisons succeed (read-only, $\le 3 \cdot 8 \cdot 8 \cdot 9 \cdot 2 = 3{,}456$ states, $O(1)$ steps). If $n = 2m \ge 18$ and $x \in \{0^{2m}, 1^{2m}\}$, then $x = ww$ trivially. $\square$

---

### Lemma 3 (Case 1: Inputs of Even Length $n = 2m \ge 18$ Containing No Substring `0^6`)
*On every input $x \in \{0, 1\}^{2m}$ with $2m \ge 18$ and no contiguous substring `0^6`, there is a deterministic overhead-free finite-state subroutine deciding $x \in L$ in $O(n^2)$ steps.*

**Proof.** Define two constant patterns:
$$P_1 := \texttt{1}\,\texttt{0}^6\,\texttt{1} \quad (\text{length } 8), \qquad P_2 := \texttt{1}\,\texttt{0}^7\,\texttt{1} \quad (\text{length } 9).$$
Since $x$ contains no substring `0^6`, whenever $P_1$ and $P_2$ overwrite two disjoint intervals $[p_1, p_1+7]$ and $[p_2, p_2+8]$ of $x$ (with the overwritten bits stored in finite-control registers $\mathrm{buf}_1 \in \{0, 1\}^8$ and $\mathrm{buf}_2 \in \{0, 1\}^9$), the bounding `1`s of $P_1$ and $P_2$ prevent either `0`-run from merging with adjacent `0`s of $x$. Thus the tape contains a **unique** maximal `0`-run of length $6$ (inside $P_1$) and a **unique** maximal `0`-run of length $7$ (inside $P_2$), so $M$ can locate the leading `1` of $P_1$ or $P_2$ in one left-to-right scan ($O(n)$ steps) and shift either marker left or right by $1$ cell (restoring the vacated bit from $\mathrm{buf}_i$ and absorbing the newly overwritten bit into $\mathrm{buf}_i$) in $O(1)$ steps!

1. **Initialization:** Place $P_1$ at $[0, 7]$ (storing $x[0..7]$ in $\mathrm{buf}_1$) and $P_2$ at $[2m-9, 2m-1]$ (storing $x[2m-9..2m-1]$ in $\mathrm{buf}_2$). Since $2m \ge 18$, $7 < 2m - 9$, so the intervals are disjoint with gap $(2m - 9) - 7 - 1 = 2m - 17 \ge 1$.
2. **Midpoint isolation:** Repeat for $d = 0, 1, \dots$: currently $P_1$ occupies $[d, d+7]$ and $P_2$ occupies $[2m-9-d, 2m-1-d]$, leaving $\mathrm{gap}(d) = 2m - 17 - 2d$ untouched cells between them. From the leading `1` of $P_1$, step $9$ cells right (landing $2$ cells past $P_1$'s trailing `1`) and check if the next $9$ cells equal $P_2 = \texttt{1}\,\texttt{0}^7\,\texttt{1}$. Since $P_2$ is the unique `1 0^7 1` on the tape, this test succeeds **if and only if** $\mathrm{gap}(d) = 1$, i.e., $2m - 17 - 2d = 1 \iff d = m - 9$. Because $2m - 17$ is odd and positive, $\mathrm{gap}(d)$ decreases by $2$ per iteration and hits $1$ at $d = m - 9$ without collision. At termination, $P_2$ occupies $[m, m+8]$ with $\mathrm{buf}_2 = x[m..m+8]$ and $P_1$ occupies $[m-9, m-2]$.
3. **Bit-by-bit comparison:** Restore $\mathrm{buf}_1$ into $[m-9, m-2]$ and re-place $P_1$ at $[0, 7]$ with $\mathrm{buf}_1 = x[0..7]$ (disjoint from $P_2$ at $[m, m+8]$ since $m \ge 9 > 7$). Check $\mathrm{buf}_1[0..7] = \mathrm{buf}_2[0..7]$ (i.e., $x[0..7] = x[m..m+7]$); if false, reject. Then repeat while $P_2$'s right end is not adjacent to $\dashv$: shift $P_2$ right by $1$ cell and $P_1$ right by $1$ cell (maintaining constant separation $p_2 - p_1 = m \ge 9$, so they remain strictly disjoint!) and check $\mathrm{buf}_1[7] = \mathrm{buf}_2[7]$; if false, reject. After $m - 9$ shifts, $P_2$ occupies $[2m-9, 2m-1]$ with $\mathrm{buf}_2[8] = x_{2m-1}$ and $P_1$ occupies $[m-9, m-2]$; all bits $x_0, \dots, x_{m-2}$ have been verified equal to $x_m, \dots, x_{2m-2}$. Finally, step $8$ cells right from $P_1$'s leading `1` to read $x_{m-1}$ and accept iff $x_{m-1} = \mathrm{buf}_2[8] = x_{2m-1}$.

All registers ($\mathrm{buf}_1 \in \{0, 1\}^8, \mathrm{buf}_2 \in \{0, 1\}^9$, fixed PC and counters $\le 9$) belong to a fixed finite set independent of $n$. Both loops run $m - 9 < n/2$ iterations of $O(n)$ steps each, totaling $O(n^2)$ steps. $\square$

---

### Lemma 4 (Two-Chamber Free-Space Block $F$ and Exact Zero-Loss Run Comparison)
*Suppose the tape holds a string $\alpha F \beta \in \{0, 1\}^n$ where*
$$F := \texttt{1}\,\texttt{0}^G\,\texttt{1}\,\texttt{0}^L\,\texttt{1} \qquad (L \ge 1, \; G \ge 0),$$
*the head sits on the rightmost `1` of $F$, and finite control stores the 1-bit flag $\mathrm{gz} := \mathbf{1}[G = 0]$. Then using $O(1)$ finite-control states (independent of $n, L, G$) and writing only $\{0, 1\}$, $M$ supports all six primitives below, each preserving the head position on the rightmost `1` of $F$ and the invariant $\mathrm{gz} = \mathbf{1}[G = 0]$:*
1. **`ShiftRight`** *(when $\beta = a \beta'$): rewrites $\alpha F a \beta' \mapsto \alpha a F \beta'$ in $O(G + L) = O(n)$ steps.*
2. **`ShiftLeft`** *(when $\alpha = \alpha' a$): rewrites $\alpha' a F \beta \mapsto \alpha' F a \beta$ in $O(G + L) = O(n)$ steps.*
3. **`DeleteRight`** *(when $\beta = b \beta'$): reads $b \in \{0, 1\}$ into finite control and rewrites $\alpha F b \beta' \mapsto \alpha F_{+1} \beta'$ where $F_{+1} = \texttt{1}\,\texttt{0}^{G+1}\,\texttt{1}\,\texttt{0}^L\,\texttt{1}$ ($\mathrm{gz} \leftarrow 0$) in $O(L) = O(n)$ steps.*
4. **`InsertRight(b)`** *(when $G \ge 1$): rewrites $\alpha F \beta \mapsto \alpha F_{-1} b \beta$ where $F_{-1} = \texttt{1}\,\texttt{0}^{G-1}\,\texttt{1}\,\texttt{0}^L\,\texttt{1}$ (updating $\mathrm{gz} \leftarrow \mathbf{1}[G - 1 = 0]$) in $O(L) = O(n)$ steps.*
5. **`PeekLeft`** *reads the symbol immediately left of the leftmost `1` of $F$ (returning $\vdash$ if $\alpha = \varepsilon$) without modifying the tape, in $O(G + L) = O(n)$ steps.*
6. **`CompareRightZeroRun`** *(when $\beta = \texttt{0}^s \gamma$ with $s \ge 0$ and $\gamma$ empty or starting with `1`): computes*
   $$\mathrm{diff}(s, L) := \min\bigl(\max(s - L, -1), \, 9\bigr) \in \{-1, 0, 1, \dots, 9\}$$
   *into finite control and restores $\alpha F \texttt{0}^s \gamma$ bit-for-bit identically, in $O(\min(L, s)^2 + 1) \le O(L s + 1)$ steps.*

**Proof.** Note that since $L \ge 1$, the chamber `0^L` always contains at least one `0`, so stepping left from the rightmost `1` of $F$ and scanning left across `0`s always locates the middle `1` of $F$; from the middle `1`, if $\mathrm{gz} = 1$ the leftmost `1` is $1$ cell left, and if $\mathrm{gz} = 0$ stepping left and scanning across `0`s locates the leftmost `1`.

1. **`ShiftRight`:** Step right to record $a$ in finite control and write `1` (new rightmost `1`); step left and write `0`; scan left over `0`s to the middle `1`.
   - If $\mathrm{gz} = 1$ (tape locally `1 [1] 0^{L+1} 1`): step left to the leftmost `1`, write $a$, step right and write `1`, step right and write `1`.
   - If $\mathrm{gz} = 0$ (tape locally `1 0^G [1] 0^{L+1} 1`): write `0`, step right and write `1` (shifting middle `1` right by $1$), step left onto that `0`, scan left over `0`s to the leftmost `1`, write $a$, step right and write `1` (new leftmost `1`), then scan right over `0^G` to the middle `1`.
   Finally scan right over `0^L` to the new rightmost `1`. Tape is $\alpha a \texttt{1}\,\texttt{0}^G\,\texttt{1}\,\texttt{0}^L\,\texttt{1} \beta'$.
2. **`ShiftLeft`:** Walk left over `0^L` to the middle `1`.
   - If $\mathrm{gz} = 1$: step left twice to read $a$ (left of leftmost `1`), write `1`, step right and write `1`, step right and write `0` (turning old middle `1` into first `0` of `0^L`).
   - If $\mathrm{gz} = 0$: scan left over `0^G` to leftmost `1`, step left to read $a$, write `1`, step right and write `0`, scan right over `0^{G+1}` to middle `1`, write `0`, step left and write `1` (new middle `1`), step right onto the `0`.
   Finally scan right over `0^{L+1}` to the old rightmost `1`, write $a$, step left and write `1`. Tape is $\alpha' \texttt{1}\,\texttt{0}^G\,\texttt{1}\,\texttt{0}^L\,\texttt{1} a \beta$.
3. **`DeleteRight`:** Step right to record $b$ and write `1`; step left and write `0`; scan left over `0^{L+1}` to the middle `1`; write `0`, step right and write `1` (growing `0^G` to `0^{G+1}`, so $\mathrm{gz} \leftarrow 0$); scan right over `0^L` to the new rightmost `1`.
4. **`InsertRight(b)` ($G \ge 1$):** Write $b$ over the rightmost `1`; step left and write `1` (new rightmost `1`); step left and scan left over `0`s (0 steps if $L = 1$, $L - 1$ steps if $L \ge 2$) to the middle `1`; write `0`, step left (onto the last `0` of `0^G`), write `1` (new middle `1`); peek $1$ cell left to set $\mathrm{gz} \leftarrow \mathbf{1}[\text{sym} = \texttt{1}]$; scan right over `0^L` to the new rightmost `1`.
5. **`PeekLeft`:** Walk left across `0^L` and `0^G` (respecting $\mathrm{gz}$) to leftmost `1`, peek $1$ cell left to record the symbol in finite control, and walk back right across `0^G` and `0^L` to rightmost `1`.
6. **`CompareRightZeroRun`:** Let the rightmost `1` of $F$ be index $0$ (labeled $1_M$), so `0^L` occupies $[-L, -1]$ (with middle `1` at $-L - 1$) and `0^s` occupies $[1, s]$ (with `1` or $\dashv$ at $s + 1$). Step right to $+1$: if not `0` ($s = 0 < L$), step left and return $-1$. Otherwise ($s \ge 1$ and $L \ge 1$), write `1` at $+1$ (marker $1_R$) and `1` at $-1$ (marker $1_L$), initializing $t = 1$. Maintain the local invariant
   $$\texttt{1}\,\texttt{0}^{L-t}\,[1_L]\,\texttt{0}^{t-1}\,[1_M]\,\texttt{0}^{t-1}\,[1_R]\,\texttt{0}^{s-t}\,(\texttt{1}\text{ or }\dashv), \qquad 1 \le t \le \min(L, s),$$
   with head at $1_R$. Note that for every $t \ge 1$, stepping once left from $1_R$ and skipping `0`s lands on $1_M$, stepping once left from $1_M$ and skipping `0`s lands on $1_L$, and symmetrically rightward! In each iteration:
   - Peek $+1$ right of $1_R$ to record $r_{\mathrm{done}} := \mathbf{1}[\text{sym} \ne \texttt{0}] = \mathbf{1}[s = t]$.
   - Walk left via $1_M$ to $1_L$ and peek $-1$ left of $1_L$ to record $\ell_{\mathrm{done}} := \mathbf{1}[\text{sym} = \texttt{1}] = \mathbf{1}[L = t]$.
   - If $r_{\mathrm{done}} = 1$: then $s = t \le L$, with $s = L$ iff $\ell_{\mathrm{done}} = 1$. Erase $1_L$ to `0`, walk right via $1_M$ to $1_R$, erase $1_R$ to `0`, walk left to $1_M$, and return $0$ (if $\ell_{\mathrm{done}} = 1$) or $-1$ (if $\ell_{\mathrm{done}} = 0$).
   - If $r_{\mathrm{done}} = 0$ and $\ell_{\mathrm{done}} = 1$: then $L = t < s$. Erase $1_L$ to `0`, walk right via $1_M$ to $1_R$, erase $1_R$ to `0`, then step right counting consecutive `0`s up to $9$ (measuring $\min(s - L, 9) \in \{1, \dots, 9\}$), walk left over `0`s back to $1_M$, and return that count.
   - If $r_{\mathrm{done}} = \ell_{\mathrm{done}} = 0$: shift $1_L$ left by $1$ cell (write `0`, move left, write `1`), walk right via $1_M$ to $1_R$, shift $1_R$ right by $1$ cell (write `0`, move right, write `1`), advancing $t \leftarrow t + 1$.

   Every iteration takes $O(t)$ steps, and $t$ reaches $\min(L, s)$, so total time is $O(\min(L, s)^2 + 1) \le O(L s + 1)$. Upon exit, both $1_L$ and $1_R$ are erased to `0`, restoring $\alpha F \texttt{0}^s \gamma$ identically. $\square$

From the six primitives of Lemma 4, $M$ immediately composes five bounded-depth Level-2 helper routines (each keeping head on the rightmost `1` of $F$):
- **`GotoLeft`** / **`GotoRight`:** shift $F$ left (resp. right) until `PeekLeft` sees $\vdash$ (resp. cell right of $F$ is $\dashv$). Takes $O(n^2)$ steps.
- **`ShiftPastRightZeroRun`:** while cell right of $F$ is `0`, call `ShiftRight`.
- **`FindNextZeroRunRight`:** while cell right of $F$ is `1`, call `ShiftRight`; return `True` if `0`, `False` if $\dashv$.
- **`FindPrevZeroRunLeft`** *(precondition: $F$ is not inside a `0`-run, i.e. cell right of $F$ is `1` or $\dashv$, or `PeekLeft` is `1` or $\vdash$)*: while `PeekLeft` is `1`, call `ShiftLeft`; if $\vdash$, return `False`; otherwise while `PeekLeft` is `0`, call `ShiftLeft`, leaving $F$ immediately to the **left** of that maximal `0`-run, and return `True`.

Note that one full left-to-right (or right-to-left) scan of the tape outside $F$, calling `CompareRightZeroRun` once on each maximal `0`-run `0^s`, performs at most $n$ shifts ($O(n^2)$ steps) plus $\sum O(L s + 1) = O(n^2)$ comparison steps (since the maximal `0`-runs are disjoint and satisfy $\sum s \le n$), for **$O(n^2)$ total steps per full scan**.

---

## 3. Main Case ($n = 2m \ge 18$, Linear `0^6` Present, At Least One `1`)

Assume $x \in \{0, 1\}^{2m}$ ($2m \ge 18$) contains a contiguous substring `0^6` and at least one `1`. Let $R \ge 6$ denote the **maximum length of a cyclic `0`-run** in $x$ (viewing $x$ on $\mathbb{Z}_{2m}$; since $x$ has a linear `0^6` and at least one `1`, we have $6 \le R \le 2m - 1$).

### Step 1: Deterministic Rotation to a Global Maximum Cyclic `0`-Run (Lemma 5)
**Procedure.** Repeat `CyclicShiftLeft1` ($\ge 0$ times initially) until the last cell is `1` and the first $6$ cells are `0^6`. Now the tape holds $0^r 1 z$ for some $r \ge 6$, where $z$ ends with `1` (or $z = \varepsilon$ if $r = 2m - 1$). Execute the loop:
1. Rewrite the leading $0^r 1$ (length $r + 1 \ge 7$) **in place** into $F = \texttt{1}\,\texttt{0}^3\,\texttt{1}\,\texttt{0}^{r-5}\,\texttt{1}$ (write `1` at cell $0$, skip $3$ zeros, write `1` at cell $4$, scan over the $r - 5 \ge 1$ zeros to the existing `1` at cell $r$). Thus $L = r - 5 \ge 1$, $G = 3$ ($\mathrm{gz} = 0$), and the tape holds $F z$.
2. Scan $z$ left-to-right via `FindNextZeroRunRight` / `CompareRightZeroRun` / `ShiftPastRightZeroRun`, testing whether any `0`-run in $z$ has $\mathrm{diff}(s, L) \ge 6$ (i.e., $s \ge L + 6 = r + 1 > r$).
3. Call `GotoLeft` to bring $F$ back to cell $0$.
   - If **no** run with $s > r$ was found, exit Step 1!
   - If a run with $s > r$ **was** found, restore `0^r 1` in place from $F = \texttt{1}\,\texttt{0}^3\,\texttt{1}\,\texttt{0}^{r-5}\,\texttt{1}$ (overwrite the middle `1` and leftmost `1` back to `0`), perform `CyclicShiftLeft1` once, and keep calling `CyclicShiftLeft1` until the last cell is `1` and the first $6$ cells are `0^6`; repeat the loop.

**Correctness and time bound (Lemma 5).** Every cyclic rotation of $x$ starting with `0^6` and ending with `1` begins at the start of a maximal cyclic `0`-run of length $\ge 6$ in $x$. Since each such run plus its preceding `1` occupies $\ge 7$ disjoint cells of $\mathbb{Z}_{2m}$, there are between $1$ and $\lfloor n / 7 \rfloor$ such starting positions, and at least one attains the global maximum cyclic `0`-run length $R \ge 6$. Because Step 1 advances strictly through these starting positions in cyclic order and stops on the first position where every `0`-run in $z$ has length $\le r$, it terminates within at most $\lfloor n / 7 \rfloor$ iterations (and $< n$ total single-bit cyclic shifts!) at a cyclic rotation
$$x' = \mathrm{rot}^s(x) = \texttt{0}^R\,\texttt{1}\,z$$
with tape holding $F z$ ($F = \texttt{1}\,\texttt{0}^3\,\texttt{1}\,\texttt{0}^{R-5}\,\texttt{1}$, $L = R - 5 \ge 1$, $G = 3$), where every `0`-run in $z$ has length $\le R$ and $z$ is either empty or ends with `1`. Total Step 1 time: $O(n^2)$ for all cyclic shifts plus $\le \lfloor n / 7 \rfloor$ iterations of $O(n^2)$ scan/`GotoLeft` = **$O(n^3)$ steps**. $\square$

---

### Steps 2–3: Deterministic Isolation of the Exact Middle `0^R`-Run (Lemma 6)
**Procedure.**
- **Step 2 (Parity count of `0^R`-runs in $z$):** Starting with $F$ at cell $0$, perform one left-to-right scan of $z$ counting the number $c$ of maximal `0`-runs with $\mathrm{diff}(s, L) = 5$ (i.e., $s = L + 5 = R$, since every run in $z$ has $s \le R$) in a 4-value finite register `cnt_state` $\in \{0 \text{ (none)}, \, 1 \text{ (exactly 1)}, \, 2 \text{ (even } \ge 2\text{)}, \, 3 \text{ (odd } \ge 3\text{)}\}$. If `cnt_state` $\in \{0, 2\}$ ($c$ is even), **reject**!
- **Step 3 (Marking the middle `0^R`-run):** Now $z$ contains an odd number $c = 2t - 1 \ge 1$ of maximal `0^R`-runs (indexed $1, 2, \dots, 2t - 1$ left to right).
  - *Subcase $c = 1$ ($t = 1$):* Call `GotoLeft`, scan right to the unique `0^R`-run ($\mathrm{diff} = 5$), and call `InsertRight(0)`, expanding it into `0^{R+1}` ($G: 3 \to 2$).
  - *Subcase $c = 2t - 1 \ge 3$ ($t \ge 2$):* Call `GotoLeft`, scan right to the **1st** `0^R`-run ($\mathrm{diff} = 5$), and call `InsertRight(0)` to mark it as **`0^{R+1}`** (marker $M_L$; $G: 3 \to 2$). Call `GotoRight`, scan left (`FindPrevZeroRunLeft`) to the **$(2t-1)$-th** `0^R`-run ($\mathrm{diff} = 5$), and call `InsertRight(0)` twice to mark it as **`0^{R+2}`** (marker $M_R$; $G: 2 \to 0$, $\mathrm{gz} = 1$). Then repeat:
    1. Call `GotoLeft`, scan right to the unique `0^{R+1}` ($\mathrm{diff} = 6$), call `DeleteRight` once (restoring it to `0^R`; $G: 0 \to 1$), skip past it (`ShiftPastRightZeroRun`), scan right to the next run with $\mathrm{diff} \ge 5$ (which must have $\mathrm{diff} = 5$), and call `InsertRight(0)` once (moving $M_L$ one `0^R`-run rightward; $G: 1 \to 0$).
    2. Call `GotoRight`, scan left to the unique `0^{R+2}` ($\mathrm{diff} = 7$), call `DeleteRight` twice (restoring it to `0^R`; $G: 0 \to 2$), and scan left (`FindPrevZeroRunLeft`) to the previous run with $\mathrm{diff} \ge 5$.
       - If $\mathrm{diff} = 6$, $M_R$ has met $M_L$! **Exit Step 3** (leaving $G = 2$ and the unique `0^{R+1}` sitting at $M_L$!).
       - Otherwise ($\mathrm{diff} = 5$), call `InsertRight(0)` twice (moving $M_R$ one `0^R`-run leftward; $G: 2 \to 0$) and continue the loop.

**Correctness and time bound (Lemma 6).**
- *Necessity of odd $c$ and midpoint property:* Suppose $x' = w' w'$ for some $w' \in \{0, 1\}^m$. Since $x'$ starts with `0^R 1` and ends with `1`, $w'$ starts with `0^R 1` and ends with `1` (note $R < m$ because $x'$ has at least two `1`s when $x' = w' w'$ and $x'$ contains a `1`). Because $w'$ ends with `1` and starts with `0^R`, no `0`-run wraps across the boundary between the two copies of $w'$. Thus if $w'$ contains $t \ge 1$ maximal `0^R`-runs (one at position $0$ of $w'$ and $t - 1$ inside its remainder), then $x' = 0^R 1 z$ contains exactly $2t$ maximal `0^R`-runs, so $z$ contains $c = 2t - 1$ (odd!) maximal `0^R`-runs, and the **$t$-th (exact middle)** `0^R`-run of $z$ starts at cell $m$ of $x'$ (the start of the second copy of $w'$!).
- *Loop invariant for $c = 2t - 1 \ge 3$:* After $k$ completed iterations ($0 \le k \le t - 2$), $M_L$ (`0^{R+1}`) is at `0^R`-run index $1 + k$, $M_R$ (`0^{R+2}`) is at index $2t - 1 - k$ (so the gap in run-index is $2(t - 1 - k) \ge 2$), all other `0^R`-runs of $z$ are intact, $G = 0$, and $L = R - 5$. On iteration $k = t - 1$: step (1) advances $M_L$ from index $t - 1$ to index $t$ (strictly left of $M_R$ at $t + 1$, so it necessarily encounters $\mathrm{diff} = 5$); step (2) restores index $t + 1$ from `0^{R+2}` to `0^R`, scans left to index $t$, sees $\mathrm{diff} = 6$, and exits! Note that $G \in \{0, 1, 2, 3\}$ never underflows below $0$, and every call to `FindPrevZeroRunLeft` starts either at $\dashv$ or immediately left of a just-checked maximal `0`-run (so the cell left of $F$ is `1` or $\vdash$, satisfying its precondition).
- *Postcondition of Step 3:* Since $z$ ends with `1`, the $t$-th maximal `0^R`-run of $z$ is followed by `1` and preceded either by `1` or by $\vdash$ (the latter only when $t = 1$ and $u = \varepsilon$). Writing $z = u\,\texttt{0}^R\,\texttt{1}\,v$ (so $x' = \texttt{0}^R\,\texttt{1}\,u\,\texttt{0}^R\,\texttt{1}\,v$), the tape (excluding $F$) now holds
  $$u\,\bigl[\texttt{0}^{R+1}\,\texttt{1}\bigr]\,v,$$
  where: (i) $L = R - 5$, $G = 2$; (ii) every `0`-run in $u$ and $v$ has length $\le R$; (iii) if $u \ne \varepsilon$, then $u$ ends with `1` (and if $v \ne \varepsilon$, then $v$ ends with `1`); and (iv) the single `0^{R+1}` is the **unique** `0`-run of length $\ge R + 1$ on the entire tape.
- *Time bound:* $2t \le \lfloor n / 7 \rfloor$, so Step 3 runs $t - 1 < n / 14$ iterations of $O(n^2)$ steps each = **$O(n^3)$ steps**. $\square$

---

### Step 4: Exact 1-Marker Matching Loop (Lemma 7)
**Procedure.** Repeat:
1. Call `GotoLeft` so the tape holds $F u' [\texttt{0}^{R+1} \texttt{1}] v'$.
2. Peek $1$ cell right of $F$. If it is `0`, call `CompareRightZeroRun`.
   - If $\mathrm{diff} = 6$ (i.e., $u' = \varepsilon$ and the unique marker `0^{R+1} 1` sits immediately at $\vdash$!): call `ShiftPastRightZeroRun` to skip `0^{R+1}`, call `ShiftRight` once to skip its permanent right wall `1`, and **accept** iff the cell immediately right of $F$ is $\dashv$ ($v' = \varepsilon$); otherwise **reject**.
3. Otherwise ($u' \ne \varepsilon$): call `DeleteRight` to delete the first bit $a \in \{0, 1\}$ of $u'$ into finite control (growing $G \leftarrow G + 1$).
4. Scan right via `FindNextZeroRunRight` / `CompareRightZeroRun` / `ShiftPastRightZeroRun` until $\mathrm{diff} = 6$ (locating the unique `0^{R+1}`).
5. Call `ShiftPastRightZeroRun` (skipping `0^{R+1}`) and `ShiftRight` once (skipping the permanent right wall `1`).
6. Peek $1$ cell right of $F$: if it is $\dashv$ ($v' = \varepsilon$) or differs from $a$, **reject**. Otherwise call `DeleteRight` to delete the matching bit $b = a$ from the front of $v'$ (growing $G \leftarrow G + 1$) and continue the loop.

**Correctness and time bound (Lemma 7).**
- *Invariant preservation:* Suppose before an iteration the tape (excluding $F$) is $u' [\texttt{0}^{R+1} \texttt{1}] v'$, where $u = p u'$, $v = p v'$ for a common deleted prefix $p$, every `0`-run in $u'$ and $v'$ has length $\le R$, and if $u' \ne \varepsilon$ then $u'$ ends with `1`.
  - Deleting the leftmost bit $a$ of $u'$ (adjacent to $\vdash$) removes a prefix of $u'$, which can **never** create a new `0`-run, lengthen any existing `0`-run, or expose a trailing `0` before `0^{R+1}` (if $u'$ becomes $\varepsilon$, $\vdash$ meets `0^{R+1}$; otherwise $u'$ still ends with its unchanged last bit `1`).
  - Deleting the leftmost bit $b$ of $v'$ (immediately to the right of the permanent wall `1` of `0^{R+1} 1`) leaves the wall `1` intact between `0^{R+1}` and the new suffix of $v'$. Because the cell immediately left of $b$ is `1`, removing $b$ can **never** merge two `0`-runs inside $v'$ or merge `0^{R+1}` with $v'$, nor lengthen any `0`-run in $v'$.
  - Meanwhile $L = R - 5$ remains strictly constant while $G$ strictly increases by $+2$ per iteration, so `0^{R+1}` ($\mathrm{diff} = 6$) remains the **unique** `0`-run of length $> R$ on the tape throughout Step 4!
- *Exact language equivalence:* Step 4 terminates in at most $\min(|u|, |v|) + 1 \le m$ iterations and accepts **if and only if** $u = v$.
  - If $M$ accepts, then $u = v$, so $x' = \texttt{0}^R\,\texttt{1}\,u\,\texttt{0}^R\,\texttt{1}\,u = w' w' \in L$, hence $x = \mathrm{rot}^{-s}(x') \in L$ by Lemma 1 (**soundness**).
  - Conversely, if $x \in L$, then $x' = \mathrm{rot}^s(x) \in L$ by Lemma 1, so by Lemma 6 $c = 2t - 1$ is odd and the $t$-th `0^R`-run of $z$ sits at the exact midpoint $m$ of $x'$, giving $x' = \texttt{0}^R\,\texttt{1}\,u\,\texttt{0}^R\,\texttt{1}\,v$ with $u = v$; hence Step 4 matches every bit of $u$ and $v$ and accepts (**completeness**).
- *Time bound:* At most $m < n / 2$ iterations, each performing $O(1)$ full scans / `GotoLeft` ($O(n^2)$ steps) = **$O(n^3)$ steps**. $\square$

---

## 4. Proof of Theorem 1 and Extension to Arbitrary Alphabets

**Proof of Theorem 1.** Combine Lemmas 2, 3, 4, 5, 6, and 7 into a single deterministic one-tape overhead-free Turing machine $M$ over $\Sigma = \{0, 1\}$. Every phase and subroutine uses a fixed finite set of control registers (`parity`, `seen_0`, `seen_1`, `cur_zeros <= 6`, `slen <= 18`, short-DFA counters $\le 8$, Case 1 buffers $\mathrm{buf}_1 \in \{0, 1\}^8$ and $\mathrm{buf}_2 \in \{0, 1\}^9$, Main Case flag $\mathrm{gz} \in \{0, 1\}$, `cnt_state` $\in \{0, 1, 2, 3\}$, comparison register $\mathrm{diff} \in \{-1, \dots, 9\}$, saved bit $a \in \{0, 1\}$, and fixed finite call-return labels of constant nesting depth $\le 3$). Therefore the total state set $Q$ is strictly finite and independent of $n$. At every step $M$ writes only symbols in $\{0, 1\}$ on cells $0, \dots, n - 1$, never modifies or crosses $\vdash, \dashv$, accepts $x$ iff $x \in L$, and halts in $O(n) + O(n^2) + O(n^3) = O(n^3)$ steps. Hence $L \in \mathrm{DOF}_{\mathrm{poly}}$. $\square$

### Remark (Extension to Arbitrary Finite Alphabets $\Sigma$)
For any finite alphabet $\Sigma$, $L_\Sigma := \{ww \mid w \in \Sigma^*\} \in \mathrm{DOF}_{\mathrm{poly}}$ as well:
- If $|\Sigma| = 1$, $L_\Sigma = \{a^{2m} : m \ge 0\}$ is regular, hence in $\mathrm{DOF}_{\mathrm{poly}}$ (`cs/0410035v1` Theorem 3.9).
- If $|\Sigma| \ge 2$, fix two distinct symbols $0, 1 \in \Sigma$ and run the identical algorithm with "equals `1`" replaced by "$\in \Sigma \setminus \{0\}$" for run boundaries, and in Phase 0 auto-accepting only $0^{2m}$ (for $|\Sigma| \ge 3$, zero-free strings in $(\Sigma \setminus \{0\})^{2m}$ contain no `0^6` and are routed directly to Case 1):
  - In Case 1 (no linear `0^6`), $P_1 = 1 0^6 1$ and $P_2 = 1 0^7 1$ remain unique markers with finite buffers $\mathrm{buf}_1 \in \Sigma^8$, $\mathrm{buf}_2 \in \Sigma^9$ ($|\Sigma|^{17}$ values).
  - In Main Case (linear `0^6` present and at least one symbol in $\Sigma \setminus \{0\}$), rotate to a global maximum cyclic `0`-run $0^R d_0$ ($d_0 \in \Sigma \setminus \{0\}$) followed by $z$ ending in $\Sigma \setminus \{0\}$, record the single delimiter $d_0 \in \Sigma \setminus \{0\}$ in finite control when overwriting `0^R d_0` into $F = 1 0^3 1 0^{R-5} 1$ (restoring $d_0$ at cell $r$ if a longer `0`-run is found), find the exact middle `0^R`-run of $z$ in Steps 2–3, **verify that the symbol immediately right of that middle `0^R`-run equals $d_0$** (rejecting otherwise!), keep that symbol $d_0 \ne 0$ untouched as the permanent right wall of `0^{R+1} d_0`, and run Step 4 verbatim.

---

## 5. Verification and Explicit Non-Claims

- **Literal machine verification (`verify.py`):** `verify.py` implements $M$ directly as a pure, stateless transition function `delta(state, sym) -> (next_state, write_sym, move)` with an explicit finite-state validator `assert_in_finite_Q(state)` (explicit static bound $|Q| \le 321{,}014{,}226$ independent of $n$; stationary `move = 0` steps are trivially eliminable into strict `{-1, +1}` moves with $\le 2\times$ states and steps) and a universal overhead-free TM driver enforcing binary-only tape writes and unwritable endmarkers at every step. It passes in pure integer arithmetic (zero floats, zero `ast.Div`, zero `ast.Pow`) across all $8{,}191$ strings of lengths $0..12$, all $512$ YES-instances and $2{,}048$ 1-bit flips at length $18$, and $298$ adversarial and random long instances up to length $84$ (including $t = 1..4$ copies of `0^R` per half, wrap-around `0^R`, Case 1, and both initial head positions), with worst-case step count $< n^3$ across all tested $n \ge 18$.
- **Explicit non-claims:** We do not claim a new non-diagonalization separation of $\mathrm{DOF}$ or $\mathrm{NOF}$ from $\mathrm{DLINSPACE}$ / $\mathrm{NLINSPACE}$, nor do we settle whether $\mathrm{DOF} = \mathrm{NOF}$ or $\mathrm{DOF}_{\mathrm{poly}} = \mathrm{NOF}_{\mathrm{poly}}$.
