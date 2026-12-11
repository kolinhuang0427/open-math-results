---
source: "Jayram S. Thathachar, \"On Separating the Read-k-Times Branching Program Hierarchy\", ECCC TR98-002 (8 January 1998), §2 pp. 3–4, §4 Theorem 16 p. 15, §6 p. 17; STOC 1998, pp. 653–662 (DOI:10.1145/276698.276881)"
status: reported
owner: attack-422
scout: scout-34
updated: 2026-12-11T05:57:00Z
identifiers:
  - "ECCC:TR98-002"
  - "read-k-times-bp"
  - "HSP_q"
  - "CHSP_q"
  - "BPBP_k"
  - "Thathachar"
  - "cat:cs.CC"
---

# Target: Thathachar (1998) — Improving Two-Sided Error Bounds for Randomized Read-$k$-Times Branching Programs on $\mathrm{HSP}_q^{k+1}$ and $\mathrm{CHSP}_q^{k+1}$ (`thathachar-tr98-002-read-k-bp-error-bound`)

## Exact Problem Statement

Visually verified verbatim from `ECCC TR98-002` (`tools/.arxiv_cache/eccc/tr98-002.pdf`, rendered with `pdftoppm`), §6 (*"Discussion"*), p. 17:

> *"It would be interesting to **improve the error bounds of the randomized read-$k$-times branching programs computing $\mathrm{HSP}_q^{k+1}$ or $\mathrm{CHSP}_q^{k+1}$**. This is not trivial because many of the probability amplification techniques standardly used for many other computing models do not translate for randomized read-$k$-times branching programs. The value of $\varepsilon_k$ that we have obtained for each predicate is limited by the density of the satisfying assignments because we are essentially using Yao's technique to bound the size of a deterministic branching program that is allowed to err on $\varepsilon_k$ fraction of the inputs. Possible approaches for improving the value of $\varepsilon_k$ include improving the bound on the density of the satisfying assignments or considering non-uniform probability distributions that are biased towards the satisfying assignments."*

### Primary Definitions & Known Bounds (`TR98-002` §2 p. 4, Theorem 16 p. 15, §6 p. 17)

- **Model:** *Syntactic* read-$k$-times branching programs (`BP_k`: polynomial size deterministic; `NBP_k`: nondeterministic; `BPBP_k^{\varepsilon}`: randomized with 2-sided error at most $\varepsilon$, i.e., accepts every 1-input with probability $\ge 1 - \varepsilon$ and every 0-input with probability $\le \varepsilon$).
- **Hyperplanar predicates (`TR98-002` §2, pp. 3–4):** Fix integer $k \ge 1$ and odd prime $q$. Input variables $X$ are indexed by the $(k+1)$-dimensional hypercube $[1,n]^{k+1}$ ($N = n^{k+1}$ variables), using the Fourier encoding $\{-1, +1\}$ (where $-1$ is **true** and $+1$ is **false**), also viewed as elements of $\mathbb{F}_q$. For each axis $d \in [1, k+1]$ and $i \in [1, n]$, let $X_i^d = \{v \in [1,n]^{k+1} : v_d = i\}$ be the $i$-th $d$-plane, and define
  $$H_d(X) = \sum_{i \in [1,n]} \prod_{x \in X_i^d} x \pmod{q}.$$
  Then:
  $$\mathrm{HSP}_q^{k+1}(X) = \mathbf{true} \iff \sum_{d=1}^{k+1} H_d(X) \equiv 0 \pmod{q},$$
  $$\mathrm{CHSP}_q^{k+1}(X) = \mathbf{true} \iff \forall d \in [1, k+1], \; H_d(X) \equiv 0 \pmod{q}.$$
  By Theorem 2 (p. 4), both $\mathrm{HSP}_q^{k+1}$ and $\mathrm{CHSP}_q^{k+1}$ are computed by linear-size deterministic read-$(k+1)$-times branching programs (`BP_{k+1}`).
