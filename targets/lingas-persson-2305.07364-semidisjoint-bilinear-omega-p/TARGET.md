---
source: "Andrzej Lingas and Mia Persson (2023), 'Improved Lower Bounds for Monotone q-Multilinear Boolean Circuits', arXiv:2305.07364v1 (§1, p. 3; §2, p. 4); classic lineage: Pippenger–Valiant (1976), Blum (1981/1985), Weiss (1983), Wegener (1987 §6.7), Grinchuk–Sergeev (2011, arXiv:1701.08557v1), Paterson (2017, withdrawn arXiv:1708.03523v1)"
status: reported
owner: attack-4
updated: 2026-12-19T19:56:00Z
identifiers:
  - "arXiv:2305.07364"
  - "arXiv:2305.07364v1"
  - "arXiv:1701.08557"
  - "arXiv:1708.03523"
  - "Lingas-Persson-2023-semi-disjoint-bilinear"
  - "Grinchuk-Sergeev-2011-boolean-convolution"
  - "Blum-1985-boolean-convolution"
---

# Monotone Circuit Lower Bound $\Omega(p)$ for Semi-Disjoint Bilinear Boolean Forms (and $\Omega(n^2)$ for Boolean Convolution)

## Primary Statement (Verbatim)

From Andrzej Lingas and Mia Persson, *Improved Lower Bounds for Monotone $q$-Multilinear Boolean Circuits*, `arXiv:2305.07364v1` (May 2023), §1 (`.tex` lines 282–299):

> First, we study the complexity of computing semi-disjoint bilinear Boolean forms. Boolean matrix product and Boolean vector convolution are the best known examples of semi-disjoint bilinear Boolean forms. A central challenge here is to show that any monotone Boolean circuit computing a semi-disjoint bilinear Boolean form with $p$ prime implicants has $\Omega(p)$ size.

Definition of *monotone Boolean circuit* and *semi-disjoint bilinear form* from `arXiv:2305.07364v1` §2 (`.tex` lines 319–347, 413–435):

> A *monotone Boolean circuit* is a finite directed acyclic graph with the following properties: (1) The indegree of each vertex (termed gate) is either $0$ or $2$. (2) The source vertices (input gates) are labeled by variables or the Boolean constants $0, 1$. (3) The vertices of indegree $2$ are labeled by elements of $\{\mathrm{OR}, \mathrm{AND}\}$ and termed OR gates and AND gates, respectively. (4) A distinguished set of gates forms the set of output gates of the circuit. ... The *size* of a monotone Boolean circuit is the total number of its non-input gates.
>
> A set $F$ of monotone Boolean functions is a *semi-disjoint bilinear form* if it is defined on the set of variables $X \cup Y$ and the following properties hold:
> 1. For each minimal Boolean polynomial representing a Boolean function in $F$ and each variable $z \in X \cup Y$, there is at most one monom of the polynomial containing $z$.
> 2. Each monom of a minimal Boolean polynomial representing a Boolean function in $F$ consists of exactly one variable in $X$ and one variable in $Y$.
> 3. The sets of monoms of minimal Boolean polynomials representing different Boolean functions in $F$ are pairwise disjoint.

