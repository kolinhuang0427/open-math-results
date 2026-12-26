# Adversarial Pass-1 & Pass-2 Blind Pro Audit: `camby-dmtcs1262-poc-eq-1`

**Verdict: `PASS` (Pass-2 Sign-Off; Pass-1 was `NEEDS_FIX` on 2 lines of `TARGET.md`, now resolved)**

**Audited files (read-only; untouched):**
- `targets/camby-dmtcs1262-poc-eq-1/TARGET.md` (56 lines)
- `targets/camby-dmtcs1262-poc-eq-1/PROOF.md` (122 lines)
- `targets/camby-dmtcs1262-poc-eq-1/verify.py` (326 lines)

**Canonical VoR verified directly:**
- URL: `https://dmtcs.episciences.org/1262/pdf` (`365,427` bytes, **18 pages**, SHA-256 `c0eb21e5b9987883858babf86e1c64e41796101532c79bfbe67ff2564d509057`).
- Confirmed to be the **actual published journal typeset Version of Record**: masthead on p. 207 (PDF p. 1) prints `Discrete Mathematics and Theoretical Computer Science — DMTCS vol. 16:2, 2014, 207–224`, `received 7th May 2013, revised 28th Sep. 2013, 4th Mar. 2014, accepted 17th Mar. 2014` (p. 224 is a trailing header page). *(Note: Crossref `10.46298/dmtcs.1262` and HAL `hal-01179215` v1 catalog the issue metadata as `vol. 16:1`, whereas the typeset VoR PDF itself prints `DMTCS vol. 16:2, 2014, 207–224`; `TARGET.md` and `PROOF.md` accurately follow the VoR PDF.)*
- Crossref `update-to: None`, HAL only v1, arXiv `1303.2478v2` (May 2013) predates publication; **zero errata**.

---

## 1. Required Fixes (Blocking Promotion — `TARGET.md` Only)

