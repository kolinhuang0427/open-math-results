# Blind Audit Report — `kelk-1207.7034-nonbinary-reticulation-fpt`

- **Auditor:** `audit-2` (independent blind Pro audit, R1)
- **Verdict:** **FAIL (R1 — 5 blocking soundness defects `B1–B5`, including concrete valid binary-network counterexamples `N_bin` / `N_bin2` breaking Step 1's hub definition `U_a, E_R`, ghost undefined variables & unproved `S \ne \emptyset` in Step 1c, and refuted inequalities in Step 3's `h \ge 3` case; reduction §3, completeness §4, Step 5, and `verify.py` are sound!)**
- **Blindness:** Strictly blind — no files under `targets/kelk-1207.7034-nonbinary-reticulation-fpt/notes/` were read before forming this verdict.
- **Files Audited (SHA-256):**
  - `TARGET.md`: `826f23a033b7623d0f09692e34281cb33e509c6168c4c1d12c1a6a4e40443086`
  - `PROOF.md`: `0901cef9f4ec21c1328407c38087af4bd10d91e056f9ebfa5b577c50116336ce`
  - `verify.py`: `59a5cede5aeceeefbe6532e7c266fcd0e5539dd8d3913f752c86ade2e997c20b`
- **Primary Source Checked Directly:**
  - Steven Kelk and Celine Scornavacca, *"Towards the fixed parameter tractability of constructing minimal phylogenetic networks from arbitrary sets of nonbinary trees"*, `arXiv:1207.7034v2` (`17` pp., downloaded PDF SHA-256 `2f6318f3d08402b8ca589e60579abfd3612ec19a7a004f30cd8f872502cec4dd`), verified verbatim §1–§2 (pp. 1–4) and §5 (p. 14).

---

## 1. Executive Summary

- **Primary-source fidelity:** Exact verbatim match to `arXiv:1207.7034v2` §5 p. 14 and the rooted nonbinary phylogenetic network display / reticulation number definitions (§1–§2, pp. 1–4).
- **Reduction (§3), Completeness (§4), Step 5, and `verify.py`:** The FPT-reduction from `k`-Multicolored Clique ($K = k + \binom{k}{2}$, $m = 2K + 2$, $r^* = 8K + 4$) is well-formed and polynomial-time; the YES-direction completeness construction (§4) is sound and verified exhaustively by `verify.py` (`1,953/1,953` trees on `k=2, N=2` at `r=28` and `34,587/34,587` trees on `k=3, N=2` at `r=52`); and Step 5 (extracting the $k$-multicolored clique once the rigid $h=2$ hub/caterpillar structure is established) is sound.
- **Soundness (§5, Steps 1–3) FAILS R1 on 5 concrete blocking defects (`B1–B5`)** — most critically **`B1`**, where standard binarizations of the canonical YES network (`N_bin` and `N_bin2`, verified to display all `1,953/1,953` trees at `r = 28` with zero suppressible nodes!) **directly refute Step 1's definitions of $U_a$ and $E_R$** (making $E_R$ miss $z_2..z_6$ in `N_bin` and literally empty $E_R = \emptyset$ in `N_bin2`!).

---

## 2. Blocking Defects (`B1–B5`)

### B1 (Fatal Structural Flaw in Step 1's Hub Definition $U_a \subseteq N^-_N(p_a)$ — `PROOF.md:172–181, 200`)
Step 1 (`PROOF.md:172–181`) defines:
- $U_a \subseteq N^-_N(p_a)$ as the set of **direct parents** of $p_a$ active in $\mathcal{T}^{\mathrm{both}}$,
- $E_R$ as all edges on directed paths used in $\mathcal{T}^{\mathrm{both}}$-switchings from some $u \in U = U_1 \cup U_2$ to some $z_i \in Z$,
and Claim 1b item 1 (`PROOF.md:200`) asserts: *"In $T^{\mathrm{both}}$, every $z_i$ must reach both $U_1$ and $U_2$ vertex-disjointly from any $z_{i'}$ ($i' \ne i$)."*

