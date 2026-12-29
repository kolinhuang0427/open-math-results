# Blind R1 Independent Audit (Standalone $k$-Trapezoid Bigraph Half): `saether-telle-vatshelle-jair4831-pswidth-decomp`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **`R1 PASS`** for the standalone $k$-trapezoid bigraph recognition theorem suite (**Theorem 1 [$k=2$], Theorem 2 [$k=3$], Corollary 3 [input $k$], and Proposition 6.1 [$k \ge 4$ threshold]** — 0 blocking defects, 0 mathematical nits; 1 trivial prose-polish remark `S1` in Lemma 2.2).
- **Scope Boundary (Strict L15):** Confirms explicitly that this resolves the $k$-trapezoid bigraph recognition half of Sæther–Telle–Vatshelle (*JAIR* **54**, 2015, §7 p. 79) negatively for $k = 2$, $k = 3$, and general input $k$ (**$\mathrm{NP}$-complete**, even on connected bipartite inputs), while fixed $k \ge 4$ and circular-arc bigraph recognition remain open (appropriate for a clean standalone `ktrap-bigraph-recog` publication split).
- **Verification Label:** `written proof, internally audited`

---

## 1. Audited Artifacts & SHA-256 Receipts

| Artifact | Path | SHA-256 |
|---|---|---|
| Target spec (untouched) | `targets/saether-telle-vatshelle-jair4831-pswidth-decomp/TARGET.md` | `f57639328560f6b5627420a9d7c70b6c914d5aad1fe317290d653220af924e28` |
| Proof & attack report | `targets/saether-telle-vatshelle-jair4831-pswidth-decomp/notes/attack-4-attack.md` | `f43581794283cbe9a679cb32f8d32228d3fb6d57d2c3859cf508fb3de22113af` |
| Verifier | `targets/saether-telle-vatshelle-jair4831-pswidth-decomp/notes/attack-4-verify.py` | `a8e27962d280551bdc887b5299f98a50b5c52ec5d53ca767a390b7d4cf2de10b` |
| Primary VoR PDF | Sæther, Telle & Vatshelle, *JAIR* **54** (2015), pp. 59–82 (`jair4831.pdf`, 24 pp., downloaded to scratch) | `b38d7ca04d48e72900f5ea2f97aeb977020d908bbed46f8db5281b02ce5cf9c2` |

Blindness honored: no other notes were read.

---

## 2. Primary-Source Fidelity Check (`jair4831.pdf`)

Verified verbatim against `jair4831.pdf` pp. 15–17 (printed pp. 73–75) and p. 21 (printed p. 79):
- **Definition of $k$-trapezoid (p. 73):** $k$ parallel line segments $(s_1, e_1), \dots, (s_k, e_k)$ joined by two non-intersecting polygonal paths $s$ and $e$; intersection graph of $k$-trapezoids.
- **Definition of $\mathcal{X}$ bigraph (p. 74):** $H$ is an $\mathcal{X}$ bigraph iff $H \cong G[A, \overline{A}]$ for some $G \in \mathcal{X}$ and $A \subseteq V(G)$.
- **Open question (§7, p. 79):** *"In other words, is the problem of recognizing if a bipartite input graph is a circular arc bigraph, or a $k$-trapezoid bigraph, polynomial-time solvable?"*
- **Strict vs. degenerate conventions:** Non-intersecting boundary paths $s$ and $e$ enforce $s_a^r < e_a^r$ strictly (up to relabeling $s \leftrightarrow e$); moreover, independently checked that Lemmas 2.1 and 3.1 remain valid even under the relaxed convention $s_a^r \le e_a^r$, while Lemma 3.3 produces strictly non-intersecting paths $s_z^r < e_z^r$ — so Theorems 1, 2, and Corollary 3 hold identically under both conventions and any strictly increasing parallel-line spacing $y_1 < \dots < y_k$.

---

## 3. Line-by-Line Proof Audit

