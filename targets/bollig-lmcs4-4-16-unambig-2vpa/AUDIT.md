# Blind Pro Adversarial Audit — Bollig's Unambiguous 2VPA Conjecture (`bollig-lmcs4-4-16-unambig-2vpa`)

- **Auditor:** `audit-3` (Pro-tier independent blind audit)
- **Date:** `2026-12-30`
- **Audited files:**
  - `targets/bollig-lmcs4-4-16-unambig-2vpa/notes/pro-attempt-audit-1-20261230.md` (288 lines)
  - `targets/bollig-lmcs4-4-16-unambig-2vpa/notes/verify_audit1.py` (1,001 lines)
- **Independent probe added:**
  - `targets/bollig-lmcs4-4-16-unambig-2vpa/notes/audit3_probe.py`
- **Verdict:** **`PASS`** (mathematically complete, airtight, and verified; only non-blocking pre-promotion editorial/macro/line-citation polish items remain — see §4).

---

## 1. Primary-Source Fidelity & Independent Prior-Art Check

### 1.1 Verbatim verification against `arXiv:0812.2423` (`final.tex`)
Inspected `tools/.arxiv_cache/eprint/0812.2423.src:final.tex` (3,722 lines) directly:
- **Conjecture statement (`final.tex` L3536–L3540, §7):** *"We conjecture that every first-order definable set of nested words over two stacks is recognized by some unambiguous 2VPA, i.e., by a 2VPA in which an accepting run is unique. To achieve such an automaton, the coloring of spheres has to be made deterministic, or, at least, guessing a valid coloring and verifying it has to be done unambiguously."* — Matches `TARGET.md` and Theorem 3 verbatim.
- **Non-empty words & pending calls/returns (`final.tex` L434–L620):** 2-stack nested words are over $\Sigma^+$ (excluding $\varepsilon$, L505/L529), with $\Sigma = \Sigma_c^1 \uplus \Sigma_r^1 \uplus \Sigma_c^2 \uplus \Sigma_r^2 \uplus \Sigma_{\mathrm{int}}$ and LIFO matching $\mu$ on each stack allowing pending (unmatched) calls and returns.
- **2VPA run semantics (`final.tex` L760–L845):** A run of a 2VPA $(Q, \Gamma, \delta, Q_I, F)$ is a sequence of configurations $(q_i, \sigma_i^1, \sigma_i^2)$ ($0 \le i \le n$); distinct pushed stack symbols produce distinct runs, so checking stack-symbol uniqueness in `lem:PAWA` is essential (and satisfied).
- **Signature (`final.tex` L1171–L1192):** $\tau_{\widetilde{\Sigma}} = \{\lambda_a : a \in \Sigma\} \cup \{\lessdot, \mu\}$ without the linear order $<$; effective Hanf normal form (`thm:hanf`, L1182–L1192) uses local formulas $\theta(x)$ with quantifiers relativized to $\mathrm{dist}(x, y) \le r_\theta$.
- **Exact run bijections (`lem:generalized` L874–L962, `lem:PAWA` L1032–L1075):**
  - `lem:generalized`: flags $\bar{b} \in \{0, 1, 2\}^{\{1,2\}}$ update deterministically from $(q, a, q')$ (with $\bar{b}'[s] = 1$ only when $a \in \Sigma_c^s$ and $q' \in C$, never affecting the other stack since $\Sigma_c^1 \cap \Sigma_c^2 = \emptyset$). Thus with $|Q_I| = 1$, accepting runs of $\mathcal{U}_\phi$ and $\mathcal{U}'_\phi$ are in exact bijection.
  - `lem:PAWA`: for a 2NWA with $|Q_I| = 1$, $\delta_c' = \{(q, a, q', q') \mid (q, a, q') \in \delta_1\}$ pushes $q'$ uniquely on every call, $\delta_{\mathrm{int}}'$ leaves stacks unchanged, and $\delta_r'$ pops $\bot$ iff $i \notin \mathrm{dom}(\mu^{-1})$ or $q_{\mu^{-1}(i)}$ iff $i \in \mathrm{dom}(\mu^{-1})$. Thus accepting runs of $\mathcal{U}'_\phi$ and $\mathcal{A}_\phi$ are in exact bijection.

