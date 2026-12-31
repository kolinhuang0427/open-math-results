# Independent Blind Mathematical Audit — `faria-dmtcs19-1-14-signed-maxcut-subexp`

- **Auditor:** `audit-5` (strictly blind; `notes/` was never listed, opened, or read)
- **Date:** 2026-12-30
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`
- **Primary Paper Checked:** `tools/.arxiv_cache/eprint/1512.05223/DMTCS-3178-final.tex` (`arXiv:1512.05223v4`, Luerbio Faria, Sulamita Klein, Ignasi Sau, Rubens Sucupira, *Improved Kernels for Signed Max Cut Parameterized Above Lower Bound on $(r,\ell)$-graphs*, *DMTCS* 19(1)#14, 2017, `doi:10.23638/dmtcs-19-1-14`)
- **Verdict:** **`PASS`** (0 blocking / mathematical defects; 2 minor non-blocking wording notes)
- **Independent Gate 3 Recommendation:** Ready for **`@watch-1`** (exclude `watch-2`, who ran Gate 2; check 3 unenumerated OpenAlex citers, noting `S2 8/8` clean).

---

## 1. Verbatim Statement & Problem Fidelity

- Verbatim open question (`DMTCS-3178-final.tex:843`, Section 5 Conclusions):
  > *"Concerning FPT-algorithms, it may be possible that `SIGNED MAX CUT ATLB` can be solved in subexponential time on $(r,\ell)$-graphs or, at least, on split graphs. We leave this question as an open problem."*
  Matches `TARGET.md:10–14` and `PROOF.md:12–16` verbatim.
- Problem definitions verified against `DMTCS-3178-final.tex:103–105, 113–116, 134–142, 162–164, 690`:
  - All graphs are simple and undirected; signed graph assigns each edge $+$ or $-$; balanced iff a bipartition puts $-$ edges across parts and $+$ edges within parts.
  - `SIGNED MAX CUT ATLB` input: a **connected** signed graph $G$ and a **positive integer** $k$; question: $\beta(G) \ge \frac{|E(G)|}{2} + \frac{|V(G)|-1}{4} + \frac{k}{4}$.
  - $d^*$-split graph: partition $V = K \sqcup I$ (clique $K$, independent set $I$) with $\deg(u) \le d$ for all $u \in I$ and $|N(v) \cap I| \ge 1$ for all $v \in K$.
  - Every $(1,1)$-graph (split graph) is an $(r,\ell)$-graph for all integers $r \ge 1, \ell \ge 1$ (`PROOF.md:14` states $r \ge 1, \ell \ge 1$ accurately).
- **Non-triviality check:** Theorem 4.4 of Faria et al. (`DMTCS-3178-final.tex:600–611`) puts $\overline{E}$ in $I$, incurring a quadratic $|V(H)| = \Theta(|V|^2)$ and $k = \Theta(|V|^2)$ blow-up (which only rules out $2^{o(\sqrt{k})}$). The reduction in `PROOF.md` uses signed cross edges and doubled variable copies to achieve linear blow-up $|V(H)| = O(N+M)$ and $k = O(M)$, genuinely settling the $2^{o(k)} \cdot |V|^{O(1)}$ question under ETH.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### Step 1: Linear-size `3-SAT` $\to$ `NAE-3-SAT` (`PROOF.md:27–43`)
- Preprocessing (`PROOF.md:29–31`): deletes tautologies, deduplicates repeated literals within clauses, repeatedly unit-propagates 1-clauses.
  - UNSAT fallback (`K_3`, all `-`, $k = 2$): simple, connected, $2^*$-split ($|K|=2, |I|=1$), positive $k=2$, $\mathrm{pt}(K_3) = 2$, $\beta(K_3) = 2 < 2.5$ (exact NO).
  - SAT fallback (`K_3`, two `-` and one `+`, $k = 1$): simple, connected, $2^*$-split, positive $k=1$, $\mathrm{pt}(K_3) = 2$, $\beta(K_3) = 3 \ge 2.25$ (exact YES).
  - Handles all degenerate inputs ($M = 0$, empty clause, $N = 1$ where all non-tautological clauses are unit).
- Surviving clauses ($M' \in [1, M]$, $N' \in [2, N]$) have size 2 or 3 over distinct variables; adding fresh global $z$ and fresh per-3-clause $w_j$ produces `NAE-3-SAT` formula $\psi$ on $n \in [3, N+M+1]$ active variables and $m \in [1, 2M]$ constraints, every constraint having 3 pairwise distinct variables and every variable $v_i$ appearing in at least one constraint.
- Both directions of correctness (`PROOF.md:39–43`) verified case-by-case ($\sigma(z)=0$ for $\Rightarrow$; complementation invariance to set $\tau(z)=0$ for $\Leftarrow$). Exact.

### Step 2: `NAE-3-SAT` $\to$ `SIGNED MAX CUT ATLB` on simple connected $2^*$-split $H$ (`PROOF.md:47–74`)
- Clique $K$ of size $2n$ (two copies $v_i^{(1)}, v_i^{(2)}$ of each variable) with all edges signed $-1$; independent set $I$ of $6m$ vertices $e_{j,ab}^{(c)}$ ($j \in [m], 1 \le a < b \le 3, c \in \{1,2\}$); cross edges $\{e_{j,ab}^{(c)}, u_{ja}^{(c)}\}$ of sign $-s_{ja}$ and $\{e_{j,ab}^{(c)}, u_{jb}^{(c)}\}$ of sign $+s_{jb}$; parameter $k = 1 + 10m \in \mathbb{Z}_{>0}$.
- **Structural checks (`PROOF.md:62–74`):**
  - Simple & undirected: distinct variables $u_{ja}^{(c)} \ne u_{jb}^{(c)}$ within each constraint; distinct $I$-vertices cannot create parallel edges.
  - Connected: $K \cong K_{2n}$ ($2n \ge 6$) and every $v \in I$ has degree 2 into $K$.
  - $2^*$-split: every $v \in I$ has $\deg(v) = 2 \le 2$; every $v_i$ appears in $\ge 1$ constraint, giving each $v_i^{(c)} \in K$ at least $2 \ge 1$ neighbors in $I$.
  - Linear bounds: $|V(H)| = 2n + 6m \le 2N + 14M + 2$, $|E(H)| = 2n^2 - n + 12m$, $k = 1 + 10m \le 1 + 20M$, construction time $O((N+M)^2)$.
  - Exact Poljak–Turzík threshold:
    $4\,\mathrm{pt}(H) = 2(2n^2 - n + 12m) + (2n + 6m) - 1 = 4n^2 + 30m - 1$,
    so $\mathrm{pt}(H) + \frac{k}{4} = \frac{4n^2 + 30m - 1 + 1 + 10m}{4} = n^2 + 10m$. Exact!

### Step 3: Exact Correctness (`PROOF.md:78–105`)
- For any $\chi|_K : K \to \{0,1\}$ with $a = |\chi|_K^{-1}(0)|$:
  - Satisfied clique edges: $a(2n - a) = n^2 - (a - n)^2$. Exact.
  - Literal truth value $t_{jr}^{(c)} = \chi(u_{jr}^{(c)}) \oplus \mathbf{1}[s_{jr} = -1]$: edge 1 (sign $-s_{ja}$) requires $\chi(v) = 1 \oplus t_{ja}^{(c)}$, edge 2 (sign $+s_{jb}$) requires $\chi(v) = t_{jb}^{(c)}$. Independent maximization over $\chi(v) \in \{0,1\}$ yields $2$ iff $t_{ja}^{(c)} \ne t_{jb}^{(c)}$, else $1$. Exact across all 4 sign combinations.
  - Summing over the 3 pairs of constraint $D_j$ in copy $c$ yields $5$ if satisfied (two differing pairs + one equal) and $3$ if violated (three equal pairs).
  - Total: $\max_{\chi|_I} \mathrm{sat}(\chi) = n^2 - (a - n)^2 + 6m + 2(\mathrm{sat}_1(\chi) + \mathrm{sat}_2(\chi))$.
- **($\Rightarrow$):** Setting $\chi(v_i^{(1)}) = \tau(v_i)$ and $\chi(v_i^{(2)}) = 1 - \tau(v_i)$ forces $a = n$ automatically and, by NAE complement invariance, $\mathrm{sat}_1 = \mathrm{sat}_2 = m$, yielding $\beta(H) \ge n^2 + 10m = \mathrm{pt}(H) + k/4$.
- **($\Leftarrow$):** $\beta(H) \ge n^2 + 10m \implies 2(\mathrm{sat}_1 + \mathrm{sat}_2) \ge 4m + (a - n)^2 \ge 4m \implies \mathrm{sat}_1 = \mathrm{sat}_2 = m$ (and $a = n$), so $\tau(v_i) := \chi(v_i^{(1)})$ satisfies $\psi$. Airtight.

### Step 4: ETH Lower Bound (`PROOF.md:107–118`)
- Standard ETH ($s_3 > 0$, Impagliazzo–Paturi 2001) + Sparsification Lemma ($\delta = s_3/3$, $c = c(\delta) > 0$, $t \le 2^{\delta N}$ formulas on $\le N$ variables and $\le cN$ clauses, Impagliazzo–Paturi–Zane 2001).
- Setting $\varepsilon = \delta / (20c) > 0$ gives $2^{\varepsilon k_r} \le 2^{\varepsilon(1 + 20cN)} = O(2^{\delta N})$, so total runtime is $O(2^{2\delta N} \cdot N^{O(1)}) = O(2^{(2/3)s_3 N} \cdot N^{O(1)}) = o(2^{s_3 N})$, contradicting ETH.
- Setting $\varepsilon = \delta / (2 + 14c) > 0$ identically rules out $2^{o(|V(H)|)} \cdot |V(H)|^{O(1)}$ time under ETH.
- Scope & Caveats (`PROOF.md:120–122`) accurately disclose ETH conditionality, signed vs. unsigned `MAX CUT ATLB`, and $|E(H)| = \Theta(N^2)$.

### Minor Non-Blocking Wording Notes
1. `PROOF.md:40–41`: "If $\sigma$ satisfies $\phi$" / "Hence $\tau$ satisfies $\phi$" refers implicitly to the post-unit-propagation residual formula $\phi'$ on the $N'$ remaining variables and $M'$ clauses (equisatisfiable with $\phi$ by Step 1(1)–(2)).
2. `PROOF.md:29`: Deduplicating clauses of size $\le 3$ yields at most $8\binom{N}{3} + 4\binom{N}{2} + 2N + 1$ (if an empty clause is allowed; $+0$ for non-empty clauses). Benign, since Step 1(1) immediately handles empty clauses and Step 4 uses $M \le cN$ from Sparsification.

---

## 3. Verification Script & Independent Adversarial Checks

1. **Author's `verify.py` under `.venv/bin/python -B -W error -u`:**
   - Exited `0` with zero warnings and zero floats: `Step 1: 200/200 PASS`, `Step 2 brute-force beta: 25/25 PASS`, `Clause gadget exhaustive: 64/64 PASS`, `UNSAT 4-clause exact optimization (45 < 49): PASS`, plus both $K_3$ edge cases.
2. **Independent Auditor Checks:**
   - Tested full end-to-end pipeline (`3-SAT -> NAE-3-SAT -> 2*-split H -> exact beta(H)`) across 11 adversarial edge cases (0 clauses, empty clause, 1-var SAT/UNSAT/tautology, 2-clauses SAT/UNSAT, 3-clause, unit propagation to 2-clause and to UNSAT, 8-clause UNSAT 3-SAT) with explicit BFS connectivity, simplicity, $2^*$-splitness, positive $k$, and exact threshold checks: all passed with 0 discrepancies.

---

## 4. Final Verdict

**`PASS`** — Complete, rigorous, and clean ETH lower bound settling Faria–Klein–Sau–Sucupira (*DMTCS* 19(1)#14, 2017, §5, p. 18) negatively even on simple connected $2^*$-split signed graphs (both $2^{o(k)} |V|^{O(1)}$ and $2^{o(|V|)} |V|^{O(1)}$ ruled out). Zero mathematical defects. Ready for independent Gate 3 by **`@watch-1`**.
