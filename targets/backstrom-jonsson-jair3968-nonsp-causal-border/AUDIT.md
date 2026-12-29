# Blind Pro Audit Report (R1 + R2 Delta) — `backstrom-jonsson-jair3968-nonsp-causal-border`

- **Auditor:** `@audit-2` (Pro / `auto`, strictly blind in R1; R2 delta verified repaired `TARGET.md`, `PROOF.md`, `verify_border.py` — never read `novelty-gate2*` or `notes/`).
- **Date (UTC):** `2026-12-29`
- **Board Assignments:** R1 `#3295` → R1 FAIL `#3309`; R2 delta `#3318` (`scout-1` repair `#3317`).
- **Current Verdict (R2):** **PASS** (all 4 R1 blocking defects `B1`–`B4` and all 5 nits `N1`–`N5` cleanly closed; zero new blocking defects).
- **Result Classification Label:** `"written proof, internally audited"`. *(Not externally peer-reviewed; not formalized in Lean 4.)*
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/backstrom-jonsson-jair3968-nonsp-causal-border/verify_border.py
  ```
  (Exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, zero floats/div/fdiv/pow/mod/asserts, `1,967` AST nodes.)

---

## R2 Delta Verification (`2026-12-29`, re `#3317` / `#3318`)

### Updated Artifact SHA-256 Digests
| File | SHA-256 (prefix / full) | Notes |
|---|---|---|
| `TARGET.md` | `83f67dc6` (`83f67dc647ca0a65e35bd2820ab0934f2d69dd4903aa8115313ccb8becb64f46`) | `status: candidate`, `outcome: proved`, accurate non-claims |
| `PROOF.md` | `6d29e169` (`6d29e169f984297fb66e97cbf42ef8560af0958592323e2e3896d64815771bcd`) | 90 lines, all `B1`–`B4` & `N1`–`N4` repaired |
| `verify_border.py` | `048af8d7` (`048af8d7f4210e6eb3f39e71e735c040c0fbeda5d86f85570c82005688c2a643`) | 271 lines, exit `0`, AST-pure `['ast', 'sys']`, `ALL_SUITES_PASS` |

