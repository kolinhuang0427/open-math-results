# Blind R1 Independent Audit: `cao-1403.1515-interval-editing-fpt`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **`R1 FAIL`** (**2 blocking defects `B1`–`B2`**, both with explicit mechanically verified counterexamples, plus **4 non-blocking technical slips/nits `N1`–`N4`**; all 4 core theorems — Theorem 1A, Lemma 1B', Theorem 2', Theorem 3A + Corollary 3A' — and the core $\pi_L/\pi_R$ splicing / $W$-branching engine of Theorem 3B are **structurally sound**, so `B1`–`B2` and `N1`–`N4` are cleanly repairable for R2!)
- **Verification Label (pending R2):** `written proof, internally audited`

---

## 1. Audited Artifacts & SHA-256 Receipts

| Artifact | Path | SHA-256 |
|---|---|---|
| Target spec | `targets/cao-1403.1515-interval-editing-fpt/TARGET.md` | `a786c257addbe9fd3f9178384d14383fe6ea76a64ec77f388998991f9e29bbfe` |
| Proof | `targets/cao-1403.1515-interval-editing-fpt/notes/attack-1-proof.md` | `2434ebe1fb4f6de85e3f04fc5b2da105845cab2c9f6ce1f273b6733b24f03aa0` |
| Verifier | `targets/cao-1403.1515-interval-editing-fpt/notes/attack-1-verify.py` | `f44eb6358d99904ef3c85dbf7324454f7aeec2e5f2ac9645d41fafcb99371dfb` |
| Primary source archive | `arXiv:1403.1515v2` (`1403.1515v2.tar.gz`) | `d8ab3a6fdee1ae39f2eb3f0f7f5ee6edae8a019a165c811e11d3183974a458b2` |
| Primary `arxiv.tex` | `1403.1515v2/arxiv.tex` (L277–283, L296–299) | `b1fe2c11d14a277911d707624107cecb44244a152ad27541afcc141bcf756b93` |
| Primary `5.decomp.tex` | `1403.1515v2/5.decomp.tex` (L966–1020) | `9254a14733cbacc14e66cfb7ff9fee97494ee7647eb576195e94a087565fbbca` |
| Primary `6.caws.tex` | `1403.1515v2/6.caws.tex` (L125–350) | `283857cd3522dc412dfc5cd49cb44327ea0382b6ede666e27529f6919c5f8a0f` |

Blindness honored: no `audit-3-*`, `watch-*`, or other non-assigned notes were read.

---

## 2. Primary-Source Statement Fidelity

Checked verbatim against `1403.1515v2/arxiv.tex` L277–283 (and concluding barriers L296–299):
- Exact problem: general unweighted undirected simple-graph **`Interval Editing`** (parameterized by total number of edge deletions + edge additions $k$, deciding $\mathrm{opt}(G) \le k$ and constructing a witnessing edit set $F \subseteq \binom{V}{2}$ with $|F| \le k$).
- Exact statement match; no conflation with `Interval Edge Deletion`, `Interval Completion`, `Interval Vertex Deletion`, or `Unit Interval Editing`.

---

## 3. Blocking Defects (`B1`–`B2`)

### `B1` — False Statement in Fact 2.1(3) & Unhandled 7-Vertex Obstruction (`rising sun`) in Step 2.3

- **Location:** `notes/attack-1-proof.md`, Section 2 Fact 2.1(3) (line 75), Section 7 Step 2.3 (line 343), and Runtime (line 367).
- **Exact claim:**
  - Fact 2.1(3): *"When $Q$ is chordal and $Q - SI(Q)$ is a single clique (star clique tree), $Q$ contains no large caw $\dagger_d, \ddagger_d$ ($d \ge 3$) since every large caw has non-adjacent non-simplicial vertices $b_1, b_d$; **thus if $Q$ is not an interval graph, $Q$ contains an induced net or sun (in $\mathcal{F}_{LI}$, size $6$)**, found in polynomial time."*
  - Step 2.3: *"If $Q$ is chordal and $Q - SI(Q)$ is a single clique while $Q$ is not an interval graph, **find an induced net or sun $H$ in $Q$ (Fact 2.1(3), $6$ modules)**, pick representatives $H_0$ in $G$, and branch on all $15$ pairs with $k - 1$."*
