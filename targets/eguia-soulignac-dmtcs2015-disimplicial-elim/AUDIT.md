# Blind Adversarial Audit: `eguia-soulignac-dmtcs2015-disimplicial-elim`

**Verdict:** `PASS` (`blockers=0`, `nits=3`)

**Audited files:** [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py)

---

## 1. Primary-Source Alignment & Openness Check

- **Compiled VoR PDF verified directly:** Downloaded `https://dmtcs.episciences.org/2131/pdf` (18 pp., Martiniano Eguía and Francisco J. Soulignac, *"Disimplicial arcs, transitive vertices, and disimplicial eliminations"*, *DMTCS* **17:2**, 2015, pp. 101–118; received 27 Jul 2014, revised 13 May 2015, accepted 1 Sep 2015; `doi:10.46298/dmtcs.2131`, `arXiv:1403.1628v1`).
- **SHA-256 & copyright check:** Compiled VoR PDF SHA-256 is `c952377e545c53c2b05af3d59a3d310c3ca65abaeab5464db98890115195f649`, matching [TARGET.md](TARGET.md) L20. Page 1 footer reads `1365–8050 © 2015 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`, matching [TARGET.md](TARGET.md) L21.
- **Verbatim §6 p. 116 open problem check:** Visually verified PDF p. 16 (journal p. 116) character-for-character against [TARGET.md](TARGET.md) L25 and [PROOF.md](PROOF.md) L6, including the printed typo $G \setminus V(S)$ for $D \setminus V(S)$ and the Figure 3 observation.
- **VoR definitions check (pp. 102, 104–105, 108, 116):**
  - *Digraph (§2, p. 104):* Finite $D = (V(D), E(D))$ with $E(D) \subseteq V(D) \times V(D)$; loops and antiparallel arcs allowed in general; simple = loop-free; oriented = no antiparallel arcs. Matches [TARGET.md](TARGET.md) L27 and [PROOF.md](PROOF.md) L9.
  - *Diclique & disimplicial arc (§2, p. 105):* $v \to w \in E(D)$ is disimplicial iff $N^-_D(w) \to N^+_D(v)$ is a diclique of $D$, i.e., $x \to y \in E(D)$ for every $x \in N^-_D(w)$ and $y \in N^+_D(v)$. Matches [TARGET.md](TARGET.md) L28 and [PROOF.md](PROOF.md) L11.
  - *Disimplicial elimination & perfection (§1, p. 102; §4.1, p. 108; §6, p. 116):* Each step $v_i \to w_i$ is disimplicial in $D \setminus \{v_1, w_1, \dots, v_{i-1}, w_{i-1}\}$ and removes both endpoints; $D$ is `PDED` iff $D \setminus V(S)$ has no arcs (isolated vertices allowed). Matches [TARGET.md](TARGET.md) L29 and [PROOF.md](PROOF.md) L12.
- **Independent openness check (`oa_cr=0`):** arXiv API query `all:disimplicial` via `tools/arxiv_fetch.py` returns only `1403.1628v1`; web search over 2015–2026 surfaces no subsequent publication resolving `PDED` recognition.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Membership in $\mathrm{NP}$ (Section 1, L21–22)
- Every valid elimination sequence has length $k \le |V(D)|$ (each step deletes two distinct vertices, or one vertex on a loop $v_i = w_i$).
- Per-step verification of $(v_i, w_i) \in E(D[V_{i-1}])$ and $N^-_{D[V_{i-1}]}(w_i) \times N^+_{D[V_{i-1}]}(v_i) \subseteq E(D)$ runs in $O(|V(D)|^2)$ time; final edgeless check of $D[V_k]$ runs in $O(|V(D)|^2)$ time; total deterministic time $O(|V(D)|^3)$. Airtight.