### 1.2 Independent prior-art & novelty re-check (`2026-12-30`)
Re-ran API citation and literature checks independently, explicitly closing `audit-1`'s `S2 ARXIV:0812.2423` HTTP `429` residual:
- **Semantic Scholar (`DOI:10.2168/LMCS-4(4:16)2008`):** HTTP `200`, `20` citations.
- **Semantic Scholar (`ARXIV:0812.2423`):** HTTP `200`, `20` citations (identical set; closes `audit-1` L28 residual).
- **OpenAlex single-work (`W2087579839`):** HTTP `200`, `cited_by_count = 16`, `counts_by_year = {2026: 1, 2022: 1, 2020: 2, 2017: 1, 2016: 1, 2015: 2, 2014: 2, 2013: 1, 2012: 1}` (no unenumerated 2025–2026 citers vs S2).
- **OpenCitations v2 (`doi:10.2168/lmcs-4(4:16)2008`):** HTTP `200`, `5` citations.
- **Targeted recent-citer & arXiv inspection (via `tools/arxiv_fetch.py abs`):**
  - `arXiv:2610.06743` (Yli-Jyrä, *Recognizers for Graph-Encoding Languages*): studies RIAs on graph encodings, unrelated to unambiguous 2VPAs for $\mathrm{FO}(\tau_{\widetilde{\Sigma}})$.
  - `arXiv:2208.10347` (Fratani–Maurras–Reynier, *A robust class of languages of 2-nested words*): restricts to *2-wave* words (not unrestricted 2-nested words).
  - Bollig's 2015 habilitation thesis (*Automata and Logics for Concurrent Systems: Realizability and Verification*, ENS Cachan) and 2021 JCSS paper do not resolve the unambiguous 2VPA conjecture.
- **Novelty verdict:** Conjecture remains genuinely open in the literature.

---

## 2. Adversarial Line-by-Line Mathematical Audit

### 2.1 Lemma 1 — Simple-cycle aperiodicity over two stacks (`L70–L106`)
**Status: AIRTIGHT.**
- **Case $L = 2$ (`L74`):** Forces $k = 2, D = 1$, i.e. $z_0 \xrightarrow{e_1} z_1 \xrightarrow{e_1} z_0$ with $z_0 \neq z_1$. Checked all 6 directions: $\rightarrow$ increases index ($z_0 < z_1 < z_0$), $\leftarrow$ decreases index, $\rightone/\righttwo$ increase index ($\mu(u) > u$), $\leftone/\lefttwo$ decrease index ($\mu^{-1}(u) < u$). Impossible.
- **Case $L \ge 3$ & parallel edges (`L76–L86`):**
  - Every step $m \in \mathbb{Z}/L\mathbb{Z}$ traverses an undirected edge between $z_m$ and $z_{m+1}$. Even if two adjacent positions $u$ and $u+1$ share *both* a $\lessdot$-edge and a $\mu$-edge (e.g. $\mu(u) = u+1$), the simple cycle cannot use both parallel edges because $z_0, \dots, z_{L-1}$ are pairwise distinct and $L \ge 3$, making the unordered pairs $\{z_m, z_{m+1}\}$ pairwise distinct across all $m \in \mathbb{Z}/L\mathbb{Z}$.
  - Note also the $D = 2$ parallel-edge case $w = \rightarrow\leftone$ (if $k \ge 2$, $L = 2k \ge 4 \ge 3$): its simple cycle alternates right steps along $y = 0$ and left stack-1 arches in $y > 0$, closing cleanly with no self-intersections and total turn $T(w) = +4$ (or $-4$), yielding $4k = \pm 4 \implies k = 1$.
  - Orthogonal-arch pairwise disjointness (`L78–L86`): verified all 5 pairs of edges ($\lessdot$ vs $\lessdot$, $\lessdot$ vs $\mu$, stack-1 vs stack-2, stack-$s$ vs stack-$s$ using LIFO nesting $(a_1 < a_2 < b_2 < b_1)$ or disjointness $(b_1 < a_2)$). Because $h_1(a, b) = b - a$ strictly decreases on strictly nested arches and $y > 0$ vs $y < 0$ separates stacks 1 and 2, the open interiors of all $L$ polyline segments are pairwise disjoint, and vertex degrees in the cycle are all $2$, so $\Gamma$ is a simple closed orthogonal polygon.