**Concrete valid-network counterexamples (verified directly on `verify.py`'s full `k=2, N=2` instance — all `1,953/1,953` trees displayed at `r = 28 = r*`, ZERO suppressible `d^- = d^+ = 1` nodes!):**
1. **`N_bin` (standard binary expansion of hubs `h1, h2`):** Replace hub $h_a$ ($a \in \{1, 2\}$) by the vertical binary chain $h_{a, 0} \to h_{a, 1} \to \dots \to h_{a, 2K-1} \to p_a$ where $h_{a, 0}$ has the $K + 2$ parents $P_H$, each $h_{a, \ell}$ ($0 \le \ell < 2K$) has child $z_{2 + \ell}$, and $p_a$ has parents $\{h_{a, 2K-1}, R'\}$. Then $r(N_{\mathrm{bin}}) = 8K + 4 = 28$, zero vertices have $d^- = d^+ = 1$, and $N_{\mathrm{bin}}$ displays **all `1,953/1,953` trees** of $\mathcal{T}$. Yet Step 1's literal sets are $U_1 = \{h_{1, 5}\}$, $U_2 = \{h_{2, 5}\}$, from which **only $z_7$ is reachable** (`z2, z3, z4, z5, z6` have ZERO paths from $U_1 \cup U_2$ in $N_{\mathrm{bin}}$, breaking $E_R$ and Claim 1b completely!).
2. **`N_bin2` (resolving reticulation leaves $p_1, p_2$, as required in every binary phylogenetic network of `1207.7034v2` p. 4!):** In `N_bin`, replace $p_a$'s parents $\{h_{a, 5}, R'\}$ by a reticulation vertex $u_a$ with parents $\{h_{a, 5}, R'\}$ and unique child $p_a$. Again $r(N_{\mathrm{bin2}}) = 28$, zero vertices have $d^- = d^+ = 1$, and $N_{\mathrm{bin2}}$ displays all `1,953/1,953` trees. Yet Step 1 gives $U_1 = \{u_1\}, U_2 = \{u_2\}$ whose unique children are $\{p_1\}, \{p_2\}$, so **$E_R = \emptyset$ is literally empty**!

*(Why a naive patch fails: redefining $U_a := \{\mathrm{lca}_{S(T)}(p_a, z_{i_a})\}$ gives $|U_1| = |U_2| = 2K$ on `N_bin`, breaking Equation `(1)`'s `(|U_1| - 1) + (|U_2| - 1) = (h - 2) + q` since $d^-(p_1) = d^-(p_2) = 2$! A valid fix must either (i) prove a rigorous hub-contraction / normalization lemma preserving $r(N)$ and all displayed trees without destroying any required clusters, or (ii) define $U_a$ as the minimal reticulation/branch components feeding $p_a$ and track the tree/DAG structure between $E_L$, $E_R$, and $p_a$ without assuming $U_a \subseteq N^-_N(p_a)$.)*

### B2 (Unproved $S \ne \emptyset$ Case & Ghost Undefined Variables `r_1, r_2, S_{p, q}` in Step 1c — `PROOF.md:263, 304–335`)
1. Claim 1a (`PROOF.md:263`) explicitly assumes **$S = \emptyset$** and defers *"any $S \ne \emptyset$ is handled in Step 1c"*. However, Step 1c never proves `(3)` when $S \ne \emptyset$:
   - In Case B (`S \ne \emptyset, S_B = \emptyset`, `PROOF.md:323–329`), the proof invokes **undefined variables** `r_1`, `r_2`, `S_{p, q}`, `c_0`, `c_L` (never defined anywhere in `PROOF.md`, remnants of an earlier deleted draft) and an **unproved inequality** $|X_2| \le \frac{3}{2}(r_1 + r_2)$, culminating in unsubstantiated assertions at L329 (*"for $r_1 + r_2 = 3$, $|X_2| \le 3$ ... for $r_1 + r_2 \ge 4$, $|X_2| \le 4$ or $\ge 2$ net"*).
   - Also at L324, the chain $\Delta_R \ge |E_\cap \cap E(D_R[W_{\mathrm{int}}])| - |S| - (h - 2) \ge p_0 - (h - 2)$ fails if some $v \in S$ has $d^+_{E_\cap}(v) = 0$ (all its $E_L$-edges lie in $E_{\mathrm{esc}}$, so $v$ contributes $-1$ to $-|S|$ and $0$ to $|E_\cap|$, requiring $|E_{\mathrm{esc}}| + \Delta_R$ instead of $\Delta_R$ alone).
2. In Case A (`h^* < h`, incl. $S_B \ne \emptyset$, `PROOF.md:312–315`), invoking Claim 1a on $D_L^*$ over $X \setminus \{x_{i^*}\}$ ($2K + 1$ leaves, odd parity) to claim $r_{\mathrm{tot}}(D_L^*) \ge 3K + 3 - h^* + s_{\mathrm{sep}}^*$ has three gaps:
   - Claim 1a assumed $S = \emptyset$ (whereas Case A specifically includes $S_B \ne \emptyset \implies S \ne \emptyset$!);
   - Claim 1a `(3)` only bounds $r_{\mathrm{tot}}(D_L) + r_{\mathrm{ext}} + r_A$ (NOT $r_{\mathrm{tot}}(D_L)$ alone), and Master Bound `(5)` omits $+ r_{\mathrm{ext}} + r_A$ from its LHS;
   - Claim 1a's $X_2$ proof uses $T^{\mathrm{clean}}$ switchings on the full network $N$, which need not restrict their hubs to $U^* = U^{(i^*)}$, and odd parity $2K - 1$ changes `(3b)`!

### B3 (Concrete Mathematical Errors in Step 3's $h \ge 3$ Case — `PROOF.md:382–398`)
1. **B3a (False implication $n_U^a + n_U^b \ge 3 \implies \max(r_1, r_2) \ge 2$ + double-counting $\Delta_{\mathrm{add}}$):** At `PROOF.md:397–398`, if $U_a^S = U_b^S = \{u_1, u_2\}$ ($u_1 \in U_1, u_2 \in U_2$), then $n_U^a + n_U^b = 4 \ge 3$, yet $W_U = U_a^S \cup U_b^S = \{u_1, u_2\}$ has $r_1 = r_2 = 1$, so $\max(r_1, r_2) = 1 < 2$! Furthermore, L393 only proves $h + \delta_{p, \mathrm{ext}} + \Delta_{\mathrm{add}} \ge 2 + n_U^a + n_U^b$ (using $\Delta_{\mathrm{add}}$!), yet L397 treats $h + \delta_{p, \mathrm{ext}} - 2 - n_U^a - n_U^b \ge 0$ while *simultaneously* adding $\Delta_{\mathrm{add}} \ge \max(0, r_1 - 1) + \max(0, r_2 - 1)$!
2. **B3b (Refuted bound $\Delta_{\mathrm{add}} \ge \max(0, r_1 - 1) + \max(0, r_2 - 1)$ — `PROOF.md:394–395`):** Take $U_1 = \{u_1, w_1, w_2\}$, $U_2 = \{u_2\}$ ($h = 4$) with $u_1, w_1, w_2 \to q_1$ forming an in-tree $T_1$ ($\Delta_R = 0$). Let $w_1 \in U_a^S \setminus U_b^S$ (used in $S(T_a)$ via $w_1 \to q_1 \to b_{j(t_1)} \to z_{j(t_1)}$ while $w_2$ is unused) and $w_2 \in U_b^S \setminus U_a^S$ (used in the *separate* switching $S(T_b)$ via $w_2 \to q_1 \to b_{\bar{j}(t_2)} \to z_{\bar{j}(t_2)}$ while $w_1$ is unused). In $T^{\mathrm{both}}(j(t_2), 1; j(t_1), i_2)$, $x_{j(t_2)}$ reaches $z_{j(t_1)}$ directly via $w_2 \to q_1 \to b_{j(t_1)} \to z_{j(t_1)}$ with **zero** extra $E_L$-edges and **$\Delta_R = 0$** (contradicting L394's claim that bypassing $w_1$ adds $+1$ to $r(D_R)$ or $r_{\mathrm{tot}}(D_L)$!).
3. **B3c (Missing $T_a \cap T_b$ overlap analysis in `(8)` — `PROOF.md:383–388`):** Unlike the $h = 2$ case (which carefully resolves $V_a \cap V_b$), the $h \ge 3$ cancellation of $n_{\mathrm{ext}}^a + n_{\mathrm{ext}}^b$, $n_B^a + n_B^b$, and $n_S^a + n_S^b$ never checks shared vertices $v_{t_1}^{*, a} = v_{t_2}^{*, b}$ (for instance, a shared $v \in S$ in both $n_S^a$ and $n_S^b$ contributes only $+1$ in $E_L$, not $+2$).

### B4 (False Paired $\ell_j = 0$ Contribution in Claim 1a Item 1 — `PROOF.md:242, 258, 267`)
`PROOF.md:242` asserts: *"If $\ell_j = 0$, $d^+_{E_L}(v_j) \ge 2$ directly gives the same $2$ for unpaired or $3$ for paired."*
- **Refutation:** If $v_j \ne v_{\bar{j}}$ and $\ell_j = 0$, then $v_{\bar{j}} \leadsto v_j$ enters $v_j$, contradicting $v_j \in S_0$. If $v = v_j = v_{\bar{j}} \in S_0$ with $\ell_j = \ell_{\bar{j}} = 0$ and $d^+_{E_L}(v) = 2$, the pair $\{x_j, x_{\bar{j}}\}$ contributes **$2$** (not $3$!) to $|E_{X_1}| + |E_{1 \to W}| - |V_1 \setminus S_0|$. While $B_1, B_2$ force both $x_j, x_{\bar{j}}$ to have external parents in $N \setminus N_0$ ($r_{\mathrm{ext}, X_1}(x_j) + r_{\mathrm{ext}, X_1}(x_{\bar{j}}) \ge 2$), one of those two charges must be explicitly reserved to make up the $-1$ deficit in $V_1$ before putting the remaining charge into $B_0$ in `(3a)`.

### B5 (Step 2 Subcase 3b Entry-Point & $h = 2$ Bypass Gaps — `PROOF.md:357, 362`)
- At `PROOF.md:357`, Subcase 3b asserts $v^*$ lies on $v_j \leadsto w$ and $v'^*$ lies on $v_{j'} \leadsto w'$, concluding $v'^* \ne v^*$ from $w' \ne w$. This fails if $c \leadsto w$ enters $V(N_0)$ at a vertex $v^*$ above *both* $w$ and $w'$ (which must instead be charged $+1$ in $F_{\mathrm{fk}}$), and omits the mixed case where $T_c$ is Subcase 3b ($c \notin V(N_0)$) and $T_c'$ is Subcase 3a ($c' \in V(N_0)$).
- At `PROOF.md:362`, the $h = 2$ elimination (*"forcing $u_1, u_2 \in T_c$ and blocking $x_j \leadsto z_{i_1}$, impossible!"*) assumes $x_j \leadsto z_{i_1}$ cannot bypass $U$ via external edges (requiring noting that any bypass into $z_{i_1}$ for $i_1 \ne j$ adds $+1$ outside $N_0$, or avoiding $E_{\mathrm{out}}$).

---

## 3. Computational Verification

Executed `.venv/bin/python -B -W error -u targets/kelk-1207.7034-nonbinary-reticulation-fpt/verify.py` — exit `0`, verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=9905
K2_N2_END_TO_END=PASS |X|=36 |T|=1953 clean=100 r=28 yes_fails=0 no_fails=1,1,1
K3_N2_END_TO_END=PASS |X|=71 |T|=34587 clean=340 r=52 yes_fails=0 no_fails=dom_2_3_1_1
R2_SOUNDNESS_CASES=PASS N_prime_nonclean=1853/1853@r=28 N_prime_clean_0_1_a=False N5_nottop_0_a=False@r=28
ABSTRACT_GADGETS=PASS M=2..4 N=2..3
SOUNDNESS_LEMMAS=PASS single_bucket_3nc=0 4_perms=0 k2_chain=0 r5_tight=3 subcase2d_hits=0 budget=PASS
ALL_CHECKS_PASSED
```
Independent Python script confirmed `N_bin` and `N_bin2` (`r = 28`, zero suppressible nodes, `1,953/1,953` trees displayed on `k=2, N=2`), refuting Step 1's `U_a, E_R` setup (`B1`).

---

## 4. Minor Non-Blocking Nits (`N1–N3`)

1. **`N1` (`PROOF.md` §4 items 4–5):** When $q_j = M_t$, $b_j$ is inserted strictly above $n_{j, M_t}$, so $b_j$ (not $n_{j, M_t}$) realizes $C_j(M_t)$ and $S_j \cup \{w_t, z_j\}$.
2. **`N2` (`PROOF.md` Step 5 item 2, L423):** Parenthetical `(0 if below a_{j,1}, M_t + 1 if above a_{j, M_t})` is off by $1$ at the top (immediately above $n_{j, M_t}$ inside $S_j$ gives $q_j = M_t$; $M_t + 1$ corresponds to attaching outside/above $S_j$).
3. **`N3` (`TARGET.md:17, 38`, `verify.py:10–15`):** `TARGET.md` cites local `scratch/harvest_2012/1207.7034/wellbounded.tex` and stale R1 tree counts (`1853` / `34,247` instead of `1953` / `34,587`, also stale in `verify.py` docstring).


---

# Independent Blind Pro Re-Audit (R2) — `kelk-1207.7034-nonbinary-reticulation-fpt`

- **Auditor:** `audit-2` (independent blind Pro re-audit, R2; board `#2465`)
- **Verdict:** **FAIL (`NEEDS_FIX` — 2 blocking soundness defects `R2-B1` and `R2-B2` + 1 minor polish nit `R2-N1`. R2 genuinely closed R1's `B1` via binarization-invariant Step 0 + Step 1, `B5` via upgraded $T^{\ge}_{t, u}$, and `N1–N3`, and eliminated R1's `B2–B4` via the Step 2 redesign; however, a concrete zero-suppressible-node valid network $N_{b\text{-}z2, \mathrm{ct}}$ at $r = 28 = r^*$ displays ALL `5,546 / 5,546` trees of the full R2 reduction and directly refutes `Fact S(2)`, `Lemma 2.2 Subclaim B`, `Lemma 2.2`'s equality statement $s_{\mathrm{sink}} = 2$, `Lemma 2.3`, `Step 3 item 2`, and `verify.py` Kill #7; and uncontracted $d^- = 1$ tree splitting inside $C(a(s))$ / $C(v^*)$ refutes `PROOF.md:L251`, `Fact S(1)`, `Subclaim A`, `Subclaim C`'s opening deduction, and `Split 1` `L368`.)**
- **Blindness:** Strictly blind — no files under `targets/kelk-1207.7034-nonbinary-reticulation-fpt/notes/` and no prior board messages from the author were read before forming this verdict.
- **Files Audited (SHA-256):**
  - `TARGET.md`: `10de33afe6feeef49c547ea0d244eeedbe20607e67c4e3a5f135d07920ff3f02` (`10de33af`)
  - `PROOF.md`: `dee5ffd11dc2cdc6de11288e45eb6ac8733f269c1b92b756f465758eba208853` (`dee5ffd1`)
  - `verify.py`: `1a483d90e4317c3557473e691c94db8f63548e5fb3e904fdcb533960db920bbe` (`1a483d90`)
  - Primary source `tools/.arxiv_cache/eprint/1207.7034.src`: `2dc7b00b18fa2e18ced931eec4b74cb654c3d54b64ed9c50a60436651e040d35` (`2dc7b00b`)

---

## 1. R2 Delta Summary (What Is Genuinely Closed vs. What Breaks)

- **Primary-source fidelity & L15 completeness:** Exact match to `arXiv:1207.7034v2` §1–§2 and §5 p. 14; R1 nits `N1–N3` are all cleanly closed (`TARGET.md` no longer cites scratch paths and matches `5,546` / `73,880` tree counts; §4 items 4–5 and Step 3 item 2 indexing are exact).
- **Verified Sound in R2:**
  - **§3–§4 (Reduction & Completeness):** Well-formed, laminar, polynomial-time FPT-reduction ($K = k + \binom{k}{2}$, $m = 2K + 2$, $r^* = 8K + 4$, $L = 2r^* + 3 = 16K + 11$, $|\mathcal{X}| = O(k^4 + k^2 N^2)$, $|\mathcal{T}| = O(k^8 + k^2 N^2)$); YES completeness verified exhaustively (`5,546/5,546` on `k=2, N=2`; `73,880/73,880` on `k=3, N=2`; `N_bin`, `N_bin2` binarizations display all `5,546` trees with $\mathcal{Q}(N) \cong \mathcal{Q}(N_{\mathrm{bin}}) \cong \mathcal{Q}(N_{\mathrm{bin2}})$).
  - **Step 0 (Lemmas 0.1–0.3, `PROOF.md:L186–234`):** Cleanly closes R1 `B1`. Anchor subtrees $T_j^*$, guard subtrees $U_j^*$ (pigeonhole over $r^* + 1$ consecutive disjoint pairs in $L - 1 = 2r^* + 2$), private leaf components $v_{p_1}, v_{p_2}, V_Z, V_W$, and the binarization-invariant quotient DAG $\mathcal{Q}(N)$ ($r(\mathcal{Q}(N)) = r(N)$, Lemma 0.3(3) projection of two-anchor disjoint clusters) are airtight.
  - **Step 1 (Lemma 1.1 & Identity ($\star$), `PROOF.md:L236–249`):** Airtight. Including $\{X_i(L) : 2 \le i < m\}$ in $T^{\mathrm{all\text{-}cat}}$ cleanly blocks $P_i^*$ from entering any $T_{j'}^*$, giving exact $2K$ pairwise distinct external edges $e_2^*, \dots, e_{m - 1}^* \in E(\mathcal{Q}(N)) \setminus E_{\mathrm{act}}^+$ with tails outside $V_{\mathrm{act}}^+ \cup S_{\mathrm{anc}}^+$.
  - **Step 2 setup, Lemma 2.1, Fact U (`PROOF.md:L253–280`):** Sound.
  - **Step 3 items 2–7 (`PROOF.md:L383–417`):** Sound *conditional on* Step 2 establishing a `2`-vertex cut $U$ separating $S_{\mathrm{anc}}$ from $\{v_{p_1}, v_{p_2}\} \cup V_Z$ in $G_{\mathrm{act}}^+ - \{s_{R_0}\}$ (with $R_{\mathrm{extra}} = \emptyset$ and $s_{R_0}$ reaching only $\{v_{p_1}, v_{p_2}\}$ avoiding $U$). The upgraded $T^{\ge}_{t, u}$ cleanly closes R1 `B5`.
- **Why R2 FAILS (`R2-B1`, `R2-B2`):** Step 2's contraction $D := \widetilde{G}_{\mathrm{act}}^+$ contracts $d^-_{G_{\mathrm{act}}^+} = 1$ tree components (including the anchor components $C(a(s))$ and branching components $C(v^*)$). While two-anchor trees project faithfully to vertex-disjoint paths in $D$, **single-anchor trees** ($\mathcal{T}^{\mathrm{pz}}$ and $\mathcal{T}^{\mathrm{split}}$) do **not**: zero-cost $d^-_N = 1$ binary resolution vertices (`ct_x` inside $C(a(s))$, or `ct_1, ct_2` inside $C(v^*)$) can realize $\{p_q, z_i\}$ inside $C(a(s))$ or split $\{p_1, z_a\}, \{p_2, z_b\}$ vertex-disjointly inside $C(a(s))$ / $C(v^*)$! This produces an actual full-network counterexample to Lemmas 2.2–2.3 (`R2-B1`) and refutes three separate subclaims of Step 2 (`R2-B2`).

---

## 2. R2 Blocking Defects (`R2-B1`, `R2-B2`)

### R2-B1 (FATAL — Concrete Valid-Network Counterexample $N_{b\text{-}z2, \mathrm{ct}}$ Displaying ALL `5,546 / 5,546` Trees at $r = 28 = r^*$, Refuting `Fact S(2)`, `Lemma 2.2 Subclaim B`, `Lemma 2.2`, `Lemma 2.3`, `Step 3 item 2`, and `verify.py` Kill #7)

**Construction of $N_{b\text{-}z2, \mathrm{ct}}$ (on `verify.py`'s full `k = 2, N = 2` YES instance, `|X| = 912`, `|T| = 5,546`, `r* = 28`):**
Start from the canonical YES network $N$ (`p_can`), apply `verify.py` Kill #7's modification:
- $b \leftarrow \{c_{R, 1}, h_1\}$, $p_1 \leftarrow \{b, h_2\}$, $p_2 \leftarrow \{b, h_2\}$, $z_2 \leftarrow \{t_2, h_1\}$ (removing $(h_2, z_2)$ to pay for $b$),

and insert one zero-cost $d^-_N = 1$ tree vertex $\mathrm{ct}_x$ (`x -> ct_x`, `ct_x -> {h1, h2}`) between each of the $K + 2 = 5$ anchor exits $x \in \{c_{0, 1}, c_{1, 1}, aa_0, aa_1, aa_2\}$ and $\{h_1, h_2\}$ (a standard binary resolution of $x \to \{x_{\text{leaf}}, h_1, h_2\}$).

**Exact Computational Verification (`k = 2, N = 2`):**
- Valid rooted phylogenetic DAG on all `|X| = 912` taxa (`|V| = 1,837`), **`r(N_{b\text{-}z2, \mathrm{ct}}) = 28 = r^*`**, and **`0` suppressible (`d^- = 1, d^+ = 1`) vertices**.
- Displays **ALL `5,546 / 5,546` trees** of the full R2 reduction (`0` failures; cross-checked on `22` trees including `pz1_0_2, pz2_0_2, split_0_2_3, split_0_3_2, hub1_0_1_2, hub2_0_1_2, pin_0_1_2_3` via `ev.naive_clusters`).
  - In particular, on `pz1_0_2` (which killed `N_{b-z2}` in `verify.py` Kill #7): choosing $h_1 \leftarrow \mathrm{ct}_{c_{0, 1}}$, $h_2 \leftarrow \mathrm{ct}_{c_{0, 1}}$, $b \leftarrow c_{R, 1}$, $p_2 \leftarrow b$, $p_1 \leftarrow h_2$, $z_2 \leftarrow h_1$ realizes $R_0(L) \cup \{p_2\}$ at $c_{R, L}$, $\{p_1, z_2\}$ at **$\mathrm{ct}_{c_{0, 1}}$**, and $X_0(L) \cup \{p_1, z_2\}$ at $c_{0, L}$!
- **Exact Quotient & Contracted DAG Parameters** (verified directly via `verify.py`'s `compute_quotient_dag`):
  - In $\mathcal{Q}(N_{b\text{-}z2, \mathrm{ct}})$: $\mathrm{ct}_{c_{0, 1}} \in s_0$, $\mathrm{ct}_{c_{1, 1}} \in s_1$, $\mathrm{ct}_{aa_t} \in \mathrm{ret}:aa_t$.
  - In $G_{\mathrm{act}}^+$: $\mathrm{ret}:z_2$ has unique active parent $\mathrm{ret}:h_1$ ($d^-_{G_{\mathrm{act}}^+}(\mathrm{ret}:z_2) = 1$), so in $D = \widetilde{G}_{\mathrm{act}}^+$, $\mathrm{ret}:z_2$ contracts into $\mathrm{ret}:h_1$, giving **$w_2 = [v_{z_2}] = \mathrm{ret}:h_1$** and $w_1^* = \mathrm{ret}:h_1 \to w_2^* = \mathrm{ret}:z_3$ in $G_{\mathrm{no}\text{-}R}$.
  - Exact parameter values: **$r(D) = 19 = 5K + 4$**, **$s_{\mathrm{sink}} = 1$**, **$s_{\mathrm{sep}} = 0$**, **$\Delta(A_{12}) = 0$**, **$\Delta(H^*(x^*)) = 0$**, **$d^+_{G'}(x^*) = 2$** for all $x^* \in A_{\mathrm{br}}$, **$R_{\mathrm{extra}} = \{\mathrm{ret}:b\}$**, **$\Delta_{\mathrm{out}} = 1$** (identity (3): $(19 - 1) + 0 + 0 + 1 = 19 = 5K + 4$).

**Exact Statements Directly Refuted by $N_{b\text{-}z2, \mathrm{ct}}$:**
1. **`Fact S(2)` (`PROOF.md:L284`):** Claims $\{p_1, z_a\}$ in $T^{\mathrm{pz}, 1}(s; a)$ projects into $\mathrm{StrictDesc}_{G'}(a(s))$. **FALSE**: $\mathrm{ct}_{c_{0, 1}}$ lies inside $C(a(s))$ itself (inside $T_0^*$ when $a(s) = s_0$, or inside $C(\mathrm{ret}:aa_t)$ when $a(s) = \mathrm{ret}:aa_t$), so it projects to $a(s) \notin \mathrm{StrictDesc}_{G'}(a(s))$.
2. **`Lemma 2.2 Subclaim B` (`PROOF.md:L307–317`):** Claims $\Delta_{\mathrm{out}} = 1$, $\Delta(H^*) = 0$ (and $d^+_{G'}(x^*) = 2$ when $s_{\mathrm{sink}} = 1$) yields a contradiction. **FALSE**: $N_{b\text{-}z2, \mathrm{ct}}$ realizes $s_{\mathrm{sink}} = 1, \Delta_{\mathrm{out}} = 1, \Delta(H^*) = 0, d^+_{G'}(x^*) = 2$ and displays every tree of $\mathcal{T}$.
3. **`Lemma 2.2` equality statement (`PROOF.md:L289`):** Claims $r(D) = 5K + 4 \implies s_{\mathrm{sink}} = 2$. **FALSE**: $N_{b\text{-}z2, \mathrm{ct}}$ has $r(D) = 5K + 4$ and $s_{\mathrm{sink}} = 1$.
4. **`Lemma 2.3` (`PROOF.md:L335`) & `Step 3 item 2` (`PROOF.md:L390`):** Claims $r(N) = 8K + 4 \implies \Delta_{\mathrm{out}} = 0$, $\Delta(A_{12}) = 2$, $R_{\mathrm{extra}} = \emptyset$ (and `Split 2` `L348` / `Split 3` `L365` depend on `Fact S(2)`'s Single-Parent Kill; `Step 3 item 2` `L390` invokes $R_{\mathrm{extra}} = \emptyset$). **FALSE**: $N_{b\text{-}z2, \mathrm{ct}}$ has $\Delta_{\mathrm{out}} = 1, \Delta(A_{12}) = 0, R_{\mathrm{extra}} = \{b\}$.
5. **`verify.py` Adversarial Kill #7 (`L1173`):** `N_{b-z2}` only failed `pz1_0_2` because it omitted the zero-cost binary resolution nodes `ct_x`.

*(Diagnostic note for repair: we verified computationally that the two-anchor upgrade $T^{\mathrm{pz2}, 1}(0, 1; 2, 3) := \{R_0(L) \cup \{p_2\}, \{p_1, z_2\}, X_0(L) \cup \{p_1, z_2\}, X_1(L) \cup \{z_3\}\}$ is displayed by canonical $N$ (`True`) and **kills $N_{b\text{-}z2, \mathrm{ct}}$ exhaustively** (`False`), because $X_1(L) \cup \{z_3\}$ consumes one of the two hubs $\{h_1, h_2\}$ so $\mathrm{ct}_{c_{0, 1}}$ can no longer take both hubs simultaneously. Any repair should verify whether upgrading $\mathcal{T}^{\mathrm{pz}}$ to two-anchor trees closes `Fact S(2)` cleanly across ALL network topologies — not just $N_{b\text{-}z2, \mathrm{ct}}$ — or instead prove Step 2 directly accounting for inside-$C(a(s))$ realizations.)*

---

### R2-B2 (Blocking — False Contraction Claim `PROOF.md:L251` & `Fact S(1)` `PROOF.md:L283`, Refuting `Subclaim A`, `Subclaim C`'s Opening Deduction, and `Split 1` `L368`)

`PROOF.md:L251` asserts that contracting $d^-_{G_{\mathrm{act}}^+} = 1$ tree components to form $D := \widetilde{G}_{\mathrm{act}}^+$ *"preserves every vertex-disjoint tree configuration of $\mathcal{F}_{\mathrm{act}}$"*, and `Fact S(1)` (`PROOF.md:L283`) concludes that in $T^{\mathrm{split}}(s; a, b)$, the two disjoint subclusters $\{p_1, z_a\}, \{p_2, z_b\}$ project in $D - \{s_{R_0}\}$ to two **vertex-disjoint** rooted trees $T_1, T_2$ rooted at **distinct** vertices $c_1, c_2 \in V(D) \setminus S_{\mathrm{anc}}^+$ **strictly below $a(s)$**.

**Why both assertions are FALSE:** Unlike two-anchor trees (whose roots lie in distinct components of $S_{\mathrm{anc}}^+$), the two subclusters $\{p_1, z_a\}$ and $\{p_2, z_b\}$ of the single-anchor tree $T^{\mathrm{split}}(s; a, b)$ can be realized in $G_{\mathrm{act}}^+$ at two incomparable $d^- = 1$ tree vertices $\tilde{c}_1, \tilde{c}_2$ inside the **same** contracted component $C(r)$ (either $C(a(s))$ or $C(v^*)$ for a branching vertex $v^* \in V(H^*)$). These trees are vertex-disjoint in $N$ and $G_{\mathrm{act}}^+$, yet collide at $[r]$ in $D$ (and when $r = a(s)$, do not lie in $\mathrm{StrictDesc}_{G'}(a(s))$!).

**Three concrete verified counterexamples (all verified `True`/`True` on BOTH $T^{\mathrm{split}}(x^*; a, b)$ and $T^{\mathrm{split}}(x^*; b, a)$ by exact switching enumeration):**
1. **Refuting `Subclaim A` headline claim (`PROOF.md:L293`, $s_{\mathrm{sink}} = 2, \Delta(H^*) = 0, d^+_{G'}(x^*) = 4$):**
   Take $x^* \to \{\mathrm{ct}_1, \mathrm{ct}_2, \ell_x\}$, $\mathrm{ct}_1 \to \{u_1, w_2^*\}$, $\mathrm{ct}_2 \to \{u_2, w_1^*\}$, $u_1 \to \{p_1, w_1^*\}$, $u_2 \to \{p_2, w_2^*\}$, $s_{R_0} \to \{p_1, p_2, \ell_R\}$.
   - $T^{\mathrm{split}}(x^*; a, b)$: $u_1 \to \{p_1, w_1^*\}$ and $u_2 \to \{p_2, w_2^*\}$.
   - $T^{\mathrm{split}}(x^*; b, a)$: $\mathrm{ct}_1 \to \{u_1 \to p_1, w_2^*\}$ and $\mathrm{ct}_2 \to \{u_2 \to p_2, w_1^*\}$ (disjoint inside $C(x^*)$!).
   - Replicating across all $K + 2$ anchors gives a multi-anchor DAG with $\Delta_{\mathrm{out}} = 0$ and **$\Delta(H^*(a)) = 0$ for EVERY $a \in A_{\mathrm{br}}$**, directly refuting `Subclaim A`'s universal statement *"$\Delta_{\mathrm{out}} = 0 \implies \Delta(H^*(a)) \ge 1$ for every $a \in A_{\mathrm{br}}$"* (note: it has $\delta^+(x^*) = 2$, so $\Delta(A_{12}) \ge 2$ still holds, but NOT $\Delta(H^*(a)) \ge 1$!).
2. **Refuting `Subclaim A` $s_{\mathrm{sink}} = 1, \Delta(H^*) = 0$ branch (`PROOF.md:L297`) AND `Subclaim C`'s opening deduction (`PROOF.md:L319`):**
   Take $x^* \to \{\mathrm{ct}_1, u_2, \ell_x\}$, $\mathrm{ct}_1 \to \{u_1, w_1^*\}$, $u_1 \to \{p_1, w_2^*\}$, $w_1^* \to u_2 \to \{p_2, w_2^*\}$, $s_{R_0} \to \{p_1, p_2, \ell_R\}$.
   - Here $s_{\mathrm{sink}} = 1$, $\Delta(H^*) = 0$, $d^+_{G'}(x^*) = 3$ ($\delta^+(x^*) = 1$).
   - $T^{\mathrm{split}}(x^*; a, b)$: $\mathrm{ct}_1 \to \{u_1 \to p_1, w_1^*\}$ and $u_2 \to \{p_2, w_2^*\}$ (disjoint!).
   - $T^{\mathrm{split}}(x^*; b, a)$: $u_1 \to \{p_1, w_2^*\}$ and $w_1^* \to u_2 \to p_2$ (disjoint!).
   - Directly refutes `L297` AND breaks `Subclaim C`'s first deduction (`L319`), which invokes Subclaim A to conclude the unique $\delta^+ = 1$ vertex $v^*$ satisfies $v^* \notin A_{\mathrm{br}}$ (whereas here $v^* = x^* \in A_{\mathrm{br}}$ has $\delta^+(x^*) = 1$ and $\Delta(H^*(x^*)) = 0$, leaving the case $v^* \in A_{\mathrm{br}}$ unproved in Subclaim C!).
3. **Refuting `Split 1` $|B_+| = 1$ elimination (`PROOF.md:L368`, $s_{\mathrm{sink}} = 2, d^+_{G'}(v^*) = 3, u_1 = v^*$):**
   Take $x^* \to \{v^*, u_2, \ell_x\}$, $v^* \to \{\mathrm{ct}_1, \mathrm{ct}_2\}$, $\mathrm{ct}_1 \to \{p_1, w_2^*\}$, $\mathrm{ct}_2 \to \{w_1^*, u_2\}$, $u_2 \to \{p_2, w_2^*\}$, $s_{R_0} \to \{p_1, p_2, \ell_R\}$.
   - Here $\mathrm{ct}_1, \mathrm{ct}_2$ contract into $v^*$, giving $u_1 = v^*$, $d^+_{G'}(v^*) = 3$ ($|B_+| = 1, \Delta(H^*) = 2$).
   - $T^{\mathrm{split}}(x^*; a, b)$: $v^* \to \{\mathrm{ct}_1 \to p_1, \mathrm{ct}_2 \to w_1^*\}$ and $u_2 \to \{p_2, w_2^*\}$ (disjoint!).
   - $T^{\mathrm{split}}(x^*; b, a)$: $\mathrm{ct}_1 \to \{p_1, w_2^*\}$ and $\mathrm{ct}_2 \to \{w_1^*, u_2 \to p_2\}$ (disjoint inside $C(v^*)$!).
   - Directly refutes `PROOF.md:L368`'s assertion that *"If $u_1 \leadsto v^*$ (or $u_2 \leadsto v^*$), the exact same argument as Subclaim A ($\Delta(H^*) = 1$) forces $v^* \in V(T_1) \cap V(T_1')$, leaving $T_2, T_2' \subseteq H^* - \{v^*\}$ ($d^+ = 1$), impossible."* (In `Split 1`, $|B_+| = 1$ with $u_1 = v^*$ can instead be eliminated via two-anchor trees such as $T^{\mathrm{esc}}$ / $T^{\mathrm{both2}}$ — once the case is actually proved!)

*(Repair note: `Fact S(1)` must explicitly account for the possibility that $T_1, T_2$ share their contracted root $[r] \in \{a(s)\} \cup V(H^*(a(s)))$ via two incomparable $d^- = 1$ vertices inside $C(r)$ using **edge-disjoint** outgoing edges of $C(r)$ — including the case $u_q = r$ where an edge $(C(r), \hat{p}_q)$ is outside $G'$ — and `Subclaim A`, `Subclaim C`, and `Split 1` must prove the corresponding cases explicitly, bounding $\Delta(A_{12})$ rather than $\Delta(H^*(a))$ alone when $d^+_{G'}(a) \ge 3$.)*

---

## 3. Minor Non-Blocking Nit (`R2-N1`)

- **`R2-N1` (`Step 3 item 1`, `PROOF.md:L381`):** `L381` justifies that vertices of $S_j \cup Y_j$ **above $c_j^*$** carry $x_j^{**}$ or $y_j^*$ (omitted from $\mathcal{F}_{\mathrm{act}}$ and $V_W$) and concludes the entire backbone $d_{j, L} \to \dots \to c_{j, 1}$ is reticulation-free in $C_0$, without explicitly justifying the suffix strictly below $c_j^*$ ($c_{j, \ell_1(j) - 1} \to \dots \to c_{j, 1}$). Either add a 1-line proof for the suffix below $c_j^*$ (every $x_{j, \ell}$ for $\ell < \ell_1(j)$ belongs to $T_j^*$ and is omitted from every non-$j$ cluster and from $V_W$, and any reticulation inside $T_j^*$ would violate Lemma 0.1(1)), or note that Step 3 items 2–7 only require the backbone from $u_j^*$ upward ($d_{j, L} \to \dots \to n_{j, 1} \to c_{j, L} \to \dots \to u_j^*$) to be reticulation-free.

---

## 4. Computational Verification (R2)

Executed `.venv/bin/python -B -W error -u targets/kelk-1207.7034-nonbinary-reticulation-fpt/verify.py` verbatim — exit `0`, empty stderr, external AST check clean (`0` floats/complex, `0` `/` or `**`, `52` asserts, stdlib-only `ast, inspect, itertools, sys`):
```text
AST_SELF_AUDIT=PASS nodes=15282
K2_N2_END_TO_END=PASS |X|=912 L=59 |T|=5546 r=28 yes_fails=0 no_fails=1,1,1
K3_N2_END_TO_END=PASS |X|=2945 L=107 |T|=73880 r=52 yes_fails=0 no_fails=dom_2_3_1_1 naive_xcheck=200
BINARIZATION_AND_EQUALITY_FAMILIES=PASS variants=4 trees=5546/5546@r=28 Q_iso=PASS N_bin2_supp=0
ADVERSARIAL_KILLS=PASS count=11 q0_ge=KILLED sumM_ge=KILLED w_q2_esc=KILLED swapped_split=KILLED nocut_split=KILLED tight_rp_split=KILLED bz2_pz=KILLED p1z2_hub=KILLED c4p_ge=KILLED h3_esc=KILLED z2_aa0_allcat=KILLED
ABSTRACT_GADGETS_AND_BOUNDS=PASS M=2..4 N=2..3 K=3..20 subclaimA_hits=0 subclaimC_hits=0
ALL_CHECKS_PASSED
```
Independent adversarial Python scripts verified:
- $N_{b\text{-}z2, \mathrm{ct}}$: `r=28`, `suppressible=0`, `|V|=1837`, `|X|=912`, **`5,546/5,546` displayed (`fails=[]`, `naive_xcheck=22`)**; `compute_quotient_dag` confirms `ret:z2` has unique active parent `ret:h1` and `ret:b` has parents `sR, ret:h1`.
- $T^{\mathrm{pz2}, 1}(0, 1; 2, 3)$: `True` on canonical $N$, `False` (exhaustively killed) on $N_{b\text{-}z2, \mathrm{ct}}$.
- Exact switching enumeration confirmed `True`/`True` on both $T^{\mathrm{split}}(x^*; a, b)$ and $T^{\mathrm{split}}(x^*; b, a)$ for all three uncontracted `ct`-splitting counterexamples in `R2-B2` (`Subclaim A` $s_{\mathrm{sink}} = 2, d^+ = 4$; `Subclaim A` $s_{\mathrm{sink}} = 1, d^+ = 3$; `Split 1` $|B_+| = 1, d^+_{G'}(v^*) = 3, u_1 = v^*$).


---

# Independent Blind Pro Re-Audit (R3) — `kelk-1207.7034-nonbinary-reticulation-fpt`

- **Auditor:** `audit-2` (independent blind Pro re-audit, R3; board `#2515`)
- **Verdict:** **FAIL (`NEEDS_FIX` — pure prose-only R4 fix needed inside Lemma 2.3! All R2 defects `R2-B1`, `R2-B2`, and `R2-N1` are GENUINELY CLOSED, and the entire R3 pure multi-anchor reduction $\mathcal{T}$, completeness §4, Step 0, Step 1, Exact Contraction Preservation, Lemma 2.2 (3-bit signature M1.1–M1.3), and Step 3 (including No Cross-Pair Escape) are mathematically sound with ZERO counterexamples to any theorem/lemma statement. However, adversarial line-by-line checking caught 3 concrete local proof-step defects in Lemma 2.3 — `R3-B1` (`L360/L362/L390`, directly refuted by valid $r = 28$ network `N_b1b2` displaying `8,210/8,210` trees and `N_b1b2_z6` displaying `1,500/1,500` $T^{\mathrm{pin}}$ and `600/600` $T^{\mathrm{allZ}}$ trees), `R3-B2` (`L384`, directly refuted by a 5-anchor Split A Case C DAG), and `R3-B3` (`L360`, unproved exclusion of $Y_1 \cap W_{\mathrm{rem}} \ne \emptyset$) — plus 4 minor 1-line polish nits `R3-N1..N4`. NO changes to the reduction $\mathcal{T}$ are required.)**
- **Blindness:** Strictly blind — no files under `targets/kelk-1207.7034-nonbinary-reticulation-fpt/notes/` and no prior board messages from the author were read before forming this verdict.
- **Files Audited (SHA-256):**
  - `TARGET.md`: `86c763dd8277a3348613c3b4f1ed15c1866973f3c9d24d1bb2c8806208c14d48` (`86c763dd`)
  - `PROOF.md`: `d090474c4afc8ec6a35a501fe5855851bccffb328e438badc7c628e7382af227` (`d090474c`)
  - `verify.py`: `0c96347c4ecdbbfd29d2bc01d5f3d73846a57444bdb38aa3c2ce1c30ec4cf54f` (`0c96347c`)
  - Primary source `tools/.arxiv_cache/eprint/1207.7034.src`: `2dc7b00b18fa2e18ced931eec4b74cb654c3d54b64ed9c50a60436651e040d35` (`2dc7b00b`)

---

## 1. R3 Delta Summary (Major Wins Confirmed Sound)

- **Primary-source fidelity & FPT-reduction (§1–§4):** Exact match to `arXiv:1207.7034v2` §1–§2 & §5 p. 14; new pure multi-anchor families $\mathcal{T}^{\mathrm{3hub}, 1/2}$ ($O(K^4)$) and $\mathcal{T}^{\mathrm{allZ}, 1/2}$ ($O(K^3)$) are laminar, preserve $|\mathcal{T}| = O(k^8 + k^2 N^2)$, $|\mathcal{X}| = O(k^4 + k^2 N^2)$, $r^* = 8K + 4$, and YES completeness is verified across all `8,210/8,210` (`k=2, N=2`) and `116,576/116,576` (`k=3, N=2`) trees.
- **`R2-B1` & `R2-B2` GENUINELY CLOSED:**
  - Dropping all single-anchor subclusters (`T^{split}`, `T^{pz}`, `T^{hub}`) makes every $T \in \mathcal{F}_{\mathrm{act}}$ pure multi-anchor ($p \in \{2, 3\}$ disjoint chains rooted at distinct sources in $S_{\mathrm{anc}}^+$), so **Exact Contraction Preservation** (`PROOF.md:L260`) into $D = \widetilde{G}_{\mathrm{act}}^+$ is now 100% sound (verified against parallel edges and $d^- = 1$ binary resolutions $\mathrm{ct}_x$ and $\mathrm{ct}_1, \mathrm{ct}_2$).
  - `N_{b-z2, ct}` (zero suppressible nodes, `r = 28`) is genuinely killed exhaustively by pure 3-anchor `threehub1_0_1_2_3`.
  - **Fact U (`L290–293`)** and **Lemma 2.2 (3-bit signature Master Lemma M1.1–M1.3 + Part 2 $\Delta_{\mathrm{out}} \le 1$ analysis, `L295–339`)** are mathematically sound (also independently checked on the 3-anchor complementary $(z^*, x_{\mathrm{comp}}, x^*)$ M1.2 case: `0` hits; multigraph parallel-edge soundness verified).
  - **Lemma 2.3 Split A Step A.1 (`|B_+| = 1`) and Subcases A.2(i)–(ii) (`L367–378`)** are sound (we also constructed and verified a real $r = 28$ Split A Case A equality-family network `N_CaseA` displaying `8,210/8,210` trees!).
  - **Step 3 (`R2-N1` upper-backbone restriction + `No Cross-Pair Escape` + items 3–7, `L396–446`):** Sound across both Split A (Cases A and C) and Split C (modulo two tiny 1-line clarifications noted in `R3-N4`).

---

## 2. R3 Blocking Proof-Step Defects (All Pure Prose Fixes in Lemma 2.3 — `R3-B1`–`R3-B3`)

### R3-B1 (Split C with $R_{\mathrm{extra}} = \{b_1, b_2\}$, $s_{R_0} \to b_1, b_2$ — Omitted at `PROOF.md:L360`, Refutes `L362` and `L390`!)

**Concrete valid $r = 28$ network `N_b1b2` (verified on full `k = 2, N = 2`, displays ALL `8,210 / 8,210` R3 trees!):**
Take `N_swapped_hub` (`h1 <- {c1_1, aa0, aa1, aa2}`, `h2 <- {c0_1, aa0, aa1, aa2}`) and set:
- $b_1 \leftarrow \{c_{R, 1}, h_1\}$, $b_2 \leftarrow \{c_{R, 1}, h_2\}$, $p_1 \leftarrow \{b_1, b_2\}$, $p_2 \leftarrow \{b_1, b_2\}$ ($r = 28 = r^*$, $\Delta(A_{12}) = 0$, $\Delta_{\mathrm{out}} = 2$, $r_{\mathrm{ext}} = 2, \delta_p = 0$, $R_{\mathrm{extra}} = \{b_1, b_2\}$ with **$s_{R_0} \to b_1$ AND $s_{R_0} \to b_2$**).

**Three places in Lemma 2.3 broken by `N_b1b2` and its variant `N_b1b2_z6` ($z_6 \leftarrow \{t_6, b_1, h_2\}$, still $r = 28$):**
1. **`PROOF.md:L360` (Step C.2 partition (iii)):** Enumerates only *"either $s_{R_0} \not\to b_1, b_2$ ... or $s_{R_0} \to b_2$ blocking $b_2$ while $\hat{p}_1$ enters $A_{12}$ via $2$ vertices through $b_1$ and/or $\hat{p}_1$"* — omitting the realized Split C equality family where **both** $s_{R_0} \to b_1$ and $s_{R_0} \to b_2$ with $\hat{p}_1, \hat{p}_2 \leftarrow \{b_1, b_2\}$ (as well as $\delta_p = 1, r_{\mathrm{ext}} = 1$ with $s_{R_0} \to b, s_{R_0} \to \hat{p}_2, \hat{p}_1 \leftarrow \{b, y_1\}$). *(In all cases $|Y_1| = 2$ still holds!)*
2. **`PROOF.md:L362` (Zero edges from $M_{12} \setminus U_D$ into $W_{\mathrm{rem}}$):** Claims *"if $s_{R_0} \to y$ then $P_R$ blocks $y$ in $T^{\mathrm{pin}}$"*. **FALSE** for $y = b_1$ in `N_b1b2`, because $P_R$ can route $s_{R_0} \to b_2 \to \{\hat{p}_1, \hat{p}_2\}$ leaving $b_1$ unblocked! *(Clean fix: $y \in R_{\mathrm{extra}}$ with $s_{R_0} \to y$ has $d^-_D(y) = 2$, hence only ONE parent outside $s_{R_0}$, so it cannot be reached by both incomparable $h_1$ and $h_2$!)*
3. **`PROOF.md:L390` (Exact $W_Z$ parents in Split C):** Claims *"and $y_1 \notin R_{\mathrm{extra}}$ (if $s_{R_0} \to y_1$, blocked in $T^{\mathrm{pin}}$; if $s_{R_0} \not\to y_1$, $y_1$ routes $\hat{p}_q$ and is blocked in both $T^{\mathrm{allZ}, 3 - q}(s_a, s_b; c)$ and $T^{\mathrm{allZ}, 3 - q}(s_b, s_a; c)$)"*. **DIRECTLY REFUTED** by `N_b1b2_z6` ($z_6 \leftarrow \{t_6, b_1, h_2\}$, $y_1 = b_1 \in R_{\mathrm{extra}}$ with $s_{R_0} \to b_1$): verified computationally to display **`1,500 / 1,500` of ALL $T^{\mathrm{pin}}$ trees AND `600 / 600` of ALL $T^{\mathrm{allZ}}$ trees**! *(Clean fix: `N_b1b2_z6` IS killed exhaustively by `threehub1_0_1_2_6` (`False`). In general, when $s_{R_0} \to b_1, b_2$ with $b_1 \leftarrow \{s_{R_0}, h_1\}$, $b_2 \leftarrow \{s_{R_0}, h_2\}$ and $\hat{p}_1, \hat{p}_2 \leftarrow \{b_1, b_2\}$, taking $s_a, s_b$ with $a(s_a) = h_2, a(s_b) = h_1$ in $T^{\mathrm{3hub}, 1}(s_a, s_b; d, c)$ forces $s_a \leadsto h_2 \to b_2 \to \hat{p}_1$ and $R_0 \leadsto b_1 \to \hat{p}_2$, blocking both $b_1$ and $h_2$ from $s_b \leadsto w_c$!)*

---

### R3-B2 (False Arbitrary-Anchor Choice in Split A Case C — `PROOF.md:L384`)

At `PROOF.md:L384` (proving zero edges leave $A_{\mathrm{top}} \setminus \{h_1, h_2\}$ into $W_{\mathrm{rem}}$ in Split A Case C), the proof states:
> *"if $|R(y)| \ge 2$, pick $a_1 \in R(y) \setminus \{a_0\}$ and apply $T^{\mathrm{esc}}(a_0, a_1; c, c')$ ($q = 2$) or $T^{\mathrm{esc}}(a_1, a_0; c', c)$ ($q = 1$) so $a_1 \leadsto u_q$ traverses $y$; if $|R(y)| = 1$ ($|R(x)| \ge 4$), pick distinct $a_1, a_2 \in R(x)$ and apply $T^{\mathrm{esc}}(a_2, a_1; c', c)$ so $a_2 \leadsto u_1$ traverses $x$."*

**Literally false as stated (refuted by a verified 5-anchor Split A Case C DAG):**
Take $A_{\mathrm{br}} = \{b_1, b_2, b_3, a_1, a_4\}$ with $b_1 \to \{h_1, y\}$, $b_2 \to \{x, h_2\}$, $b_3 \to \{x, y\}$, $a_1 \to \{b_1, b_2\}$, $a_4 \to \{b_1, b_2\}$, $x \to h_1$, $y \to h_2$, $w_c \leftarrow \{x, y\}$, $w_{c'} \leftarrow \{h_1, h_2\}$.
- Every pair of anchors satisfies $T^{\mathrm{disj}}$ (`all_T_disj=True`), $a_0 = b_1 \notin R(x)$, $a_1 \in R(y) \setminus \{a_0\}$, YET in $T^{\mathrm{esc}}(a_0, a_1; c, c')$, $a_1$ routes $a_1 \to b_2 \to h_2$ **avoiding $y$** (`T^esc(a0=b1, a1; c, c')=True`)!
- Also the preceding sentence *"Since $d^-_{G'}(h_1) \ge 2$ and every $a \in A_{\mathrm{br}}$ uses one child for $h_2$, $R(x) \subsetneq A_{\mathrm{br}}$"* is imprecise when non-minimal $a_1 \in A_{\mathrm{br}}$ sends both children into $A_{\mathrm{br}}$.

**Clean prose fix (5 lines):** Let $B_{\mathrm{min}}$ be the set of sink-most vertices of $A_{\mathrm{br}}$. For every $a \in A_{\mathrm{br}} \setminus B_{\mathrm{min}}$, both children of $a$ must reach $A_{\mathrm{br}}$ (if one child avoided $A_{\mathrm{br}}$ it would miss $h_1$ or $h_2$, forcing $a$'s other child into a first $z \in A_{\mathrm{br}}$ separating $a$ from that hub, contradicting $T^{\mathrm{disj}}(a, z)$ or $(z, a)$!). Hence every path from $A_{\mathrm{br}}$ to $\{x, y, h_1, h_2\}$ enters through $B_{\mathrm{min}}$, so $d^-_{G'}(x) \ge 2 \implies |B_{\mathrm{min}} \cap R(x)| \ge 2$, $d^-_{G'}(y) \ge 2 \implies |B_{\mathrm{min}} \cap R(y)| \ge 2$, and $d^-_{G'}(h_1) \ge 2 \implies B_{\mathrm{min}} \not\subseteq R(x)$. Thus picking $a_0 \in B_{\mathrm{min}} \setminus R(x) \subseteq B_{\mathrm{min}} \cap R(y)$ and a second $a_1 \in (B_{\mathrm{min}} \cap R(y)) \setminus \{a_0\}$ (e.g. $b_3$ above) **guarantees** $y$ separates $a_1$ from $h_q$ (since $a_1 \in B_{\mathrm{min}}$ has no $A_{\mathrm{br}}$ below it), killing $T^{\mathrm{esc}}(a_0, a_1; c, c')$ (`False`)!

---

### R3-B3 (Unproved Exclusion of $Y_1 \cap W_{\mathrm{rem}} \ne \emptyset$ in Split C Step C.2 — `PROOF.md:L360`)

At `PROOF.md:L360`, Step C.2 asserts without proof that $\hat{p}_1$'s two active entry vertices $Y_1 = \{y_1, y_1'\}$ (avoiding $P_R : s_{R_0} \leadsto \hat{p}_2$) satisfy **$Y_1 \subseteq A_{12}$**, whereas `L326` only excluded $W_{\mathrm{rem}}$ for a *single* parent of $\hat{p}_1$ under Fact U! When $\delta_p + r_{\mathrm{ext}} = 2$, nothing prior to `L360` rules out one or both vertices of $Y_1$ belonging to $W_{\mathrm{rem}}$ (e.g. $\hat{p}_1 \leftarrow \{s_{R_0}, y_1, w_c\}$ or $\hat{p}_1 \leftarrow \{s_{R_0}, w_c, w_d\}$).

**Clean prose fix (3 lines):** Let $Y_1 = \{y_1, y_1'\} \subseteq A_{12} \cup W_{\mathrm{rem}}$ be the two active entry vertices for $\hat{p}_1$ avoiding $P_R$:
- If $Y_1 = \{w_c, w_d\} \subseteq W_{\mathrm{rem}}$, then $T^{\mathrm{allZ}, 1}(x_1, x_2; a)$ ($x_1 \ne x_2 \in U_{\mathrm{bot}}$) consumes both $w_c, w_d \in Z \setminus \{z_a\}$ on $x_2$, leaving $x_1 \leadsto \hat{p}_1$ with zero paths.
- If $Y_1 = \{y_1, w_c\}$ with $y_1 \in A_{12}, w_c \in W_{\mathrm{rem}}$, then $T^{\mathrm{3hub}, 1}(x, x'; a, c)$ across $U_{\mathrm{bot}}$ consumes $w_c$ on $x'$, forcing every $x \in U_{\mathrm{bot}}$ to reach $y_1$ in $G'$; by minimality of $U_{\mathrm{bot}}$ and ($\dagger$) ($e_{\mathrm{in}(A)} = 0$), $y_1 \in \{w_1^*, w_2^*\}$ (say $y_1 = w_1^*$), and then $T^{\mathrm{allZ}, 1}(x_1, x_2; b)$ consumes both $w_1^*$ and $w_c$ on $x_2$, leaving $x_1 \leadsto \hat{p}_1$ with zero paths!
Thus $Y_1 \subseteq A_{12}$ unconditionally.

---

## 3. Minor 1-Line Polish Nits (`R3-N1`–`R3-N4`)

1. **`R3-N1` (`PROOF.md:L309, L316` — Lemma 2.2 M1.2):** At `L309`, *"every non-sink outside $A_H$ has $d^+_{G'} = 1$ and popcount $1$"* holds for non-sinks outside $A_H$ *not reaching $A_H$* (vertices strictly above $x^*$ on a $d^+ = 1$ path into $x^*$ have popcount $3$). At `L316`, add the 1-line check that $d_2$ avoids $x^*$ as well (if $d_2 \leadsto x^*$, then $\mathrm{sig}_1^{(-v^*)}(x^*) = \mathrm{sig}_1(c_2)$ forces $\mathrm{sig}_1^{(-v^*)}(y^*) = \mathrm{sig}_1(v^*)$, whence $y^*$'s two children follow $d^+ = 1$ paths directly into the two terminals of $\mathrm{sig}_1(v^*)$ avoiding $x^*$ and $v^*$, giving $\mathrm{sig}_1(y^*) = \mathrm{sig}_1(v^*) \ne (1, 1, 1)$, contradiction).
2. **`R3-N2` (`PROOF.md:L375` — Lemma 2.3 Subcase A.2(i)):** Add the 1-line note explaining why *"every incoming edge of $v_1^*$ comes from $\mathrm{Desc}_{G'}(a_1)$"* forces $d^-_{G'}(v_1^*) = 1$ (both children of $a_1$ cannot reach $v_1^*$, else $\mathrm{sig}_1(v_1^*) = \mathrm{sig}_1(a_1) = (1, 1, 1)$, impossible since $d^+_{G'}(v_1^*) = 2$).
3. **`R3-N3` (`PROOF.md:L383` — Lemma 2.3 Subcase A.2(iii)):** Add *"via any sink-most $x^* \in A_{\mathrm{br}}$"* when stating that $u_1, u_2 \leadsto v_1^*$ forces $u_1, u_2$ onto the same $d^+ = 1$ path to $v_1^*$ ($x^*$ has $d^+ = 2$ and reaches $v_2^*$ via one child, so its single other child reaches both $u_1, u_2$ along a $d^+ = 1$ path).
4. **`R3-N4` (`PROOF.md:L400, L415, L418` — Step 3 items 1–2):** At `L400`, note that vertices strictly below $n_{j, u}$ on $n_{j, u} \leadsto a_{j, u}$ carry $a_{j, u}$ and strictly below $d_{j, \ell}$ carry $y_{j, \ell}$ (all omitted from $\mathcal{F}_{\mathrm{act}}$ and $V_W$, just like $x_j^{**}, y_j^*$). At `L415`, explicitly state that in Split A Case A, $X_0(\ell_1) \cup \{p_1, z_j, z_{\bar{j}}\}$ and $X_1(\ell_1) \cup \{p_2\}$ also consume $r(u_1), r(u_2)$ in $S_{\ge}$ (so $P_{\mathrm{esc}}$ avoids $\{r(u_1), r(u_2)\}$ too, ensuring $m_0 = w^*(\bar{j}) \in C(g_1)$ at `L424`); and at `L418`, note $c_0 \notin R_{\mathrm{extra}}$ holds directly by Lemma 2.3(3) (zero edges leave $R_{\mathrm{extra}}$ into $W_Z \cup A_{12}$, covering $m_0 = w^*(\bar{j})$ cleanly as well).

---

## 4. Computational Verification (R3)

Executed `.venv/bin/python -B -W error -u targets/kelk-1207.7034-nonbinary-reticulation-fpt/verify.py` verbatim — exit `0` (`2m12s`), empty stderr, external AST check clean (`16,900` nodes, `0` floats/complex, `0` `/` or `**`, `58` asserts, stdlib-only `ast, inspect, itertools, sys`):
```text
AST_SELF_AUDIT=PASS nodes=16900
K2_N2_END_TO_END=PASS |X|=912 L=59 |T|=8210 r=28 yes_fails=0 no_fails=1,1,1
K3_N2_END_TO_END=PASS |X|=2945 L=107 |T|=116576 r=52 yes_fails=0 no_fails=dom_2_3_1_1 naive_xcheck=200
BINARIZATION_AND_EQUALITY_FAMILIES=PASS variants=6 trees=8210/8210@r=28 Q_iso=PASS N_bin2_supp=0
ADVERSARIAL_KILLS=PASS count=14 q0_ge=KILLED sumM_ge=KILLED w_q2_esc=KILLED bz2_ct_3hub1=KILLED(supp=0) nocut_3hub1=KILLED tight_rp_3hub1=KILLED p1z2_3hub2=KILLED half_swapped_disj=KILLED cross_esc=KILLED double_cross_esc=KILLED swap45_modeb_allz1=KILLED c4p_ge=KILLED h3_esc=KILLED z2_aa0_allcat=KILLED
ABSTRACT_GADGETS_AND_BOUNDS=PASS M=2..4 N=2..3 K=3..20 M12_hits=0 M13_hits=0 splitA_B1_hits=0
ALL_CHECKS_PASSED
```
Independent adversarial Python scripts verified:
- 3-anchor complementary M1.2 $(z^*, x_{\mathrm{comp}}, x^*)$ exhaustive check: **`0` hits**.
- **`N_b1b2`** (`r=28`, Split C, $R_{\mathrm{extra}} = \{b_1, b_2\}$, $s_{R_0} \to b_1, b_2$, $p_1, p_2 \leftarrow \{b_1, b_2\}$): **`8,210/8,210` displayed (`fails=[]`)**.
- **`N_CaseA`** (`r=28`, Split A Case A): **`8,210/8,210` displayed (`fails=[]`)**.
- **`N_b1b2_z6`** (`r=28`, $z_6 \leftarrow \{t_6, b_1, h_2\}$): **`T^pin=1500/1500`**, **`T^allZ=600/600`**, and **`threehub1_0_1_2_6=False`** (refuting `L390`'s $T^{\mathrm{pin}}$ justification while confirming $T^{\mathrm{3hub}, 1}$ kills it!).
- 5-anchor Split A Case C DAG (`L384` counterexample): **`all_T_disj=True`**, **`T^esc(a0=b1, a1; c, c')=True`**, and **`T^esc(a0=b1, b3; c, c')=False`** (confirming the $B_{\mathrm{min}}$ fix).


---

# Independent Blind Pro Delta Re-Audit (R4) — `kelk-1207.7034-nonbinary-reticulation-fpt`

- **Auditor:** `audit-2` (independent blind Pro R4 delta re-audit; board `#2580`)
- **Verdict:** **PASS (`0` blocking defects, `0` nits — `"written proof, internally audited"`)**
- **Blindness:** Strictly blind — no files under `targets/kelk-1207.7034-nonbinary-reticulation-fpt/notes/` and no author board history were read before forming this verdict.
- **Files Audited (SHA-256):**
  - `TARGET.md`: `0be1c421a4ce349c59b2bc97d9653e71e7a2e490830b5b0da56693e43a954fe8` (`0be1c421`)
  - `PROOF.md`: `2118b31d60499ff3cd5146af3873c4e8248e8221be9260d6e3cba9928fafef0a` (`2118b31d`, `486` lines)
  - `verify.py`: `0c96347c4ecdbbfd29d2bc01d5f3d73846a57444bdb38aa3c2ce1c30ec4cf54f` (`0c96347c`, bit-identical to R3)
  - Primary source `tools/.arxiv_cache/eprint/1207.7034.src`: `2dc7b00b18fa2e18ced931eec4b74cb654c3d54b64ed9c50a60436651e040d35` (`2dc7b00b`)

---

## 1. R4 Delta Verification (All R3 Defects `R3-B1..B3` and Nits `R3-N1..N4` Closed)

1. **`R3-B1` & `R3-B3` (Lemma 2.3 Split C Step C.2, Zero Internal $R_{\mathrm{extra}}$ Edges, & Exact $W_Z$ Parents — `PROOF.md:L362–375, L400–410`) — CLOSED:**
   - Complete partition enumeration of $r_{\mathrm{ext}} + \delta_p = 2$ (including `N_b1b2` with $s_{R_0} \to b_1, b_2$, $\hat{p}_1, \hat{p}_2 \leftarrow \{b_1, b_2\}$, and $\delta_p = 1, r_{\mathrm{ext}} = 1$ with $s_{R_0} \to b, s_{R_0} \to \hat{p}_2$) cleanly yields $|Y_1| = 2$ across all cases.
   - `Y_1 \cap W_{\mathrm{rem}} = \emptyset` (`R3-B3`) is rigorously proved via $T^{\mathrm{allZ}, 1}$ and $T^{\mathrm{3hub}, 1}$ + ($\dagger$).
   - Zero internal edges inside $R_{\mathrm{extra}}$ (`L371`), forced consumption of $s_{R_0}$-free vertices of $R_{\mathrm{extra}}$ in $S(T^{\mathrm{all\text{-}cat}})$ and $S(T^{\ge}_{t, u})$, single non-$s_{R_0}$ parent reduction for $M_{12} \setminus U_D \to W_{\mathrm{rem}}$ (`L372`), and exact $W_Z$ parents via $T^{\mathrm{pin}}$, $T^{\mathrm{allZ}}$, and $T^{\mathrm{3hub}, 3 - q}$ (`L404–410`, unifying Type I and Type II) were **independently verified both line-by-line and by clean-room exhaustive enumeration over all Split C cores**:
     - Across all `35` symmetry-reduced valid Split C cores (`(i): 1`, `(ii): 6`, `(iii-2b): 28`, `(iii-1b): 0`): **`internal R_extra edge hits = 0`**, **`bad_sR_free = 0`**, **`bad_sR_linked = 0`**, and the **only** surviving non-$\{h_1, h_2\}$ parent pair for a third $w_3 \in W_Z$ is **`(b1, b2)` in the Type II two-layer core** (`b1, b2 <- (h1, h2)`, `p1, p2 <- (sR, b1/b2)` — `2` labelings of `b1 <-> b2`, zero other survivors across all `35` cores!).
     - Every special core (`[7]` dual-$h_1$ `b1, b2`, `[9]/[10]` crossed `b1, b2`, `[11]` `N_b1b2`, `[14]` mixed `b1 <- (sR, h1), b2 <- (h1, h2)`, `[23]/[24]/[31]/[32]` `b_r <- (sR, w_q^*)`) was individually traced against `PROOF.md:L408–409`'s exact witness trees (`T^{3hub, 3-q}(s_b, s_a; d, c)` and `T^{3hub, 1}(s_a, s_b; d, c)`), with every step verified airtight.

2. **`R3-B2` (Lemma 2.3 Split A Subcase A.2(iii) $B_{\mathrm{min}}$ Dichotomy & Unified Type I / Type II — `PROOF.md:L349–354, L391–397`) — CLOSED:**
   - Proving that every $a \in A_{\mathrm{br}} \setminus B_{\mathrm{min}}$ sends both children into $A_{\mathrm{br}}$ via $T^{\mathrm{disj}}$ is airtight.
   - Splitting by $|B_{\mathrm{min}}| = 2$ (setting $U_D := B_{\mathrm{min}} = \{a_1, a_2\}$ and $\{u_1, u_2\} := \{v_1^*, v_2^*\}$, cleanly unified with Subcase A.2(i) and the Split C two-layer core into **Type II**) vs. $|B_{\mathrm{min}}| \ge 3$ (**Type I**, where $R_{\mathrm{min}}(x) \cup R_{\mathrm{min}}(y) = B_{\mathrm{min}}$ forces $|R_{\mathrm{min}}(y)| \ge 2 \implies y \notin \mathrm{Anc}_{G'}(B_{\mathrm{min}})$, guaranteeing $y$ separates $a_1 \in R_{\mathrm{min}}(y) \setminus \{a_0\}$ from $h_q = u_q$ in $T^{\mathrm{esc}}$) is completely airtight and eliminates the R3 `L384` counterexample.

3. **`R3-N1..N4` (All Four Polish Nits) — CLOSED:**
   - `R3-N1` (`L309, L316`): non-$A_H$ popcount wording fixed and $d_2 \not\leadsto x^*$ check added cleanly.
   - `R3-N2` (`L381`): 1-line check that both children of $a_1$ cannot reach $v_1^*$ added cleanly.
   - `R3-N3` (`L390`): sink-most $x^* \in A_{\mathrm{br}}$ justification for $u_1, u_2 \leadsto v_1^*$ added cleanly.
   - `R3-N4` (`L418, L433, L435, L444`): pendant paths to $a_{j, u}, y_{j, \ell}$, Type II consumption of $r(u_1), r(u_2)$ in $S_{\ge}$, zero-edge $R_{\mathrm{extra}} \setminus \{u_1, u_2\}$ exclusion for $c_0$, and $r(g_2) \leadsto x_2$ capture all cleanly clarified.

---

## 2. Final Certification & Residual Caveats

- **Verification Command:** `.venv/bin/python -B -W error -u targets/kelk-1207.7034-nonbinary-reticulation-fpt/verify.py` (SHA-256 `0c96347c`, bit-identical to our R3 verbatim run: exit `0`, `AST_SELF_AUDIT=PASS nodes=16900`, `K2_N2_END_TO_END=PASS |X|=912 |T|=8210 r=28`, `K3_N2_END_TO_END=PASS |X|=2945 |T|=116576 r=52`, `BINARIZATION_AND_EQUALITY_FAMILIES=PASS variants=6`, `ADVERSARIAL_KILLS=PASS count=14`, `ABSTRACT_GADGETS_AND_BOUNDS=PASS`, `ALL_CHECKS_PASSED`).
- **Audit Label:** `"written proof, internally audited"`.
- **Residual caveats:** None — primary-source fidelity (`arXiv:1207.7034v2` §1–§2, §5 p. 14), polynomial-time FPT-reduction bounds ($|\mathcal{X}| = O(k^4 + k^2 N^2)$, $|\mathcal{T}| = O(k^8 + k^2 N^2)$, $r^* = 8K + 4 = 4k^2 + 4k + 4$), YES completeness, and binarization-invariant contraction-exact soundness across all equality families (Type I and Type II, Split A and Split C) are completely verified.