- **Explicit 7-vertex counterexample (`rising sun`):**
  Let $G = Q = \text{rising sun}$ on $7$ vertices $\{0, 1, 2, 3, 4, 5, 6\}$ with edges `[(0,1),(1,2),(2,3),(4,0),(4,1),(4,2),(5,1),(5,2),(5,3),(4,5),(6,4),(6,5)]` (matching Cao's `1403.1515v2/rising-sun.pdf`):
  1. $Q$ is **prime**, **chordal**, and **non-interval**.
  2. $SI(Q) = \{0, 3, 6\}$, and $Q - SI(Q) = \{1, 2, 4, 5\} \cong K_4$ is a **single clique**.
  3. By Cao `5.decomp.tex` L969–971 (*"If $G - SI(G)$ is a clique, then we have a clique tree decomposition for $G$ that is a star, which is trivially a caterpillar"*), `decompose(Q)` does **not** return an obstruction in Step 2.1 — it returns a star caterpillar decomposition.
  4. Because `rising sun` is a **minimal** forbidden induced subgraph for interval graphs of size $7$, **every $6$-vertex induced subgraph of `rising sun` is an interval graph** (mechanically verified: `non-interval 6-subgraphs = []`). In particular, `rising sun` contains **no induced net and no induced sun**!
  5. Therefore Fact 2.1(3) is literally false and Step 2.3 fails on `rising sun` (and any blow-up of `rising sun` with clique non-simplicial modules).
- **Exact classification & required repair:** Among all minimal chordal forbidden induced subgraphs for interval graphs, mechanically verified:
  - `net` ($n=6$), `sun` ($n=6$), and **`rising sun` ($n=7$)** all have $H - SI(H)$ equal to a single clique ($K_3, K_3, K_4$ respectively);
  - `long claw` ($n=7$), true `whipping top` ($n=7$), and $\dagger_d, \ddagger_d$ ($d \ge 3$) all have non-adjacent non-simplicial vertices.
  Thus Fact 2.1(3), Step 2.3, and the runtime analysis must be updated to detect an induced subgraph in **$\{\text{net}, \text{sun}, \text{rising sun}\} \subset \mathcal{F}_{LI}$** (size $\le 7$, branching on at most $\binom{7}{2} = 21$ pairs, $O(n^7)$ or $O(n^3)$ greedy deletion to a minimal non-interval induced subgraph — already within $B(k)$ since $21 \le 36$).

### `B2` — Backwards Sort Order in Fact 2.1(4) Breaks Theorem 3B Step 1 *(iii)* & Zero Leakage Claim (2)

- **Location:** `notes/attack-1-proof.md`, Section 2 Fact 2.1(4) (line 76) and Section 6 Theorem 3B Step 1 *(iii)* (line 242).
- **Exact claim:**
  - Fact 2.1(4): *"Constructing $\mathcal{K}$ by processing $s \in SI(Q)$ in **nondecreasing order of $(\max_{v \in N_Q(s)} \mathrm{left}(v),\, \min_{v \in N_Q(s)} \mathrm{right}(v))$** (as in `6.caws.tex`, Section 6.1) guarantees that the very first module $s$ placed in $SP(Q)$ has **no $s' \in SP(Q) \setminus \{s\}$ with $[\mathrm{left}(s'), \mathrm{right}(s')] \subsetneq [\mathrm{left}(s), \mathrm{right}(s)]$**."*
  - Theorem 3B Step 1 *(iii)* relies on this property to conclude *"Zero edges between $SP(Q) \setminus \{s\}$ and $IN(F)$"*, which is used in Step 1 (excluding $SP(Q)$ from $D(b_i)$) and Step 3 Zero Leakage Claim (1) & (2).
- **Explicit 16-vertex prime chordal locally-interval counterexample (exposing a genuine sort-direction typo inherited from Cao `6.caws.tex` L138–161):**
  Take the 16-vertex graph $Q$ built from intervals $b_i = [i, i+1]$ ($0 \le i \le 11$), $c_{\mathrm{out}} = [2, 10]$, $c_{\mathrm{in}} = [4, 8]$, plus $s$ adjacent only to $\{c_{\mathrm{out}}\}$ and $s'$ adjacent only to $\{c_{\mathrm{out}}, c_{\mathrm{in}}\}$. Mechanically verified:
  1. $Q$ is **prime** ($16$ singleton modules), **chordal**, and **locally interval** (zero induced subgraphs in $\mathcal{F}_{LI}$).
  2. $SI(Q) = \{b_0, b_{11}, s, s'\}$, $Q - SI(Q)$ has $9$ maximal cliques $K_0, \dots, K_8$, and $SP(Q) = \{s, s'\}$ (both $Q - \{s\}$ and $Q - \{s'\}$ are non-interval while $Q - \{s, s'\}$ is interval).
  3. On $Q - SI(Q)$:
     $$(\mathrm{left}(s), \mathrm{right}(s)) = (0, 8), \qquad (\mathrm{left}(s'), \mathrm{right}(s')) = (2, 6).$$
  4. In **nondecreasing** order of $(\mathrm{left}, \mathrm{right})$, $(0, 8) < (2, 6)$, so **`s` is processed BEFORE `s'`** and placed into $SP(Q)$ first — even though $[\mathrm{left}(s'), \mathrm{right}(s')] = [2, 6] \subsetneq [0, 8] = [\mathrm{left}(s), \mathrm{right}(s)]$ and **$s' \in SP(Q) \setminus \{s\}$ is adjacent to $c_{\mathrm{in}} \in IN(F)$**!
  5. Moreover, on non-chordal olive-ring cycles $\mathcal{C}$, even nonincreasing $\mathrm{left}$ fails for arcs wrapping around $K_0$.
- **Required repair:** In Cao's `lem:olive-ring-decomposition` (`5.decomp.tex` L1001–1014), placement of every $s \in SI(Q)$ is decided independently against the initial hole/path decomposition of $Q - SI(Q)$ (insertion of new bags does not alter $K_i \cap K_{i+1}$). Replace Fact 2.1(4)'s selection rule with **choosing $s \in SP(Q)$ minimizing circular arc-length $(\mathrm{right}(s) - \mathrm{left}(s)) \bmod |\mathcal{C}|$** (computable in linear time on both caterpillar paths and non-chordal olive-ring cycles!). Then any proper sub-arc $[\mathrm{left}(s'), \mathrm{right}(s')] \subsetneq [\mathrm{left}(s), \mathrm{right}(s)]$ has strictly smaller circular arc-length, so no $s' \in SP(Q) \setminus \{s\}$ can satisfy $[\mathrm{left}(s'), \mathrm{right}(s')] \subsetneq [\mathrm{left}(s), \mathrm{right}(s)]$, restoring Theorem 3B Step 1 *(iii)* and Zero Leakage Claim (1)–(2) unconditionally.

---

## 4. Non-Blocking Technical Slips / Nits (`N1`–`N4`, fix alongside `B1`–`B2` in R2)

- **`N1` (Theorem 3B Step 4, Rule 4, line 299):** Sets $\rho_i = \xi - 2\epsilon - \eta$ (for $\ell_i = \ell_{\mathrm{use}}, M_i \in X_{\mathrm{use}}$) and $\xi + 2\epsilon + \eta$ ($M_i \in Y_{\mathrm{use}}$) with *"`\eta > 0` smaller than the gap between `\xi - 2\epsilon` and `\phi_L(\ell_{\mathrm{use}} - 2/3)`"*. However, a clique module $u \in K_{\ell_{\mathrm{use}}} \cap (X_{\mathrm{use}} \cup Z_{\mathrm{use}})$ with $\mathrm{left}(u) = \ell_{\mathrm{use}}$ starts at $\ell_u = \phi_L(\ell_{\mathrm{use}} - \tfrac{1}{3}) > \phi_L(\ell_{\mathrm{use}} - \tfrac{2}{3})$. Thus $\eta$ must be smaller than $\min\bigl((\xi - 2\epsilon) - \phi_L(\ell_{\mathrm{use}} - \tfrac{1}{3}),\, \phi_R(\ell_{\mathrm{use}} + \tfrac{1}{3}) - (\xi + 2\epsilon)\bigr)$ (strictly positive since $\ell_{\mathrm{use}} - \tfrac{1}{3} < \ell_{\mathrm{use}} - \tfrac{1}{4}$ and $\ell_{\mathrm{use}} + \tfrac{1}{4} < \ell_{\mathrm{use}} + \tfrac{1}{3}$).
- **`N2` (Theorem 3B Step 3, lines 261 & 264):**
  1. Line 264 claims *"every $v \in N_G(s)$ covers $[\pi_L, \pi_R]$ (since $v \sim_{G'} u_0$ and $v \sim_{G'} v_0$)"*. Intersecting $I^*_{u_0}$ and $I^*_{v_0}$ alone does not force $I^*_v$ to contain $\pi_L$ and $\pi_R$; the valid reason (already proved in Step 2) is $r^*_{b_{p+2}} < \ell^*_{u_0} \le \pi_L < \pi_R \le r^*_{v_0} < \ell^*_{b_{q-2}}$ together with $v \sim_{G'} b_{p+2}, b_{q-2}$, which forces $[\pi_L, \pi_R] \subset [r^*_{b_{p+2}}, \ell^*_{b_{q-2}}] \subseteq I^*_v$.
  2. Line 261: if $u_0 \in K_{\ell_L + 1} \setminus K_{\ell_L}$ happens to be a non-clique simplicial module in $SI(Q) \setminus SP(Q)$, pick any single vertex $u'_0 \in u_0 \subseteq D(b_{p+4}) \subseteq B_{t_L}^L$ (untouched by $F^*$), so $\{u'_0\} \cup V(S_L)$ is a clique in $G'$ and $\pi_L \in I^*_{u'_0} \cap \bigcap_{v \in S_L} I^*_v$ works identically.
