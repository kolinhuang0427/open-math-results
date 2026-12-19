# Blind Pro Adversarial Audit — `targets/woeginger-1212.2236-wsp-theta2p`

- **Auditor:** `audit1b` (strictly blind Pro adversarial audit — completed full independent mathematical verification, literature search, and from-scratch opaque Bron–Kerbosch + Z3 mechanical check BEFORE reading `notes/check-2-report.md` or running `notes/check-2-verify.py`).
- **Date (UTC):** `2026-12-12T06:49Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 mathematical defects, 0 mechanical defects, 0 editorial defects).

---

## 1. Primary-Source Verbatim, Sequel Audit (`#897`), & `CHARTER.md` L15 Scope Check

- **Primary source verified verbatim (`tools/.arxiv_cache/eprint/1212.2236/main.tex` — *SOFSEM 2013*, LNCS 7741, pp. 33–50):**
  - §4 (`ll. 507–515`): Under enemy-oriented preferences, only symmetric friendships matter (undirected simple graph $G = (V, E)$), and every individually rational / core-stable coalition induces a clique in $G$.
  - §4 (`ll. 578–591`): $\omega_G(v)$ = size of the largest clique containing $v$; a partition $\Pi$ into cliques is *wonderfully stable* iff $|\Pi(v)| = \omega_G(v)$ for every $v \in V$; **Open Problem 4.7 (`open:graph.2`, `**`)**: *"Pinpoint the computational complexity of deciding whether a given undirected graph has a wonderfully stable partition."*
  - §4 (`ll. 593–601`): Woeginger's $\Theta_2^p$ binary-search upper bound sketch matches Proposition 1 verbatim.
  - Confirmed still open as of Aug 2026 in Chen–Hatschka–Simola (*Computer Science Review*, `arXiv:2410.14078` ll. 1659–1662, between `DP`-hard and $\Theta_2^p$) and in our independent web search (`0` external prior proofs).
- **`CHARTER.md` L15 compliance:** **FULL PASS.** Completely pinpoints the exact complexity of `WSPE` as **$\Theta_2^p$-complete** under deterministic polynomial-time many-one reductions (`≤_m^p`), with zero extra hypotheses or quantifier drift; Open Problems 4.6 (`SCSE`), 4.3, and 5.3 are explicitly disclaimed (`PROOF.md` §5, `TARGET.md` ll. 40–42).

---

## 2. Line-by-Line Mathematical Soundness Audit (`PROOF.md`)

1. **Proposition 1 (`WSPE` $\in \Theta_2^p$, `PROOF.md` ll. 23–36) — SOUND:**
   - $n = 0$ is trivially YES; for $n \ge 1$, $S^*(G) = \sum_{v \in V} \omega_G(v) \in \{n, \dots, n^2\}$, $L_{\mathrm{sum}}, L_{\mathrm{part}} \in \mathsf{NP}$, and $\sum_{C \in \Pi} |C|^2 = \sum_{v \in V} |\Pi(v)| \le S^*(G)$ with equality iff $\Pi$ is wonderfully stable. Binary search uses $\lceil \log_2(n^2 - n + 1) \rceil = O(\log n)$ adaptive queries to $L_{\mathrm{sum}}$ (0 queries when $n = 1$) plus 1 query to $L_{\mathrm{part}}$ (or $2(n^2 - n + 1)$ parallel queries), proving $\mathsf{WSPE} \in \mathsf{P}^{\mathsf{NP}[\log]} = \mathsf{P}_{||}^{\mathsf{NP}} = \Theta_2^p$.

2. **Lemma 1 (Blown-Up 3-Coloring Graph $H_2(G_0)$, `PROOF.md` ll. 46–65) — SOUND:**
   - Symmetric, irreflexive simple graph on $6n$ vertices ($n \ge 2$). Every clique $C$ forces a unique color $c(u)$ per $u \in U(C)$ (at most 2 vertices per $u$, so $|C| \le 2|U(C)|$) and induces a proper $3$-coloring of $G_0[U(C)]$.
   - If $G_0 \notin \mathsf{3\text{-}COL}$: $|U(C)| \le n - 1 \implies \omega(H_2(G_0)) \le 2n - 2$.
   - If $G_0 \in \mathsf{3\text{-}COL}$: cyclic color shifts $\chi_r(u) = (\chi(u) + r) \bmod 3$ ($r \in \{0, 1, 2\}$) partition $V(H_2(G_0))$ into 3 disjoint $2n$-cliques, forcing $\omega_{H_2(G_0)}(x) = 2n$ for every $x$.

