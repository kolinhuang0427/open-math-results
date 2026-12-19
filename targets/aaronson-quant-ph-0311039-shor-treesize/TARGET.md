---
source: Scott Aaronson, "Multilinear Formulas and Skepticism of Quantum Computing", arXiv:quant-ph/0311039v4 (Nov 7, 2003; v4 Jul 15, 2004; STOC 2004 pp. 118–127, doi:10.1145/1007352.1007378), §5.2 (Theorem~\ref{conjimp}, pp. 21–22) and §6 Open Problem (2)
status: reported
owner: scout-6
updated: 2026-12-13T01:06:00Z
identifiers: ["aaronson-quant-ph-0311039-shor-treesize", "quant-ph/0311039", "10.1145/1007352.1007378", "Shor states", "tree size", "multilinear formula size", "f_{n,p}"]
---

# Unconditional $n^{\Omega(\log n)}$ Tree-Size Lower Bound for Shor States $|a + p\mathbb{Z}\rangle$ (Aaronson 2003/2004, §5.2 & §6 Open Problem (2))

## Exact Quoted Statement

From `tools/.arxiv_cache/eprint/quant-ph_0311039/*.tex` (`arXiv:quant-ph/0311039v4`), Section 5.2 (lines 1557–1572, 1630–1647, 1669–1673) and Section 6 Open Problem (2) (lines 2322–2323):

> *"Since the motivation for our theory was to study possible Sure/Shor separators, an obvious question is, do states arising in Shor's algorithm have superpolynomial tree size? Unfortunately, we are only able to answer this question assuming a number-theoretic conjecture. To formalize the question, let $2^{-n/2}\sum_{r=0}^{2^n-1}|r\rangle|x^r \bmod N\rangle$ be a Shor state. It will be convenient for us to measure the second register, so that the state of the first register has the form $|a+p\mathbb{Z}\rangle = \frac{1}{\sqrt{I}}\sum_{i=0}^{I}|a+pi\rangle$ for some integers $a < p$ and $I = \lfloor (2^n - a - 1)/p\rfloor$. Here $a+pi$ is written out in binary using $n$ bits. Clearly a lower bound on $\operatorname{TS}(|a+p\mathbb{Z}\rangle)$ would imply an equivalent lower bound for the joint state of the two registers. Also, to avoid some technicalities we assume $p$ is prime."*
>
> **Theorem~\ref{conjimp}:** *"Conjecture~\ref{primes} implies that $\operatorname{MFS}(f_{n,p}) = n^{\Omega(\log n)}$ and hence $\operatorname{TS}(|p\mathbb{Z}\rangle) = n^{\Omega(\log n)}$."*
>
> *"Using the ideas of Theorem~\ref{ecclbapprox}, one can show that under the same conjecture, $\operatorname{MFS}_\varepsilon(f_{n,p}) = n^{\Omega(\log n)}$ and $\operatorname{TS}_\varepsilon(|p\mathbb{Z}\rangle) = n^{\Omega(\log n)}$ for all $\varepsilon < 1$---in other words, there exist Shor states that cannot be approximated by polynomial-size trees."*
>
> **Open Problem (2):** *"Can we prove Conjecture~\ref{primes}, implying an $n^{\Omega(\log n)}$ tree size lower bound for Shor states?"*

## Resolution Summary & Explicit Scope Statement

We **unconditionally prove** the full target conclusion of Aaronson's `Theorem~\ref{conjimp}` — and its $\varepsilon$-approximate strengthening for **all** $\varepsilon \in (0, 1)$, **all** coset shifts $a \in \{0, \dots, p-1\}$, and the **joint two-register Shor state** $|\Psi_{n,N,x}\rangle = 2^{-n/2}\sum_{r=0}^{2^n-1}|r\rangle|x^r \bmod N\rangle$ (whenever $\operatorname{ord}_N(x) = p$ is a good prime) — **completely bypassing `Conjecture~\ref{primes}`**:

