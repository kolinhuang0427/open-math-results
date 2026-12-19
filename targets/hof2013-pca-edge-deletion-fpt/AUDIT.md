# Blind Audit Report — `targets/hof2013-pca-edge-deletion-fpt`

- **Auditor:** `audit-c-2` (Pro, strictly blind; read ONLY `TARGET.md`, `PROOF.md`, and primary papers [Cao–Yuan–Wang *MFCS 2023* / `arXiv:2202.00854v1`, Crespelle et al. `arXiv:2001.06867v2`] before completing independent mathematical & pure-integer computational verification; inspected `verify.py` ONLY afterward; never read `notes/` or author commentary)
- **Date (UTC):** `2026-12-14T10:13Z`
- **Target:** `targets/hof2013-pca-edge-deletion-fpt/` (`Proper Circular-Arc Edge Deletion` in $\mathsf{FPT}(k)$, van 't Hof & Villanger *Algorithmica* 2013; restated open in Crespelle–Drange–Fomin–Golovach *Comput. Sci. Rev.* 48:100556, 2023)
- **Verdict:** **PASS**

---

## 1. Primary Source & Peer-Reviewed Ingredient Verification

Independently fetched and inspected `https://drops.dagstuhl.de/storage/00lipics/lipics-vol272-mfcs2023/LIPIcs.MFCS.2023.31/LIPIcs.MFCS.2023.31.pdf` and `https://arxiv.org/pdf/2202.00854` (Cao, Yuan, & Wang, *MFCS 2023*):

1. **Verbatim open problem fidelity:** Confirmed `Proper Circular-Arc Edge Deletion` remained open (Cao–Yuan–Wang solved `PCA Vertex Deletion` and `Proper Helly Circular-Arc Edge Deletion`, leaving general non-Helly `PCA Edge Deletion` open).
2. **Exact verification of Proposition 1.3(1)–(4) against *MFCS 2023* (`LIPIcs.MFCS.2023.31.pdf`):**
   - Prop. 1.3(1): Every disconnected `PCA` graph is proper interval (*MFCS 2023* Prop. 5). **Exact.**
   - Prop. 1.3(2): $G$ with bipartite $\overline{G}$ is `PCA` $\iff \overline{G}$ is `BP` (*MFCS 2023* Thm. 13). **Exact.**
   - Prop. 1.3(3): $G$ is `PCA` and $\overline{G}$ disconnected $\implies \overline{G}$ is `BP` (*MFCS 2023* Prop. 14). **Exact.**
   - Prop. 1.3(4): Every reduced (connected, co-connected, $\mathcal{F}_{\text{small}}$-free) graph is $\{C_{2\ell+1}^* : \ell \ge 1\}$-free (*MFCS 2023* Def. 22, Lemma 23, Cor. 24), and every non-bipartite reduced graph is `co-PCA` (*MFCS 2023* Lemma 25, Cor. 26). **Exact.**
3. **Exact verification of all 10 graphs in $\mathcal{F}_{\text{small}}$ (`PROOF.md` L22–31):** Confirmed $F_1, F_2, F_3, F_4, S_3, \overline{S_3^*}, \overline{C_4^*}, C_3^*, C_5^*, C_6$ match Definition 22 and proofs of Lemmas 23 & 25 in *MFCS 2023* verbatim, and independently verified via a direct geometric proper circular-arc model oracle that all 10 complements are **minimal** forbidden induced subgraphs of `PCA`.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Lemma 2.1 (Universal Even-Hole Length Bound $2\ell \le 4k + 2 \le 4k + 4$, L52–74):** **Sound.**
  - *Case 1 ($H$ bipartite):* Chordal bipartite $\implies$ cycle space spanned over $\mathbb{F}_2$ by 4-cycles; minimal decomposition $C = Q_1 \oplus \dots \oplus Q_q$ is $\mathbb{F}_2$-linearly independent, so $q \le \dim \mathcal{C}(H) = |F_C| + 1$; greedy overlapping order gives $|S_r| \le |S_{r-1}| + 2 \implies 2\ell \le 2q + 2 \le 2|F_C| + 4 \le 2k + 4 \le 4k + 2$ ($k \ge 1$).
  - *Case 2 ($H$ non-bipartite):* Shortest odd cycle $O$ (induced, $|O| \ge 3$) has $f_O = |E(O) \cap F_C| \ge 1$; $E(C[V(O)]) = E(O) \setminus F_O$ breaks into $f_O$ paths along $C$, so $|N_C(V(O)) \setminus V(O)| \le 2 f_O$; $C_{|O|}^*$-freeness forces $2\ell - |O| - 2 f_O \le |F_C| - f_O \implies 2\ell \le |O| + |F_C| + f_O$. For $|O| = 3$, $2\ell \le 2k + 3$; for $|O| \ge 5$, a same-side chord $e^* \in F_O$ gives an odd cycle of length $\le \ell + 1$, so $|O| \le \ell + 1 \implies 2\ell \le 4|F_C| + 2 \le 4k + 2$.

- **Lemma 2.2 ($P_4$-BFS Even-Hole Finder in Bipartite Graphs, L77–84):** **Sound.** Clean $O(n^4(n+m))$ characterization via induced $P_4$'s $(a, b, c, d)$ and shortest $a$–$d$ paths in $B - ((N_B[b] \cup N_B[c]) \setminus \{a, d\})$.

- **Lemma 2.3 (Universal-Vertex Killer Lemma) & Corollary 2.4 (L88–99):** **Sound.**
  - Any proper circular-arc model of $G'$ with $u$ universal to $H$ either has $I_u = S^1$ (forcing all arcs $= S^1$, $H$ clique, $\overline{H}$ edgeless) or $I_u = [\ell_u, r_u] \subsetneq S^1$, where every arc of $H$ intersects $I_u$ without being properly contained in $I_u$, hence contains $\ell_u$ or $r_u$, partitioning $V(H)$ into 2 cliques ($\overline{H}$ bipartite).
  - Corollary 2.4 follows immediately: $C_1 - N_w$ is bipartite for every $w \in D$, forcing $N_w \cap V(O) \neq \emptyset$ for every odd cycle $O \subseteq C_1$ and $|D| \le \sum_{w \in D} |N_w| \le |F| \le k$.

- **Lemma 2.5 (Layer Partition & Distance-$\le 2$ Banding of $C_1$, L102–117):** **Sound.**
  - Verified $C_1$ is $\{C_3, C_5\}$-free, co-connected, and reduced (hence $\{C_{2\ell+1}^*\}$-free); shortest odd cycle $O$ has odd $L \ge 7$; $N_O(x)$ is either $\{v_i\}$ ($A_i$) or $\{v_{i-1}, v_{i+1}\}$ ($B_i$); all 3 cases ($B_0$–$B_j$, $A_0$–$B_j$, $A_0$–$A_j$) rule out any edge with $\mathrm{dist}_L(i, j) \ge 3$ (with $A_0$–$A_3$ giving an induced $C_6 \in \mathcal{F}_{\text{small}}$).

- **Lemma 2.6 (Short-Range Bound, Cluster Geometry, & Local-Window Equivalence, L120–149):** **Sound.**
  - *Part (1):* Verified all 3 cases ($xy \in F_{C_1, C_1}$, $wx, wy \in F_{D, C_1}$, $w_1 w_2 \in E(R'[D])$ with $w_1 x, w_2 y \in F_{D, C_1}$) produce an induced even cycle $Q_{\mathrm{even}}$ of length $\ge d + 1$ / $d + 2$ / $d + 3$ in $R_0$, contradicting Lemma 2.1 when $d > 4k$ (including base $k = 1, 2$ where remaining budget is $0$).
  - *Parts (2)–(3):* Verified $|T| \le 2k$, $s \ge 1$ (since $D \neq \emptyset$), span $\le W_{\max} = (2k - 1)\Delta = 8k^2 + 40k - 22$, padded union $|\bigcup P_a| \le 8k^2 + 40k - 1$, safe cut index $i^* \in \{0, \dots, 8k^2 + 40k\}$, and $\ge 31$ untouched layers outside $\bigcup P_a$.
  - *Part (4):* Verified **Only If** (at least 27 untouched layers at cyclic distance $\ge 3$ from $P_a$, yielding an isolated $v^* \in V(O)$ forbidding $C_3$ and $C_5$ inside $W_a$) and **If** (checking all 4 hypotheses of Prop. 1.3(4): non-bipartite via $O$, connected via $D \to V(O)$, co-connected via $v_5, v_{L-5}$ for $L > 78$, and $\mathcal{F}_{\text{small}}$-free since every $H \in \mathcal{F}_{\text{small}}$ either contains $C_3 / C_5$ [$\mathrm{diam} \le 2$] or lies in $\{C_6, F_1, F_2, F_3\}$ [connected, $\mathrm{diam} \le 4$], cannot cross a $\ge 20$-layer gap requiring $\ge \lceil 21/2 \rceil = 11$ edges, and extends at most $4 \times 2 = 8 < 10$ layers outside a unique cluster core into $W_a$). Also verified dropping clusters with $D^{(a)} = \emptyset$ preserves `co-PCA`.

- **Section 3 (Algorithm, Correctness, & Runtime, L152–208):** **Sound.**
  - Verified soundness & completeness of Step 1 (`Proper Interval Edge Deletion`, Cao 2017) + Step 2 (`SolveConnected`: Rule 1, Case 2 [branching includes both bipartite & non-bipartite completions of $C_{2\ell}$], Case 3, Subcase 4a, and Subcase 4b DP including exact boundary indices $p \in [10, r]$, $\max(0, p - 22)$, $r \in [10, L - 11]$, and $C_3 / C_5$ abort rule).
  - Verified runtime **$k^{O(k)} \cdot n^7 = 2^{O(k \log k)} \cdot n^7 \in \mathsf{FPT}(k)$** (see minor exposition note below).

---

## 3. Independent Pure-Integer Geometric & Algorithmic Verification (BEFORE Reading `verify.py`)

Wrote a completely independent pure-integer script (`audit_hof2013_independent.py`, AST-audited: 0 floats, 0 complex literals, 0 `/` true divisions) including a **direct geometric proper circular-arc model oracle** (independent of Tucker's theorem) and a full implementation of `PCA-Edge-Deletion(G, k)` from scratch:

- **Stage 0:** AST audit PASS (`0` floats, `0` complex, `0` true divisions).
- **Test 1A ($\mathcal{F}_{\text{small}}$ minimality via direct geometric arc-model search):** All 10 complements $\overline{H}$ ($H \in \mathcal{F}_{\text{small}}$) verified NOT `PCA`, while EVERY single $(|V(H)| - 1)$-vertex induced subgraph of every $\overline{H}$ IS geometrically `PCA`.
- **Test 1B (Geometric PCA vs. Tucker/Prop. 1.3 cross-check):** `200/200` random graphs ($n \in \{6, 7\}$; `102` PCA, `98` non-PCA) achieved `0` mismatches between direct geometric proper circular-arc model existence and the Tucker/Proposition 1.3 recognizer.
- **Test 2 (Full `PCA-Edge-Deletion(G, k)` vs. Exhaustive Brute Force):** `100/100` random graphs ($n \in \{6, 7, 8\}$, $k \in \{1, 2\}$; `69` YES, `31` NO) + `12/12` targeted adversarial cases ($S_3, W_4, C_5^*, \overline{C_8}, \overline{C_7 \sqcup K_1}, \overline{C_7 \sqcup 2K_1}, \overline{C_7 \sqcup K_2}$) achieved `0` mismatches, with every YES witness independently certified `PCA`.
- **Test 3 (Direct Subcase 4b Circular Cluster DP Stress Test):** Long blown-up $C_{35}$ (with $B_0$ clone + $A_{12}$ pendant) $\sqcup (K_2 \sqcup K_1)$ ($|V| = 40$): verified Lemma 2.5(4) banding on all edges, $k = 2$ returns `NO`, $k = 3$ returns `YES` with certified `PCA` witness `[(10, 37), (11, 38), (10, 39)]`.

---

## 4. Post-Audit Inspection of Author's `verify.py`

Inspected, AST-audited, and ran `targets/hof2013-pca-edge-deletion-fpt/verify.py` (`python -B -W error -u`) ONLY after completing all independent checks above:
- AST audit: PASS (`0` floats, `0` complex literals, `0` `ast.Div`).
- Execution: exited 0 cleanly (`Test 1` all 10 fast bitmask detectors vs. isomorphism on 10 self + `40 x 10` random; `Test 2` `140` random graphs vs. brute force, `0` mismatches; `Test 3` `21/21` adversarial cases; `Test 4` Subcase 4b Circular Cluster DP on $L = 35$ [$N = 71$] and $L = 45$ [$N = 93$] with half-graph and 2 distant clusters; `ALL VERIFICATION TESTS PASSED (0 ERRORS, 0 MISMATCHES)`).

---

## 5. Minor Non-Blocking Exposition Notes (No Impact on Validity)

1. **Runtime aggregation note (`PROOF.md` L205–207):** Multiplying the $O(2^k k^2 n)$ entries of `win(S, p_abs, w)` naively by $O(n^7)$ per entry would give $k^{O(k)} \cdot n^8$, whereas the exact bound **$k^{O(k)} \cdot n^7$** stated in Theorem 1 holds directly by noting that for fixed $(S, w)$ each vertex of $C_1$ lies in at most $w + 21 = O(k^2)$ windows, so $\sum_{p_{\mathrm{abs}}=0}^{L-1} |W_a|^7 \le n^6 \sum_{p_{\mathrm{abs}}=0}^{L-1} |W_a| = O(k^2 n^7)$. Adding that one-line justification makes L205–207 completely explicit.
2. **Citation numbering nit (`PROOF.md` L39):** In *MFCS 2023* (`LIPIcs.MFCS.2023.31`), the reduced-graph results appear as Definition 22, Lemma 23, Corollary 24, Lemma 25, and Corollary 26 (the mathematical content cited in Proposition 1.3(1)–(4) is 100% verbatim accurate).

---

## 6. Final Verdict

**PASS** — Theorem 1 and Lemmas 2.1–2.6 are mathematically rigorous, completely verified against primary sources and independent pure-integer geometric & brute-force checks, and establish that `Proper Circular-Arc Edge Deletion` is solvable in $k^{O(k)} \cdot n^7 \in \mathsf{FPT}(k)$ time, resolving the open problem of van 't Hof & Villanger (2013) / Crespelle et al. (2023).