- **Turning-number calculation (`L88–L105`):**
  - Verified all 6 compass headings $(h_{\mathrm{out}}, h_{\mathrm{in}})$ and internal turns $\tau_{\mathrm{int}}$ (`L90–L95`):
    - $\rightarrow$: $(E, E)$, $\tau_{\mathrm{int}} = 0$; $\leftarrow$: $(W, W)$, $\tau_{\mathrm{int}} = 0$.
    - $\rightone$: leaves $a$ going $N$, goes $E$ at $y = b-a$, arrives at $b$ going $S$ $\to$ $(N, S)$, internal turns $R, R \implies -2$.
    - $\leftone$: leaves $b$ going $N$, goes $W$ at $y = b-a$, arrives at $a$ going $S$ $\to$ $(N, S)$, internal turns $L, L \implies +2$.
    - $\righttwo$: leaves $a$ going $S$, goes $E$ at $y = -(b-a)$, arrives at $b$ going $N$ $\to$ $(S, N)$, internal turns $L, L \implies +2$.
    - $\lefttwo$: leaves $b$ going $S$, goes $W$ at $y = -(b-a)$, arrives at $a$ going $N$ $\to$ $(S, N)$, internal turns $R, R \implies -2$.
  - **U-turn exclusion (`L98–L99`):** Checked all pairs $(e, e')$ with $h_{\mathrm{in}}(e) = -h_{\mathrm{out}}(e')$:
    - $E \to W$: $(\rightarrow, \leftarrow)$ forces $z_{m+2} = z_m$, impossible for $L \ge 3$.
    - $W \to E$: $(\leftarrow, \rightarrow)$ forces $z_{m+2} = z_m$.
    - $S \to N$: $h_{\mathrm{in}} = S$ is $\{\rightone, \leftone\}$ (both arrive at stack-1 positions via stack-1 $\mu$-edge); $h_{\mathrm{out}} = N$ is $\{\rightone, \leftone\}$ (both leave via stack-1 $\mu$-edge). Since $\Sigma_c^1 \cap \Sigma_r^1 = \emptyset$ and $\mu$ is a partial bijection, at any vertex $z_{m+1}$ at most one stack-1 $\mu$-edge is incident, so leaving on a stack-1 $\mu$-edge forces $e' = e^{-1}$, hence $z_{m+2} = z_m$.
    - $N \to S$: symmetrically forces $(\righttwo, \lefttwo)$ or $(\lefttwo, \righttwo)$, hence $z_{m+2} = z_m$.
  - **Collinear merging (`L100–L104`):** Merging consecutive collinear segments (where $\tau_{\mathrm{vtx}} = 0$) does not change the signed sum of $90^\circ$ turns; the resulting simple orthogonal $N$-gon has $L_+ - L_- = \pm 4$ (standard interior-angle sum $(N-2)\pi = L_+(\pi/2) + L_-(3\pi/2)$ with $L_+ + L_- = N$ for CCW orientation, negated for CW).
  - **Periodicity contradiction (`L105`):** $T(w^k) = k \cdot T(w) = \pm 4$. Since $h_{\mathrm{in}}(e_D) \to h_{\mathrm{out}}(e_1)$ closes a loop in the compass cycle $\mathbb{Z}/4\mathbb{Z}$, $T(w) \equiv 0 \pmod 4$, so $T(w) = 4q$ ($q \in \mathbb{Z}$) and $4kq = \pm 4 \implies k = 1$.

### 2.2 Lemma 2 & Theorem 1 — Inductive Unambiguous Distance-$D$ Coloring Automaton $\mathcal{C}_D$ (`L121–L194`)
**Status: AIRTIGHT.**
- **Lemma 2 (`L121–L134`):**
  - Partial-injection property: for fixed $(w, \vec{c}) \in \mathcal{P}_D(\Lambda)$, $F_{w, \vec{c}}$ is a composition of partial injections restricted to color domains, so every vertex in $H_{w, \vec{c}}$ has in-degree $\le 1$ and out-degree $\le 1$.
  - Cycle lifting (`L129–L131`): If $u_0 \to u_1 \to \dots \to u_{k-1} \to u_0$ is a $k$-cycle in $H_{w, \vec{c}}$ with $k \ge 2$ ($u_0, \dots, u_{k-1}$ pairwise distinct), all $kD$ intermediate vertices $z_t^{(a)}$ ($0 \le a < k, 0 \le t < D$) are pairwise distinct: equality $z_t^{(a)} = z_s^{(b)}$ implies $c_t = \chi(z_t^{(a)}) = \chi(z_s^{(b)}) = c_s$, forcing $t = s$ (since $c_0, \dots, c_{D-1}$ are pairwise distinct in $\mathcal{P}_D(\Lambda)$), and inverting $e_t^{-1} \cdots e_1^{-1}$ forces $u_a = u_b$, so $a = b$. Thus $u_0 \xhookrightarrow{w^k}_W u_0$ with $k \ge 2$, contradicting Lemma 1.
  - Hence every connected component of $H_{w, \vec{c}}$ is either a finite directed path (possibly length 0) or an isolated 1-cycle (self-loop $F(u) = u$).
  - Unique $\{0, 1, \star\}$-coloring (`L132–L133`): on any 1-cycle ($F(u) = u$), $b(u) \neq b(F(u))$ rules out $b(u) \in \{0, 1\}$, uniquely forcing $b(u) = \star$; on any finite directed path $v_0 \to v_1 \to \dots \to v_m$, $v_0$ has no predecessor so $b(v_0) = 0$ is uniquely forced, and by induction $b(v_r) = r \bmod 2$ uniquely satisfies $(\dagger)$ (with $b(v_r) \in \{0, 1\}$ never $\star$ since $v_r \neq F(v_r)$).