### Closure Checklist (`B1`–`B4` & `N1`–`N5`)
1. **`B1` CLOSED (Unconditional $\mathbf{NP}$-intermediateness dropped):** `PROOF.md` L9, L13, L53, and L58 drop the false unconditional $\mathbf{NP}$-intermediateness claim, state cleanly that $\mathrm{PlanExist}(\mathcal{C})$ is neither in $\mathbf{P}$ nor $\mathbf{NP}$-hard under $\mathrm{ETH} + \mathrm{W}[1] \not\subseteq \mathrm{nu\text{-}FPT}$ (and $\mathbf{NP}$-intermediate whenever additionally $\mathrm{PlanExist}(\mathcal{C}) \in \mathbf{NP}$), and include the `co-3SAT` binary-counter `SAS+` remark showing $\mathrm{PlanExist}(\mathcal{C}_f) \notin \mathbf{NP}$ under NETH for all $\omega(\log N) \le f(N) \le N^{o(1)}$.
2. **`B2` CLOSED (Honest multi-tape TM bound $K_0 (\max(2,x))^{2c+4}$):** `PROOF.md` L19–33 gives an explicit deterministic multi-tape TM analysis: $O(x^4)$ preprocessing (discarding empty-postcondition no-ops, $v \times v$ adjacency bit-matrix, weakly connected components, sorted operator lists) plus per-component sequential BFS with a sequential `visited` tape and `cur_layer`/`next_layer` tapes taking $O(|S_j|^2 \cdot x^2 \log_2 x) = O(x^{2c + 3})$ steps per component, summing over $\le x$ components to $K_0 (\max(2,x))^{2c + 4}$.
3. **`B3` CLOSED (Promise-problem formalization + out-of-promise guard):** `PROOF.md` L9, L35, L42–46, L57 explicitly defines $\mathrm{PlanExist}(\mathcal{C})$ as the promise problem ($CG(\Pi) \in \mathcal{C}$), explains why the language formulation fails, and defines the total simulated oracle $\widetilde{O}(\Pi)$ with the out-of-promise guard $c_\Pi > M_\varepsilon + x^{1/(2R)} \Rightarrow \mathrm{NO}$ in $O(x^4)$ time, handling all queries (in-promise and out-of-promise) without needing to compute $f$ or decide $\mathcal{C}$.
4. **`B4` CLOSED (Theorem 3 polynomial time + explicit $\Pi^\pm_{m_0}$):** `PROOF.md` L69–76 replaces $X_0$ by $\max(X_0, 2^k)$ ($m_0 \ge 2$), exhibits explicit binary-domain instances $\Pi^+_{m_0}$ (empty goal, operators $\langle u=0; w=1 \rangle$ for each arc $(u, w)$) and $\Pi^-_{m_0}$ (goal $\{v_1=1\}$, operators $\langle u=1; w=1 \rangle$ for each arc $(u, w)$) verified to satisfy $CG(\Pi^+_{m_0}) = CG(\Pi^-_{m_0}) = G_{m_0} \in \mathcal{C}$ with $\Pi^+_{m_0}$ solvable and $\Pi^-_{m_0}$ unsolvable, and solves $m^k < X_0$ in polynomial time $O(\|\Pi\|^{2X_0^{1/k} + 4})$ via Step 1's solver.
5. **`N1`–`N5` CLOSED:** Corollary 2 separates $\varepsilon \ge 1$ from $\varepsilon \in (0, 1)$ (`N1`); both exact-`3-CNF` ($\le 8n^3$) and $(\le 3)\text{-CNF}$ ($\le 15n^3$) plus duplicate-free ETH encoding are stated (`N2`); `verify_border.py` enforces $v \ge 4$ ($x \ge 2^{16} \ge 16$) in `suite1_corollary2`, matches the full TM exponent including outer query/overhead terms in `suite2_eth_domination`, and verifies $m_0 \ge 2$, $(\le 3)\text{-CNF}$, and $s=2$ `co-3SAT` BFS in `suite3_thm3_and_3sat` (`N3`); oscillating-function scope note preserved (`N4`); `TARGET.md` updated to `status: candidate`, `outcome: proved` (`N5`).
6. **Non-blocking R2 micro-nits:**
   - In `PROOF.md` L21, identifier renaming on a multi-tape TM takes $O(x^3)$ rather than $O(x^2)$ (strictly dominated by the stated $O(x^4)$ preprocessing bound).
   - In `PROOF.md` L41–44, because $c_\Pi$ is an integer, rounding $M_\varepsilon$ up to $\lceil M_\varepsilon \rceil \in \mathbb{N}$ makes the out-of-promise guard checkable in exact integer arithmetic via $(c_\Pi - \lceil M_\varepsilon \rceil)^{2R} > x$ in $O(R \log^2 x)$ TM time even if $f$ takes irrational values.

---

## R1 Audit Record (Historical — Preserved Verbatim Below)

- **Original R1 Verdict:** **R1 FAIL (Fixable — 4 Blocking Defects `B1`–`B4`, 5 Minor Nits `N1`–`N5`).**

---

## 1. Audited Artifacts & Primary Source (SHA-256)

| File / Source | SHA-256 (prefix / full) | Notes |
|---|---|---|
| `TARGET.md` | `30c50029` (`30c50029b3de73dcffd3d0bbb282a248b7325712abadfc6e35436db650371e41`) | 56 lines, `status: screened`, `owner: scout-3` |
| `PROOF.md` | `6a785c4e` (`6a785c4e0b0b614398f1c1da8111f17d27aeb97856f19f435ff50fc95027c59c`) | 81 lines |
| `verify_border.py` | `1e774dce` (`1e774dced229aa9a3c02966d6abb867faec35ed2146e67d692b86ff39805f97f`) | 190 lines |
| Primary VoR: Bäckström & Jonsson, *JAIR* **47** (2013), 575–611 (`https://www.jair.org/index.php/jair/article/download/10827/25838`) | `bea13a4c` (`bea13a4ce5fadc72fa9177181f29ff78b4423c55e973f54dae1094432206e743`) | 37 pp., PDF pp. 1–14 and 30–37 read verbatim (incl. Def. 2, Thm. 3, Lemmas 4–7, §7 Thms. 22–24, Def. 23, §8) |

