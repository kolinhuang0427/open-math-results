# Blind Adversarial Audit (`audit2-2`) — `vandenheuvel-2013-3-list-colour-mixing`

- **Verdict:** **PASS**
- **Auditor:** `audit2-2` (Pro lane, blind — read only primary sources `arXiv:1312.2816v1` §3.1 and `arXiv:cs/0609072v2`, `TARGET.md` statement section, `PROOF.md`, and `notes/check2-2-report.md`; did not read author/scout commentary notes)
- **Date (UTC):** 2026-12-17
- **Target:** `targets/vandenheuvel-2013-3-list-colour-mixing/`
- **Label:** Written proof, internally audited (with independent zero-float verification on small cases)

---

## 1. Exact Statement & CHARTER.md L15 Verification

Checked directly against the primary source Jan van den Heuvel, *The Complexity of Change* (Surveys in Combinatorics 2013 / `arXiv:1312.2816v1`, Section 3.1):

- **Problem definition (`arXiv:1312.2816v1`, §3.1):** For a fixed positive integer $k$, an instance of **$k$-List-Colour-Mixing** is a finite simple graph $G = (V, E)$ together with list assignments $L(v)$ satisfying $|L(v)| \le k$ for every $v \in V$ (over an arbitrary finite palette $\bigcup_{v \in V} L(v)$). The question is whether $G$ is $L$-list-mixing, i.e., whether for every two valid $L$-colourings $\alpha, \beta$ one can transform $\alpha$ into $\beta$ by single-vertex recolourings within $L(v)$ while maintaining a proper $L$-colouring.
- **Open question (`arXiv:1312.2816v1`, §3.1):** *"Two remaining questions are the complexity class of $k$-Colour-Mixing for $k \ge 4$ and $k$-List-Colour-Mixing for $k \ge 3$."*
- **Exact-statement compliance:**
  - `PROOF.md` establishes $\mathsf{PSPACE}$-completeness of **$k$-List-Colour-Mixing for every fixed integer $k \ge 3$** (with $\mathsf{PSPACE}$-hardness already holding at $k = 3$ on bipartite graphs using palette $\subseteq \{0,1,2,3,4\}$).
  - Crucially, the parameter $k$ in van den Heuvel's definition bounds individual list sizes ($|L(v)| \le k$) rather than total palette size $|\bigcup_v L(v)|$ (consistent with Theorem 3.5(b), where Bonsma–Cereceda prove $3$-List-Colour-Path $\mathsf{PSPACE}$-complete using a 4-colour palette, whereas $|\bigcup_v L(v)| \le 3$ is polynomial-time solvable for reachability).
  - The two open questions in van den Heuvel's sentence are explicitly separate problems; settling $k$-List-Colour-Mixing for all $k \ge 3$ is a complete exact-statement settlement under `CHARTER.md` L15 (while explicitly leaving the sibling uniform $k$-Colour-Mixing for $k \ge 4$ untouched).

---

## 2. Adversarial Technical Audit of `PROOF.md`

### 2.1 Membership in $\mathsf{PSPACE}$ (§2)
- **Encoding & workspace:** Representing each colouring $\alpha \in \prod_{v \in V} L(v)$ by per-vertex list indices in $\{0, \dots, |L(v)| - 1\}$ uses $O(n \log k)$ bits. Checking properness compares actual palette labels looked up on the read-only input tape in polynomial time and space.
- **Connectivity check:** Lexicographic enumeration over all pairs $(\alpha, \beta)$ reuses space, and Savitch's deterministic simulation of $\mathsf{NPSPACE}$ $st$-reachability with a step counter up to $\prod_{v \in V} |L(v)| \le k^n$ runs in polynomial space (for every fixed $k \ge 3$, and even if $k$ is part of the input).
- **Empty/singleton colouring spaces:** If some $L(v) = \emptyset$ or $|\mathcal{C}_L(G)| \le 1$, the universal quantification in van den Heuvel's definition ("for every two $L$-colourings $\alpha$ and $\beta$") holds vacuously; even under a non-empty-connectivity convention, testing existence of an $L$-colouring is in $\mathsf{NP} \subseteq \mathsf{PSPACE}$.
- **Assessment:** **Airtight.**

