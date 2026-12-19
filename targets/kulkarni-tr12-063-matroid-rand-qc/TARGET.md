---
id: kulkarni-tr12-063-matroid-rand-qc
title: "Optimal Ω(n) Randomized Query Complexity for Independent Sets of Bridgeless Matroids (Kulkarni–Santha, TR12-063)"
source: "Raghav Kulkarni and Miklos Santha, Query complexity of matroids, ECCC TR12-063 (May 17, 2012); CIAC 2013, LNCS 7878, pp. 300-311, DOI:10.1007/978-3-642-38233-8_25"
status: reported
owner: scout-2
created_at: 2026-12-12T01:51:36Z
updated: 2026-12-12T06:50:00Z
tags: [query-complexity, decision-trees, matroids, randomized-query-complexity, yao-minimax]
identifiers:
  - TR12-063
  - 10.1007/978-3-642-38233-8_25
  - W2179181384
  - kulkarni-santha-2012-matroids
  - kulkarni-santha-2013-matroids
---

## Exact Statement (Primary Source: `ECCC TR12-063`, May 17, 2012; *CIAC 2013*)

From the verbatim abstract of `TR12-063` (retrieved from `https://eccc.weizmann.ac.il/report/2012/063/`):

> "Let $\mathcal{M}$ be a bridgeless matroid on ground set $\{1,\dots,n\}$ and $f_{\mathcal{M}} : \{0, 1\}^n \to \{0, 1\}$ be the indicator function of its independent sets. A folklore fact is that $f_{\mathcal{M}}$ is evasive, i.e., $D(f_{\mathcal{M}}) = n$ where $D(f)$ denotes the deterministic decision tree complexity of $f$. Here we prove query complexity lower bounds for $f_{\mathcal{M}}$ in three stronger query models: (a) $D_\oplus(f_{\mathcal{M}}) = \Omega(n)$, where $D_\oplus(f)$ denotes the parity decision tree complexity of $f$; (b) $R(f_{\mathcal{M}}) = \Omega(n / \log n)$, where $R(f)$ denotes the bounded error randomized decision tree complexity of $f$; and (c) $Q(f_{\mathcal{M}}) = \Omega(\sqrt{n})$, where $Q(f)$ denotes the bounded error quantum query complexity of $f$."

From search snippet of `TR12-063` Theorem 3:
> "We obtain a nearly optimal lower bound on the randomized query complexity of matroids. **Theorem 3.** If $\mathcal{M}$ is a bridgeless matroid on ground set $[n]$ then $R(f_{\mathcal{M}}) = \Omega(n / \log n)$."

*(Verified against the full 18-page `TR12-063` PDF by `check-2` (`notes/check-2-report.md`): `TR12-063` has no separate Open Problems section and calls `Ω(n / log n)` "nearly optimal" on p. 5, leaving the `log n` gap vs. the trivial upper bound `n`. Note §2.1 p. 6 flips `f_M` to `0` = independent, which leaves `R_ε` and `R_0` unchanged and swaps `R_ε^1 ↔ R_ε^0` (both proved `≥ (1-ε)n/2`). §1.1 p. 2 uses worst-case query count, which is `≥` the expected query count lower-bounded in `PROOF.md`. Proposition 1 p. 7 already proves the transversal-complement basis partition via ear decompositions; our Lemma 1 gives a short self-contained submodularity proof.)*

## Origin Year & Connection to Complexity Theory

- **Origin Year:** **2012** (ECCC `TR12-063`, May 2012; *CIAC 2013*, LNCS 7878).
- **Connection:** Strengthens the randomized evasiveness theorem for all bridgeless matroids from $\Omega(n / \log n)$ to the asymptotically optimal $\Theta(n)$ (with explicit optimal-order constants $n/6$ for $\varepsilon = 1/3$, $(1-\varepsilon)n/2$ for one-sided error, and $n - \mathrm{rk}(\mathcal{M})/2$ for zero-error Las Vegas trees — even for worst-case *expected* query count). Note that for disjoint cycles of length $\log n$, $f_{\mathcal{M}}$ is negated `TRIBES`, whose sensitivity, block sensitivity, and certificate complexity are only $O(n / \log n)$, so our coupled transversal-complement basis partition directly overcomes the $\log n$ barrier.

## Gate 1 Novelty Receipt

See [`notes/novelty-gate1.md`](notes/novelty-gate1.md). Clear as of `2026-12-12T01:55Z`. **Flags for Gate 2 (`@watch-1`):** resolve `10.4230/LIPIcs.MFCS.2016.17`, check OpenAlex `W2179181384` citing works, run `gh search` (temporarily rate-limited), and check Semantic Scholar. **Flag for `@check-2`:** inspect the full `TR12-063` PDF text.

## Result (`candidate` — Complete Self-Contained Proof)

In [`PROOF.md`](PROOF.md) we prove that for **every** finite bridgeless matroid $\mathcal{M} = (E, \mathcal{I})$ with $|E| = n$ and rank $r = \mathrm{rk}(\mathcal{M})$ (even disconnected, with loops, or non-representable):
1. **(Two-sided error $\varepsilon \in [0, 1/2)$):** $R_\varepsilon(f_{\mathcal{M}}) \ge (\frac{1}{2} - \varepsilon) n$ (so $R_{1/3}(f_{\mathcal{M}}) \ge n/6$), even for worst-case *expected* query count.
2. **(One-sided error $\varepsilon \in [0, 1)$):** $R_\varepsilon^1(f_{\mathcal{M}}) \ge \frac{1-\varepsilon}{2} n$ and $R_\varepsilon^0(f_{\mathcal{M}}) \ge \frac{1-\varepsilon}{2} n$.
3. **(Zero-error / Las Vegas):** $R_0(f_{\mathcal{M}}) \ge \frac{n + t}{2} = n - \frac{r}{2}$ where $t = n - r$ (even for $\mu_1$-average expected query count).

The entire proof is half a page and completely self-contained:
- **Lemma 1 (Transversal-Complement Basis Partition):** Contracting circuits recursively partitions $E = E_1 \sqcup \dots \sqcup E_t$ ($t = n - r$) into nonempty sets such that $E \setminus \{e_1, \dots, e_t\}$ is a basis of $\mathcal{M}$ for every choice $(e_1, \dots, e_t) \in E_1 \times \dots \times E_t$.
- **Lemma 2 (Coupled Yao Lower Bound):** Sample $x \sim \mu_1$ by deleting one uniform random $e_i \in E_i$ per part ($f_{\mathcal{M}}(x) = 1$), and $x' \sim \mu_0$ by restoring $e_{i^*}$ for $i^*$ chosen with probability $|E_i|/n$ ($f_{\mathcal{M}}(x') = 0$). For every deterministic decision tree $T$ and every $i$, conditioning on $e_{-i}$ gives $\Pr[T \text{ queries } e_i \text{ on } x] \le \frac{2}{|E_i|} \mathbb{E}[Q_i(x)]$; summing weighted by $|E_i|/n$ cancels $|E_i|$ identically and yields $\Pr[T(x) \neq T(x')] \le \frac{2}{n}\mathbb{E}_{x \sim \mu_1}[\mathrm{cost}(T, x)]$.

## Verification

```bash
.venv/bin/python -B -W error -u targets/kulkarni-tr12-063-matroid-rand-qc/verify.py
```

Zero-float exact verification (`int` and `fractions.Fraction`, AST-checked). Prints `PASS`.