- **`N3` (Theorem 3B Step 4 Subcase 2b, line 310):** Uses the path $b_{p+3} - b_{p+4} - \dots - b_{14k+11}$ (and symmetrically $b_{d-14k-10} - \dots - b_{q-3}$). Strictly speaking, $b_{p+3} \notin V_{\mathrm{in}}$ (since $\mathrm{right}(b_{p+3}) = \ell_L$, so $b_{p+3} \notin S_L \cup U_{\mathrm{mid}}$), and edge $b_{p+3}b_{p+4}$ is never deleted in $G''$. The clean subpath lying wholly in $V_{\mathrm{in}} \cap P_L \subseteq R_0$ is $b_{p+4} - \dots - b_{14k+11}$ (since $b_{p+4} \in S_L$ is never in $Y^*$, hence lies in $L^* \cup X^* \cup Z^*$, while $b_{14k+11} \in R^*$), and symmetrically $b_{d-14k-10} - \dots - b_{q-4}$ on the right.
- **`N4` (Verifier `notes/attack-1-verify.py`, line 2116):** The hardcoded `whipping top` test graph in `verify_interval_recognizer()` is non-minimal (it contains an induced `net` on `{0, 1, 2, 3, 5, 6}`). Replace with the true 7-vertex minimal `whipping top` matching Cao's `whipping-top.pdf`: `[(0,1),(1,2),(2,3),(3,4),(5,0),(5,1),(5,2),(5,3),(5,4),(6,2)]`.