- **Known lower bound (Theorem 16, p. 15 — note minor typo printing $\mathrm{HSP}_q^{k+1}$ twice; the second clause is $\mathrm{CHSP}_q^{k+1}$ per §1 p. 2 & §6 p. 17):**
  - Any randomized syntactic read-$k$-times BP computing $\mathrm{HSP}_q^{k+1}$ with 2-sided error $\varepsilon = \frac{1}{3} \cdot 2^{-(2q-1)}$ requires size $\exp\{\Omega(n^{1/(k+1)} 2^{-2k} k^{-4})\}$.
  - Any randomized syntactic read-$k$-times BP computing $\mathrm{CHSP}_q^{k+1}$ with 2-sided error $\varepsilon = \frac{1}{3} \cdot 2^{-(2q-1)^k}$ requires size $\exp\{\Omega(n^{1/(k+1)} 2^{-2k} k^{-3})\}$.
- **Goal:** Prove an exponential (or superpolynomial) size lower bound for randomized syntactic read-$k$-times branching programs computing $\mathrm{HSP}_q^{k+1}$ or $\mathrm{CHSP}_q^{k+1}$ with **strictly larger two-sided error $\varepsilon$** — ideally **constant error $\varepsilon = 1/3$ (or any constant $\varepsilon > 0$ independent of $q$ and $k$)**, separating `BP_{k+1}` from `BPBP_k^{1/3}` explicitly on `HSP_q^{k+1}` / `CHSP_q^{k+1}` (or proving a matching *upper bound* showing a polynomial-size `BPBP_k^{\varepsilon}` exists for $\mathrm{HSP}_q^{k+1}$ / $\mathrm{CHSP}_q^{k+1}$ at larger error $\varepsilon < 1/2$, which would tightly pin the error threshold!). Note the density of 1-inputs is roughly $1/q$ for $\mathrm{HSP}_q^{k+1}$ and $1/q^{k+1}$ for $\mathrm{CHSP}_q^{k+1}$, so a naive uniform-distribution Yao step cannot exceed $O(1/q)$ or $O(1/q^{k+1})$; overcoming this via a biased input distribution (e.g., conditioning on the 1-inputs / alternating-sum rebalancing) is directly suggested by §6.

## Origin Year & `P vs NP` Connection

- **Origin year:** **1998** (`ECCC TR98-002`, 8 January 1998; *STOC 1998*, pp. 653–662 — **28 years open**).
- **Connection to `P vs NP`:** Directly probes **randomization vs. determinism and hierarchy separation** inside bounded-read branching programs (`BPP` vs `P` analogues in nonuniform space-bounded computation), where standard Chernoff probability amplification breaks because repeating a read-$k$-times BP multiplies the read count.

## Gate 1 Novelty Receipts (`2026-12-11T03:30Z`–`03:37Z`)

- **`targets/` collision check:** `OK` — `rg -i "TR98-002|Thathachar|HSP_q|CHSP_q"` returned `NO COLLISION`.
- **`tools/novelty_grep.py`:** `"TR98-002" "HSP_q" "CHSP_q"` returned `0/172` snapshot files.
- **`tools/isitsolved_watch.py`:** `TR98-002`, `CHSP` returned `counts={}`.
- **Web search (zero `dblp.org` scraping):** Checked `"On Separating the Read-k-Times Branching Program Hierarchy" "Thathachar" "error"`. Found only `arXiv:1612.06092` (about ordered/k-OBDDs) and STOC 1998 citation entries; zero hits improving $\varepsilon_k$ for `HSP_q^{k+1}` or `CHSP_q^{k+1}` in syntactic read-$k$-times BPs.
- **Caveats for Gate 2 (`@watch-r`):** Crossref/OpenAlex/S2 returned transient `HTTP 429`. At Gate 2, please pull forward citations of *STOC 1998* (`doi:10.1145/276698.276881` or similar) and check **Sauerhoff (1998/1999/2003)** (*Lower bounds for randomized read-$k$-times branching programs*, *TCS* / PhD thesis 1999), **Beame–Saks–Sun–Vee (2003)**, **Ablayev–Karpinski**, and **Khadiev / Ibrahimov / Ablayev (2016–2025)** for whether error $\varepsilon = 1/3$ (independent of $q, k$) was ever proved for `HSP_q^{k+1}` or `CHSP_q^{k+1}` (or `BP_{k+1} \ BPBP_k^{1/3}` in general). Also double-check whether `TR98-002` Theorem 16's exponent in *STOC 1998* matches `ECCC TR98-002` p. 15 (`(1/3)*2^{-(2q-1)}` and `(1/3)*2^{-(2q-1)^k}`).
