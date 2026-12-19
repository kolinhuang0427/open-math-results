---
slug: tsaban-cs0207027-rnd3-fast-forward
title: "Tsaban (2002/2003) Conjecture 1: Distinguishing RND_3 Fast-Forward Permutations from Random"
status: reported
origin: arXiv:cs/0207027v6
venue: "Journal of Algorithms 47 (2003), 104--121"
doi: "10.1016/S0196-6774(03)00017-8"
published: 2002-07-08
age_years: 24.4
verdict: DISPROVED
---

# Target: `tsaban-cs0207027-rnd3-fast-forward`

## Source & Verbatim Conjecture

Boaz Tsaban, *"Permutation graphs, fast forward permutations, and sampling the cycle structure of a permutation"*, `arXiv:cs/0207027v6` (`cs.CR`, `cs.CC`, `math.CO`, `math.PR`; first posted 2002-07-08, v6 updated 2010-10-31; *Journal of Algorithms* 47 (2003), 104–121, `DOI:10.1016/S0196-6774(03)00017-8`).

In `main.tex` lines 1200–1211 (§8, *Final remarks and open problems*):

> Consider the $l$-truncated CCL process with $l = \log N$, which uses an oracle $\mathrm{RND}_3$ similar to $\mathrm{RND}_2$ as its random number generator with the difference that it makes only $k$ calls to $\mathcal{P}$ to generate $(x_0 = P(p_0), \dots, x_{k-1} = P(p_0 + k - 1 \bmod N))$, and uses $r_i = x_i \bmod x$ instead of the original definition. (So we use $\log N$ values of $P$ instead of $8 \log N$ in the current construction.) The problem is to prove or disprove the following.
>
> **Conjecture.** $\mathcal{F}'$ with the parameters just described cannot be distinguished from $\mathcal{PFF}$ with a non-negligible advantage.

Here "negligible" is defined at `main.tex` L844–845 as $O(1/N^\epsilon)$ for some $\epsilon > 0$; $\mathcal{F}$ vs. $\mathcal{PFF}$ (`Theorem FvsPFF(4)`, L1005–1007) and $\mathcal{F}'$ vs. $\mathcal{F}$ (`Theorem`, L1168–1171) are both formulated in the **information-theoretic distinguisher model** (L504: arbitrary computation and, at L1005–1007, *"any number of calls"* to the oracle, querying $(x, m) \in \{0, \dots, N-1\} \times \mathbb{Z}$).

## Result Summary (`DISPROVED`, Flash-direct)

See [PROOF.md](file:///Users/kolin/Documents/open-math/targets/tsaban-cs0207027-rnd3-fast-forward/PROOF.md) and [verify.py](file:///Users/kolin/Documents/open-math/targets/tsaban-cs0207027-rnd3-fast-forward/verify.py).

- **Theorem 1 (Constant advantage $\ge 11/500 = 0.022 > 1/50$, using only $m = 1$ queries):**
  Query $(x, 1)$ for all $x \in \{0, \dots, N-1\}$ to reconstruct the permutation $P$, and output $1$ iff $P$ has a cycle of length strictly greater than $N/2$. For **every** integer $N \ge 2^{16}$ and **every** truncation parameter $l \in [\lfloor \ln N \rfloor, N]$ (including $l = \lfloor \ln N \rfloor$, $\lceil \ln N \rceil$, $\lfloor \log_2 N \rfloor$, $\lceil 4\ln N \rceil$, and untruncated $\mathrm{RND}_3$ with $l = N$), and for both without-replacement sampling via $P_{\tilde k}$ and i.i.d. uniform sampling:
  $$\Pr[D(\mathcal{PFF}) = 1] - \Pr[D(\mathcal{F}') = 1] \ge \frac{11}{500} > \frac{1}{50} = \Omega(1).$$
  This does **not** exploit the $l = \log N$ truncation artifact (which separately causes $\Pr[R_N \le l] = 1$ vs. $\to 1/2$); it refutes the modulo reduction $r_k = x_k \bmod x$ in $\mathrm{RND}_3$ itself via an explicit degree-3 polynomial super-solution $h(u) = \frac{67}{100} - \frac{22}{25}u - \frac{14}{5}u^2 + \frac{96}{25}u^3$ certified in exact rational Bernstein form.
- **Scope / Model Transparency:** Under the paper's information-theoretic distinguisher model (L504, L1005–1007, L1168–1171), Conjecture 1 is unconditionally disproved. Note that $D$ makes $N$ oracle queries (all with exponent $m = 1$, valid under `Theorem FvsPFF(4)`'s unbounded-call model); whether a distinguisher restricted to $\mathrm{poly}(\log N)$ queries (and $\mathrm{poly}(\log N)$-bit exponents $|m|$) can distinguish $\mathcal{F}'$ from $\mathcal{PFF}$ is **not** resolved here.

## Gate 1 Novelty Status

Logged in [notes/scout-5-screen.md](file:///Users/kolin/Documents/open-math/targets/tsaban-cs0207027-rnd3-fast-forward/notes/scout-5-screen.md). All checks clear (`0` prior resolutions across `novelty_grep.py` 115 files, `isitsolved_watch.py`, `hexagonmath.org`, `api.figshare.com`, quoted `zenodo.org`, GitHub Search API, live `arxiv_fetch.py`, `OpenCitations` 5/5, `Semantic Scholar` 8/8 `next=None` on both `ARXIV:cs/0207027` and `DOI:10.1016/S0196-6774(03)00017-8`, and `search_web`).