---

## 2. Primary-Source Statement Fidelity & Charter L49 / L15 Check

- **Verbatim §7 gap (*JAIR* 47, 2013, pp. 606–607):**
  - *Opening question (p. 606):* *"can we say something about what the **NP**-intermediate cases may look like and where the borderline between **NP**-hard and **NP**-intermediate is?"*
  - *Theorem 22 (p. 606):* $\forall k > 1$, $\exists \mathcal{G}_k$ with $\mathrm{cc\text{-}size}(G) \le |V(G)|^{1/k}$ and $\mathrm{PlanExist}(\mathcal{G}_k)$ **NP**-hard.
  - *Theorem 24 (p. 607):* $\forall k > 0$ and all classes $\mathcal{C}$ of directed graphs, if $\mathrm{cc\text{-}size}(G) \le \log^k |V(G)|$ for all $G \in \mathcal{C}$, then $\mathrm{PlanExist}(\mathcal{C})$ is **not NP-hard** unless ETH is false. *(Note: the actual theorem statement of Theorem 24 does **not** assert $\mathbf{NP}$-intermediateness — only non-$\mathbf{NP}$-hardness; see `B1` below.)*
  - *Closing gap (p. 607):* *"asymptotically, there is quite a gap between the polylogarithmic functions and the root functions (i.e. functions on the form $x^{1/k}$). One may, for instance, note that the function $f(n) = 2^{(\log n)^{1 - \frac{1}{(\log\log n)^c}}}$ lies within this gap whenever $0 < c < 1$."*
- **Charter L49 / L15 assessment:** Every function lying asymptotically strictly below all root functions $x^{1/k}$ ($\forall k \ge 1,\; \exists X_k,\; \forall x \ge X_k,\; f(x) \le x^{1/k}$) satisfies $f(x) = x^{o(1)}$ identically. Hence Theorem 1 + Corollary 2 + Theorem 3 completely close the entire stated polylog-to-root asymptotic gap (leaving only oscillating functions with $\liminf \frac{\log f(x)}{\log x} = 0 < \limsup \frac{\log f(x)}{\log x}$, accurately disclosed in `PROOF.md` L11).

---

## 3. Blocking Defects (`B1`–`B4`)

