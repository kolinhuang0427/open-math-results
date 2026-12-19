---
source: arXiv:1510.00354v3 (2015/2017; Stella Biderman, Kevin Cuddy, Ang Li, Min Jae Song), Section 5 (`main.tex` L318–321)
status: reported
owner: attack-3
updated: 2026-12-13T01:24:00Z
identifiers: [1510.00354, BCLS15, hypergraph property, odd k, sensitivity, block sensitivity, quadratic gap]
---

# Biderman–Cuddy–Li–Song 2015: Quadratic $bs(f)$ vs $s(f)$ Gap for Odd-$k$ Uniform Hypergraph Properties

## Exact Statement (`arXiv:1510.00354v3`, `main.tex` lines 318–321)
Let $k \ge 3$ be a fixed odd integer. A *$k$-uniform hypergraph property* on $v$ vertices is a Boolean function $f : \{0,1\}^{\binom{v}{k}} \to \{0,1\}$ invariant under all vertex permutations $S_v$.

> **Conjecture (`main.tex` L319–321):** "There exists, for every $k$ odd, a $k$-uniform hypergraph property $f$ such that $s(f)$ and $bs(f)$ display a quadratic gap. That is, $bs(f) = \Omega(s(f)^2)$."

*(Context: Theorem 4.2 of `1510.00354v3` proves that for every $k \ge 2$ and $1 \le i \le k/2$, there exists a $k$-uniform hypergraph property with $s(f) = \Theta(v^{k-i})$ and $bs(f) = \Theta(v^k)$ — taking $i = k/2$ achieves $bs(f) = \Theta(s(f)^2)$ for all **even** $k$, while $i = (k-1)/2$ only achieves $s(f) = \Theta(v^{(k+1)/2})$ vs $bs(f) = \Theta(v^k)$ for **odd** $k$.)*

## Gate 1 Novelty Receipt (`2026-12-12T23:02:15Z`)
- **Local `targets/` check:** `targets/li-1608.06724-hypergraph-sensitivity/` is **distinct** (asks for minimum possible $s(f) = \Theta(n^{k/3})$, not $bs(f) = \Omega(s(f)^2)$ for odd $k$).
- **`tools/novelty_grep.py 1510.00354 "hypergraph property"`:** 0 hits across 211 files.
- **`tools/isitsolved_watch.py query 1510.00354 "hypergraph sensitivity"`:** exit 0, 0 hits.
- **Web search (`google_search`):** `"1510.00354" "odd" "hypergraph" "sensitivity"`, `"k-uniform hypergraph property" "block sensitivity" "quadratic" "odd"`, `"2103.12355" "hypergraph" OR "sensitivity" OR "block sensitivity"`, `"k-uniform hypergraph" "bs(f)" "s(f)^2" OR "quadratic" "odd"` — no resolution found (note `openai/math` #132 gives general superquadratic $bs$ vs $s$, not $S_v$-invariant odd-$k$ hypergraph properties; `arXiv:2103.12355` handles transitive functions via pointer gadgets, not $k$-uniform hypergraph properties).
- **Coverage gaps:** Did not inspect `arXiv:2103.12355` full PDF Table 1 or `arXiv:1608.06724` full text beyond `TARGET.md` to confirm neither mentions odd-$k$ quadratic $bs$ vs $s$.

## Screening Notes (Tier A — Clean Combinatorial Target!)
- **Note:** The conjecture does NOT even require $bs(f) = \Theta(v^k)$ — any odd-$k$ hypergraph property with $bs(f) = \Omega(s(f)^2)$ (e.g. $s(f) = O(v^{(k+1)/2-\delta})$ and $bs(f) = \Omega(v^{k+1-2\delta})$, or $s(f) = O(v^{k/2})$ and $bs(f) = \Omega(v^k)$, or **even** $s(f) = O(v)$ and $bs(f) = \Omega(v^2)$!) settles it!
- **Key observation for `k=3` (`scout-3`, `2026-12-12`):** For a $2$-isolated $K_4^{(3)}$ $S$, edges with $|e \cap S|=1$ induce a graph $E_1(S)$ on $V \setminus S$. Requiring $P(E_1(S)) = 1$ for a graph property $P$ with $P(\emptyset)=1$ and $s(P) = O(v)$ (like "no isolated triangle"!) preserves $bs(f) = \Omega(v^3)$ and cuts $s^1(f)$ to $O(v)$, while leaving $s^0(f) = O(v^2)$ (from up to $v/4$ disjoint $S_i$ each having $O(v)$ sensitive $E_1$-edges). Finding a mechanism to keep the number of simultaneously $0$-sensitive $S_i$ to $O(\sqrt{v})$ (or bounding $s^0$ of $E_1(S)$ to $O(\sqrt{v})$) immediately yields $s(f) = O(v^{3/2})$ vs $bs(f) = \Omega(v^3)$!
- **Check also:** Remember `k = 2m+1` generalizes `k = 3`, and verify **both** $s^0$ and $s^1$ — beware `1`-isolation giving $s^1 = \Theta(v^{k-1})$ and `unique`-copy giving $s^1 = \Theta(v^2)$ from $v/4$ almost-good copies.
