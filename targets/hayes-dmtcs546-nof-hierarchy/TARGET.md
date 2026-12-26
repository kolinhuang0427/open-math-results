---
title: "Non-constructive best-case equipartition separation of the k-party NOF hierarchy beyond k = O(log n)"
source: "Thomas P. Hayes, Separating the k-party communication complexity hierarchy: an application of the Zarankiewicz problem, Discrete Mathematics and Theoretical Computer Science 13:4 (2011), 15-22, Section 3, p. 21"
year: 2011
age_years: 15.1
area: "communication complexity / number-on-forehead / boolean functions / probabilistic method"
identifiers: ["doi:10.46298/dmtcs.546", "dmtcs:546"]
vor_url: "https://dmtcs.episciences.org/546"
vor_pdf_url: "https://dmtcs.episciences.org/546/pdf"
vor_pdf_sha256: "ff267da29a21a00670f65f052511c1a3d8937929a209c88a1e052924b1e51800"
license: "Diamond open access (Discrete Mathematics & Theoretical Computer Science)"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-26T11:03:27Z"
---

# Hayes (2011), Section 3: Non-Constructive $k$- vs $(k+1)$-Party NOF Separation Beyond $k = O(\log n)$

## Verbatim Target Statement

From Thomas P. Hayes, *Separating the $k$-party communication complexity hierarchy: an application of the Zarankiewicz problem*, *Discrete Mathematics and Theoretical Computer Science* (*DMTCS*) vol. **13:4**, 2011, pp. 15–22 (received Feb 18, 2011; revised Oct 20, 2011; accepted Oct 21, 2011; published Nov 13, 2011), Section 3, p. 21:

> For the question of separating the $k$-party communication hierarchy, we do not even know of a non-constructive proof that the $k$-player versus $(k+1)$-player separation extends beyond $k = O(\log n)$ players, in either the best-case or the worst-case partition models. An answer to this question would be welcome.

Here, for a Boolean function $f : \{0,1\}^n \to \{0,1\}$ and an integer $k \ge 2$, the *best-case equipartition* deterministic Number-on-Forehead (NOF) communication complexity $C_k^{\mathrm{best}}(f)$ is the minimum over all ordered partitions $W = (W_1, \dots, W_k)$ of $[n]$ with part sizes differing by at most $1$ of the worst-case bit cost of a deterministic $k$-party NOF protocol computing $f$ under $W$ (Hayes, pp. 15–16).

## Verdict

**Proved (`status: candidate`, `outcome: proved`).** **Yes** in the **best-case equipartition deterministic NOF model**: there is an elementary non-constructive (counting) proof extending the $k$-player versus $(k+1)$-player separation from $k = O(\log n)$ all the way to $k = o(n^{1/3})$ (and constant-factor separation up to $k = \Theta(n^{1/3})$).

Specifically, for all integers $n \ge 16$ and $2 \le k \le n$ with $k \le 2^{\lceil n/(k+1) \rceil}$, there exists $f : \{0,1\}^n \to \{0,1\}$ such that
$$C_{k+1}^{\mathrm{best}}(f) \le k + 1 \qquad \text{and} \qquad C_k^{\mathrm{best}}(f) \ge \lfloor n/k \rfloor - \lceil n/(k+1) \rceil + \lfloor \log_2(k+1) \rfloor - 2 > \frac{n}{k(k+1)} + \log_2(k+1) - 5.$$
For any $2 \le k(n) = o(n^{1/3})$, this gives $C_{k+1}^{\mathrm{best}}(f_n) \le k + 1$ versus $C_k^{\mathrm{best}}(f_n) = \Omega(n/k^2) = \omega(k)$ (e.g., $O((\log n)^2)$ vs $\Omega(n/(\log n)^4)$ at $k = \lfloor (\log_2 n)^2 \rfloor$, and $O(n^{1/4})$ vs $\Omega(n^{1/2})$ at $k = \lfloor n^{1/4} \rfloor$).

The proof in `PROOF.md` takes the family $\mathcal{F}$ of mod-$2$ sums $\sum_{i=1}^{k+1} g_i(x_{-V_i}) \pmod 2$ over a single fixed equipartition $V = (V_1, \dots, V_{k+1})$: every $f \in \mathcal{F}$ has a $(k+1)$-bit protocol under $V$, the exact $\mathbb{F}_2$-dimension of $\mathcal{F}$ is $d = 2^n - \prod_{i=1}^{k+1}(2^{|V_i|} - 1) \ge \frac{k+1}{2} 2^{n - \lceil n/(k+1) \rceil}$ (by Bonferroni), and counting all normalized depth-$(c+1)$ deterministic $k$-party NOF protocols across all $\le k^n$ equipartitions yields strictly fewer than $2^{2^{c+2} 2^{n - \lfloor n/k \rfloor}}$ functions.

## Verification Output

Command: `.venv/bin/python -B -W error -u targets/hayes-dmtcs546-nof-hierarchy/verify.py` (exit `0`, pure-integer AST-clean, `575` lines, `3528` nodes, imports `['sys']`, `AST_BAD: []`):

```text
EXACT_SMALL_OK n3_dim=7 dims={(2, 1, 1): 13, (2, 2, 1): 23, (2, 2, 2): 37, (2, 2, 2, 2): 175} n3_one_spk=38le256
BONF_AND_N4_OK bonf_cases=120 n16_k2_d=4993 logN=273 bound=1024
REGIME_OK k=16 n=27200 floor_log2n=14 Ck1_le=17 Ck_ge=102 floor_ratio=6
REGIME_OK k=100 n=1515000 floor_log2n=20 Ck1_le=101 Ck_ge=154 floor_ratio=1
REGIME_OK k=100 n=10000000 floor_log2n=23 Ck1_le=101 Ck_ge=994 floor_ratio=9
REGIME_OK k=1000 n=10010000000 floor_log2n=33 Ck1_le=1001 Ck_ge=10007 floor_ratio=9
REGIME_OK k=1000 n=10000000007 floor_log2n=33 Ck1_le=1001 Ck_ge=9997 floor_ratio=9
REGIME_OK k=10000 n=10000000000000000 floor_log2n=53 Ck1_le=10001 Ck_ge=99990011 floor_ratio=9998
NEGATIVE_TEST_OK n=16 k=8 S=2 M=2 bound=1le3
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This result resolves Hayes's (2011, Section 3, p. 21) open question for a **non-constructive** $k$- versus $(k+1)$-party separation beyond $k = O(\log n)$ in the **best-case equipartition deterministic NOF model**, up to $k(n) = o(n^{1/3})$ (and constant-factor separation at $k(n) = \Theta(n^{1/3})$).
- It does **not** settle the **worst-case partition model**, does **not** extend beyond $k(n) = \Theta(n^{1/3})$, does **not** obtain $C_k^{\mathrm{best}} = \Omega(n)$ versus $C_{k+1}^{\mathrm{best}} = O(1)$ for growing $k$, does **not** cover randomized or quantum NOF models, and does **not** construct explicit functions.
- The proof in `PROOF.md` is self-contained and `verify.py` verifies finite integer instances and cleared-denominator inequalities; it has not been externally peer-reviewed and has not been formalized in Lean 4.