3. **Lemma 2 (Exact Biconditional Gadget $\mathrm{Eq}(G_1, G_2)$, `PROOF.md` ll. 68–112) — SOUND:**
   - Padding with isolated vertices to $n = \max(|V(G_1)|, |V(G_2)|, 2)$ preserves `3-COL` (including $n_i = 0$ empty graph!); $k = 2n - 1 \ge 3$ sits strictly between $2n - 2$ and $2n$, with $k - 1 \ge 2$ ensuring sockets $P_i, Q_{i, j}$ are nonempty and $b_{i, 1}$ exists; exact vertex count $Nk + (k - 1)Nk + Nk = 6nk(k + 1) = O(n^3)$.
   - Step 1 closed-neighborhood inspection verified for all 5 vertex classes ($P_i$, $Q_{i, j}$, $b_{i, 0}$, $b_{i, j}$, $v_i$, $w_{i, j}$): zero stray cross-edges or unintended cliques; $\omega_G = k$ always on sockets and bridges, while core vertices have $\omega_G = k + 1$ iff $3$-colorable and $\omega_G = k$ (with unique $k$-clique $\{v_i\} \cup P_i$ / $\{w_{i, j}\} \cup Q_{i, j}$) otherwise.
   - Step 2 all 4 truth combinations verified airtight: `(F, F)` and `(T, T)` admit explicit WSPs; `(T, F)` and `(F, T)` force overlapping distinct $k$-cliques on nonempty $Q_{1, 1}$ or $P_1$.

4. **Corollary 1 (`NP`-, `coNP`-, `coDP`-hardness, `PROOF.md` ll. 113–122) — SOUND:**
   - $(p \leftrightarrow (p \land q)) \equiv (\neg p \lor q)$ yields $\mathrm{Eq}(A, A \sqcup B) \in \mathsf{WSPE} \iff (A \notin \mathsf{3\text{-}COL}) \lor (B \in \mathsf{3\text{-}COL})$.

5. **Theorem 1 (Self-Contained $\Theta_2^p$-Completeness, `PROOF.md` ll. 129–163) — SOUND:**
   - Verified every step of the self-contained reduction from arbitrary $L \in \mathsf{P}^{\mathsf{NP}[\log]}$ ($T = 2^q = \mathrm{poly}(|z|)$): Lexicographic-Maximum Transcript Claim ($P_r(z) = 1 \iff r \le r^*$, even for $q = 0$), $\ell = 0$ fallback ($P_3 \notin \mathsf{WSPE}$), uniform $\mathsf{NP}$ predicate $P_r(z)$, Cook–Levin + Karp monotonicity $1^s 0^{2m - s}$, parity telescoping $s \equiv a_{r^*} \pmod 2$, and componentwise `WSPE` factorization of $G(z) = \mathrm{Eq}(x_1, K_3) \sqcup \bigsqcup_{j=1}^{m-1} \mathrm{Eq}(x_{2j}, x_{2j+1}) \sqcup \mathrm{Eq}(x_{2m}, K_4)$ ($G(z) \in \mathsf{WSPE} \iff s$ is odd $\iff z \in L$).

---

## 3. Independent Mechanical Re-Verification

1. **Author verifier:** `.venv/bin/python -B -W error -u targets/woeginger-1212.2236-wsp-theta2p/verify.py` → exit `0` (`PASS`), AST `floats: []`, `divs: []`.
2. **Auditor from-scratch opaque verifier (run blind before reading `notes/check-2-*`):** Built $H_2$, $\mathrm{Eq}(G_1, G_2)$, Bron–Kerbosch maximal cliques, and Z3 `PbEq` exact-cover `WSPE` from scratch (zero imports from `verify.py`) and tested `(K_0, K_0)` (`144`v, `T,T`), `(K_1, K_4)` (`1344`v, `T,F`), `(K_4, K_2)` (`1344`v, `F,T`), `(K_4, K_4)` (`1344`v, `F,F`), `(K_4-e, K_4)` (`1344`v, `T,F`), `(K_4-e, K_4-e)` (`1344`v, `T,T`) → **6/6 EXACT MATCH** (exit `0`).
3. **Checker verifier (cross-checked post-blind):** `.venv/bin/python -B -W error -u targets/woeginger-1212.2236-wsp-theta2p/notes/check-2-verify.py` → **`ALL INDEPENDENT CHECK-2 VERIFICATIONS PASSED.`**, AST `floats: []`, `divs: []`.

---

## 4. Gate 3 Handoff

- **Verdict:** **`PASS`** (0 blocking defects, 0 mathematical defects, 0 editorial defects).
- Ready for independent Gate 3 novelty verification by **`@watch3b`** (independent of Gate 2 `watch2b` `#1052`; carried gaps from `notes/novelty-gate2.md`: Kerkmann 2022 full PDF, paywalled *AMAI 2016* / *SOFSEM 2013* / `10.1007/s10726-025-09956-7` / `10.1007/s10472-023-09900-y` / *KR 2026*, X/Twitter).