---

## 5. Audit Summary of Verified Core Pillars

Aside from `B1`–`B2` and `N1`–`N4`, every pillar of the proof passed ruthless line-by-line verification:
1. **Theorem 1A (Unconditional Clique Module Preservation):** **PASS.** Direct interval-copying argument preserves all disjoint clique modules simultaneously and strictly reduces cost if any clique module loses an internal edge.
2. **Lemma 1B' (Conditional Non-Clique Module Preservation):** **PASS.** When $N_G(M)$ stays a clique in $G'$, Helly's property on $I^*_{v^*} \cap \bigcap_{u \in A^*} I^*_u$ yields a non-endpoint $\xi$ with $\Phi(\xi) \le c(v^*)$, preserving all external clique modules.
3. **Proposition 1C (Trivial & Interval Quotients):** **PASS.** Prime graphs have no adjacent simplicial vertices, so each $M \in SI(Q)$ projects cleanly into $[\xi_M - \epsilon, \xi_M + \epsilon]$.
4. **Theorem 2' (NHCAG Long-Hole Editing Theorem, $g \ge 8k + 8$):** **PASS.** Unwrapped interval model on $(0, 3)$ verified across all module classes including $K_a \cap SI(Q)$, $K_b \cap SI(Q)$, $S' \cap SI(Q)$, $T' \cap SI(Q)$; normal-Helly minimal circle-covering hole argument gives $|C| \ge g > k + 3$; non-$SI$-internal cut potential avoids any double-counting with $\sum_{M \in SI(Q)} \mathrm{opt}(G[M])$.
5. **Theorem 3A (Single-Bag Tripartition Cut Theorem):** **PASS.** All 10 terms of $\Sigma = \sum_{u \in L} w(u)\Delta_L(\ell_u - \epsilon) + \sum_{v \in R} w(v)\Delta_R(r_v + \epsilon)$, exact cancellations $L_1 + R_2 = 0$, $R_1 + L_2 = 0$, single-vertex inequalities $L_4 + L_5 \le 0$, $R_4 + R_5 \le 0$, lexicographic potential $\Phi$, and Step 2 elimination of disjoint pairs in $M$ verified exact.
6. **Corollary 3A' (Module Wholeness, Simplicial Exclusion, Single Min-Cut):** **PASS.** Verified even when $S_L, S_R$ touch weight-$W_\infty$ anchors $a_{\mathrm{left}}, b_{\mathrm{right}}$, and verified every directed edge/capacity in the $2|K_\ell| + 2$-node flow network.
7. **Theorem 3B & Section 7 Algorithm + $2^{O(k\log k)} n^{O(1)}$ Runtime:** **PASS modulo `B1`–`B2` and `N1`–`N3`.** Complete $5 \times 5$ adjacency audit between $W_{\mathrm{out}}, N_G(s), Z_{\mathrm{verts}}, S_L \cup S_R, U_{\mathrm{mid}}$, index gaps ($j - (p+3) \ge 4$, $(q-3) - j' \ge 4$), `#s > k` boundary (`W' = +\infty`), ear-chord branching in Step 2.4, $1 \le |E^-_{W'}| + |E^+_{W'}| \le k$, and branching bound $B(k) \le 400(k+2)^2$ all verified exact.
8. **Verifier Execution:** `.venv/bin/python -B -W error -u targets/cao-1403.1515-interval-editing-fpt/notes/attack-1-verify.py` exited `0` (`AST_SELF_AUDIT=PASS nodes=22368 | ... | ALL_CHECKS_PASSED`), stdlib-only, zero floats, zero `/` division.
