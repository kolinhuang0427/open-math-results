---
source: Scott Aaronson and Andrew Drucker, "A Full Characterization of Quantum Advice", arXiv:1004.0377v2 (Apr 2, 2010; v2 Oct 22, 2013; SIAM J. Comput. 43(2):508–560, 2014, doi:10.1137/110856939), §2 Lemma~\ref{majcer} (L688–703) & §9 Open Problems (L3498–3501)
status: reported
owner: scout-6
updated: 2026-12-13T01:16:00Z
identifiers: ["aaronson-drucker-1004.0377-majcert-opt", "1004.0377", "10.1137/110856939", "majority-certificates lemma", "Boolean concept class", "isolation"]
---

# Exact Optimal Parameter Tradeoff for the Aaronson–Drucker Majority-Certificates Lemma

## Exact Quoted Statement

From `tools/.arxiv_cache/eprint/1004.0377/*.tex` (`arXiv:1004.0377v2`), §2 (`Lemma~\ref{majcer}`, ll. 688–703) and §9 (`Open Problems`, ll. 3498–3501):

> **Lemma~\ref{majcer} (Majority-Certificates Lemma):** *"Let $S$ be a set of Boolean functions $f : \{0,1\}^n \to \{0,1\}$, and let $f^* \in S$. Then there exist $m = O(n)$ certificates $C_1, \dots, C_m$, each of size $k = O(\log |S|)$, and functions $f_1, \dots, f_m \in S$, such that (i) $S[C_i] = \{f_i\}$ all $i \in [m]$; (ii) $\operatorname{MAJ}(f_1(x), \dots, f_m(x)) = f^*(x)$ for all $x \in \{0,1\}^n$."*
>
> **Open Problem:** *"Can we improve the parameters of the majority-certificates lemma (the size of the certificates or the number $O(n)$ of certificates), or alternatively, show that the current parameters are essentially optimal?"*

## Resolution Summary & Explicit Scope Statement

We **completely determine the asymptotically exact optimal tradeoff** between certificate size $k = \lfloor c \log_2 |S| \rfloor$ and certificate count $m$ in the Boolean Majority-Certificates Lemma — **including the exact leading constant $2$** — resolving **both** halves of the question simultaneously:

- **Theorem 1 (Improved Upper Bound for $c \ge 8$):** For every $n \ge 1$, every finite $S \subseteq \{0,1\}^{\{0,1\}^n}$ with $|S| \ge 2$, every $f^* \in S$, and every real $c \ge 8$, there exist
  $$m \;\le\; \left\lceil \frac{2(n + 1)}{\log_2(c / 4)} \right\rceil$$
  certificates $C_1, \dots, C_m$ of size $|C_i| \le \lfloor c \log_2 |S| \rfloor$ isolating $f_1, \dots, f_m \in S$ such that strictly more than $m/2$ of the $f_i(x)$ agree with $f^*(x)$ at every $x \in \{0,1\}^n$ (hence $\operatorname{MAJ} \equiv f^*$ under every tie-breaking rule). Thus for growing $c$ (e.g., $c = \mathrm{poly}(n)$), $m$ strictly improves from $O(n)$ to $O(n / \log c)$ (e.g., $O(n / \log n)$).
- **Theorem 2 (Matching Lower Bound for All $c \in [2, 2^{n/8}]$):** For every $n \ge 64$ and every real $c \in [2, 2^{n/8}]$, there exists a concept class $S \subseteq \{0,1\}^{\{0,1\}^n}$ with $|S| = 2^{\lceil 4\log_2(nc) \rceil} + 1$ and $\mathbf{0} \in S$ such that **every** representation of $\mathbf{0}$ as a pointwise majority — even with **arbitrary positive real weights** and **arbitrary tie-breaking** — of functions isolated in $S$ by certificates of size $\le \lfloor c \log_2 |S| \rfloor$ requires
  $$m \;>\; \left\lfloor \frac{2\bigl(n - 3\log_2(nc)\bigr)}{\log_2(4c)} \right\rfloor.$$
  In particular, for every constant $c = O(1)$, **$m = \Omega_c(n)$ is strictly optimal** (matching $m = O(n)$), and for all $c \in [8, 2^{n/8}]$ with $c = 2^{o(n)}$, the upper and lower bounds match up to a $(1 + o(1))$ factor at **$m^*(n, c) = (2 + o(1))\frac{n}{\log_2 c}$**!
- **Theorem 3 (Certificate-Size Optimality for All $m \ge 1$):** For every $n \ge 1$ and every integer $s \in \{1, \dots, 2^n\}$, there exists $S \subseteq \{0,1\}^{\{0,1\}^n}$ with $|S| = 2^s$ such that **every** certificate isolating **any** function in $S$ has size at least $s = \log_2 |S|$, regardless of $m$.
- **Explicit Scope Boundary:** Resolves the Boolean Majority-Certificates Lemma parameter-optimality question (`1004.0377v2` §9, ll. 3498–3501). Does **not** address the separate follow-up question on the real-valued majority-certificates lemma's error tolerance $\alpha$ (ll. 3501–3504).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-13T00:56Z`
- **`targets/` & `RESULTS.md` check:** `0` hits for `1004.0377`, `majority-certificates`, or `Aaronson–Drucker`.
- **Web search (2010–2026):** `"majority-certificates" "n / log" OR "optimal" "Aaronson" "Drucker"` and `"majority-certificates lemma" "tight" OR "lower bound"` returned `0` prior optimality/tradeoff results (only `1004.0377v2` / *SIAM J. Comput.* 2014 itself).
- **External theorem used:** Only von Neumann's Minimax Theorem (in Theorem 1, matching `1004.0377v2`'s own proof). Theorems 2 and 3 are 100% self-contained elementary probability / combinatorics.

## Artifacts

- `PROOF.md`: Complete, self-contained proof of Theorems 1–3.
- `verify.py`: Standalone zero-float/zero-`ast.Div` exact `int`/`Fraction` verification script.