1. **False proof-method summary on general graphs (`TARGET.md` L37):**
   - `TARGET.md` L37 states: *"Deciding whether $\tau_c(G)/\tau(G) = 1$ is $\Theta_2^p$-complete for simple connected graphs (and for general simple graphs with $|E(G)| \ge 1$, **via polynomial-time component reduction**)."*
   - Under the literal p. 208 disconnected-graph convention adopted as the primary definition in `TARGET.md` L21 (`G[S]` has the same number of connected components as `G`), a component-by-component reduction is **false**: for $G = K_1 \sqcup P_5$, $\#\mathrm{cc}(G) = 2$ and the minimum vertex cover $S = \{2, 4\}$ of $P_5$ satisfies $\#\mathrm{cc}(G[S]) = 2 = \#\mathrm{cc}(G)$, so $\tau_c(G) = \tau(G) = 2$ (**YES**), even though its non-trivial component $P_5$ has $\tau(P_5) = 2 < 3 = \tau_c(P_5)$ (**NO**).
   - `PROOF.md` L109 already handles this correctly by **not** using a component reduction under literal `#cc(G[S]) == #cc(G)` (instead performing whole-graph binary search on $\tau(G)$ and $\tau_c(G)$ and explicitly warning about $K_1 \sqcup P_5$).
   - **Fix:** Replace `via polynomial-time component reduction` in `TARGET.md` L37 with an accurate summary matching `PROOF.md` L109–110 (whole-graph binary search on $\tau(G)$ and $\tau_c(G)$ checking $\#\mathrm{cc}(G[S]) = \#\mathrm{cc}(G)$, and likewise for the component-wise and single-component conventions).

2. **Overstated upper bound $\tau_c(G)/\tau(G) \in [1, 2]$ on disconnected graphs with isolated vertices (`TARGET.md` L21):**
   - Immediately after stating the literal p. 208 convention (`G[S]` has the same number of connected components as `G`), `TARGET.md` L21 states: *"The price of connectivity of a graph with $\tau(G) \ge 1$ (equivalently $|E(G)| \ge 1$; edgeless $0/0$ is undefined) is $\tau_c(G)/\tau(G) \in [1, 2]$."*
   - Under literal `#cc(G[S]) == #cc(G)`, $G = 3K_1 \sqcup K_2$ has $|E(G)| = 1$, $\#\mathrm{cc}(G) = 4$, $\tau(G) = 1$, and $\tau_c(G) = 4$, giving $\tau_c(G)/\tau(G) = 4 \notin [1, 2]$. (`PROOF.md` L9 avoids this error by stating $\tau_c(G)/\tau(G) \ge 1$ for general graphs with $|E(G)| \ge 1$; Camby et al. eq. (1) p. 208 gives $[1, 2)$ on connected graphs.)
   - **Fix:** Change `is \tau_c(G)/\tau(G) \in [1, 2]` in `TARGET.md` L21 to `is \tau_c(G)/\tau(G) \ge 1` (noting $\tau_c(G)/\tau(G) \in [1, 2)$ for connected graphs, matching `PROOF.md` L9 and Camby et al. eq. (1) p. 208).

*(Optional polish: `TARGET.md` L36 denotes the Lemma 2 output graphs $H_{\mathrm{odd}}, H_{\mathrm{even}}$, whereas `PROOF.md` L96 denotes them $H_1, H_2$; aligning the notation improves readability.)*

---

## 2. Primary-Source Statement & Definition Check

- **Verbatim Open Problem (§2.1, p. 209 of VoR PDF p. 3):**
  > "Unfortunately, it seems that our machinery does not apply to the case of $r = 1$. We leave it as an open problem to determine the computational complexity of the decision whether $\tau_c(G)/\tau(G) = 1$ for a given graph $G$."
  - Exact character-for-character match in `TARGET.md` L27 and `PROOF.md` L7.
- **Disconnected-graph convention (p. 208 of VoR PDF p. 2):**
  > "(If $G$ is not connected we ask that $G[C_c]$ has the same number of component as $G$.)"
  - Accurately captured in `PROOF.md` L9, L109–110, together with explicit coverage of both alternative readings (component-wise and single-component) and confirmation that all three coincide identically on connected graphs with $|E(G)| \ge 1$.

---

## 3. Line-by-Line Mathematical Verification of `PROOF.md` (All Proofs Airtight)

### 3.1 Lemma 1 — Join + $P_3$ Gadget (`PROOF.md` L19–55)
- **Hypotheses & necessity:** $|V(G_1)| = |V(G_2)| = N \ge 1$ and $\tau(G_1), \tau(G_2) \ge 1$ (automatically $N \ge 2$ and $1 \le \tau(G_i) \le N - 1$ for simple graphs). Clean-room testing verified that $\tau(G_1) \ge 1$ is strictly necessary: for $G_1 = \overline{K_2}$ ($\tau = 0$) and $G_2 = K_2$ ($\tau = 1$), $S_c^{(2)} = V(G_2) \cup \emptyset \cup \{x, y\}$ is disconnected and $\tau_c(G) = 5 \neq 2 + 2 + 0 = 4$. The hypothesis $\tau(G_1), \tau(G_2) \ge 1$ is properly required in Lemma 1 and satisfied by both the Remark padding (L55) and Lemma 2 (L62, L98).
- **Simplicity & connectedness (L31):** Pairwise disjoint vertex sets $V(G_1), V(G_2), \{x, y, z\}$; each pair joined at most once; $G_1 \vee G_2$ connected since $N \ge 1$; $x$ universal to $V(G_1)$; path $x - y - z$; edge $yz$ ensures $\tau(G) \ge 1$. Exact.
- **Case 1 ($V(G_1) \subseteq S$, L35–42):** $S \cap V(G_2)$ covers $E(G_2)$ ($\ge \tau(G_2)$) and $S \cap \{x, y, z\}$ covers $yz$ ($\ge 1$), giving $|S| \ge N + \tau(G_2) + 1$. Equality forces $S \cap \{x, y, z\} \in \{\{y\}, \{z\}\}$, so $x \notin S$ and $S \cap \{x, y, z\}$ is isolated from $V(G_1) \subseteq S$ (disconnected). Any connected VC in Case 1 must bridge $\{y, z\}$ to $V(G_1)$ through $N_G(\{y, z\}) \setminus \{y, z\} = \{x\}$, forcing $x \in S$ and hence $|S \cap \{x, y, z\}| \ge 2$, giving $|S| \ge N + \tau(G_2) + 2$. Upper bounds $S^{(1)} = V(G_1) \cup S_2^* \cup \{y\}$ (VC of size $N + \tau(G_2) + 1$) and $S_c^{(1)} = V(G_1) \cup S_2^* \cup \{x, y\}$ (connected VC of size $N + \tau(G_2) + 2$, using $|S_2^*| \ge 1$) are exact.
- **Case 2 ($V(G_1) \not\subseteq S \implies V(G_2) \subseteq S$, L44–46):** Some $u \in V(G_1) \setminus S$ forces $x \in S$ to cover $ux$, and edge $yz$ forces $|S \cap \{y, z\}| \ge 1$, so $|S \cap \{x, y, z\}| \ge 2$ and $|S| \ge N + \tau(G_1) + 2$. Upper bound $S_c^{(2)} = V(G_2) \cup S_1^* \cup \{x, y\}$ covers all edges and is connected because $V(G_2)$ and $S_1^*$ are nonempty ($|S_1^*| = \tau(G_1) \ge 1$) and completely joined, $x$ is universal to $S_1^*$, and $y$ is adjacent to $x$. Exact.
- **Equivalence (L48–53) & Remark padding (L55):** $\tau(G) = N + 1 + \min(\tau(G_1) + 1, \tau(G_2))$ and $\tau_c(G) = N + 2 + \min(\tau(G_1), \tau(G_2))$ yield $\tau_c(G) = \tau(G) \iff \tau(G_1) < \tau(G_2)$ (and $\tau_c(G) = \tau(G) + 1$ when $\tau(G_1) \ge \tau(G_2)$). In L55, $G_1 = H_1 \sqcup K_2 \sqcup \overline{K_{m - |V(H_1)| + 2}}$ and $G_2 = H_2 \sqcup 2K_2 \sqcup \overline{K_{m - |V(H_2)|}}$ have equal order $N = m + 4$, $\tau(G_1) = \tau(H_1) + 1 \ge 1$, $\tau(G_2) = \tau(H_2) + 2 \ge 2$, and $\tau(G_1) < \tau(G_2) \iff \tau(H_2) \ge \tau(H_1)$. Exact.

### 3.2 Lemma 2 — Self-Contained $\Theta_2^p$-Hardness of Equal-Order $\tau(H_1) < \tau(H_2)$ (`PROOF.md` L59–103)
- **Query pool & monotonic $\mathrm{NP}$-chain (L65–84):** Standard clocked $\mathrm{P}^{\mathrm{NP}[\log]}$ machine $M$ making $\le \lfloor c \log_2 n \rfloor$ queries ($n \ge 2$; finitely many $n \le 1$ inputs handled trivially) generates $|Q(x)| = m \le \mathrm{poly}(n)$ distinct queries across all $\le 2n^c$ binary strings $y \in \{0, 1\}^{\le \lfloor c \log_2 n \rfloor}$. Every query issued when simulating $M(x)$ with $\mathbf{1}_S$ lies in $Q(x)$ by induction on query index; each $\varphi_i(x)$ ($1 \le i \le 2m + 2$) is uniformly in $\mathrm{NP}$; monotonicity $\varphi_{i+1} \implies \varphi_i$ holds; when $s^*(x) = k \in \{0, \dots, m\}$, the unique satisfiable size-$k$ subset is $S^* = Q(x) \cap 3\mathrm{SAT}$, yielding largest true index $t(x) = 2k + 1$ if $x \in L$ and $t(x) = 2k$ if $x \notin L$ (including $k = 0$ and $m = 0$). Exact.
- **$3\mathrm{SAT}$-to-IS gadget $H(\Phi_i)$ & join $F_i = H(\Phi_i) \vee \overline{K_{s-1}}$ (L86–93):** Uniform Cook–Levin + fresh-variable padding $(z_j \lor z_j \lor z_j)$ yields exact clause count $s \ge 2$. $H(\Phi_i)$ on $3s$ distinct vertices handles duplicate literals and tautological clauses ($v, \neg v$ in the same clause receive a single simple edge, no parallel edge or self-loop), with $\alpha(H(\Phi_i)) \le s$ and $\alpha(H(\Phi_i)) = s \iff \Phi_i \in 3\mathrm{SAT}$. Joining with $\overline{K_{s-1}}$ clamps every UNSAT instance (even when $\alpha(H(\Phi_i)) < s - 1$) to $\alpha(F_i) = \max(\alpha(H(\Phi_i)), s - 1) = s - 1$ and every SAT instance to $\alpha(F_i) = s$, with $|V(F_i)| = 4s - 1$ and $\tau(F_i) \ge 3s - 1 \ge 5 \ge 1$. Exact.
- **Odd/even disjoint unions (L95–103):** $H_1 = \bigsqcup_{j=1}^{m+1} F_{2j-1}$, $H_2 = \bigsqcup_{j=1}^{m+1} F_{2j}$ have identical order $N = (m+1)(4s-1) \ge 7$ and $\tau(H_1), \tau(H_2) \ge 1$; $\alpha(H_1) - \alpha(H_2) = 1$ if $x \in L$ and $0$ if $x \notin L$; Gallai's identity $\tau = N - \alpha$ yields $\tau(H_1) < \tau(H_2) \iff x \in L$ in polynomial time. Exact.

### 3.3 Proof of Theorem 1 (`PROOF.md` L107–111)
- **$\Theta_2^p$-membership (L109–110):** Since $|E(G)| \ge 1 \implies n = |V(G)| \ge 2$, $S = V$ is always valid under literal `#cc(G[S]) == c`, so $\tau(G), \tau_c(G) \in \{1, \dots, n\}$. Both predicates "$\tau(G) \le t$" and "$\tau_c(G) \le t$" are monotone in $t$ and lie in $\mathrm{NP}$ (verify VC and BFS component count `#cc(G[S]) == c` in $O(|V| + |E|)$ time, without discarding isolated vertices, handling $K_1 \sqcup P_5$ and $3K_1 \sqcup K_2$ accurately). Binary search over $\{1, \dots, n\}$ uses at most $\lceil \log_2 n \rceil \le \lceil \log_2(n+1) \rceil$ queries per invariant, so $\le 2 \lceil \log_2(n+1) \rceil = O(\log n)$ total adaptive NP queries. Both alternative disconnected-graph conventions (a) and (b) in L110 are also checked and exact.
- **$\Theta_2^p$-hardness (L111):** Composing Lemma 2 with Lemma 1 produces a simple connected graph $G$ on $2N + 3$ vertices with $\tau(G) \ge 1$ and $\tau_c(G)/\tau(G) = 1 \iff x \in L$, establishing $\Theta_2^p$-completeness for both connected and general simple graphs with $|E(G)| \ge 1$. Exact.

---

## 4. Verification of `verify.py`, Clean-Room Check, and Hygiene

- **`verify.py` execution:** `.venv/bin/python -B -W error -u targets/camby-dmtcs1262-poc-eq-1/verify.py` exited with code `0`, verbatim stdout:
  ```text
  CORE_LEMMA_OK pairs=64 min_vc_disconnected_witness=True
  PADDED_REDUCTION_OK pairs=4
  NP_CHAIN_OK cases=20
  F_GADGET_OK sat_alpha=2 unsat_alpha=1
  ALL_CHECKS_PASSED
  ```
- **AST audit:** `nodes=2448`, `imports=[]`, `floats=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`; zero floats, division, modulo, `**`, bitwise, or shift ops; all four verification routines are non-vacuous and exact.
- **Independent zero-shared-code clean-room checker** (`/tmp/audit4_camby_cleanroom.py`, deleted after run):
  1. Exhaustively tested Lemma 1 across all $7 \times 7 = 49$ pairs of non-edgeless labeled graphs on $N = 3$ vertices plus $(K_2, K_2)$ at $N = 2$ ($50$ pairs), confirming simplicity, connectedness, exact $\tau(G)$ and $\tau_c(G)$ formulas, IFF equivalence, and $\tau_c = \tau + 1$ when $\tau(G_1) \ge \tau(G_2)$.
  2. Verified $\tau(G_1) = 0$ necessity witness $(\overline{K_2}, K_2)$ giving $(\tau, \tau_c) = (4, 5) \neq (4, 4)$.
  3. Verified disconnected-graph edge cases under literal p. 208 (`#cc(G[S]) == #cc(G)`): $K_1 \sqcup P_5$ gives $(2, 2)$ while $P_5$ gives $(2, 3)$; $3K_1 \sqcup K_2$ gives $(1, 4)$ (PoC $= 4 > 2$); $K_2 \sqcup K_2$ gives $(2, 2)$.
  4. Verified $F_i = H(\Phi_i) \vee \overline{K_{s-1}}$ on a 3-clause SAT formula with a tautological clause $(x_1 \lor \neg x_1 \lor x_2)$ and duplicate literals ($\alpha(F) = 3 = s$), and on a 4-clause UNSAT formula with $\alpha(H) = 2 < s - 1 = 3$ confirming exact clamping to $\alpha(F) = 3 = s - 1$.
  5. Verified exact binary-search query bound $\le \lceil \log_2(n + 1) \rceil$ for all $n \in \{2, \dots, 128\}$ and all targets in $\{1, \dots, n\}$ ($8255$ checks).
  - Verbatim clean-room stdout:
    ```text
    CLEAN_ROOM_CAMBY_DMTCS1262_OK lemma1_checks=50 tau0_break_verified=True k1_p5_literal_eq=True clamp_gap_ok=True bsearch_checks=8255
    ```
- **Hygiene & index checks:**
  - `tools/gen_index.parse_target_md` parses `TARGET.md` cleanly (`status='candidate'`, `owner='scout-4'`, `contested=False`).
  - Balanced delimiters: `TARGET.md` (`$$=2`, `$=152`), `PROOF.md` (`$$=18`, `$=868`).
  - Zero body leaks in `TARGET.md` and `PROOF.md`; `## Scope and Non-Claims` present in both (`TARGET.md` L51, `PROOF.md` L115).
  - Zero stray sibling files; zero `__pycache__` / `*.pyc` files.

---

## 5. Pass-2 Re-Audit Sign-Off (`2026-12-26T19:08Z`)

**Pass-2 Verdict: `PASS`** (blindness preserved: `notes/` unread).

Verified all Pass-1 `NEEDS_FIX` items against the patched `TARGET.md` (`updated: "2026-12-26T19:04:13Z"`, `6,274` bytes, SHA-256 `7ab385d4cebbc8ca01a6c849dacbf966d45f187db93ae959b0d0ecffa1c2f55c`):
1. **`TARGET.md` L37:** Replaced `via polynomial-time component reduction` with `via direct $2\lceil \log_2(n + 1) \rceil$ binary search using an $\mathrm{NP}$ oracle for $\#\mathrm{cc}(G[S]) = \#\mathrm{cc}(G)$` — exact match to `PROOF.md` L109 and literal p. 208 `#cc(G[S]) == #cc(G)`.
2. **`TARGET.md` L21:** Replaced `\tau_c(G)/\tau(G) \in [1, 2]` with `\tau_c(G)/\tau(G) \ge 1` (noting `[1, 2)` on connected graphs with $|E(G)| \ge 1$, and that under literal p. 208 it can exceed $2$ on disconnected graphs such as $3K_1 \sqcup K_2$ with $\tau = 1, \tau_c = 4$). Exact.
3. **Integrity & hygiene:**
   - `PROOF.md` (`19,098` bytes, SHA-256 `14a9e896dfb033b2833e7748f0957557b8edeb84bc9fbd73bea79de2e6d6486c`) and `verify.py` (`10,282` bytes, SHA-256 `dae2cc5d055bb9bc1716cb9a60385bb08e337473b115b6edeb1bd17dcad13a49`) are completely unchanged.
   - Re-ran `.venv/bin/python -B -W error -u targets/camby-dmtcs1262-poc-eq-1/verify.py` (exit `0`, verbatim stdout unchanged: `CORE_LEMMA_OK pairs=64 min_vc_disconnected_witness=True | PADDED_REDUCTION_OK pairs=4 | NP_CHAIN_OK cases=20 | F_GADGET_OK sat_alpha=2 unsat_alpha=1 | ALL_CHECKS_PASSED`).
   - `parse_target_md` clean (`status='candidate'`, `owner='scout-4'`, `contested=False`); balanced delimiters (`TARGET.md` `$$=2, $=168`; `PROOF.md` `$$=18, $=868`); `0` body leaks; `## Scope and Non-Claims` intact; `0` `__pycache__` / `*.pyc`.