### 2.2 Reduction & Structural Properties (Section 2, L24–57)
- **Step 2.1 (Pure-literal preprocessing, L27–33):** Preserves satisfiability in polynomial time. Empty clauses are never deleted by pure-literal removal, so any formula containing an empty clause hits the UNSAT branch and maps to $(x_1) \wedge (\neg x_1)$ ($n = 1, m = 2$). Remaining reduced instances satisfy $n \ge 1$, $m \ge 1$, every clause has length $1$–$3$ (padded to length $3$ by repeating its last literal), and every literal $+i, -i$ ($1 \le i \le n$) occurs at least once.
- **Step 2.2 (Construction of $D(\phi)$, L35–57):**
  - Vertex count: $|H| + |L| + |D_{\mathrm{var}}| = n + 2n + n = 4n$; per clause $|C_j^{\mathrm{v}}| + |G_j| + |W_j| + |Q_j| + |S_j| + |\{b_j\}| = 3 + 3 + 3 + 7 + 4 + 1 = 21$; total $|V(D)| = 4n + 21m$. Exact.
  - Arc count: the 9 arc families act on pairwise disjoint ordered pairs of vertex classes, with counts $2n + 2n + 3m + 3m + 6m + 3m + 63m + 16m + nm = 4n + (94 + n)m$. Even with duplicate literals or tautological clauses, the $3m$ arcs $\ell_{j,k} \to c_{j,k}$ have distinct targets $c_{j,k}$, so exact equality $|E(D)| = 4n + (94 + n)m$ holds on every reduced instance.
  - Simple, loop-free, oriented: ordering $(H, W, B, G, L, D_{\mathrm{var}}, C, Q, S)$ makes every cross-class arc strictly forward (all 9 cross-class directions $H \to L$, $L \to D_{\mathrm{var}}$, $L \to C$, $G \to C \cup Q$, $W \to C \cup B \cup Q \cup S$, $B \to D_{\mathrm{var}} \cup S$, $C \to Q$ are strictly forward), and the only intra-class arcs are directed $3$-cycles $c_{j,0} \to c_{j,1} \to c_{j,2} \to c_{j,0}$ inside $C$. Hence zero loops and zero antiparallel arcs. Moreover, for $n \ge 1, m \ge 1$, every $D(\phi)$ is weakly connected and satisfies $|E| > |V|$.

### 2.3 Completeness (Section 3, L61–74)
Every step's diclique condition $N^-_{\mathrm{cur}}(v) \times N^+_{\mathrm{cur}}(u) \subseteq E(D)$ was verified directly:
1. **Phase 1:** For each $i$, $N^-_{\mathrm{cur}}(\ell) = \{h_i\}$ (singleton) and $N^+_{\mathrm{cur}}(h_i) = \{t_i, f_i\}$, so $h_i \to \ell$ is disimplicial. Deletes $H \cup T_\alpha$.
2. **Phase 2:** For each $j$, pick $k_j \in \{0, 1, 2\}$ with $\ell_{j,k_j} \in T_\alpha$ (already deleted).
   - $g_{j,k_j} \to c_{j,k_j}$: $N^-_{\mathrm{cur}}(c_{j,k_j}) = \{c_{j,k_j-1}, g_{j,k_j}, w_{j,k_j}\}$ (no other literal points to $c_{j,k_j}$) and $N^+_{\mathrm{cur}}(g_{j,k_j}) = \{c_{j,k_j}\} \cup Q_j$; all three in-neighbors dominate $\{c_{j,k_j}\} \cup Q_j$. Valid.
   - $w_{j,k_j} \to b_j$: $c_{j,k_j}$ is dead, so $N^-_{\mathrm{cur}}(b_j) = W_j$ and $N^+_{\mathrm{cur}}(w_{j,k_j}) = \{b_j\} \cup Q_j \cup S_j$; all of $W_j$ dominates $\{b_j\} \cup Q_j \cup S_j$. Valid.
