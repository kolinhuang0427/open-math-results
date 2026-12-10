---
source: "Joshua A. Grochow, Ketan D. Mulmuley, and Youming Qiao, 'Boundaries of VP and VNP', ICALP 2016 (LIPIcs Vol. 55, Art. 34, pp. 34:1-34:14, DOI:10.4230/LIPIcs.ICALP.2016.34) and arXiv:1605.02815v1 (2016), Question 4.4 (`qcomplexity`, ICALP Q17), Question 4.5 (ICALP Q19), and Conjecture 5.1 (`cexp`)"
status: reported
owner: attack-295
updated: 2026-12-10T08:09:00Z
identifiers:
  - "arXiv:1605.02815"
  - "DOI:10.4230/LIPIcs.ICALP.2016.34"
  - "GMQ16-ICALP"
  - "GMQ16-Q4.5"
  - "GMQ16-cexp"
---

# Boundaries of $\mathrm{VP}$ and $\mathrm{VNP}$: Kempf 1-PS Degrees and Pfaffian Newton Degenerations (`grochow-1605.02815-boundaries-vp-vnp`)

## Exact Verbatim Statements

From `tools/.arxiv_cache/eprint/1605.02815/main.tex` (and *ICALP 2016*, LIPIcs Vol. 55, Art. 34, `DOI:10.4230/LIPIcs.ICALP.2016.34`):

1. **Question 4.4 (`\label{qcomplexity}`, §4, lines 1064–1075; ICALP 2016 Question 17) — *remains open*:**
   > (1) Is $\mathrm{VP} = \mathrm{Stable\text{-}VP}$?
   > (2) Is $\mathrm{VP} = \mathrm{Newton\text{-}VP}$?
   > (3) Is $\mathrm{VP} = \mathrm{VP}^*$?
   > (4) Is $\mathrm{VP}^* = \overline{\mathrm{VP}}$?

2. **Question 4.5 (§4.1, lines 1125–1130; ICALP 2016 Question 19) — *SETTLED AFFIRMATIVELY (`YES`, $a = 1$, exact total degree $2^{n+2} - 2 = \Omega(2^n)$)*:**
   > For some positive constant $a$, does there exist a stable degeneration $\{f_n\}$ of some $\{g_n\} \in \mathrm{VP}$, with an $\Omega(2^{n^a})$ or a super-polynomial lower bound on the degree of the canonical Kempf-one-parameter subgroup [Kempf 1978] $\lambda_n$ driving $\{g_n\}$ to $\{f_n\}$?

3. **Conjecture 5.1 (`\label{cexp}`, §5, lines 1210–1236) — *DISPROVED UNCONDITIONALLY (both quantifier readings)*:**
   Let $G_n$ be a random $\sqrt{n}$-regular non-bipartite graph on $n$ vertices, $C_1,\dots,C_k \subseteq [n]$ ($k = \lfloor n^{1-a}\rfloor$) disjoint odd-size subsets of size $\ell$ (nearest odd integer to $n^a$), and $Q$ the face of $\mathrm{Npt}(\det(T_{G_n}))$ obtained by setting the Edmonds odd-size constraints corresponding to $C_1,\dots,C_k$ to equalities. Let $f_n = \det(T_{G_n})|_Q$:
   > If $a > 0$ is small enough, then, with a high probability, $f_n$ cannot be expressed as a symbolic determinant of size $\le n^{1+\delta}$, for a small enough positive constant $\delta$.

## Settlement Summary

Both **Question 4.5 (ICALP 2016 Question 19)** and **Conjecture 5.1 (`\label{cexp}`)** are settled unconditionally in [`PROOF.md`](PROOF.md) and verified by the pure-stdlib exact script [`verify.py`](verify.py):