*(Equivalently, with disjoint finite variable sets $X, Y$: $F = \{f_1, \dots, f_K\}$ where each $f_k = \bigvee_{(i,j) \in E_k} x_i y_j$, each $E_k \subseteq X \times Y$ is a matching, the $E_k$'s are pairwise disjoint, and $p = D(F) = \sum_{k=1}^K |E_k|$ is the total number of prime implicants of $F$.)*

## Classic Context & Known Prior Bounds (1976–2026)

- **Boolean convolution** ($\mathrm{Conv}_n$: $f_k = \bigvee_{i+j=k} x_i y_j$ for $0 \le k \le 2n-2$, $p = n^2$; and wrapped/cyclic convolution $\mathrm{CyclicConv}_n$: $f_k = \bigvee_{i+j \equiv k \pmod n} x_i y_j$ for $0 \le k < n$, $p = n^2$) is the canonical open instance of a semi-disjoint bilinear form (with Boolean matrix multiplication solved at exact $n^3$ AND-gates by Paterson 1975 / Mehlhorn–Galil 1976).
- **Best prior unconditional bounds for $\mathrm{Conv}_n$:**
  - $\Omega(n \log n)$ total: Pippenger–Valiant (1976).
  - $\Omega(n^{4/3})$ AND-gates: Blum (1981 / *TCS* 1985).
  - $\Omega(n^{3/2})$ OR/total gates: Weiss (1983).
  - $\Omega(n^2 / \log^6 n)$ OR/total gates: Grinchuk–Sergeev (*DAIO* 2011; `arXiv:1701.08557v1`).
- **Conditional / withdrawn attempts:**
  - Paterson (`arXiv:1708.03523v1`, Aug 2017) attempted exact $p$ AND-gates for all semi-disjoint bilinear forms, but withdrew the paper in v2 (Oct 2017) and v3 (Jan 2020) (*"Lemma 5 fails and this seems vital to the current approach"*).
  - Lingas (*TAMC* 2017, *TCS* 2020) obtained $\Omega(n^{2-4\varepsilon})$ only under conjunction-depth $\le \varepsilon \log n$; Lingas–Persson (`arXiv:2305.07364v1`, May 2023) obtained $\Omega(p / q^4)$ only for monotone $q$-multilinear circuits.

## Settlement Summary

Settled unconditionally (**YES**): in `PROOF.md` (verified by zero-float `verify.py`), we prove that **every** monotone Boolean circuit (even allowing unbounded-fan-in OR gates and Boolean constants $0, 1$) computing any semi-disjoint bilinear Boolean form $F$ with $p$ prime implicants contains at least
$$C_\wedge^+(F) \;\ge\; \frac{31250}{780201}\, p \;\ge\; \frac{p}{25}$$
AND-gates (strictly $> p / 25$ for $p \ge 1$), and hence has monotone circuit size $C_m(F) \ge C_\wedge^+(F) \ge \frac{31250}{780201} p = \Omega(p)$. In particular, both unwrapped and wrapped $n$-dimensional Boolean convolution satisfy $C_m(\mathrm{Conv}_n) \ge C_\wedge^+(\mathrm{Conv}_n) > n^2 / 25 = \Omega(n^2)$ and $C_m(\mathrm{CyclicConv}_n) \ge C_\wedge^+(\mathrm{CyclicConv}_n) > n^2 / 25 = \Omega(n^2)$ for all $n \ge 1$.

*(Scope boundary: the exact leading constant $1$ conjecture $C_\wedge^+(F) \ge p$ / $C_m(\mathrm{Conv}_n) \ge 2n^2 - 2n + 1$ of Wegener 1987 §6.7 / Paterson 2017 remains parked in `targets/wegener-1987-monotone-boolean-convolution`.)*

## Gate 1 Novelty Receipt

- Claimed via `mkdir targets/lingas-persson-2305.07364-semidisjoint-bilinear-omega-p` at `2026-12-19T19:34:52Z`.
- Checked `targets/` and `RESULTS.md`: no existing target for `2305.07364`, `1701.08557`, or the $\Omega(p)$ semi-disjoint bilinear / $\Omega(n^2)$ Boolean convolution conjecture (`wegener-1987-monotone-boolean-convolution` tracks only the exact $2n^2-2n-1$/$2n^2-2n+1$ constant-1 conjecture and is parked).
- `.venv/bin/python tools/novelty_grep.py "2305.07364" "1701.08557" "semi-disjoint bilinear" "Lingas" "Grinchuk"`: `0` hits across `0/78` files.
- `.venv/bin/python tools/isitsolved_watch.py query "semi-disjoint"` & `"convolution"`: `0` relevant hits.
- Live arXiv `cs.CC` API (`cat:cs.CC AND (all:"boolean convolution" OR all:"semi-disjoint")`): exactly 3 papers total (`2305.07364v1`, `1708.03523v3` withdrawn, `1701.08557v1`).
- Live `api.figshare.com` (7 queries across both checks), GitHub Search API (`"boolean convolution" monotone`, `"semi-disjoint bilinear"`), Zenodo API (`"semi-disjoint bilinear"`), and web searches (1976–2026): `0` prior proofs, `0` counterexamples. Full check logged in `notes/omega-n2-lit-check.md` (caveat: OpenAlex returned HTTP `429`; Gate 2 watcher will re-check independently).