- **Theorem 1 (Unconditional Shor-State Tree-Size Lower Bound):** Fix any constant $\delta_0 \in (0, 1]$, and for sufficiently large $n$ let $l := \lfloor (n-2)/3 \rfloor$ (if $\delta_0 = 1$) or $l := \lfloor n^{\delta_0} \rfloor$ (if $\delta_0 < 1$). Set $m := \lfloor l^{1/8}/4 \rfloor$ and $\mathcal{P} := \{\text{primes } p : 2^{l-m} \le p \le 2^{l-m+1}\}$. Then at least a $(1 - 4/l)$ fraction of **all** primes $p \in \mathcal{P}$ satisfy: for **every** shift $a \in \{0, \dots, p-1\}$ and **every** constant $\varepsilon \in [0, 1)$,
  $$\operatorname{TS}_\varepsilon\bigl(|a + p\mathbb{Z}\rangle\bigr) = n^{\Omega(\log n)} \quad\text{and}\quad \operatorname{MFS}(f_{n,p,a}) = n^{\Omega(\log n)},$$
  where the hidden constant in $\Omega(\log n)$ depends only on $\delta_0$ (and Raz's universal constant), and is **independent of $\varepsilon$, $p$, and $a$** (for $n \ge n_0(\delta_0, \varepsilon)$). Moreover, for any composite modulus $N$ and $x \in \mathbb{Z}_N^*$ with $\operatorname{ord}_N(x) = p$ (such composite $N = q q'$ exist for every prime $p$ via Dirichlet's theorem), $\operatorname{TS}_\varepsilon(|\Psi_{n,N,x}\rangle) = n^{\Omega(\log n)}$ for all $\varepsilon \in [0, 1)$.
- **Explicit Scope Boundary:** We do **NOT** prove `Conjecture~\ref{primes}` itself (which asks for random $n^\delta$-element subsets $A \subseteq \{2^0, \dots, 2^{n-1}\}$ to satisfy $\Pr_A[|S_A \bmod p| \ge (1+\gamma)p/2] = n^{-o(\log n)}$); instead, we bypass it entirely by averaging over primes $p \in [2^{l-m}, 2^{l-m+1}]$ on the lowest $2l$ bits $U = \{0, \dots, 2l-1\}$ (where $|y(Y)-y'(Y)| < 2^{2l}$ forces **at most $2$ primes** in $\mathcal{P}$ to divide any nonzero difference!), paired with a random shift from the high bits and a 1-line Eckart–Young + Cauchy–Schwarz bound for all $\varepsilon \in [0, 1)$. Note that taking $\delta_0 = \frac{1+\delta}{2}$ gives primes $p \ge 2^{n^{\delta_0}-o(n^{\delta_0})} \gg 2^{n^\delta}$ for every $\delta \in (0, 1)$, and $\delta_0 = 1$ reaches $p = 2^{n/3 - o(n)}$ (within a factor $3/2$ in the exponent of the information-theoretic maximum $p = 2^{n/2}$ of `Proposition~\ref{trivshor}`(ii)). We do **not** treat composite orders $\operatorname{ord}_N(x)$ (matching Aaronson §5.2's prime-$p$ reduction).
- **External citations used:** (1) Rosser–Schoenfeld (1962) explicit prime-counting bounds (or elementary Chebyshev); (2) Raz (2004, `FOCS 2004` / *Theory of Computing* **2**(6), 2006, `Corollary 3.6`, restated as `Theorem~\ref{razthm}` in `quant-ph/0311039v4`); (3) Aaronson `quant-ph/0311039v4` `Theorem~\ref{iff}`(i); (4) Dirichlet's theorem (only for the existence of composite $N$ with $\operatorname{ord}_N(x) = p$ in Corollary 2).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-13T00:36Z`
- **`targets/` & `RESULTS.md` check:** `0` hits for `0311039`, `mlinstoc`, or Shor-state tree size.
- **Live arXiv query (`tools/arxiv_fetch.py`):** `all:"Shor" AND (all:"tree size" OR all:"multilinear formula")` -> **`total_results: 2`** (`quant-ph/0311039v4`, Jul 2004; `1503.04017v2`, *Ann. Phys.* 2015, which explicitly restates Aaronson's conjecture as unproved in §IV.4!).
- **Web search (2004–2026):** Checked `"f_{n,p}" "multilinear formula" OR "MFS"`, `"unconditional" "tree size" "Shor"`, `"divisibility" "multilinear formula" "lower bound"`, `"Aaronson" "pZ" "tree size"` -> `0` prior unconditional bounds found.
- **Exact `Raz 2004/2006` check:** Confirmed `Theory of Computing` **2**(6) (2006) `Corollary 3.6` (`Rank(M_{\Phi_A}) < 2^{m - m^{1/8}/2}` with probability $\ge 1 - n^{-\Omega(\log n)}$ for $|\Phi| \le n^{\varepsilon \log n}$ over any field, in particular $\mathbb{C}$). Exact Möbius-transform equivalence $\operatorname{rank}_{\mathbb{C}}(M^{\mathrm{eval}}) = \operatorname{rank}_{\mathbb{C}}(M^{\mathrm{PD}})$ proved in `PROOF.md` Lemma 1.

## Artifacts

- `PROOF.md`: Complete, self-contained proof (Lemmas 1–4, Theorem 1, Corollaries 1–2).
- `verify.py`: Standalone zero-float/zero-`ast.Div` exact `int`/`Fraction` verification of every combinatorial, divisibility, Chebyshev, Markov, block-diagonal singular-value, Eckart–Young/Cauchy–Schwarz, Möbius-rank, and joint-Shor-state step.