3. **Phase 3:** $H \cup T_\alpha \cup B$ is dead, so for each $i$, the unique surviving $\ell_i \in F_\alpha \cap \{t_i, f_i\}$ satisfies $N^-_{\mathrm{cur}}(d_i) = \{\ell_i\}$ (singleton), making $\ell_i \to d_i$ disimplicial. Deletes $F_\alpha \cup D_{\mathrm{var}}$.
4. **Phase 4:** Clauses are now pairwise disconnected with $c_{j,k_j}, g_{j,k_j}, w_{j,k_j}$ deleted.
   - $g_{j,k_1} \to c_{j,k_1}$ ($k_1 = k_j + 1 \bmod 3$): $c_{j,k_j}$ and $L$ are dead, so $N^-_{\mathrm{cur}}(c_{j,k_1}) = \{g_{j,k_1}, w_{j,k_1}\}$ dominates $N^+_{\mathrm{cur}}(g_{j,k_1}) = \{c_{j,k_1}\} \cup Q_j$. Valid.
   - $g_{j,k_2} \to c_{j,k_2}$ ($k_2 = k_j + 2 \bmod 3$): $c_{j,k_1}$ and $L$ are dead, so $N^-_{\mathrm{cur}}(c_{j,k_2}) = \{g_{j,k_2}, w_{j,k_2}\}$ dominates $N^+_{\mathrm{cur}}(g_{j,k_2}) = \{c_{j,k_2}\} \cup Q_j$. Valid.
   - $w_{j,k_1} \to s_{j,0}$ then $w_{j,k_2} \to q_{j,0}$: remaining arcs form the complete diclique $\{w_{j,k_1}, w_{j,k_2}\} \to (Q_j \cup S_j)$, so both steps are disimplicial and leave only isolated vertices in $Q \cup S$.
- Confirmed no step requires $\ell_{j,0}, \ell_{j,1}, \ell_{j,2}$ or $i_{j,0}, i_{j,1}, i_{j,2}$ to be distinct (works identically on duplicate literals and tautological clauses). Airtight.

### 2.4 Soundness (Section 4, L78–132)
Every lemma, quantifier, induction step, and case was checked adversarially:
- **Lemma 1(a)–(c) (L81–89):**
  - (a) All arcs incident to $g_{j,k}$ are $g_{j,k} \to c_{j,k}$ and $g_{j,k} \to q_{j,r}$; while $c_{j,k}$ is alive, $c_{j,k} \in N^-_{s-1}(q_{j,r}) \cap N^+_{s-1}(g_{j,k})$ and $c_{j,k} \not\to c_{j,k}$ (loop-free), so $g_{j,k} \to q_{j,r}$ cannot fire. Exact.
  - (b) $s_{j,r}$ has out-degree $0$ and $N^-_D(s_{j,r}) = \{b_j\} \cup W_j$; while $b_j \in V_s$, only $w_{j,k} \to s_{j,r}$ can delete vertices of $S_j$, at most $|W_j| = 3$ times, leaving $|V_s \cap S_j| \ge 4 - 3 = 1$. Exact.
  - (c) $q_{j,r}$ has out-degree $0$ and $N^-_D(q_{j,r}) = C_j^{\mathrm{v}} \cup G_j \cup W_j$ (size $9$); while $c_{j,k} \in V_s$, none of $c_{j,k}, g_{j,k}, w_{j,k}$ can fire into $q_{j,r}$ (for $g_{j,k}, w_{j,k}$, $c_{j,k}$ gives the loop-free obstruction $c_{j,k} \not\to c_{j,k}$), so at most $6$ vertices of $Q_j$ can be deleted, leaving $|V_s \cap Q_j| \ge 7 - 6 = 1$. Exact.