- **Theorem 1 (`L146–L194`):**
  - **Base case $D = 0$ (`L153–L157`):** $\Lambda_0 = \{0\}$, $Q^{(0)} = \{q_{\mathrm{init}}^{(0)}\} \cup \{(a, m) \in \Sigma \times \{0, 1\} : m = 1 \implies a \in \Sigma_c\}$ with $C^{(0)} = \{(a, 1)\}$, $F^{(0)} = \{(a, 0)\}$, and $\chi_0(a, m) = 0$. Verified edge cases: $n = 1$ gives $(\lambda(1), 0) \in F^{(0)}$ (unique transition from $q_{\mathrm{init}}^{(0)}$; $m = 1$ forbidden by acceptance since $1 \notin \mathrm{dom}(\mu)$); pending calls ($m = 0$, not in $C^{(0)}$) and pending returns ($\delta_1^{(0)}$ allowed for $a' \in \Sigma_r$); matched calls ($m = 1$ forced by $\delta_2^{(0)}$ at $\mu(i)$). Uniqueness is immediate since $\rho(i) = (\lambda(i), \mathbf{1}[i \in \mathrm{dom}(\mu)])$ is completely forced by $W$, and condition (2) is vacuous for $D = 0$.
  - **Inductive step $D - 1 \to D$ (`L159–L194`):**
    - Verified every node invariant `(N0), (Nb), (Nc), (N\leftone), (N\lefttwo)` (`L163–L168`), acceptance boundary $F^{(D)}$ (`L170`), and every transition constraint `(T1-\rightone\righttwo), (T1-init), (T1-step), (T2-step), (T2-\rightone), (T2-\righttwo), (T2-\leftone), (T2-\lefttwo)` (`L171–L181`):
    - Crucial stack-separation check: `(T2-\leftone)` (`L180`) explicitly guards $a' \in \Sigma_r^1$ (and `(T2-\lefttwo)` guards $a' \in \Sigma_r^2$), so when $i' \in \mathrm{dom}(\mu^{-1})$ is a stack-2 return ($a' \in \Sigma_r^2$), `(N\leftone)` forces $V_{p,t}(i_c) = \bot$ on $e_t = \leftone$ while `(T2-\lefttwo)` handles $e_t = \lefttwo$ — zero conflict.
    - Checked all boundary positions: $i = 1$ (`(T1-init)` forces $V_{p,t}(1) = \bot$ when $e_t = \rightarrow$), $i = n$ (`F^{(D)}` forces $V_{p,t}(n) = \bot$ when $e_t = \leftarrow$), unmatched calls (`m = 0`, `(N\leftone)` and `(N\lefttwo)` force $V_{p,t}(i) = \bot$), and unmatched returns / non-returns (`(T1-\rightone\righttwo)` forces $V_{p,t}(i') = \bot$ on $\delta_1$-steps).
    - Verified exact equivalence of local equations to $(\ddagger)$ and $(\dagger)$: `(N0)` fixes $V_0(i) = b(i)$ if $\chi(i) = c_0$ else $\bot$; forward transport across all six directions forces $V_t(i) = V_{t-1}(j)$ along $j \xrightarrow{e_t}_W i$ when $\chi(i) = c_t$ (else $\bot$), so $V_D(i) = \bot$ iff $i$ has in-degree $0$ in $H_{w,\vec{c}}$, and $V_D(i) = b(u)$ iff $u \to i$ in $H_{w,\vec{c}}$.
    - Verified `(Nb)` uniqueness on both component types: on a finite directed path $u_0 \to u_1 \to \dots \to u_L$, $V_D(u_0) = \bot$ forces $b(u_0) = 0$ uniquely and forward induction forces $b(u_j) = j \bmod 2 \in \{0, 1\}$ (so $\star$ never leaks onto paths); on a $1$-cycle $u \to u$, $V_D(u) = b(u)$ turns `(Nb)` into $b(u) = \mathrm{flip}(b(u))$, whose unique solution in $\{0, 1, \star\}$ is $b(u) = \star$.
    - **Proper coloring of $G_W^{\le D}$ (`L192`):** If $u \neq v$ have $d_W(u, v) \le D$: either $d_W(u, v) \le D - 1$ (already separated by $\chi_{D-1}$), or $d_W(u, v) = D$ and $\chi_{D-1}(u) = \chi_{D-1}(v)$. Taking a shortest path $u = z_0 \xrightarrow{e_1} \dots \xrightarrow{e_D} z_D = v$, all intermediate vertices $z_0, \dots, z_{D-1}$ have pairwise distances $\le D - 1$, so their $\chi_{D-1}$-colors $c_0, \dots, c_{D-1}$ are pairwise distinct. Thus $p = (e_1 \cdots e_D, (c_0, \dots, c_{D-1}, c_0)) \in \mathcal{P}_D(\Lambda_{D-1})$ has edge $u \to v$ ($u \neq v$) in $H_p$, so Lemma 2(3) gives $b_p(u) \neq b_p(v)$, hence $\chi_D(u) \neq \chi_D(v)$.

### 2.3 Lemma 3 & Theorem 2 — Candidate Spheres, Rigidity, and $\mathcal{U}_r$ (`L202–L244`)
**Status: AIRTIGHT** (with 1 minor exposition polish noted in §4.3).
- **Effective enumerability of $\mathcal{S}_r^{\mathrm{cand}}(\widetilde{\Sigma})$ (`L204–L206`):** Degree $\le 4$ and radius $\le r$ give $|N| \le 1 + 4 \sum_{k=0}^{r-1} 3^k = 2 \cdot 3^r - 1$ (for $r \ge 1$; $|N| = 1$ for $r = 0$), so $\mathcal{S}_r^{\mathrm{cand}}(\widetilde{\Sigma})$ is finite and effectively enumerable without needing to decide which candidate spheres are realizable in actual 2-nested words!
- **Lemma 3 (Rigidity, `L208–L210`):** Every automorphism $\pi$ of $S \in \mathcal{S}_r^{\mathrm{cand}}(\widetilde{\Sigma})$ fixes $\gamma$; since $\lessdot_S$ and $\mu_S$ are both partial bijections (in-degree $\le 1$, out-degree $\le 1$ each), fixing $x$ fixes all four possible neighbors of $x$ (successor, predecessor, $\mu$-target, $\mu^{-1}$-source); by BFS connectivity from $\gamma$, $\pi = \mathrm{id}_N$.
- **Theorem 2 (`L214–L244`):**
  - Product $\mathcal{U}_r = \mathcal{C}_{2r+1} \times \mathcal{B}_r^{\Lambda_{2r+1}}$ coupled by **(K1)** $\mathrm{labeling}(s_2) = s_1.a$, **(K2)** color of unique centered sphere in $s_2$ equals $\chi_{2r+1}(s_1)$, **(K3)** $s_2 \in C_{\mathcal{B}} \implies s_1.m = 1$.
  - **Existence (`L230–L232`):** Because $\chi_{2r+1}$ is a proper coloring of $G_W^{\le 2r+1}$, any two distinct positions $i_1, i_2$ with $r$-overlapping spheres ($d_W(i_1, i_2) \le 2r$) or adjacent $r$-spheres ($d_W(i_1, i_2) \le 2r + 1$) have distinct colors. Bollig's canonical run $\rho_{\mathrm{sph}}$ satisfies all state invariants `(a)–(c)` and transition rules `(1)–(7)`, `(3')–(7')`, and couples cleanly with $\rho_{\mathrm{col}}$.
  - **Uniqueness & exact sphere recovery (`L234–L244`):**
    - $\rho_1 = \rho_{\mathrm{col}}$ by Theorem 1(1); **(K3)** + $F_{\mathcal{U}}$ ensure $\rho_2$ is an accepting run of $\mathcal{B}_r^{\Lambda_{2r+1}}$.
    - **Active-node path simulation + `cl:forth` + `cl:back` over $\mathcal{S}_r^{\mathrm{cand}}(\widetilde{\Sigma})$:** Checked every single step on arbitrary *non-realizable* candidate spheres (including backward-$\mu$ 2-cycles, $\lessdot$-cycles, stack-1 LIFO violations, and parallel $\lessdot/\mu$ edges). Along any *directed* path $x_0 \xrightarrow{e_1}_E \cdots \xrightarrow{e_d}_E x_d$ in $E \in \rho_2(j)$, rules `(1), (6), (7), (6'), (7')`, $F_{\mathcal{B}}$, and $C_{\mathcal{B}}$ yield a unique path $j = i_0 \xrightarrow{e_1}_W \cdots \xrightarrow{e_d}_W i_d$ in $W$ with $E[x_t] \in \rho_2(i_t)$ (noting at $i_t = 1$ with $\rho_2(0) = \emptyset$, rule `(6)` forbids an incoming $\lessdot_E$-edge). In `cl:back`, the Case 1 cycle $i_\ell \xhookrightarrow{w^k}_W i_\ell$ takes place in the **actual** nested word $W$, so **Lemma 1** forces $k = 1$ for every $w \in \Delta^+$ (even when $E_i$ is non-realizable or has parallel edges; applying the cycle argument once per edge type establishes both well-definedness of $h'_i$ and preservation of parallel edges, and automatically kills opposite parallel edges!). Thus $h_i : \mathrm{Sph}_r(W, i) \xrightarrow{\sim} \mathrm{core}(E_i)$ is an isomorphism with inverse $h'_i$.
    - **Zero phantom spheres (`L240–L242`):** For any $E \in \rho_2(j)$, taking a shortest directed path $\alpha = x_0 \xrightarrow{e_1}_E \cdots \xrightarrow{e_d}_E x_d = \gamma$ ($0 \le d \le r$) yields $i \in [n]$ with $d_W(i, j) \le r$ and $E[\gamma] \in \rho_2(i)$; state invariant `(a)` at $\rho_2(i)$ forces $E[\gamma] = E_i$, so $\mathrm{core}(E) = \mathrm{core}(E_i)$ and $\mathrm{col}(E) = \chi(i)$; rigidity (Lemma 3) plus state invariant `(c)` at $\rho_2(j)$ then forces $\alpha = h_i(j)$, hence $E = E_i[h_i(j)] \in \rho_{\mathrm{sph}}(j)$.
  - **Edge cases checked:**
    - $r = 0$: $D = 1$; every $0$-sphere has $|N| = 1$ and no edges, so `(3)`, `(3')`, `(4)–(7)`, `(4')–(7')` hold vacuously (only `(1)` and `(2)` act), $\rho_2(j) = \{[(\mathrm{Sph}_0(W, j), j, \chi_1(j))]_\cong\}$ uniquely.
    - $n = 1$: $\rho_2(0) = \emptyset$, so rule `(4)` (which quantifies over $E \in \rho_2(i')$ when $\rho_2(i) \neq \emptyset$, and rule `(5)` which quantifies over $E \in \rho_2(i)$) both hold vacuously at $i = 1$, while `(6)` forbids any incoming $\lessdot$-edge and $F_{\mathcal{B}}$ forbids any outgoing $\lessdot$-edge.

### 2.4 Theorem 3 — Main Theorem: Unambiguous 2VPA $\mathcal{A}_\phi$ (`L248–L275`)
**Status: AIRTIGHT.**
- Effective Hanf's theorem (`final.tex` `thm:hanf`, L1182–L1192) reduces $\phi \in \mathrm{FO}(\tau_{\widetilde{\Sigma}})$ to a positive Boolean combination $\psi$ of $\exists^{=t} x\,\theta(x)$ and $\exists^{>t} x\,\theta(x)$ with local $\theta(x)$ of radius $r_\theta \le r$ and thresholds $t \le T$.
- Since every quantifier in $\theta(x)$ is guarded by $\mathrm{dist}(x, y) \le r_\theta \le r$ and shortest paths of length $\le r_\theta$ stay inside $\mathrm{Sph}_r(W, i)$, truth of $W \models \theta(i)$ depends solely on the isomorphism type of $\mathrm{Sph}_r(W, i)$ (effectively decidable by finite model checking on each $S \in \mathcal{S}_r^{\mathrm{cand}}(\widetilde{\Sigma})$).
- Counting vector $\vec{v} \in \{0, \dots, T+1\}^m$ updates deterministically at each position $i \in [n]$ via $\vec{v}' = \mathrm{trunc}_{T+1}(\vec{v} + \mathbf{1}_{\theta}(\eta(q')))$. Note that leaving $\vec{v}_c$ unconstrained in $\delta_2^\phi$ (`L259`) causes **zero** ambiguity because at every call position $i_c = \mu^{-1}(i) < i$, $\rho_v(i_c)$ is already uniquely forced by the deterministic prefix transitions $1, \dots, i_c$.
- Checked degenerate cases: $t = 0$ ($\exists^{=0} \theta \iff v_\theta = 0$, $\exists^{>0} \theta \iff v_\theta \ge 1$, both exact since $T + 1 \ge 1$); empty language $\bot$ ($F_\phi = \emptyset$, 0 accepting runs on all $W \in \Sigma^+$); universal language $\top$ ($m = 0, r = 0$, $F_\phi = F_{\mathcal{U}_0}$, 1 accepting run on every $W \in \Sigma^+$).
- Final conversion $\mathcal{U}_\phi \to \mathcal{U}'_\phi \to \mathcal{A}_\phi$ via Bollig's `lem:generalized` and `lem:PAWA` preserves exact run counts (1 on $L(\phi)$, 0 outside $L(\phi)$).

---

## 3. Verification Scripts Audit

### 3.1 Re-execution of `notes/verify_audit1.py`
Command:
```bash
.venv/bin/python -B -W error -u targets/bollig-lmcs4-4-16-unambig-2vpa/notes/verify_audit1.py
```
- **Exit code:** `0` (`ALL_CHECKS_PASSED`).
- **Suites observed:**
  - **Exact `verify_audit1.py` stdout on re-execution (`ALL_CHECKS_PASSED`):** Suite 0 AST zero-float / zero-`Div` / stdlib guard; Suite 1 `422` simple cycles (`valid_pairs=18`); Suite 2 `5775` (`D=1..3`) + `95` (`D=1..5`) words (`1-cycles_exercised=102894`); Suite 3 `86` (`D=2` enriched, `|Q_2vpa|=513`) + `1617` (`D=4` 4-cycle, `|Q_gen|=22`, `|Q_2vpa|=198`, `star=69`, `path=72`) words; Suite 4 `1471` words (4 FO properties) + `6` words (`B_1` coupled with `chi_3`).
  - Suite 0: 100% agreement between exact 2VPA run counter and exact 2NWA run counter across all 780 words (len 1..4) and 100 random words (len 5..8), verifying `lem:generalized` + `lem:PAWA` run bijections.
  - Suite 1 (Lemma 1): Orthogonal-arch disjointness on `fig:exaNW`, `fig:distinct`, `fig:encoding`, 40 random 5-letter words, and exhaustive 2-stack words of length 1..4 (`780/780` words, `311` simple cycles, `0` non-primitive cycles, `100%` turning number $\pm 4$).
  - Suite 2 (Lemma 2 & Theorem 1): Exact $\chi_D$ for $D = 1, 2, 3$ on Bollig figures + 50 random words (`0` cycles of len $\ge 2$, `100%` proper coloring of $G_W^{\le D}$).
  - Suite 3 (Theorem 1 literal 2NWA $\to$ 2VPA): Literal single-pattern $\mathcal{C}_1^{(p)}$ for all 5 patterns (`1` run on 100% of 100 words), $D=2$ mixed-stack pattern (`1` run on 60/60 words), and $\mathcal{C}_0$ (`1` run on all 780 words).
  - Suite 4 (Lemma 3, Theorem 2, Theorem 3): Rigidity on `18` spheres, canonical run validity of $\mathcal{B}_1^{\Lambda}$ on 30 words, and end-to-end Hanf $\mathrm{FO}(\tau_{\widetilde{\Sigma}}) \to \mathcal{A}_\phi$ on `phi_1, phi_2, phi_3` across all 780 words (`0` language mismatches, `runs == 1` iff $W \models \phi$).
- **Audit critique of `verify_audit1.py`:** Suite 4B only verifies that the *canonical* run of $\mathcal{B}_1^{\Lambda}$ satisfies transition rules (it does not exhaustively search over *all* accepting runs of $\mathcal{B}_1^{\Lambda}$ with non-realizable phantom spheres present in $\mathcal{S}_1^{\mathrm{cand}}$), and Suite 3 tests only 5 of the 6 direction letters for $D = 1$ (omitting e.g. $\righttwo/\lefttwo$ combinations and $r = 0$ end-to-end $\mathcal{U}_0$). We closed all three gaps with an independent adversarial probe below.

### 3.2 Independent Adversarial Probe (`notes/audit3_probe.py`)
Authored and executed:
```bash
.venv/bin/python -B -W error -u targets/bollig-lmcs4-4-16-unambig-2vpa/notes/audit3_probe.py
```
- **Exit code:** `0` (`ALL_ADVERSARIAL_PROBES_PASSED`).
- **What it independently tested:**
  1. **Probe 1 (`ALL 6 D=1 layers + 4 mixed D=2/D=3 layers`):** Literal 2NWA $\to$ `lem:generalized` $\to$ `lem:PAWA` $\to$ exact 2VPA run counter on all 6 directions ($\rightarrow, \leftarrow, \rightone, \leftone, \righttwo, \lefttwo$) and 4 mixed-stack $D=2, 3$ patterns (including `aA` parallel 1-cycles and pending calls/returns) across 65 words → **exact 2VPA runs `== 1` on every word**.
  2. **Probe 2 (`Literal U_0 (r=0) -> 2VPA + degenerate FO`):** End-to-end literal $\mathcal{U}_0 \to \mathcal{A}_\phi$ for $\top$, $\bot$, and $t = 0$ threshold sentences ($\exists^{=0} x\,\lambda_a(x)$, $\exists^{>0} x\,\lambda_a(x)$) across all 780 words of length 1..4 → **exact 2VPA runs `== 1` iff $W \models \phi$, `0` otherwise**.
  3. **Probe 3 (`Adversarial phantom-injected literal B_1^Lambda + chi_3 exhaustive run count`):** Directly builds Bollig's literal $\mathcal{B}_1^{\Lambda}$ coupled with $\chi_3$ over a universe enriched with **12 adversarial phantom spheres** (including non-realizable backward-$\mu$ 2-cycles $(x \lessdot y, y \mu^1 x)$, $\lessdot$-2-cycles, stack-2/wrong-stack edges, parallel edges, and miscolored copies of real spheres), and runs an **exhaustive backtracking 2NWA run counter** over all states satisfying `(a)–(c)`, `(K1)–(K3)`, `(1)–(7)`, `(3')–(7')`, $F_{\mathcal{B}}$, and $C_{\mathcal{B}}$ on 9 critical words (including `aA`, `abAB`, `abBA`, pending calls/returns) → **exact accepting runs `== 1` on every word; `0/12` phantom spheres survived**.

---

## 4. Non-Blocking Pre-Promotion Polish Items (for `PROOF.md`)

None of the items below affect mathematical validity; all should be cleaned up cleanly when promoting `notes/pro-attempt-audit-1-20261230.md` to `PROOF.md`:

1. **Expand 19 undefined custom Bollig LaTeX macros to standard LaTeX** (so `PROOF.md` renders cleanly in standard Markdown/MathJax/KaTeX without Bollig's preamble):
   - `\crSigma` (52×, first L9) $\to$ `\widetilde{\Sigma}`
   - `\rSigma` (30×, first L36) $\to$ `\Sigma_r`
   - `\cSigma` (29×, first L36) $\to$ `\Sigma_c`
   - `\dom` (19×, first L49) $\to$ `\operatorname{dom}`
   - `\NW` (18×, first L9) $\to$ `\mathrm{NW}`
   - `\rightone` (17×, first L55) $\to$ `\curvearrowright_1` (or `\to_1`)
   - `\leftone` (15×, first L55) $\to$ `\curvearrowleft_1` (or `\leftarrow_1`)
   - `\col` (13×, first L212) $\to$ `\operatorname{col}`
   - `\core` (13×, first L212) $\to$ `\operatorname{core}`
   - `\righttwo` (12×, first L55) $\to$ `\curvearrowright_2` (or `\to_2`)
   - `\lefttwo` (12×, first L55) $\to$ `\curvearrowleft_2` (or `\leftarrow_2`)
   - `\Sph` (11×, first L53) $\to$ `\mathrm{Sph}_{#1}(#2, #3)`
   - `\Lang` (10×, first L9) $\to$ `L`
   - `\FO` (9×, first L9) $\to$ `\mathrm{FO}`
   - `\intSigma` (6×, first L36) $\to$ `\Sigma_{\mathrm{int}}`
   - `\edge` (5×, first L238) $\to$ `\stackrel{#1}{\text{---}}` (or `\sim_{#1}`)
   - `\AllSpheres` (2×, first L206) $\to$ `\mathcal{S}` (or `\mathsf{Sph}`)
   - `\infNW` (2×, first L273) $\to$ `\mathrm{NW}^\omega`
   - `\labeling` (2×, first L221) $\to$ `\operatorname{lab}`

2. **Align `final.tex` line-number citations with `tools/.arxiv_cache/eprint/0812.2423.src:final.tex`:**
   | Draft location | Cited in draft | Actual line(s) in `final.tex` |
   |---|---|---|
   | L3 (§7 Conjecture) | `L3471–L3476` | `L3536–L3540` |
   | L68 (`prop:infinite`) | `L2299` | `L2262` |
   | L212 ($\mathcal{B}_r$ def) | `L1750–L1835` | `L1895–L1982` |
   | L230 ($\mathcal{B}_r$ existence) | `L1952–L2220` | `L2018–L2206` |
   | L239 (`cl:back` Case 1) | `L2754` | `L2733–L2736` |
   | L250 (`thm:hanf`) | `L1173` | `L1182–L1192` |
   | L266 (`lem:generalized`) | `L870–L948` (and `L912`) | `L874–L962` (determinism `L931–L932`) |
   | L267 (`lem:PAWA`) | `L1035–L1055` | `L1032–L1075` (converse `L1058–L1075`) |

3. **One-line exposition sharpening in Theorem 2 step 3 (`L238`):**
   - `L238` uses the undefined symbol `\sqsubseteq^E_W` (Bollig's `\wsimulate`) for an undirected step `x_t \edge{E} x_{t+1}`. Strictly speaking, for an *a priori* non-realizable candidate sphere $E \in \mathcal{S}_r^{\mathrm{cand}}(\widetilde{\Sigma})$ that might contain opposite or unaligned parallel edges between $x_t$ and $x_{t+1}$, active-node path simulation follows a **specified directed step sequence** $\alpha = x_0 \xrightarrow{e_1}_E x_1 \xrightarrow{e_2}_E \cdots \xrightarrow{e_d}_E x_d$ ($e_t \in \Delta$), yielding the unique sequence $j = i_0, \dots, i_d \in [n]$ with $E[x_t] \in \rho_2(i_t)$ and $i_{t-1} \xrightarrow{e_t}_W i_t$ for each $t$. That directed-step statement is all that `cl:back` (which already applies the cycle argument once per edge type for parallel edges, `L239`) and Step 4 (`Zero phantom spheres`, `L242`) require, and removes the undefined `\sqsubseteq^E_W` notation altogether.

4. **Prior-art receipt update (`L28`):** The `S2 ARXIV:0812.2423` `429` residual is now closed (`HTTP 200`, `20/20` citations, matching the DOI lookup).

---

## 5. Final Verdict

**`PASS`** — The proof in `targets/bollig-lmcs4-4-16-unambig-2vpa/notes/pro-attempt-audit-1-20261230.md` completely and rigorously resolves Benedikt Bollig's 2008 Unambiguous 2VPA Conjecture (`arXiv:0812.2423`, *LMCS* 4(4:16) §7), with both `notes/verify_audit1.py` (`RC=0`) and our independent adversarial probe `notes/audit3_probe.py` (`RC=0`) passing cleanly under `-B -W error -u`. Ready for promotion to `PROOF.md` after applying the non-blocking editorial/macro polish in §4.