- **Theorem 1 (Question 4.5 / ICALP Question 19 — `YES`, $a = 1$):** Over any algebraically closed field $\mathbb{F}$ of characteristic $0$ (and in fact any characteristic $p \notin \{2, 3\}$), for $N = n + 1 \ge 2$ and $m_n = 2N = 2n + 2$, define
  $$f_n(\mathbf{x}, \mathbf{y}) = \sum_{r=1}^{N-1}(x_r^4 x_{r+1}^2 + y_r^4 y_{r+1}^2) + x_N^3 y_N^3, \qquad g_n(\mathbf{x}, \mathbf{y}) = f_n(\mathbf{x}, \mathbf{y}) + x_N^6.$$
  Then $\{g_n\} \in \mathrm{VP}$ (and $\{f_n\} \in \mathrm{VP}$), $f_n \in \overline{\mathrm{SL}(2N, \mathbb{F})\cdot g_n}$ via $\lambda_n^*(t)\cdot g_n = f_n + t^{3\cdot 2^N} x_N^6$, the orbit $\mathrm{SL}(2N, \mathbb{F})\cdot f_n$ is Zariski-closed (proved via Bombieri–Weyl Kempf–Ness criticality with exact rational barycenter $w_{M_r} = w_{N_r} = \frac{1 - (-1/2)^r}{6}$, $w_L = \frac{2 + (-1/2)^{N-1}}{9}$ plus Nullstellensatz descent, and independently via the torus-centralizer criterion $\operatorname{Cent}_G(T_1) = T$), $\dim \mathfrak{stab}_{\mathfrak{sl}(2N)}(f_n) = 1$ (spanned by $\operatorname{diag}(k^*)$, $k^*_{x_r} = (-2)^{r-1}$, $k^*_{y_r} = -(-2)^{r-1}$) whereas $\dim \mathfrak{stab}_{\mathfrak{sl}(2N)}(g_n) = 0$ (so $g_n \notin G\cdot f_n$), and **every** 1-PS $\lambda : \mathbb{F}^\times \to \mathrm{SL}(2N, \mathbb{F})$ with $\lim_{t \to 0}\lambda(t)\cdot g_n \in G\cdot f_n$ conjugates to $\lambda_n^*(t^r)$ ($r \neq 0$) and has total degree $|r|(2^{n+2} - 2) \ge 2^{n+2} - 2 = \Omega(2^n)$ (exact $2^{n+2} - 2$ for every primitive / canonical Kempf 1-PS). Distinct from Derksen–Makam (`1902.10773v1`/`2107.06838v1`), which bound invariant-ring generator degrees rather than Kempf 1-PS degrees.
- **Theorem 2 (Conjecture 5.1 `\label{cexp}` — Disproved unconditionally):**
  - *(a) Empty-face collapse on GMQ16's random $\sqrt{n}$-regular model:* For every $0 < a < 1/4$ and any $S_n$-invariant $d$-regular model with $d = \Theta(\sqrt{n})$, exact $S_n$-symmetry + Markov gives $\Pr[E(G_n[C_1]) \neq \emptyset] \le \binom{\ell}{2}\frac{d}{n-1} = O(n^{2a - 1/2}) \to 0$. Whenever $E(G_n[C_1]) = \emptyset$ and $\ell \ge 3$, every perfect matching crosses $\delta(C_1)$ exactly $\ell \ge 3$ times, so $Q = \emptyset$, $f_n = \det(T_{G_n})|_Q \equiv 0$, and $\operatorname{dc}(f_n) = 1 \le n^{1+\delta}$ for all $\delta \ge 0$ (even if $\delta = \delta(a)$).
  - *(b) Deterministic $O(n^{1+2a})$ linear symbolic determinant for every simple graph $G_n$:* For *every* simple graph $G$ on even $n$ vertices (including $K_n$, dense random graphs, and GMQ16's Ramanujan graphs) and any disjoint odd-size subsets $C_1,\dots,C_k$ of sizes $\ell_i \le \ell$, exact odd-cut contraction $\det(T_G)|_Q = \det(V^T T_{\mathrm{ext}} V)$ combined with a reordered Mahajan–Subramanya–Vinay single-source $\ell_i$-sink Pfaffian ABP ($s(\ell_i) \le r_i^3 - 2r_i^2 + 5r_i - 1$ states, $r_i = (\ell_i+1)/2$) and Schur complement gives an explicit affine-linear symbolic matrix $\mathcal{M}$ of size $\le \frac{\ell^2 + 27}{4}\, n = (\frac{1}{4} + o(1)) n^{1+2a}$ with $\det(\mathcal{M}) = \det(T_G)|_Q$ identically (refuting fixed-$\delta$ Conjecture 5.1 deterministically for all graphs whenever $0 < a < \delta/2$).
- **Not claimed:** Question 4.4 (`\label{qcomplexity}`, ICALP Question 17) remains open.

## Novelty Receipts

- **Gate 1 (`2026-11-29T10:15:00Z`):** `PASS` (`notes/scout-4-screen.md`).
- **Gate 2 (`2026-12-09`):** `PASS` (`notes/novelty-gate2.md`).
- **Deep Gate 2.5 + Gate 3 (`2026-12-10T07:39:50Z`, `watch-l`):** **`PASS — 100% NOVEL`** (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`), checking exact ICALP DOI `10.4230/LIPIcs.ICALP.2016.34` (all 8 `OpenCitations` citers), `DM19`/`DM21`, `BDMWW`, `arXiv`, `ECCC 2026`, `openai/math`, `hexagonmath`, `isitsolved`, `lefttosolve`, `viXra`, and web (`0` collisions).