- **Lemma 2(a)–(d) (L91–101):**
  - (a) $d_i, \ell_{j,k}, c_{j,k} \in V_s \implies g_{j,k} \in V_s$ by Lemma 1(a); $(g_{j,k}, d_i) \in N^-_s(c_{j,k}) \times N^+_s(\ell_{j,k})$ is a non-arc. Exact.
  - (b) While $d_i \in V_s$, no step $s' \le s$ can execute $t_i \to d_i$, $f_i \to d_i$, $b_j \to d_i$, or (by (a)) $\ell \to c_{j,k}$. Only $h_i \to t_i$ and $h_i \to f_i$ remain, and both delete $h_i$, so at most one fires; $|V_s \cap \{t_i, f_i\}| \ge 1$. Exact.
  - (c) $b_j, d_i \in V_s \implies \exists s_{j,r} \in V_s \cap S_j$ (Lemma 1(b)) and $\exists \ell' \in V_s \cap \{t_i, f_i\}$ (Lemma 2(b)); $(\ell', s_{j,r}) \in N^-_s(d_i) \times N^+_s(b_j)$ is a non-arc. Exact.
  - (d) $b_j, c_{j,k} \in V_{s-1}$ gives non-arc $(b_j, c_{j,k}) \in N^-_{s-1}(d_i) \times N^+_{s-1}(\ell)$. Exact.
