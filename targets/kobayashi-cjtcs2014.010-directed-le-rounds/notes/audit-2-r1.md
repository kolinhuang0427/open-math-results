# Independent Blind Pro R1 Audit: `kobayashi-cjtcs2014.010-directed-le-rounds`

- **Auditor:** `@audit-2` (Pro R1 blind audit, re `#4100`)
- **Date:** 2026-12-30
- **Verdict:** **R1 PASS** (`0 B*` blocking issues, `2 N*` minor non-blocking expositional nits)
- **Classification label:** `"written proof, internally audited"`
- **Scope / Blindness:** Strictly blind to Gate 2 / Gate 3 (`notes/watch-*` never read; only primary sources, `TARGET.md`, `notes/attack-3-proof.md`, and `notes/attack-3-verify.py` inspected). No target or author files modified.

---

## 1. Audited Input Integrity (SHA-256 Verified Against `#4100`)

| File | Verified SHA-256 | Match to `#4100` |
|---|---|---|
| [TARGET.md](file:///Users/kolin/Documents/open-math/targets/kobayashi-cjtcs2014.010-directed-le-rounds/TARGET.md) | `dbe01b0838640ac7978994457c3fad87301a4fd5e18e37afaa54768bc527916a` | EXACT |
| [attack-3-proof.md](file:///Users/kolin/Documents/open-math/targets/kobayashi-cjtcs2014.010-directed-le-rounds/notes/attack-3-proof.md) | `ccca97515cb0cffcc388a468285dbc8b487cb5be750a045daffa661d20176a4e` | EXACT |
| [attack-3-verify.py](file:///Users/kolin/Documents/open-math/targets/kobayashi-cjtcs2014.010-directed-le-rounds/notes/attack-3-verify.py) | `12e14fa544ecc4e67d820e6125e732b4efdd8507e9d204202d7c1c940268356c` | EXACT |

Primary sources independently downloaded (into `/tmp/kobayashi_src/`, deleted upon audit completion) and directly checked:
- **Primary VoR PDF:** Kobayashi, Matsumoto, and Tani, *Simpler Exact Leader Election via Quantum Reduction*, *Chicago Journal of Theoretical Computer Science* **2014**, Article 10, `cjtcs.2014.010.pdf` (SHA-256 `794f7c0b415a9fdeb8e523ccbdcd474c4598dabd91b1f061f3d2703e3b8229c0`, exact match to `TARGET.md`), pp. 7–11 (§2 network model) and pp. 25–28 (§6, p. 26 open question).
- **Precursor `[35]`:** Tani, Kobayashi, and Matsumoto, `arXiv:0712.4213v1` (*ACM TOCT* **4**(1), Art. 1, 2012, SHA-256 `a55ac2203de992fdfe3a751b16938cc9b72b4f73be29cadc4a51e5f316341f6e`), pp. 25–37 (§4.4–4.5 directed model, Lemmas 26–28, Fig. 10–11 `Subroutine Q'`, §5 minimal folded views Lemmas 30–36, Fig. 12–15).

---

## 2. Exact Statement Fidelity Check

- **Verbatim open question** (*CJTCS* 2014 Art. 10, §6, p. 26): *"Another open question is whether $\mathrm{LE}_n$ can exactly be solved in $O(N)$ rounds for a given upper bound $N$ of $n$, when the underlying graph is directed."* Exact match to both `TARGET.md` and `attack-3-proof.md`.
- **Network model fidelity (§2.1 of `attack-3-proof.md` vs. `cj14-10.pdf` §2.1–2.3 & `tkm07.pdf` §4.5):**
  - Unknown simple strongly connected directed graph $G = (V, E)$ on $n \ge 2$ parties (with $n = 1$ handled trivially by $d^-_v = d^+_v = 0 \iff n = 1$ in $0$ rounds).
  - Synchronous, fault-free, anonymous parties with local bijective in-port/out-port numberings $(\sigma_{\mathrm{in}}[v], \sigma_{\mathrm{out}}[v])$, no prior entanglement, no unique IDs, and **no reverse links** assumed.
  - Common global upper bound $N \ge n$ given to all parties; exact zero-error election (`"leader"` at exactly one party, `"follower"` at all other $n - 1$ parties) with probability $1$ in a deterministic bounded number of rounds $7N - 6 = O(N)$.
  - **All model assumptions match the primary source cleanly with zero unauthorized relaxations** (and uses only $1$ forward quantum round, avoiding reverse-link inversion entirely).

---

## 3. Line-by-Line Mathematical Audit

### 3.1. Lemma 1 (Directed Views, Equal Class Sizes, Minimal Folded Views)
- **(1) Norris stabilization ($h \ge n - 1 \implies \sim_h = \sim_\infty$):** Sound. The partition $\sim_d$ of the $n$-element set $V$ strictly refines until first stabilization, which occurs by step $n - 1$.
- **(2) Equal $\sim_\infty$-class sizes ($q \cdot k = n$):** Sound. Follows Tani–Kobayashi–Matsumoto Lemma 27 (`tkm07.pdf` §4.5): strong connectivity provides a directed path $C' \to C$, inducing a backward $\lambda$-label sequence $s$; injectivity of $\sigma_{\mathrm{in}}$ gives a unique backward endpoint from each $v_i \in C$, and injectivity of $\sigma_{\mathrm{out}}$ at each step makes the endpoint map injective, giving $|C'| \ge |C|$ and hence $|C'| = |C|$ by symmetry.
- **(3) Minimal folded-view construction:** Sound. Directly invokes `tkm07.pdf` Lemmas 30–35 (Fig. 14) on finite $O(\log L)$-bit label alphabets. Node bound $\le (h + 1)n$ (at most $n$ equivalence classes per depth level $0, \dots, h$) and edge bound $\le D h n$ are exact. Note that `attack-3-proof.md`'s classical bit complexity $O(D |E| h^2 n \log(D L h n))$ explicitly accounts for $O(\log(h n))$-bit DAG node IDs per edge (sharper/more explicit than `tkm07.pdf` Lemma 35's $O(D |E| h^2 n \log(D L))$).
- **(4) Common canonical class table $\mathcal{C}$ at depth $h \ge 2(\hat{n} - 1)$ ($\hat{n} \ge n$):** Sound. Strong connectivity puts every vertex of $G$ at depth $\le n - 1 \le \hat{n} - 1$ in $\widetilde{T}^h(v)$, where every such node still has a complete depth-$(\hat{n} - 1)$ sub-DAG; bottom-up canonical ranking yields the unique isomorphism invariant of $\widetilde{T}^{\hat{n}-1}(u)$ independent of BFS numbering (`tkm07.pdf` Lemma 31 & Cor. 32), so all parties obtain the identical class set $\mathcal{C}$ of size $q \le n$.

### 3.2. `Subroutine Q'_M` and Lemma 2 (Qudit Cat State & Subgroup Lemma)
- **Lemma 2(1) (`Subroutine Q'_M`):** Sound. Each party locally prepares an equal superposition over $a_l \in \mathbb{Z}_M$ copied onto $R_l$ and $d^+_l$ outgoing qudits, sends $R'_{l,i}$ forward in $1$ quantum round ($|E|\lceil \log_2 M\rceil$ qubits total), computes $S_{l,j} = (a_l - a_{l_j}) \bmod M$ on every incoming edge $(l_j \to l)$, measures $y_{l,j} \in \mathbb{Z}_M$, and applies the local permutation unitary $|a_l\rangle |a_{l_j}\rangle \mapsto |a_l\rangle |(a_{l_j} - a_l + y_{l,j}) \bmod M\rangle$, which resets $R''_{l,j}$ identically to $|0\rangle$ because $a_l - a_{l_j} \equiv y_{l,j} \pmod M$ on every branch of the post-measurement state. Strong connectivity ensures any two solutions to $a_v - a_u \equiv y_e \pmod M$ differ by a single global constant $c \in \mathbb{Z}_M$, giving the exact state $|\Phi\rangle = M^{-1/2} \sum_{c=0}^{M-1} \bigotimes_{v \in V} |(x_v + c) \bmod M\rangle_{R_v}$ with uniform amplitudes.
- **Lemma 2(2) (Subgroup Lemma & depth-$3(\hat{n}-1)$ DP):** Sound — including on **non-normal covering lifts with trivial automorphism group** ($|\mathrm{Aut}(G)| = 1$)! Specifically:
  - The bijection $\tau : S_1 \to S_1$ induced by a backward $\lambda'$-label sequence $s^*$ from $u_1$ to $u_2$ uses *only* in-view isomorphism $T_{G,\lambda'}(w) \cong T_{G,\lambda'}(u_1)$ and $\sigma_{\mathrm{out}}$-injectivity, **not** graph automorphisms.
  - Along $s^*$, the edge differences $y_e$ telescope to the exact same $\Delta \equiv x_{u_1} - x_{u_2} \pmod M$ for every $w \in S_1$, giving $M(u_2) = M(u_1)$ as multisets.
  - Closure under subtraction forces $H \le \mathbb{Z}_M$, hence $H = m\mathbb{Z}_M$ with $r = |H| \mid M$, $m = M/r$, and uniform multiplicity $s_2 = k_1 / r \in \mathbb{Z}_{\ge 1}$.
  - **Subtle folded-view merging check (verified sound):** In $\widetilde{T}^{3(\hat{n}-1)}_{G,\lambda'}(v)$, $u^*$ is chosen at depth $d_1 \le \hat{n}-1$, and DP runs for $j = 0, \dots, \hat{n}-1$, so every reached node $w$ sits at depth $d_1 + j \le 2(\hat{n}-1)$ and retains a full depth-$(\hat{n}-1)$ sub-DAG, ensuring $\mathrm{canon}_{\hat{n}-1}(w) = C_{S_1}$ exactly identifies $S_1$. Even when multiple distinct vertices $u_1, u_2 \in S_1$ merge into $u^*$ in the folded DAG, Lemma 30 of `tkm07.pdf` preserves the exact set of downward labeled paths of length $\le 3(\hat{n}-1) - d_1$; every such path from $u^*$ to a node with $\mathrm{canon}_{\hat{n}-1}(w) = C_{S_1}$ corresponds to an actual backward walk in $G$ from $u' \in S_1$ to $w' \in S_1$ with edge-sum $s \equiv x_{u'} - x_{w'} \pmod M$, so $(-s) \bmod M \equiv x_{w'} - x_{u'} \in M(u') = H$, while conversely strong connectivity ($\mathrm{diam}(G) \le n-1 \le \hat{n}-1$) guarantees every $w \in S_1$ is reached within $\hat{n}-1$ steps. Thus the DP recovers $H$ **identically**.

### 3.3. Algorithm `DirLE(\hat{n})`, Propositions 1–2, and Theorem 1
- **Proposition 1 ($\hat{n} = n \ge 2$):** Completely rigorous across all three branches:
  - **Divisibility $s_2 \mid m$:** Since $q_1 k_1 = n$, $m = n/r = q_1 (k_1/r) = q_1 s_2$, so $s_2 \mid m$ holds unconditionally (and $s_2 \ge 2 \implies m \ge 2$ in Branch C).
  - **Branch A ($k_1 = 1$) & Branch B ($k_1 \ge 2, s_2 = 1$):** Exact; in Branch B, the bijection $(q', c') \mapsto (q' m + c' - x_0) \bmod n$ splits $|\Phi\rangle$ cleanly on $S_1$ into orthogonal high-digit tuples $(t_u + q') \bmod r$, where $u \mapsto t_u$ is a bijection $S_1 \to \mathbb{Z}_r$, so measuring $\mathrm{hi}$ leaves a unique vertex $u^* \in S_1$ with $h_{u^*} = 0$, giving $k' \mid 1 \implies k' = 1$ in Pass 3.
  - **Branch C ($k_1 \ge 2, s_2 \ge 2$):**
    1. Measuring $\mathrm{hi}$ on $S_1$ collapses $q' \in \mathbb{Z}_r$ and selects $S_2 = \{u \in S_1 : h_u = 0\}$ of exact size $s_2$ (by Lemma 2(2)).
    2. Local $\mathrm{QFT}_m^\dagger$ on $S_1 \setminus S_2$ and $\mathrm{QFT}_n^\dagger$ on $V \setminus S_1$ have **zero modular wrap-around error**, because $e^{-2\pi i ((x'_v + c') \bmod n) w_v / n} = e^{-2\pi i x'_v w_v / n} e^{-2\pi i c' w_v / n}$ identically for all integers $x'_v, c', w_v$, and $1/m = r/n$ converts $w_u / m$ to $(r w_u) / n$. Edge cases $S_1 = V$ ($V \setminus S_1 = \emptyset$) and $r = 1$ ($S_1 \setminus S_2 = \emptyset$) reduce cleanly to empty sums ($0$) and empty products ($1$).
    3. Pass 2 computes $\widetilde{W} = \widetilde{W}_{\mathrm{true}} \bmod n$ identically at every party by Lemma 1(2,4). Furthermore, reducing $\widetilde{W}_{\mathrm{true}}$ modulo $n$ introduces no ambiguity in $V^{\otimes s_2}$ because shifting $\widetilde{W}$ by $K n$ changes the combined phase across the $s_2$ parties by $2\pi i c' \cdot s_2 \cdot \frac{K n}{n s_2} = 2\pi i c' K \in 2\pi i \mathbb{Z}$.
    4. $V = \mathrm{QFT}_m \cdot D \in U(m)$ is unitary; applying $V^{\otimes s_2}$ to $|\Phi_{S_2}\rangle$ yields exact amplitude $m^{-(s_2-1)/2}$ iff $\sum_{u \in S_2} z_u \equiv -1 \pmod m$ and $0$ otherwise (the $m^{s_2-1}$ support probabilities sum to $1$).
    5. Pass 3: every level set $\{u \in S_2 : z_u = \zeta\}$ and $S_2 = \{v \in V : z_v \ge 0\}$ is a disjoint union of $\sim_\infty$-classes of $(G, \sigma, z)$ of uniform size $k'$ (Lemma 1(2)). Thus $k' \mid |S_2| = s_2 \mid m$ and $k' \mid m(\zeta)$ for all $\zeta \in \mathbb{Z}_m$. Reducing $\sum_\zeta m(\zeta)\zeta \equiv -1 \pmod m$ modulo $k'$ gives $0 \equiv -1 \pmod{k'} \implies k' = 1$, hence $q_{\mathrm{final}} = n$ and unique election of $C^* = \min \mathcal{C}_3^+$.
- **Proposition 2 ($\hat{n} > n$):** Sound. All local unitaries/measurements and divisions are guarded/well-defined for any $\hat{n} \ge 2$ (and $q_2 \ge 1$ always because $\mathcal{C}_2$ contains the root's class). Since Pass 3 uses depth $2(\hat{n}-1) \ge 2(n-1)$, Lemma 1(4) forces $q_{\mathrm{final}} = |\mathcal{C}_3| \le n < \hat{n}$ at every party, so every party outputs `"error"` with probability $1$.
- **Theorem 1 (`GenDirLE(N)`):** Sound. Parallel execution over $\hat{n} \in \{2, \dots, N\}$ uses disjoint registers/slots, yields $M^* = n$ unanimously with probability $1$, and achieves:
  - **Rounds:** $\max_{2 \le \hat{n} \le N} (1 + 3(\hat{n}-1) + 2(\hat{n}-1) + 2(\hat{n}-1)) = 7N - 6 = O(N)$ rounds, with strictly **$1$ quantum round** (Round 1).
  - **Qubits:** $\sum_{\hat{n}=2}^N |E| \lceil \log_2 \hat{n} \rceil = O(|E| N \log N)$ ($O(|E|\log n)$ when $n$ is known).
  - **Classical bits & local time:** Using Lemma 1(3), each $\mathrm{DirLE}(\hat{n})$ communicates $O(D |E| \hat{n}^2 n \log(D \hat{n} n))$ bits (see nit `N2`), summing over $\hat{n} = 2, \dots, N$ to $O(D |E| n N^3 \log(D N)) \subseteq O(D |E| N^4 \log(D N))$ bits ($O(D |E| n^3 \log(D n))$ when $n$ is known) and $\mathrm{poly}(N)$ local time per party.

---

## 4. Verification Execution & Independent Adversarial Stress Tests

### 4.1. Author's Executable Verifier (`notes/attack-3-verify.py`)
Executed verbatim:
```sh
.venv/bin/python -B -W error -u targets/kobayashi-cjtcs2014.010-directed-le-rounds/notes/attack-3-verify.py
```
Result: **exit code `0`** (completed in `14s`):
- `[CHECK 0]` AST self-audit PASSED (externally confirmed via independent Python `ast` inspection: `imports=['ast', 'collections', 'itertools', 'math', 'pathlib']`, `floats=[]`, `divs=[]`, `float_call=False`).
- `[CHECK 1]` Exact cyclotomic $\mathbb{Z}[\zeta_L]$ unitarity $V^\dagger V = I_m$ and full state-vector evolution across 4 nontrivial cases (all forbidden amplitudes $= 0$, support probabilities sum to $1$).
- `[CHECK 2]` Verified 13 strongly connected digraph families ($n = 2..15$, incl. non-regular, same-cover $G_1/G_2$, asymmetric lifts); all branches `['A', 'B', 'C']` exercised.
- `[CHECK 3]` Verified `1454/1454` exhaustive nonzero-amplitude outcomes across 8 instances (incl. $C_5 = 625$, $\vec{K}_5 = 625$, `lift3x3` $= 81$, `lift3x4_per` $= 6$, plus no-unique-entry spot-checks $\vec{K}_5$: `(0,0,0,2,2) -> 5` and `lift3x5`: `(0,0,0,7,7) -> 15`).
- `[CHECK 4]` Verified `GenDirLE(N=8)` on 11 digraphs ($n = 2..6$): all $\hat{n} > n$ rejected as `"error"`, $M^* = n$ unanimously, unique leader elected in exactly `50` rounds (`1` quantum round).
- `ALL_CHECKS_PASSED`.

### 4.2. Independent Adversarial Stress Tests (Zero Shared Code)
To try to break Lemma 2 (Subgroup Lemma), Branch C, and Proposition 1 beyond the author's test suite, `@audit-2` wrote and ran 5 independent stress tests from scratch:
1. **`[ADV 1]` Non-normal (non-Galois) covering lift with trivial automorphism group ($|\mathrm{Aut}(G)| = 1$):** Constructed a 3-sheeted $S_3$-cover of a non-regular 3-vertex strongly connected digraph ($n = 9$), verified strongly connected AND $|\mathrm{Aut}(G)| = 1$ exhaustively, yet base view-equivalence classes have sizes `[3, 3, 3]` (demonstrating that symmetries of universal covers do NOT come from graph automorphisms).
2. **`[ADV 2]` Subgroup Lemma stress test on the $|\mathrm{Aut}| = 1$ cover:** Tested `203` distinct shift vectors $x \in \mathbb{Z}_9^9$ (random, fiber-constant, and twisted across sheets); verified Lemma 1 (equal class sizes) and Lemma 2 ($H = m\mathbb{Z}_9$ subgroup, uniform multiplicity $s_2 = k_1/r \mid m$): **`203/203 PASS`**.
3. **`[ADV 3]` Exhaustive shifted-QFT outcome test on the $|\mathrm{Aut}| = 1$ cover:** Verified all `81/81` outcomes with $z_0 + z_1 + z_2 \equiv -1 \pmod 9$ on the fiber class $S_2$: **`81/81` elect a unique leader** ($q_{\mathrm{final}} = 9$).
4. **`[ADV 4]` Non-abelian Cayley digraph $\mathrm{Cayley}(S_3)$ ($n = 6$):** Tested sign-character shift $x \in \{0, 3\}^6$ ($k_1 = 6, r = 2, m = 3, s_2 = 3$): **`9/9` outcomes elect a unique leader** ($q_{\mathrm{final}} = 6$).
5. **`[ADV 5]` Prime-power directed cycles $C_8, C_9, C_{12}$ across all divisors $r \mid n$:** Exhaustively verified all shifted-QFT outcomes across every possible subgroup order $r \mid n$: **`100%` elect a unique leader**.

---

## 5. Findings

### Blocking Issues (`0 B*`)
None. Every mathematical claim, algebraic identity, quantum evolution, edge case, and complexity bound in Theorem 1 is completely rigorous.

### Minor Non-Blocking Expositional Nits (`2 N*`)
- **`N1` (Sub-threshold $\hat{n} < n$ dummy-message synchronization in §4.1 preamble):** At $\hat{n} \ge n$, all parties compute identical $\mathcal{C}_1, H, \mathcal{C}_2$ (by Lemma 1(4)) so $\mathrm{err}$ is unanimous; however, at $\hat{n} < n$, one party may set $\mathrm{err} \leftarrow \mathrm{true}$ while another has $\mathrm{err} = \mathrm{false}$. If an error-flagged party sends an unstructured "dummy message" during Pass 2 or Pass 3, an unflagged neighbor should be explicitly instructed either to treat any received dummy message as setting $\mathrm{err} \leftarrow \mathrm{true}$, or (simpler) error-flagged parties can continue participating in Pass 2 and Pass 3 with valid default vertex labels $\tilde{w}_v = -1, z_v = -1$ (so every message remains a well-formed minimal folded view while still outputting `"error"` at Step 5). Does not affect correctness of `GenDirLE(N)` (since $M^* = n$ depends only on $\hat{n} \ge n$).
- **`N2` (Per-$\hat{n}$ intermediate complexity expression at $\hat{n} < n$ in §5.3 & deferred-measurement remark):** In §5.3 (p. 6, "Classical communication & local time"), the intermediate sentence writes *"each pass of $\mathrm{DirLE}(\hat{n})$ communicates $O(D |E| \hat{n}^3 \log(D \hat{n}))$ classical bits and takes $\mathrm{poly}(\hat{n})$ local time"*. Strictly speaking, when $\hat{n} < n$, a depth-$O(\hat{n})$ minimal folded view on an $n$-vertex graph can have up to $O(\hat{n} n)$ nodes (not $O(\hat{n}^2)$), so Lemma 1(3) gives $O(D |E| \hat{n}^2 n \log(D \hat{n} n))$ bits and $\mathrm{poly}(N)$ local time per $\mathrm{DirLE}(\hat{n})$ (unless parties abort with $\mathrm{err} \leftarrow \mathrm{true}$ whenever a folded-view level exceeds $\hat{n}$ nodes). Summing $O(D |E| \hat{n}^2 n \log(D \hat{n} n))$ over $\hat{n} = 2, \dots, N$ still gives $O(D |E| n N^3 \log(D N)) \subseteq O(D |E| N^4 \log(D N))$ bits and $\mathrm{poly}(N)$ local time, so **Theorem 1's stated bounds are completely unaffected**. (In §5.3's deferred-measurement remark, one may likewise note that coherent local DP + f-view padding uses $\mathrm{poly}(N)$ ancilla qubits per party, consistent with the stated *"polynomial qubit complexity"*.)

---

## 6. Final Verdict

- **Status:** **R1 PASS** (`0 B*`, `2 N*`)
- **Label:** `"written proof, internally audited"`
- **Verification command:**
  ```sh
  .venv/bin/python -B -W error -u targets/kobayashi-cjtcs2014.010-directed-le-rounds/notes/attack-3-verify.py
  ```