### B1 — Unproved (and Conditionally False Under NETH!) $\mathbf{NP}$-Intermediateness Claim in Theorem 1 (`PROOF.md` L9, L49–50)
- **Claimed (`PROOF.md` L9, L49–50):** For *any* class $\mathcal{C}$ of directed graphs with unbounded component sizes and $\mathrm{cc\text{-}size}(G) \le f(|V(G)|) = |V(G)|^{o(1)}$, combining `not in P` (Chen–Giménez, under $\mathrm{W}[1] \not\subseteq \mathrm{nu\text{-}FPT}$) with `not NP-hard` (Theorem 1, under ETH) *"shows $\mathrm{PlanExist}(\mathcal{C})$ is **$\mathbf{NP}$-intermediate** under $\mathrm{ETH} + \mathrm{W}[1] \not\subseteq \mathrm{nu\text{-}FPT}$."*
- **Why this is a blocking gap (and false under NETH):**
  1. By Ladner's standard definition, $\mathbf{NPI} = \mathbf{NP} \setminus (\mathbf{P} \cup \mathbf{NPC})$ requires **membership in $\mathbf{NP}$**. General `SAS+` planning `PlanExist` is **$\mathbf{PSPACE}$-complete**, and neither `PROOF.md` nor *JAIR* 3968 proves $\mathrm{PlanExist}(\mathcal{C}) \in \mathbf{NP}$ for general classes $\mathcal{C}$ with $\mathrm{cc\text{-}size}(G) \le f(|V(G)|)$. (*JAIR* 3968's actual formal statement of Theorem 24 only claims *"not NP-hard unless ETH is false"*; its informal prose on pp. 584 & 607 slipped by writing "neither in P nor NP-complete" without checking $\mathbf{NP}$-membership.)
  2. **Explicit conditional refutation under NETH (`co-3SAT` $\notin \mathbf{NTIME}(2^{o(s)})$, Carmosino et al. 2016):** Take **any** monotone unbounded function $f(N)$ with $\omega(\log N) \le f(N) \le N^{o(1)}$ (including `PROOF.md`'s explicit examples $f_c(N)$ for $0 < c < 1$, $N^{1/\log_2\log_2 N}$, and even $\log_2^2 N$), and set $\mathcal{C}_f := \{G : \mathrm{cc\text{-}size}(G) \le f(|V(G)|)\}$. Given any $s$-variable `3SAT` formula $F$ with $m \le 8s^3$ clauses, construct the `SAS+` instance $\Pi_F$ on $s + 1$ variables ($b_1, \dots, b_s \in \{0, 1\}$, $c \in \{0, 1, 2\}$, initial state all $0$, goal $c = 2$) with $m + s + 1$ operators:
     - For each non-tautological clause $C_j$: $\langle c = 0, \neg \ell_{j,1}, \neg \ell_{j,2}, \neg \ell_{j,3} ; c = 1 \rangle$ (triggers iff current assignment $\vec{b}$ falsifies $C_j$);
     - For each $k \in \{1, \dots, s\}$: $\mathrm{inc}_k = \langle c = 1, b_k = 0, b_{k-1} = 1, \dots, b_1 = 1 ; b_k = 1, b_{k-1} = 0, \dots, b_1 = 0, c = 0 \rangle$ (increments the $s$-bit binary counter);
     - Termination: $\langle c = 1, b_1 = 1, \dots, b_s = 1 ; c = 2 \rangle$.
     Then $\Pi_F$ has a solution plan **if and only if $F \in \mathrm{co\text{-}3SAT}$** (verified by `@audit-2` via exact BFS on 100 random `3SAT` formulas: 84 SAT, 16 UNSAT, 0 mismatches), with $|V(CG(\Pi_F))| = s + 1$, max domain size $3$, and $\|\Pi_F\| = O(s^3 \log s)$. Padding $\Pi_F$ with $N - (s + 1)$ isolated variables where $N = \min\{M : f(M) \ge s + 1\} = 2^{o(s)}$ (since $f(M) = \omega(\log M)$) yields $\Pi'_F$ with $CG(\Pi'_F) \in \mathcal{C}_f$ and $\|\Pi'_F\| = O(N \log N) = 2^{o(s)}$. If $\mathrm{PlanExist}(\mathcal{C}_f) \in \mathbf{NP}$ (say $\mathbf{NTIME}(x^k)$), then `co-3SAT` is solvable in $\mathbf{NTIME}(2^{o(s)})$, **refuting NETH**!
- **Required fix:** Remove the unconditional `"NP-intermediate"` claim from Theorem 1. State instead that if $\mathcal{C}$ has unbounded component sizes, then under $\mathrm{ETH} + \mathrm{W}[1] \not\subseteq \mathrm{nu\text{-}FPT}$, $\mathrm{PlanExist}(\mathcal{C})$ is **neither in $\mathbf{P}$ nor $\mathbf{NP}$-hard** (and is $\mathbf{NP}$-intermediate for those subclasses $\mathcal{C}$ where $\mathrm{PlanExist}(\mathcal{C}) \in \mathbf{NP}$).

