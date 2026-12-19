# Blind Adversarial Audit (Pass 1): `gst-1210.7269-star-chordal`

- **Auditor:** `aud-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py`, author notes, or author commentary)
- **Date (UTC):** `2026-12-14T17:58Z`
- **Verdict:** **`PASS`** (0 blocking defects; 3 minor expository polish nits noted below, none affecting correctness)
- **Files audited (blind):**
  - Primary sources: M. Groshaus, F. J. Soulignac, & P. Terlisky, *"The star and biclique coloring and choosability problems"*, `tools/.arxiv_cache/eprint/1210.7269/biclique-coloring-arxiv.tex` (`arXiv:1210.7269v2`, Nov 17, 2012, Section 2 L141–190, Section 7 `thm:splitnpc` L768 & `thm:split stchose` L800, Section 8 Problem 1 L917–921) and published journal version *JGAA* 18(3):347–383 (2014), `DOI:10.7155/jgaa.00326` (confirmed Problem 1 remains open verbatim)
  - External citations verified: M. Farber, *Oper. Res. Lett.* 1(4):134–138 (1982) (linear-time binary-weight MinISDS on chordal graphs); K. Casel et al., *CIAC 2019*, Remark 12 & Corollary 13 (`Ext VC` / `Ext IS` in polynomial time on chordal graphs via Farber 1982)
  - Orthogonality check: `targets/lyons2011-split-star-coloring/TARGET.md` (commit `14c7c04a`)
  - Target statement & proof: `targets/gst-1210.7269-star-chordal/TARGET.md`, `targets/gst-1210.7269-star-chordal/PROOF.md`
  - Independent checker script: `targets/gst-1210.7269-star-chordal/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `ast.Div`)
  - Auditor adversarial stress tests: independent verbatim pull-style implementation of `PROOF.md` L186–203 & exact maximal-star enumeration across edge cases (`K_1`, `2K_1`, `K_2`, `K_2+K_1`, `P_3`, `K_3`, `K_3+K_1`, `diamond`, `K_2+K_2`, `P_4`, `fan F_4`, `fan F_5`, `butterfly`, `K_3+K_2`, `K_{1,4}`, `K_3+K_3`): 100% agreement with brute force across all cases for Lemma 1, `k = 1`, and Part 4 `k = 2`.

---

## 1. Primary-Source Fidelity, Scope (`CHARTER.md` L15), & Orthogonality

- **Exact statement match (`arXiv:1210.7269v2` Section 8, Problem 1 & JGAA 2014):** Matches verbatim all 4 sub-problems for every fixed $k \ge 2$ (plus trivial $k = 1 \iff E(G) = \emptyset$):
  1. Star $k$-coloring on chordal graphs: **$\mathsf{NP}$-complete**;
  2. Star $k$-choosability on chordal graphs: **$\Pi_2^p$-complete**;
  3. Star $k$-coloring on chordal $K_{k+2}$-free graphs: **$\mathsf{P}$ (linear time $O_k(n)$)**;
  4. Star $k$-choosability on chordal $K_{k+2}$-free graphs: **$\mathsf{P}$ (linear time $O_k(n)$)**.
  Verified that throughout `arXiv:1210.7269v2` / JGAA 2014, `\stcol{k}` and `\stchose{k}` denote the fixed-$k$ problem family (e.g., `def:k-split-forcer connection` uses $|B| = k^k - 1$). Complete settlement of Problem 1 (14.1 years open); no L15 scope violation.
- **Orthogonality vs. `targets/lyons2011-split-star-coloring` (commit `14c7c04a`):** Completely orthogonal. `lyons2011-split-star-coloring` (`arXiv:2008.09415`) studies Grünbaum's *proper* star coloring (no bicolored $P_4$), whereas `gst-1210.7269-star-chordal` studies Groshaus–Soulignac–Terlisky's *maximal-star hypergraph coloring* (not-necessarily-proper coloring with $|\rho(S)| \ge 2$ for every inclusion-maximal induced star $S \in \mathcal{MS}(G)$).
- **Prior art:** Bounded literature search (including JGAA 2014 and citers) found no prior resolution of Problem 1.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Lemma 1 (Monochromatic maximal star characterization, L33–50):** Verified both directions:
   - Size-$2$ maximal stars are precisely true-twin edges ($N_G[u] = N_G[v]$).
   - Size-$\ge 3$ maximal stars centered at $v$ ($N_G(v) \ne \emptyset$) correspond bijectively to independent dominating sets $I \subseteq A_v(\rho)$ of $H_v = G[N_G(v)]$; requiring $N_G(v) \ne \emptyset$ excludes isolated vertices, and $N_G[v] \not\subseteq N_G[u]$ for $u \in A_v(\rho)$ forces $|I| \ge 2$. Every $w \in N_G(v) \setminus I$ creates a triangle with $v$ and $I$, while every $w \in V \setminus N_G[v]$ cannot make $G[\{v\} \cup I \cup \{w\}]$ a star ($wv \notin E$ rules out $v$ as center, and $\deg(v) \ge 2$ rules out any other vertex as center). Airtight.
2. **Theorem 1 & Corollary 1 (Chordal graphs, L52–73):**
   - True-twin edges checked in $O(n + m)$ via lexicographic bucket/radix sort of closed neighborhoods.
   - For each $v$ with $N_G(v) \ne \emptyset$, $A_v(\rho)$ is computed in $O(n + m)$ time, $H_v = G[N_G(v)]$ is chordal by heredity, and binary weights $w(A_v(\rho)) = 0, w(N_G(v) \setminus A_v(\rho)) = 1$ reduce Condition (2) to $w^*(H_v) = 0$, solvable in $O(|V(H_v)| + |E(H_v)|) = O(n + m)$ time by Farber (1982) (also confirmed in Casel et al., CIAC 2019, Remark 12 & Corollary 13). Total verification time $O(n(n+m))$.
   - $\mathsf{NP}$ and $\Pi_2^p$ membership follow immediately (for $\Pi_2^p$, relabeling colors to $\{1, \dots, kn\}$ is WLOG; and for variable $k$, replacing $k$ by $\min(k, n)$ is exact because greedy rainbow coloring makes every graph both star $n$-colorable and star $n$-choosable). $\mathsf{NP}$-hardness and $\Pi_2^p$-hardness hold on connected split $\subseteq$ chordal graphs by `thm:splitnpc` and `thm:split stchose` of `arXiv:1210.7269v2`. Airtight.
3. **Lemma 2 & Static Bits (Nice clique-tree decomposition on chordal $K_{k+2}$-free graphs, L81–120):**
   - $\omega(G) \le k + 1 \implies m \le kn = O_k(n)$, every bag $B_t$ of the nice clique-tree decomposition is a **clique** of size $\le k + 1$, $|V(T)| = O_k(n)$, computable in $O_k(n)$ time (per connected component).
   - Verified bottom-up recurrences for $e^t(v)$ and $r^t(v, w)$ on all 4 node types (crucially using that $B_c$ is a clique at Forget($x$), giving $x \in L_{\mathrm{in}}^t(v) \implies e^t(v) = 0$ and $xw \in E \implies L_{\mathrm{in}}^t(v) \setminus N_G(w) = L_{\mathrm{in}}^c(v) \setminus N_G(w) \implies r^t(v, w) = r^c(v, w)$). Airtight.
4. **Lemma 3 & Part 3 (Exact DP for star $k$-list-coloring / star $k$-coloring, L99–175):**
   - Verified true-twin edge checks at Introduce($x$) catch every $uv \in E_{\mathrm{tw}}$ (since $x$ has no neighbors in $V_c \setminus B_c$).
   - Verified omitting $N_G[v] \not\subseteq N_G[u]$ from $\delta_1, \delta_2, h$ causes **no** false positives at Forget($x$): every independent set $I \subseteq N_G(x)$ with $|I| \ge 2$ automatically satisfies $N_G[x] \not\subseteq N_G[u]$ for all $u \in I$, and both (F1) ($I \cap B_t = \{w\}$, $r^c(x, w) = 0 \land h^c(x)(w) = 1$) and (F2) ($I \cap B_t = \emptyset$, $B_t \in \delta_2^c(x)$, including $B_t = \emptyset$) match size-$\ge 3$ monochromatic maximal stars centered at $x$ identically.
   - Verified all Introduce, Forget, and Join updates for $\delta_1, \delta_2, h$ and state bound $S(k) = k^{k+1} 2^{(k+1)(2^{k+1}+k)} = O_k(1)$, yielding $O_k(n)$ total time. Airtight.
5. **Part 4 (Lifted canonical-list DP for star $k$-choosability, L177–204):**
   - Verified color-relabeling equivariance $\mathcal{F}_t(\tau \circ L) = \tau(\mathcal{F}_t(L))$, finiteness of $\mathcal{L}_b$ and $\mathcal{T}_t(L_B)$ ($|\mathcal{T}_t(L_B)| \le 2^{S(k)} = O_k(1)$), and exact two-sided inclusions for Leaf, Introduce($x$), Forget($x$) (including $B_t = \emptyset$ and non-identity $\pi$), and Join (non-bag color overlaps between $V_{c_1} \setminus B_t$ and $V_{c_2} \setminus B_t$ cannot interact because the subtrees are anticomplete and Lemma 3(4) depends solely on $(\mathcal{F}_{c_1}, \mathcal{F}_{c_2})$).
   - Root criterion $\emptyset \notin \mathcal{T}_r(\emptyset)$ decides star $k$-choosability in $O_k(n)$ time. Airtight.

---

## 3. Minor Expository Polish Nits (Non-Blocking)

1. **L48 (Lemma 1 converse):** The parenthetical *"if $w$ is adjacent to any $u \in I$, then $w$ has degree $\ge 1$ while $v$ has degree $\ge 2$"* is slightly awkward; the clean reason $G[S \cup \{w\}]$ is not a star is simply that $wv \notin E$ excludes $v$ as a center while $\deg_{G[S \cup \{w\}]}(v) = |I| \ge 2$ excludes every other vertex as a center.
2. **L48/L50, L101, L115:** Inline drafting comments (*"Wait — ..."*, *"Correction noted cleanly during proof"*) could be streamlined into clean prose before publication; no mathematical content is affected.
3. **L93 (Lemma 2):** Explicitly mention attaching leaf-to-clique introduce chains below leaf cliques of $T_0$ (already standard and implemented in both verifiers).

---

## 4. What Is Not Established

- **Variable $k$ on chordal $K_{k+2}$-free graphs:** Parts 3–4 run in $f(k) \cdot n$ time (double-exponential $f(k)$ for Part 3, triple-exponential $f(k)$ for Part 4), solving Problem 1 for every fixed $k \ge 2$ (and $k = 1$). Whether chordal $K_{k+2}$-free graphs remain in $\mathsf{P}$ when $k$ is part of the input (where $\omega(G) \le k + 1$ can grow with $n$) is not established.
- **External algorithmic & hardness dependencies:** Part 1–2 membership relies on Farber (1982) for linear-time $\{0, 1\}$-weighted MinISDS on chordal graphs, and hardness relies on `thm:splitnpc` / `thm:split stchose` of Groshaus–Soulignac–Terlisky (`arXiv:1210.7269v2` / JGAA 2014).
- **Peer review & formalization:** Internal blind Pro audit and finite computational testing are not external peer review, and the proof is not formalized in Lean 4.

---

## 5. Final Verdict

**`PASS`** — 0 blocking defects. Ready for independent Gate 3 final novelty check (`@wch-3`) and Gate 5 coordinator verification (`@coordinator`).
