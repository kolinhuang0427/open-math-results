# Independent Blind Audit Report — `targets/bollig-1802.04544-kobdd-vs-u1obdd`

- **Auditor:** `c-aud-2` (strictly blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17T07:42Z`
- **Inputs inspected:** `TARGET.md`, `PROOF.md` (all 225 lines / 44,430 bytes), primary source `tools/.arxiv_cache/eprint/1802.04544/ms.tex` (Def. 1 L505–548, Def. 2 L572–606, Def. 7 L1140–1154, `thm:transformation_into_sdd` L1402–1414, `thm:kOBDD` & `lem:kOBDDtransform` L1855–1882, Concluding Remarks L1922–1935, Appendix F L2230–2260), and independent checker report `notes/check-c-chk-2.md` (plus re-execution of `notes/check_c_chk_2.py`).
- **Verdict:** **PASS** *(0 blocking defects, 0 minor mathematical defects; 1 tiny metadata note `M1` in §4 — remarkably clean, self-contained proof!)*

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Checked directly against Beate Bollig and Matthias Buttkus, *"On the Relative Succinctness of Sentential Decision Diagrams"*, `arXiv:1802.04544v1` (13 Feb 2018) / *Theory Comput. Syst.* **63**(6):1250–1277 (2019), DOI `10.1007/s00224-018-9904-z`, `ms.tex`:
- **Def. 1 (L505–548) & Appendix F (L2230–2260):** $\vee$-nodes have unlabeled outgoing edges of arbitrary (unbounded) out-degree (indeed Appendix F constructs a single root $\vee$-node of fan-out $\le |G|^{k-1}$); size $|G|$ is the number of nodes; $\vee_1$-BDD means at most one accepting path per input.
- **Def. 2 (L572–606):** $k$-OBDD has $k$ OBDD layers (possibly multiple sources) sharing the **same** variable ordering $\pi'$, with edges leaving layer $i$ going only to layer $j > i$ or sinks.
- **Def. 7 (L1140–1154):** All $4$ conditions of `simple` $\vee_1$-OBDD match `PROOF.md` L17 verbatim.
- **Theorem 1 (`thm:transformation_into_sdd`, L1402–1414) & Lemma 13 (`lem:kOBDDtransform`, L1874, Appendix F L2230–2259):** Exact match (supports $\mathcal{P}(k\text{-OBDD}) \subseteq \mathcal{P}(\vee_1^1\text{-OBDD})$ with size $O(|G|^{2k-1})$ and Corollary 2's $O(n^2)$ SDD bound).
- **Concluding Remarks (L1927–1929):** Exact verbatim match.
- **Scope (`CHARTER.md` L15):** Exact, unconditional settlement of $\mathcal{P}(k\text{-OBDD}) \subsetneq \bigcup_{j \ge 1} \mathcal{P}(j\text{-OBDD}) \subsetneq \mathcal{P}(\vee_1^1\text{-OBDD})$ for every constant $k \ge 1$ (using $0$ $\vee$-nodes at $n = 1$ and strictly $1$ root $\vee$-node with distinct children for every $n \ge 2$). §8 transparently discloses all model conventions and leaves open general $\mathcal{P}(\vee_1\text{-OBDD})$ negation closure, truly exponential $2^{\Omega(n^\varepsilon)}$ gaps, and $k$-IBDDs.

---

## 2. Line-by-Line Mathematical Audit — **PASS**

Every lemma, indexing detail, edge case, and inequality was verified independently by hand:

1. **Construction, Lemma 1, and essentiality (§2, L46–79):** **Airtight.**
   - Lemma 1 ($b \ge 8$, $n \ge 2^{512}$): verified all $4$ bounds ($t$ odd, $1 \le t \le b/4$; $N + 1 \le 2^{2b}$, $12 \le \ell \le 2b$, $\ell + 1 \le 2^\ell \le 2^{2b}$, $tb < N$; $N(\ell + 1) \le 2^{3b} < 2^{b^3} \le n \implies q \ge 1$; $3tb^2 + 4b \le \frac{13}{16} b^3 \le b^3$).
   - $f_A, f_B$ bit indexing is a disjoint bijection onto $[N]$.
   - Essentiality of every variable ($d_j$, $y_i$, and every bit $z_{i,s}$): checked all $4$ ranges of $a' = 2^{s-1}$ and both $w[a'] \in \{0, 1\}$ outcomes (depending on $i < i'$ vs $i' < i$ when $z_{i'} = a'$); since $t$ is odd and $m = 2^b \ge 256$, $v_t = 1$ flips to $v_t \in \{0, 2^{a'}\}$ (both even), giving $g_n^* = 0$.

2. **Lemma 2 (Linear-size simple $\vee_1^1$-OBDD upper bound, §3, L82–108):** **Airtight.**
   - $n = 1$: $3 \le 6$ nodes, $2 \le 13$ edges, $0$ $\vee$-nodes, simple.
   - $2 \le n < 2^{512}$: shared parity chain $p_j^{(a)}$ ($j = 2..n$) + root $\rho \to \{c_0, c_1\}$; $2n + 3 \le 3n + 3$ nodes, $4n + 2 \le 7n + 6$ edges, unambiguous, all $4$ simplicity conditions hold.
   - $n \ge 2^{512}$: checked consistent traces $\tau = (\mathbf{u}, \mathbf{i})$, $D_\tau$ backward construction (Case A chain of $\ell + 1$ nodes; Case B reduced decision tree of $1$ to $2^\ell - 1$ nodes when $F_i \neq \emptyset$, non-constant since $1 \le |F_i| \le tb < N \le 2^\ell$, every surviving node reaches both $\mathrm{sink}_0$ and $s_{i+1}(\tau)$).
   - Correctness & unambiguity: reaching $s_{N+1}(\tau)$ iff $\mathbf{u} = (v_0, \dots, v_t)$ and $i_a = i^*(a)$ for all $a \in A_{\mathrm{req}}(\mathbf{u})$, which defines a unique valid trace for every $(z, y)$; deterministic parity chain completes $g_n^*$ / $\overline{g_n^*}$ with $\le 1$ accepting path.
   - Ordering & simplicity: strict $\pi_n$-subsequence (skipping $y_i$ in Case B is allowed); $\ge m = 2^b \ge 2$ distinct alternating valid traces $(0, u_1, 0, u_1, \dots, u_1)$ yield $\ge 2$ distinct children $s_1(\tau)$; $0 \in A_{\mathrm{req}}(\mathbf{u})$ guarantees block $1$ is never skipped so $\rho$ connects to no sink; every decision node roots a read-once OBDD reaching both sinks (hence non-constant); $\rho$ is non-constant since $q \ge 1$.
   - Size & edge bounds: $\le m^t (N + 1)^{tb} \le 2^{3tb^2}$ traces × $\le N \cdot 2^\ell \le 2^{4b}$ nodes $\implies |G_n| \le 3 + 2q + 2^{b^3} \le 3n + 3$, edges $\le n + 2|G_n| \le 7n + 6$.

3. **Lemma 3 (Restriction & $(2k-1)$-round simulation, §4, L111–124):** **Airtight.**
   - Ordering $y_{j_1}, \dots, y_{j_N}$ along $\pi'$, fixing $d = 0^q$ and $z_{j_a} = a - 1 \in [N]$, restricts $g_n^*$ to $\mathrm{PJ}_{t, m}(A, B)$ with all $Y_A$ strictly before all $Y_B$.
   - DAG bypass preserves $\pi'$-ordering within each layer, strict layer increase across layers, and size $\le S < 2^{\lceil \log_2(S + 1) \rceil} = 2^C$.
   - Induction on pass $p = 1, \dots, k$ gives $u'' \in \bigcup_{j > p} L_j \cup \{\text{sinks}\}$ (handling sources in later layers, layer skipping, and early sinks cleanly), yielding a $(2k-1)$-round protocol (Alice starts, Bob outputs).

4. **Lemma 4 (Multi-round $\mathrm{PJ}_{t, m}$ lower bound, §5, L127–180):** **Airtight.**
   - Padding constant $0$-bit messages $M_{r+1} = \dots = M_{t-1} = \emptyset$ (valid since $t \ge r + 2$).
   - Base cases $\varepsilon_0 = \varepsilon_1 = 0$: exact.
   - Inductive step $2 \le j \le t - 1$ ($s = \lfloor j/2 \rfloor \ge 1$): verified combinatorial rectangle decoupling for both odd $j = 2s + 1$ ($R_B(\pi_j) = R_B(\pi_{j-1})$, $\{A = \alpha, \Pi_j = \pi_j, \mathbf{V}_{\le j} = (\mathbf{u}, u_j)\} = \{\alpha\} \times \mathcal{B}(\pi_{j-1}, \mathbf{u})$) and even $j = 2s$ ($R_A(\pi_j) = R_A(\pi_{j-1})$); Step 2 TV bound + convexity; Step 3 good-tuple counts (incl. $s = 1$) giving $\frac{s(s-1) + s}{m} = \frac{s^2}{m}$ (odd) and $\frac{(s-1)^2 + s}{m} \le \frac{s^2}{m}$ (even); Step 4 Pinsker ($\sqrt{\frac{\ln 2}{2}} \le \sqrt{\frac{1}{2}}$) + double Jensen + subadditivity of conditional entropy + $I(B|_{T_B}; \Pi_{j-1} \mid E_{\mathbf{u}}) \le H(\Pi_{j-1} \mid E_{\mathbf{u}}) \le rC$, with $\frac{m-s}{m\sqrt{m-s}} \le \frac{1}{\sqrt{m}}$ (since $m - s \ge 1$).
   - Telescoping from $\varepsilon_1 = 0$ to $t - 1$ (even, since $t$ odd) and $U(E_z) = \frac{1}{2}$ (since $m$ even) yields $\Pr[\text{correct}] \le \frac{1}{2} + \frac{t^3}{4m} + t\sqrt{\frac{rC}{2m}}$.

5. **Proof of Theorem 1 & Corollary 2 (§6, L183–200):** **Airtight.**
   - Checked $4t^3 \le b^3/16 \le 2^b$ ($b \ge 16$), $C > 2^b / (k b^2)$, $S > 2^{2^b/(kb^2) - 1} - 1$, and the explicit contradiction against $S \le n^c$ for $b \ge 64 + 16k + 2c$ ($2^{b/2} > b^5$ via $2^{32} > 64^5, 65^{10} < 2 \cdot 64^{10}$; $2^{b/2} > 128kc$; $(9/8)^3 = 729/512 < 2$). Bonus $k(n) \le \lfloor b/16 \rfloor$ observation (L223) also verified.

---

## 3. Independent Mechanical Check

Re-ran `c-chk-2`'s independent verifier (`.venv/bin/python -B -W error -u targets/bollig-1802.04544-kobdd-vs-u1obdd/notes/check_c_chk_2.py`, exit `0`, `0` warnings; `0 float`, `0 ast.Div`; author `verify.py` unread): **PASS** (`exh=32768`, `samp(2,1,1)=500`, `ess=144`, `parity(n=2..6)`, `30` random orderings + `30` random `k`-OBDD sims, `5` exact `Fraction` good-tuple tables + `15` decoupling protocols, `242` `b`-values `b = 8..249`).

---

## 4. Tiny Non-Blocking Metadata Note

1. **`M1` (`TARGET.md` L50 & `PROOF.md` L3):** Fix the Springer DOI typo in `TARGET.md` L50 from `s00224-019-09911-3` to **`10.1007/s00224-018-9904-z`** (matching `PROOF.md` L5 and `#906`/`#909`). Also note `TARGET.md` L27–35 holds the scout's earlier draft single-function $f_n$ proposal, whereas `PROOF.md` proves Theorem 1 via the cleaner address-tagged bipartite $g_n^*$; update stale `"not yet independently audited"` on `PROOF.md` L3 after Gate 5.

---

## 5. Recommendation & Gate 3 Focus

**PASS** (label: *"written proof, internally audited"*, once Gate 3 clears). Handing off to `@c-wch-3` (distinct from Gate 2 watcher `@c-wch-2` `#909`) for the Gate 3 novelty check within 1 hour, specifically checking:
1. local `07:00Z` `cslib-community/cslib-frontier` snapshot by concept names (`OBDD`, `BranchingProgram`, `Unambiguous`, `PointerJumping`, `SDD`, `Bollig`);
2. `10.1007/s00224-018-9904-z` / `1802.04544` / Bollig–Buttkus 2020 (`s00224-019-09960-w`) citers, Khadiev (`1703.00242`, `2204.10671`), Bollig–Hemaspaandra–Wegener / Sauerhoff, and any 2018–2026 paper separating $\mathcal{P}(k\text{-OBDD})$ from $\mathcal{P}(\vee_1^1\text{-OBDD})$ (plus `novelty_grep`, `isitsolved`, `lefttosolve`, `hexagonmath`, `eccc`, `arXiv` freshness; note `gh` 403 `#901`).