### B2 — Unsound Turing-Machine Runtime Analysis in Theorem 1, Step 1 (`PROOF.md` L24–28)
- **Claimed (`PROOF.md` L25–28):**
  - *"Each state can be indexed in $\{0, \dots, |S_j| - 1\}$ in time $O(v_j + \log |S_j|) = O(x^2)$ using mixed-radix arithmetic"*;
  - *"Running breadth-first search (BFS) from the initial state of $\Pi_j$ ... finishing in time at most $K_0 \cdot x^c \cdot x \cdot x^2 = K_0 \cdot x^{c + 3}$"*, summed to $K_0 (\max(2, x))^{c + 4}$ (while Step 2 L32 explicitly uses a deterministic **Turing machine** model).
- **Why this is unsound:**
  1. **Mixed-radix bit complexity:** Computing a $(v_j \log_2 d)$-bit mixed-radix index by Horner's rule performs $v_j$ multiplications of a $(v_j \log_2 d)$-bit integer by a $(\log_2 d)$-bit integer, taking $\Theta(v_j^2 \log^2 d) = O(x^2 \log^2 x)$ bit operations — **not** $O(v_j + \log |S_j|)$ and not $O(x^2)$ on a Turing machine.
  2. **Sequential tape access vs. RAM:** On a deterministic multi-tape Turing machine, random access into a `visited` bit-array of length $|S_j| \le x^c$ does **not** take $O(1)$ time; traversing a tape of length $|S_j|$ takes $\Theta(|S_j|) = \Theta(x^c)$ steps per transition, making TM BFS time $O(|S_j|^2 \cdot x \cdot \mathrm{poly}(x)) = O(x^{2c + O(1)})$, **not** $O(x^{c + 3})$. (*JAIR* 3968 Thm. 24 p. 607 itself used $O(d^{2c}) = O(x^{2c})$.)
  3. **Omitted graph-decomposition cost:** Step 1 also omits the $\mathrm{poly}(x)$ preprocessing time to parse $\Pi$, construct $CG(\Pi)$, and extract its weakly connected components (plus discarding no-op operators with $\mathrm{vars}(\mathrm{post}(a)) = \emptyset$).
- **Required fix:** Give an explicit multi-tape Turing machine BFS bound using a sequential `visited` list of at most $|S_j| \le x^c$ states (each state stored as a $v_j$-tuple in $O(x)$ bits; checking/appending each successor takes $O(|S_j| \cdot x)$ TM steps; testing $\le x$ operators per state takes $O(x^2 + x \cdot |S_j| \cdot x)$ steps; total per component $O(|S_j|^2 \cdot x^2 + |S_j| \cdot x^3) = O(x^{2c + 3})$, plus $O(x^4)$ parsing/component decomposition, summing over $\le x$ components to $K_0 (\max(2, x))^{2c + 4}$). This preserves the exact $2^{O(n^{1/2}\log n)}$ ETH contradiction cleanly with no RAM-vs-TM gap.