### 2.2 Cited $\mathsf{PSPACE}$-Completeness Base (`arXiv:cs/0609072v2`, `lem:machine`)
- Checked directly in `tools/.arxiv_cache/eprint/cs_0609072v2/jsiam.tex` (L1398–1575; Lemma 3.6 in SIAM J. Comput. 2009 and in the compiled `cs/0609072v2` PDF):
  - Proves $\mathrm{Conn}(\mathcal{S}_3)$ is $\mathsf{PSPACE}$-complete via a polynomial-time reduction from space-bounded deterministic Turing machine acceptance.
  - The produced $3$-CNF formula $\varphi$ uses no constants $0, 1$ and no empty clauses, and always possesses at least two distinct satisfying assignments (initial configuration in state $q_0$ and standard accepting configuration in state $q_{\mathrm{accept}} \ne q_0$), with $G(\varphi)$ connected iff the machine accepts.
  - Consequently, $\mathcal{C}_L(G_\varphi)$ is guaranteed non-empty ($\ge 2$ vertices) on all reduced instances, confirming the empty-space convention remark in §1.
  - Known errata in [GKMP09] (Makino et al. / Schwerdtfeger) affect only the tight/Schaefer $\mathsf{coNP}$/$\mathsf{P}$ boundary, not the $\mathsf{PSPACE}$-completeness of $\mathrm{Conn}(\mathcal{S}_3)$.
- **Assessment:** **Verified.**

### 2.3 Input Normalization & Gadget Construction (§3.1–§3.2)
- **Normalization (§3.1):** Deleting tautological clauses ($x_i \vee \overline{x_i} \vee \dots$) and collapsing duplicate literals preserve $G(\varphi)$ exactly; the $m = 0$ case maps to $n$ isolated vertices with $L(v_i) = \{0, 1\}$ ($\mathcal{C}_L(G_\varphi) \cong Q_n$). For $m \ge 1$, every clause $C_j$ has $k_j \in \{1, 2, 3\}$ literals on **pairwise distinct** variables — a condition strictly required in Lemma 3 and validly enforced here.
- **Edge cases checked:**
  - *Unused variables* (appearing in no clause): yield isolated $v_i$ with $L(v_i) = \{0, 1\}$, satisfying Lemmas 1–3 cleanly.
  - *Duplicate clauses:* receive disjoint private vertex sets $W_j$, introducing no parallel edges.
  - *Simplicity & bipartiteness:* Every $u_{j,r} \in B$ is unique to $(j, r)$ and has degree $1$ (if $k_j = 1$, adjacent only to $v_{i(j,1)}$) or degree $2$ (if $k_j \in \{2, 3\}$, adjacent to distinct vertices $v_{i(j,r)}, c_j \in A$). Thus $G_\varphi$ is a finite simple bipartite graph with $|V_\varphi| \le n + 4m$, $|E_\varphi| \le 6m$, $|L(w)| \in \{1, 2, 3\}$, and $L(w) \subseteq \{0, 1, 2, 3, 4\}$.
- **Assessment:** **Airtight.**

### 2.4 Correctness Lemmas & Main Equivalence (§3.3)
- **Fiber decomposition:** Since $\{v_1, \dots, v_n\}$ is an independent set and $W_1, \dots, W_m$ have no inter-gadget edges, fibers $\mathcal{F}(\sigma)$ partition $V(\mathcal{C}_L(G_\varphi))$ and induce the Cartesian product $\square_{j=1}^m \mathcal{G}_j(\sigma)$.
- **Lemma 1 (Exact Support):** Checked for $k_j = 1$ (forced $u_{j,1} = s_{j,1}$ blocks $\sigma(x_{i(j,1)}) = s_{j,1}$) and $k_j \in \{2, 3\}$: when $T_j(\sigma) = \emptyset$, all $u_{j,r}$ are forced to $r+1$, exhausting $L(c_j) = \{2, \dots, k_j+1\}$; when $r_0 \in T_j(\sigma)$, setting $c_j = r_0+1$, $u_{j,r_0} = s_{j,r_0}$, $u_{j,r} = r+1$ ($r \ne r_0$) respects all lists and edges. **Airtight.**
- **Lemma 2 (Fiber Connectivity — frozen/isolated colouring check):** Checked exhaustively for all $|T_j(\sigma)| \in \{1, 2, 3\}$ (giving fiber sizes $1, 4, 12$ for $k_j = 3$ and $1, 4$ for $k_j = 2$). No frozen or isolated colouring can exist within a fiber because:
  1. Any $r \notin T_j(\sigma)$ is fixed to $r+1$, forcing $\alpha(c_j) = r_1 + 1$ for some $r_1 \in T_j(\sigma)$ and $\alpha(u_{j,r_1}) = s_{j,r_1}$.
  2. When $r_1 \ne r_0 \in T_j(\sigma)$, recolouring $u_{j,r_0}$ to $s_{j,r_0}$ is unblocked (since $\sigma(x_{i(j,r_0)}) \ne s_{j,r_0}$ and $\alpha(c_j) = r_1 + 1 \notin \{0, 1\}$), after which $r_0 + 1$ appears in no neighbour's colour (as $r_0 + 1 \notin L(u_{j,r})$ for all $r \ne r_0$), so $c_j$ moves cleanly to $r_0 + 1$.
  3. Finally every $u_{j,r}$ ($r \in T_j(\sigma) \setminus \{r_0\}$) moves to $r + 1$ without conflicting with $v_{i(j,r)} \in \{0, 1\}$ or $c_j = r_0 + 1$.
  4. Total path length to $\alpha^*$ is at most $2 + (k_j - 1) = k_j + 1 \le 4$. Finite Cartesian products of non-empty connected graphs are connected. **Airtight.**