1. **Lemma 2.1 (Geometric Disjointness Equivalence):** **PASS.** Piecewise-linear cross-sections $[s_a(t), e_a(t)]$ and $[s_b(t), e_b(t)]$ yield disjoint relatively open sets $U_+ = \{t : e_a(t) < s_b(t)\}$ and $U_- = \{t : e_b(t) < s_a(t)\}$; connectedness of $[1, k]$ and affineness on each $[r, r+1]$ give $T_a \cap T_b = \emptyset \iff (\forall r, e_a^r < s_b^r) \lor (\forall r, e_b^r < s_a^r)$. Exact.
2. **Lemma 2.2 (Membership in $\mathrm{NP}$):** **PASS.** Identical-rank integer compression preserves all strict $<$ and non-strict $\ge$ inequalities on each line; for arbitrary input $k$ (even encoded in binary), keeping at most $2|E(H)|$ witness lines (one with $e_x^{r_1} \ge s_y^{r_1}$ and one with $e_y^{r_2} \ge s_x^{r_2}$ per edge) and padding to $k$ by line duplication preserves every edge and non-edge exactly, yielding a polynomial-size certificate. *(Trivial style note `S1`: remove conversational `"wait:"` phrasing in lines 59–60 if copied to standalone `PROOF.md`.)*
3. **Lemma 3.1 ($C_4$-Free Incidence Poset Decomposition):** **PASS.** Connectivity of $H_G = \overline{I(G)}$ fixes the unique bipartition $\{V, E\}$. Strict partial order $\prec_P$ ($a \prec_P b \iff \forall r, e_a^r < s_b^r$) partitions $E = E_{\mathrm{up}} \sqcup E_{\mathrm{down}} \sqcup E_{\mathrm{thru}}$. Pure-source/pure-sink claim (using simplicity of $G$ and irreflexivity/transitivity of $\prec_P$) forces $V_-^* \cap V_+^* = \emptyset$, $E_{\mathrm{up}} \subseteq \binom{V_-^* \cup V_0}{2}$, $E_{\mathrm{down}} \subseteq \binom{V_+^* \cup V_0}{2}$, $E_{\mathrm{thru}} \subseteq V_-^* \times V_+^*$, and exact coordinate representations for $G_{\mathrm{up}}$ and $G_{\mathrm{down}}$ (by negating coordinates for $G_{\mathrm{down}}$). Exact.
4. **Lemma 3.2 (Universal Cores Lemma — Zero Perturbation):** **PASS.** Claim 1 (strict vertex antichain on $V_{\ge 2}$, using simplicity + $\deg_{G'}(w) \ge 2$) and Claim 2 (strict edge antichain on $E_{\ge 2}$) verified exact. The explicit tie-breaking rule ($e <_{L_r} v$ whenever $y_e^r = x_v^r$) yields an exact $k$-realizer $(L_1, \dots, L_k)$ of $I(G'[V_{\ge 2}])$ with zero perturbation needed (verified all 4 pair cases, including ruling out $e \prec_{\bigcap L_r} v$ via Claim 1 on $(u, v)$ for $u \in e \subseteq V_{\ge 2}$). Exact.
5. **Lemma 3.3 (Sufficiency from $2$-Partition into $\mathcal{D}_k$):** **PASS.** Even-integer shifts $\alpha_r(z) \in [-2M, -2]$ and reversed $\beta_r(z) \in [2, 2M]$ with $B_1 = 10M + 10, B_2 = 20M + 20$ guarantee strict $s_z^r < e_z^r$ across all 5 interval types and exact $T_v \cap T_e = \emptyset \iff v \in e$ across all 6 $(V_\pm, E)$ pair cases (the parity step $\alpha_r(v) < \alpha_r(u) + 1 \iff \alpha_r(v) \le \alpha_r(u)$ for through edges relies cleanly on $V_\pm$ being strict antichains in $I(G[V_\pm])$). Exact.
6. **Lemma 4.1 (Acyclicity for $k = 2$):** **PASS.** Elementary self-contained proof: on any cycle $C \subseteq V_{\ge 2}$, Claim 1 at $k = 2$ forces strictly opposite orderings in $x^1$ and $x^2$, preventing any edge from jumping an intermediate index, contradicting cyclicity. Exact.
7. **Lemma 4.2 ($K_{m,m}$ Pigeonhole Lemma for $k = 2, m \ge 6$):** **PASS.** $C_4$-freeness on $L \times R$ for $G_{\mathrm{up}}$/$G_{\mathrm{down}}$ plus forest edge bound $a_0 b_0 \le 2(a_0 + b_0 - 1) \iff (a_0 - 2)(b_0 - 2) \le 2$ (forbidding $a_0, b_0 \ge 4$) and all 3 cases verified exact (and exhaustively checked over all 784 partitions).
8. **Theorem 1 ($2$-Trapezoid Bigraph Recognition is $\mathrm{NP}$-Complete):** **PASS.**
   - NAE-3SAT with 3 distinct variables per clause (valid gadget preprocessing verified).
   - $m_i = \max(6, 4d_i)$, 4 vertex-disjoint $K_3$ copies per clause: simple graph $G_\Phi$, polynomial size $|V| = O(n+M), |E| = O(n+M^2)$, connected $H_{G_\Phi}$ of diameter $\le 3$.
   - Completeness: NAE assignment splits every clause $K_3$ into $(2,1)$ or $(1,2)$, so $G_\Phi[V_\pm]$ are matchings; explicit $2$-realizer $(L_1, L_2)$ checked on all 5 pair classes; Lemma 3.3 produces strict integer $2$-trapezoid bigraph model.
   - Soundness: Lemma 4.2 gives $\le 1$ defector per literal set, so $\le 3$ of the 4 disjoint $K_3$'s contain a defector; surviving $K_3$ forbids all-T ($G_{\mathrm{up}}$ cycle) and all-F ($G_{\mathrm{down}}$ cycle). Exact.
9. **Lemma 5.1 (Planarity for $k = 3$):** **PASS.** Lemma 3.2 + Schnyder (1989, *Order* **5**:323–343, Thm. 4.1) gives $G'[V_{\ge 2}]$ planar; edges outside $G'[V_{\ge 2}]$ attach degree-1 leaves or isolated $K_2$'s, preserving planarity. Exact.
10. **Lemma 5.2 ($K_{m,m}$ Pigeonhole Lemma for $k = 3, m \ge 11$):** **PASS.** Planarity gives $K_{3,3}$-freeness and bipartite-planar Euler bound $a_0 b_0 \le 2(2(a_0 + b_0) - 4) \iff (a_0 - 4)(b_0 - 4) \le 8$ (valid for $a_0, b_0 \ge 2 \implies a_0 + b_0 \ge 4 \ge 3$, forbidding $a_0, b_0 \ge 7$); note that extra intra-side edges inside $L$ or $R$ in Theorem 2 do not affect Lemma 5.2 since deleting them leaves a bipartite planar subgraph on $(L \cap V_0, R \cap V_0)$. Exact (and exhaustively checked over 6,084 + 11,025 partitions).
11. **Theorem 2 ($3$-Trapezoid Bigraph Recognition is $\mathrm{NP}$-Complete):** **PASS.**
    - $m_i = \max(13, 14 d_i)$, 7 vertex-disjoint $K_5$ copies per clause (2+2+1 vertices from the 3 distinct literal sets): $T_i, F_i$ are independent in $B_i$, so intra-literal edges of $K_5$ create zero parallel edges; $G_\Phi^{(3)}$ is simple and $H_{G_\Phi^{(3)}}$ is connected of diameter $\le 3$.
    - Completeness: every NAE clause $K_5$ splits $(4,1)$ or $(3,2)$, leaving cliques of size $\le 4$ on each side. Independently verified the explicit $3$-realizer of $I(K_4)$ (`L1: 0<1<3<2`, `L2: 1<2<3<0`, `L3: 2<0<3<1`) — all 6 vertex pairs, all 15 edge pairs (strictly incomparable by max-vertex bucket vector alone!), and all 24 vertex-edge pairs hold exact; component reversal gives explicit $3$-realizers without invoking Schnyder.
    - Soundness: Lemma 5.2 gives $\le 2$ defectors per literal set, so $\le 6$ of the 7 disjoint $K_5$'s contain a defector; surviving $K_5$ forbids all-T ($G_{\mathrm{up}}$ non-planar) and all-F ($G_{\mathrm{down}}$ non-planar). Exact.
12. **Corollary 3 (Input $k$) & Proposition 6.1 ($\dim(I(K_{m,m})) \le 4$):** **PASS.** Corollary 3 follows immediately from Lemma 2.2 and Theorem 1 ($k = 2$). Proposition 6.1's explicit 4-realizer verified on all vertex, edge, and incidence pairs.

---

## 4. Verifier & Independent Checks

1. **Author's verifier executed verbatim:**
   ```sh
   .venv/bin/python -B -W error -u targets/saether-telle-vatshelle-jair4831-pswidth-decomp/notes/attack-4-verify.py
   ```
   - Exit code: `0`.
   - Verbatim stdout:
     ```text
     AST_SELF_AUDIT=PASS nodes=9591 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] | K2_MODELS_PAIRS=37152 K66_PIGEON=18/784 K5_DECOMPS=0 | K3_K5_K33_NO_3REALIZER=OK K3_MODEL_PAIRS=55272 K3_PIGEON=[(11, 6084, 72), (13, 11025, 72)] | K4_KMM_4REALIZERS=[3, 4, 5] | CAB_NEG=S2K13,compK4me,IK4_FALSE C8_2SAT_PAIRS=130 | ALL_CHECKS_PASSED
     ```
   - Audited all 1,227 lines: stdlib-only `['ast', 'sys']`, zero floats/complex, only `Add`/`Sub`/`Mult` + `USub`/`Not`.
2. **Independent multi-clause & padded-line stress checks (`audit-1`):**
   - Multi-clause $k = 2$ NAE-3SAT ($4$ vars, $5$ clauses, $m_i = 4 d_i > 6$): $|V| = 120, |E| = 972$, all $116{,}640$ pairs verified exact against Lemma 2.1.
   - Multi-clause $k = 3$ NAE-3SAT ($3$ vars, $2$ clauses, $m_i = 28 > 13$): $|V| = 168, |E| = 2{,}492$, all $418{,}656$ pairs verified exact.
   - Padded-line $k = 8$ duplication check (verifying Lemma 2.2 padding): all $418{,}656$ pairs verified exact.