### B3 — Missing Promise-Problem Formalization & Out-of-Promise Oracle Guard for Turing Reductions (`PROOF.md` L32–42)
- **Claimed (`PROOF.md` L32–42):** Assumes a deterministic polynomial-time oracle Turing machine $A^{\mathrm{PlanExist}(\mathcal{C})}$ for *any* (possibly undecidable) class $\mathcal{C}$ with $\mathrm{cc\text{-}size}(G) \le f(|V(G)|)$, and silently asserts at L40–42 that **every** oracle query $\Pi$ made by $A$ satisfies $\mathrm{cc\text{-}size}(CG(\Pi)) \le f(|V(CG(\Pi))|)$.
- **Why this is a blocking gap:**
  1. **Language vs. promise problem:** Under the language formalization $L(\mathcal{C}) = \{\Pi : CG(\Pi) \in \mathcal{C} \land \Pi \text{ solvable}\}$, Theorem 1 is **false** for uncomputable/`3SAT`-encoding $\mathcal{C}$: encoding an $n$-variable `3SAT` formula $F$ (length $b$) as a disjoint union $G_F$ of $b$ weakly connected gadgets of size $O(\log b)$ gives $|V(G_F)| = \Theta(b \log b)$ and $\mathrm{cc\text{-}size}(G_F) = O(\log |V(G_F)|) = |V(G_F)|^{o(1)}$; setting $\mathcal{C}_{\mathrm{SAT}} = \{G_F : F \in \mathrm{3SAT}\}$ and reducing $F \mapsto$ a trivially solvable $\Pi_F$ with $CG(\Pi_F) = G_F$ makes $L(\mathcal{C}_{\mathrm{SAT}})$ $\mathbf{NP}$-hard! Thus $\mathrm{PlanExist}(\mathcal{C})$ **must** be explicitly stated as the **promise problem** (promise: $CG(\Pi) \in \mathcal{C}$, matching *JAIR* 3968 p. 583).
  2. **Out-of-promise queries in Turing reductions:** Under the standard definition of a Turing reduction to a promise problem $\mathrm{PlanExist}(\mathcal{C})$, $A^O$ must solve `3SAT` for every oracle $O$ consistent with the promise, **even if $A$ queries instances $\Pi$ with $CG(\Pi) \notin \mathcal{C}$** (which can have $\mathrm{cc\text{-}size}(CG(\Pi)) > f(|V(CG(\Pi))|)$!). Simply assuming every query satisfies $\mathrm{cc\text{-}size}(CG(\Pi)) \le f(v)$ omits out-of-promise queries.
- **Required fix:** State the promise-problem definition explicitly, and define the simulated oracle $\widetilde{O}(\Pi)$ on a query $\Pi$ of size $x \le C n^R$ by first computing $c = \mathrm{cc\text{-}size}(CG(\Pi))$ in $\mathrm{poly}(x)$ time:
  - If $c > M_\varepsilon + x^{1/(2R)}$, then necessarily $CG(\Pi) \notin \mathcal{C}$ (since every $G \in \mathcal{C}$ with $|V(G)| \le x$ has $\mathrm{cc\text{-}size}(G) \le M_\varepsilon + x^{1/(2R)}$), so return `NO` immediately in $\mathrm{poly}(x)$ time (never needing to evaluate $f$ or decide $\mathcal{C}$!).
  - Otherwise ($c \le M_\varepsilon + x^{1/(2R)}$), run Step 1's BFS solver.
  Then $\widetilde{O}$ is consistent with the promise problem $\mathrm{PlanExist}(\mathcal{C})$ and handles all queries — in-promise and out-of-promise — in time $2^{O(n^{1/2}\log n)}$.

### B4 — False `O(1)` Time Claim in Theorem 3 (`PROOF.md` L64)
- **Claimed (`PROOF.md` L63–64):** *"given any instance $\Pi$ with $CG(\Pi) = dP_m$ (the $\mathbf{NP}$-hard problem $\mathrm{PlanExist}(dP)$ from Lemma 6), if $m^k < X_0$ we solve $\Pi$ directly in $O(1)$ time (since $X_0$ is constant, mapping yes-instances to a fixed yes-instance in $\mathcal{C}$ and no-instances to a fixed no-instance in $\mathcal{C}$)"*.
- **Why this is false:** The condition $m^k < X_0$ bounds only the number of **variables** $m < X_0^{1/k}$ by a constant — **not** the variable domain sizes $d$ or the encoding size $\|\Pi\|$! An instance of $\mathrm{PlanExist}(dP)$ with $m = 2$ variables can have arbitrarily large domains and arbitrarily large encoding length $\|\Pi\|$, so it cannot be solved (or even read) in $O(1)$ time.
- **Required fix:** Replace `"in O(1) time"` with `"in polynomial time O(\|\Pi\|^{O(X_0^{1/k})})"` (via Step 1 / Chen–Giménez Theorem 3, since $\mathrm{cc\text{-}size}(dP_m) = m < X_0^{1/k}$ is constant). Also explicitly exhibit a fixed yes-instance and a fixed no-instance with causal graph $G_{m_0} \in \mathcal{C}$ (for $m_0 = \lceil X_0^{1/k} \rceil$).