- **Lemma 3 (Transition Compatibility):** For $\sigma, \sigma' \models \varphi$ differing only on $x_i$: clauses without $x_i$ have $\mathcal{F}_j(\sigma) = \mathcal{F}_j(\sigma') \ne \emptyset$ and no edge to $v_i$; clauses containing $x_i$ cannot have $k_j = 1$ (since both $\sigma, \sigma'$ satisfy $C_j$) and contain $x_i$ at a unique position $r$ (by §3.1 distinctness). The assignment falsifying $\ell_{j,r}$ must satisfy some $\ell_{j,r'}$ with $r' \ne r$; since $x_{i(j,r')} \ne x_i$, we have $r' \in T_j(\sigma) \cap T_j(\sigma')$. Choosing the canonical extension anchored at $r'$ places colour $r + 1 \in \{2, 3, 4\}$ on $u_{j,r}$, so every neighbour of $v_i$ has colour disjoint from $L(v_i) = \{0, 1\}$, allowing a single-vertex recolouring of $v_i$. **Airtight.**
- **Theorem Proof ($G(\varphi)$ connected $\iff \mathcal{C}_L(G_\varphi)$ connected):** Both directions hold cleanly, giving an exact bijection between connected components of $G(\varphi)$ and $\mathcal{C}_L(G_\varphi)$.
- **$k = 3 \implies k \ge 3$ lifting:** Exact and immediate since van den Heuvel's definition requires $|L(v)| \le k$; the identity map reduces $3$-List-Colour-Mixing to $k$-List-Colour-Mixing for every fixed $k \ge 3$.

---

## 3. Independent Check Incorporation (`notes/check2-2-report.md`)

- `@check2-2` independently confirmed the verbatim primary-source match against `arXiv:1312.2816v1` §3.1 and `arXiv:cs/0609072v2`, executed a clean-room zero-float verifier (`notes/check2_2_indep_verify.py`) passing `214/214` exact checks (all 14 single-clause polarity gadgets, all 84 2/3-clause formulas on 3 variables, structured edge cases, and 100 mixed 3-CNF formulas), and verified that the author's `verify.py` passes cleanly with zero floats.

---

## 4. Non-Blocking Editorial / Citation Notes

None of the following affect mathematical correctness or validity, and are recorded solely for precision:
1. **Citation label (`PROOF.md` L29, L117):** `[GKMP09, Lemma 3.6]` is also numbered **Lemma 3.6** (the 8th `\begin{lemma}` environment, `\label{lem:machine}`) in `arXiv:cs/0609072v2` (`jsiam.tex`), rather than `Lemma 9` (the 9th lemma environment is Lemma 3.7, exponential diameter).
2. **Palette equality (`PROOF.md` L5):** For an arbitrary $3$-CNF formula without ternary clauses, $\bigcup_{v \in V} L(v) \subseteq \{0, 1, 2, 3, 4\}$ (equality $= \{0, 1, 2, 3, 4\}$ does hold on the image of GKMP09's Turing-machine reduction, which always includes ternary clauses).
3. **Degenerate path case $t = 0$ (`PROOF.md` L108):** When $\sigma_\alpha = \sigma_\beta$ ($t = 0$), $\alpha$ and $\beta$ connect directly inside $\mathcal{F}(\sigma_0)$ by Lemma 2 without invoking Lemma 3.

---

## 5. Final Ruling

**PASS.** The proof in `PROOF.md` is mathematically complete, rigorous, and free of gaps, and satisfies `CHARTER.md` L15 for the exact open question on $k$-List-Colour-Mixing ($k \ge 3$) from `arXiv:1312.2816v1` §3.1. Ready for Gate 3 freshness check (`@watch2-2`) and coordinator verification.