- **Assignment extraction $\alpha$ (L103–107):** Since $t_i \to d_i \in E(D)$ cannot survive in $D[V_K]$, $s(i)$ is well-defined; Lemma 2(a) and 2(c) exhaustively rule out all incident arcs to $\{t_i, f_i, d_i\}$ except $\{h_i \to t_i, h_i \to f_i, t_i \to d_i, f_i \to d_i\}$, so $\alpha(i)$ is uniquely defined.
- **Claim induction for a falsified clause $C_j$ (L109–118):** $t(j)$ is well-defined since $c_{j,0} \to c_{j,1} \in E(D[U_j])$. All 5 arc families incident to $\{\ell_k, d_{i_k}\}$ are exhausted at each $1 \le s' \le t(j) - 1$:
  - $h_{i_k} \to \ell_k$: forces $s' = s(i_k)$ (any $e_{s(i_k)}$ kills $h_{i_k}$ or $d_{i_k}$), contradicting $\ell_k$ being $\alpha$-FALSE.
  - $\overline{\ell_k} \to d_{i_k}$: $s' = s(i_k)$ makes $\ell_k$ $\alpha$-TRUE; $s' > s(i_k)$ forces $e_{s(i_k)} = (h_{i_k} \to \overline{\ell_k})$, so $\overline{\ell_k} \notin V_{s'-1}$, impossible.
  - $\ell_k \to d_{i_k}$: blocked by Lemma 2(d) using $b_j, c_{j,k} \in V_{s'-1}$.
  - $\ell_k \to c_{j',k'}$: blocked by Lemma 2(a) using $d_{i_k} \in V_{s'-1}$.
  - $b_{j'} \to d_{i_k}$: blocked by Lemma 2(c).
- **11-arc lock at $s = t(j) - 1$ (L120–132):** Verified that items 1–11 partition every arc of $D$ having at least one endpoint in $U_j = C_j^{\mathrm{v}} \cup G_j \cup W_j \cup \{b_j\}$ (all incoming arcs to $U_j$ are $\ell_k \to c_{j,k}$; internal arcs are $c_{j,k-1} \to c_{j,k}$, $g_{j,k} \to c_{j,k}$, $w_{j,k} \to c_{j,k}$, $w_{j,k} \to b_j$; outgoing arcs from $U_j$ are $c_{j,k}/g_{j,k}/w_{j,k} \to q_{j,r'}$, $w_{j,k}/b_j \to s_{j,r''}$, $b_j \to d_i$). Every witness pair $(x, y) \in N^-_s(v) \times N^+_s(u)$ lies in $V_s$ (using $U_j \cup \{\ell_0, \ell_1, \ell_2, d_{i_0}, d_{i_1}, d_{i_2}\} \subseteq V_s$ and Lemma 1(c) for $q_{j,r} \in V_s$) and is a genuine non-arc of $D$. None of items 1–11 assumes $\ell_0, \ell_1, \ell_2$ or $i_0, i_1, i_2$ are distinct. Airtight.

---

## 3. Verifier, Determinism & Hygiene Audit

- **Script metadata & AST purity ([verify.py](verify.py)):**
  - SHA-256: `d9fce94d0bfc74fe1288bdff4a04925ebf283cda35335d61516d554cf7498935` (`sha8=d9fce94d`), `548` lines, `5593` AST nodes — exact match with [TARGET.md](TARGET.md) L48 and [PROOF.md](PROOF.md) L138.
  - Imports: `['ast', 'signal', 'sys']` only. Zero `ImportFrom`, zero `random`, zero `float`/`complex`, zero `/`/`//`/`**`/`pow`/`eval`/`exec`/`input`/`compile`/`__import__`/`sys.argv`. `signal.alarm(30)` enforced.
- **Execution & determinism:**
  - Command: `.venv/bin/python -u -B -W error targets/eguia-soulignac-dmtcs2015-disimplicial-elim/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`.
  - Exit codes: `RC=[0, 0]`, empty stderr, byte-identical stdout (`DET=True`):
    `PASS eguia-soulignac-dmtcs2015-disimplicial-elim lines=548 ast=5593 exact=6/6(1var_UNSAT=471_states) sat=16/16 unsat=13/13 walks=1000 neg_ctrl=3/3`
- **Independent probe checks:**
  - Verified exact equality $|E(D(\phi))| = 4n + (94 + n)m$, loop-freeness, orientedness, and weak connectivity across 5 normal, duplicate-literal, and tautological formulas, plus 4-phase SAT witnesses on tautological and duplicate-literal clauses with 1, 2, or 3 true literals per clause.
  - Independently ran a pure-set VoR exhaustive DFS (and `verify.py`'s bitmask `exhaustive_pded`) on `1var_UNSAT` at the **full proof parameters `nq=7, ns=4`** (`|V| = 46`): both confirm `False` (not `PDED`) across exactly `16,051` reachable states (`0.69`s bitmask). Also confirmed all `3/3` negative controls (`NC1`, `NC2`, `NC3`) remain `PDED` (`True`, `0.00`s each) at `nq=7, ns=4`.
- **Hygiene & leak scan:**
  - [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) have zero local URI links, zero local user paths, zero stray mention tokens, zero raw LaTeX cross-reference commands, balanced display and inline math delimiters (`TARGET.md`: 0 display / 74 inline; `PROOF.md`: 2 display / 1116 inline), and `NO_PYCACHE=OK`.

---

## 4. Blockers & Non-Blocking Nits

### Blockers (`0`)
None.

### Minor Non-Blocking Nits (`3`)
1. **Sink counts in `verify.py` Sections 0, 1, and 4 (`nq=2, ns=1` vs. proof's `nq=7, ns=4`):** [verify.py](verify.py) L377, L403, L496, L501, and L506 pass `nq=2, ns=1` for the bitmask cross-check, the `6/6` exact DFS cases (`1var_UNSAT=471` states), and the `3/3` negative controls, while Sections 2 and 3 use the exact proof parameters `nq=7, ns=4`. [PROOF.md](PROOF.md) L138 does not mention that the `471`-state exact check uses reduced sink counts. Non-blocking because the general proof is independent of finite checks, Sections 2–3 test `nq=7, ns=4`, and our independent check confirms `1var_UNSAT` (`False`, `16,051` states, `0.69`s) and all `3/3` negative controls (`True`, `0.00`s each) hold verbatim at `nq=7, ns=4`.
2. **Inequality `<=` vs. exact equality `=` for $|E(D(\phi))|$:** [TARGET.md](TARGET.md) L38 states $|E(D(\phi))| \le 4n + (94 + n)m$ and [verify.py](verify.py) L169 asserts `<=`, whereas [PROOF.md](PROOF.md) L56 establishes exact equality $|E(D)| = 4n + (94 + n)m$ for every reduced instance. Both statements are valid; exact equality is tighter.
3. **Empty digraph $K_0 = (\emptyset, \emptyset)$ in vacuous SAT base case:** [PROOF.md](PROOF.md) L31 outputs $K_0 = (\emptyset, \emptyset)$ when pure-literal preprocessing deletes all clauses. While valid under §2 p. 104 (finite $V(D)$), outputting a nonempty edgeless digraph $K_1 = (\{v\}, \emptyset)$ would also accommodate conventions requiring $V(D) \neq \emptyset$.