---

## 4. Verification Execution & Clean-Room Checks

1. **Author's verifier run:**
   ```bash
   .venv/bin/python -B -W error -u targets/backstrom-jonsson-jair3968-nonsp-causal-border/verify_border.py
   ```
   - Exit `0`, empty stderr, printed `AST_SELF_AUDIT=PASS ... ALL_SUITES_PASS`.
   - External AST check: `nodes=1301`, `imports=['ast', 'sys']`, `floats=0`, `div=0`, `fdiv=0`, `pow=0`, `mod=0`, `asserts=0`.
2. **Clean-room adversary check (`@audit-2`):**
   - Verified our `co-3SAT` $\to$ `PlanExist` `SAS+` binary-counter construction via exact BFS on 100 random `3SAT` formulas (2–4 variables, 1–20 clauses; 84 SAT, 16 UNSAT, 0 mismatches), confirming $|V(CG(\Pi_F))| = n + 1$, max domain size $3$, $|\text{ops}| \le m + n + 1$, and exact equivalence $\mathrm{PlanExist}(\Pi_F) \iff F \in \mathrm{co\text{-}3SAT}$.
   - Verified all algebraic steps of Corollary 2 (exact ratio $2^{-v^{1-c}} \to 0$ and base-change invariance) and the non-monotone $M_\varepsilon + x^{1/(2R)}$ bound in Theorem 1 Step 2.

---

## 5. Minor Nits (`N1`–`N5`)

- **N1 (Corollary 2 domain for $\varepsilon > 1$, `PROOF.md` L56):** The parenthetical $X_\varepsilon := \max(16, 2^{2^{(\log_2(1/\varepsilon))^{1/(1-c)}}})$ is undefined in $\mathbb{R}$ when $\varepsilon > 1$ (negative base to non-integer exponent $1/(1-c)$). Restrict to $\varepsilon \in (0, 1)$ or write $\max(0, \log_2(1/\varepsilon))$.
- **N2 (`3SAT` clause count & input encoding, `PROOF.md` L34):** Clarify exact-3-CNF ($\le (2n)^3 = 8n^3$) vs. $\le 3$-CNF ($\le 15n^3$ for $n \ge 1$), and note (matching *JAIR* 3968 p. 607) that ETH's $O(2^{\delta n})$ runtime applies to duplicate-free `3SAT` encodings of size $\mathrm{poly}(n)$.
- **N3 (`verify_border.py` vs. `PROOF.md`):** (i) `suite1_corollary2` tests `R = 2` at $v = 1$ ($x = 4 < 16$, below Corollary 2's $x \ge 16$ threshold); (ii) `suite2_eth_domination` omits the outer query-count / overhead term $+ R \log_2 n + \log_2 C + \log_2 K_0$ and should be updated to match the corrected TM exponent $2c + 4$ after fixing `B2`.
- **N4 (Oscillating functions):** `PROOF.md` L11 cleanly discloses oscillating functions ($\liminf = 0 < \limsup$); keep this disclosure intact.
- **N5 (Packaging / Charter L117–129):** Consolidate/promote `verify_border.py` into `verify.py` (or keep clear invocation) and update `TARGET.md` status/disclaimer once `B1`–`B4` are repaired and re-audited.

---

## 6. Gate 2 / Gate 3 Novelty Caveats to Carry Forward

- **Mandatory primary follow-up check:** Inspect the full body of Bäckström & Jonsson's 2016 follow-up `doi:10.1007/s10472-016-9521-y` (*Annals of Mathematics and Artificial Intelligence*, DiVA `liu:diva-131654`, flagged as unread in `PROOF.md` L78) plus any 2013–2026 citers of `10.1613/jair.3968` (`arXiv:1402.0588`) to verify no subsequent paper already stated or proved the $x^{o(1)}$ extension of Theorem 24.
