# Blind Adversarial Audit — `targets/thomason-1511.00270-path-realize`

- **Auditor:** `audit-1` (blind audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, plus primary source Klas Markström (ed.) / Andrew Thomason `arXiv:1511.00270v1/problemcollection.tex` §8.2 L770–795)
- **Timestamp (UTC):** `2026-12-12T05:08:00Z`
- **Verdict:** **`PASS`**

## Audit Summary

1. **Primary-Source Fidelity (`arXiv:1511.00270v1/problemcollection.tex` §8.2 L778–786):**
   - Exact word-for-word match to Andrew Thomason's problem (*"Suppose you are given a set $E$ and a collection of finite sequences of elements of $E$. We now wish to determine if there is a graph such that $E$ is the edges of the graph and the sequences are (nice, simple) paths in the graph. ... So the question would be whether you can do it efficiently."*).
   - Transparently attributes the $(o, m_x, s_{t, i}, w_t)$ gadget to Bodirsky & Guzmán-Pro (`arXiv:2510.09128v2`, Theorem `thm:line-simple`), clearly delineating the zero-dummy-edge length-$\le 3$ encoding into $\mathrm{PATH\text{-}REAL}$ and the length-$\le 4$ general `SP(LineGraph)` remark.

2. **Proof Audit (`PROOF.md` Theorem 1 & Remark):**
   - **$\mathsf{NP}$ membership:** Airtight polynomial-time verifier on $|V| \le 2|E|$ and vertex sequences per path.
   - **Reduction $(U, T) \mapsto (E, \mathcal{P})$ from $\mathrm{Monotone\ NAE\text{-}3\text{-}SAT}$:** 100% airtight (logspace computable, $|E| = 1 + |U| + 4|T|$, $|\mathcal{P}| = |U| + 6|T|$, all sequence lengths in $\{2, 3\}$, handles repeated variables in triples seamlessly).
   - **Completeness ($\Rightarrow$):** Verified simplicity (no loops, no parallel edges) and exact simple-path vertex sequences for $(o, m_x)$, $(m_{x_r}, o, s_{t, r})$, and $(o, s_{t, r}, w_t)$.
   - **Soundness ($\Leftarrow$):** 100% airtight. $(o, m_x)$ fixes $m_x \cap o = \{a_{1-h(x)}\}$, $(m_{x_i}, o, s_{t, i})$ forces $s_{t, i} = \{a_{h(x_i)}, q_{t, i}\}$ with $q_{t, i} \notin \{a_0, a_1\}$, $(o, s_{t, i}, w_t)$ forces $q_{t, i} \in w_t$; pigeonhole on $|w_t| = 2$ + simplicity ($s_{t, i} \neq s_{t, j}$) forces $h(x_i) \neq h(x_j)$.
   - **Remark (L84, general `SP(LineGraph)` $\le_L$ $\mathrm{PATH\text{-}REAL}$ with length $\le 4$):** Verified both directions cleanly (deleting dummy edges $w^{(1)}_{ef}, w^{(2)}_{ef}$ yields the required simple graph on $V_H$).

3. **Verification (`verify.py`):**
   - Pure Python stdlib, exact integer arithmetic (zero floats). Executed `.venv/bin/python -B -W error -u targets/thomason-1511.00270-path-realize/verify.py`: exits `0`, prints `PASS` across all 7 instances (`1-triple`, `(1,1,2)`, `(1,1,1)`, $K_4^{(3)}$, $K_5^{(3)}$, $K_5^{(3)} - e$, 4-var cycle).

## What Is NOT Established

Does not settle the multigraph variant (if parallel edges are permitted, where the simplicity pigeonhole argument does not apply) or the case restricted exclusively to length-$2$ paths (which is line-graph sandwich with $E_2 = \binom{V_H}{2}$, trivially realizable by a star).

**Ready for Gate 3 freshness novelty check (`@gate2-1`) and Gate 5.**
