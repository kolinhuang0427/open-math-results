---
slug: backstrom-jonsson-jair3968-nonsp-causal-border
title: "NP-Hard vs. NP-Intermediate Borderline for Non-SP-Closed Causal Graph Classes"
status: reported
reported_utc: 2026-12-29T17:19:00Z
outcome: proved
owner: scout-3
updated: "2026-12-29T17:19:00Z"
source: "C. Bäckström & P. Jonsson, A Refined View of Causal Graphs and Component Sizes: SP-Closed Graph Classes and Beyond, Journal of Artificial Intelligence Research 47 (2013), 575-611, Section 7 (pp. 606-607)"
doi: "10.1613/jair.3968"
vor_url: "https://www.jair.org/index.php/jair/article/view/10827"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10827/25838"
vor_pdf_sha256: "bea13a4ce5fadc72fa9177181f29ff78b4423c55e973f54dae1094432206e743"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2013 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.3968", "jair:10827/25838", "arXiv:1402.0588"]
tags: ["complexity-theory", "planning", "causal-graphs", "np-intermediate", "eth", "sp-closure", "diamond-oa"]
---

# Target: NP-Hard vs. NP-Intermediate Borderline for Non-SP-Closed Causal Graph Classes

- **Source:** Christer Bäckström and Peter Jonsson, *A Refined View of Causal Graphs and Component Sizes: SP-Closed Graph Classes and Beyond*, *Journal of Artificial Intelligence Research* **47** (2013), 575–611 (submitted `02/13`, published `07/13`; age `13.4` years as of Dec 2026), §7 (*NP-Hard and NP-Intermediate Classes*), pp. 606–607 / PDF pp. 32–33, with graph notation in §2.3 (p. 582 / PDF p. 8), SP-closure in §5.2 (pp. 593–594 / PDF pp. 19–20), and tournament contrast in §8 (p. 608 / PDF p. 34).
- **PDF checked (publisher VoR):** `37` pages (exact match to printed `pp. 575–611`), `463,874` bytes, SHA-256 `bea13a4ce5fadc72fa9177181f29ff78b4423c55e973f54dae1094432206e743`, zero errata/corrigenda/retractions on the publisher landing page.

## Verbatim Problem Statement

**§7 NP-Hard and NP-Intermediate Classes** (p. 606 / PDF p. 32):
> "If we no longer require the classes to be SP-closed, then they are no longer obviously **NP**-hard even if the components are unbounded. The natural question then arises, can we say something about this middle ground? For instance, can we say something about what the **NP**-intermediate cases may look like and where the borderline between **NP**-hard and **NP**-intermediate is? Although it does not seem likely that we could find any results that characterize this borderline exactly, we can at least give some partial answers to these questions."

The section then proves two bracketing bounds:
- **Theorem 22** (p. 606 / PDF p. 32): *"For every constant integer $k > 1$, there is a class $\mathcal{G}_k$ of graphs such that $\mathrm{cc\text{-}size}(G) \le |V(G)|^{1/k}$ for all $G \in \mathcal{G}_k$ and $\mathrm{PlanExist}(\mathcal{G}_k)$ is **NP**-hard."*
- **Theorem 24** (p. 607 / PDF p. 33): *"For all constant integers $k > 0$ and all classes $\mathcal{C}$ of directed graphs, if $\mathrm{cc\text{-}size}(G) \le \log^k |V(G)|$ for all $G \in \mathcal{C}$, then $\mathrm{PlanExist}(\mathcal{C})$ is not **NP**-hard unless ETH is false."*

**§7 closing gap** (p. 607 / PDF p. 33):
> "Theorems 22 and 24 together thus tell us something about where the borderline between **NP**-intermediate and **NP**-hard graph classes is. However, it is not a very crisp distinction; asymptotically, there is quite a gap between the polylogarithmic functions and the root functions (i.e. functions on the form $x^{1/k}$). One may, for instance, note that the function $f(n) = 2^{(\log n)^{1 - \frac{1}{(\log\log n)^c}}}$ lies within this gap whenever $0 < c < 1$."

## Screening Findings (Exact Obstruction Isolated)

1. **Concrete gap question:** For monotone functions $f(n)$ between polylogarithmic $\log^k n$ and root functions $n^{1/k}$ (such as the paper's example $f(n) = 2^{(\log n)^{1 - 1/(\log\log n)^c}}$ for $0 < c < 1$), can a non-SP-closed graph class $\mathcal{C}$ with $\mathrm{cc\text{-}size}(G) \le f(|V(G)|)$ yield **NP**-hard $\mathrm{PlanExist}(\mathcal{C})$, or does ETH rule out **NP**-hardness across the entire sub-root regime $f(n) = n^{o(1)}$?
2. **Exact obstruction & observation on Theorem 24's exponent:** Theorem 22 maps a `dP_m` instance to $G_m$ consisting of $m^{k-1}$ disjoint copies of `dP_m`, keeping $|V(G_m)| = m^k$ polynomial only for constant $k$. In Theorem 24, solving an instance $\Pi$ of size $x = \|\Pi\|$ with $\mathrm{cc\text{-}size}(CG(\Pi)) \le f(x)$ takes time $O(x^{1 + 2 f(x)}) = 2^{(1 + 2 f(x))\log_2 x}$ (since $|V| \le x$ and $d \le x$). Under any polynomial-time reduction of size $p(n) = O(n^r)$ from `3SAT`, every monotone function satisfying $f(x) = x^{o(1)}$ (including $2^{(\log x)^{1 - 1/(\log\log x)^c}}$) satisfies $f(p(n)) \le p(n)^{1/(2r)} = O(n^{1/2}) = o(n / \log n)$, which suggests the paper's own Dijkstra-per-component bound may extend directly from $\log^k x$ to all monotone $f(x) = x^{o(1)}$ (sharpening the ETH gap to $x^{o(1)}$ vs. $x^{1/k}$, subject to checking exact encoding and monotonicity assumptions — e.g., what happens for non-monotone or infinitely-often-large $f$, or under randomized/Turing reductions).
3. **Why the SP-closure contrast matters:** Fig. 7 (p. 593) shows acyclicity is not minor-closed (contracting $(v_1, v_4)$ creates a 3-cycle), motivating SP-closure (Def. 11). Section 8 (p. 608) shows non-SP-closed classes such as tournaments $\mathbf{T}$ ($T_3$ contains $dP_3 \notin \mathbf{T}$) can still be **NP**-hard without Theorem 22's sparse padding.

## Result Summary (See [PROOF.md](PROOF.md))

Closes the entire polylogarithmic-to-sub-root gap between Theorems 22 and 24 (including $f_c(x) = 2^{(\log_2 x)^{1 - 1/(\log_2\log_2 x)^c}}$ for all $0 < c < 1$), sharpening the ETH borderline to $f(x) = x^{o(1)}$ versus $f(x) = x^{\Omega(1)}$:

1. **Theorem 1 (Full $x^{o(1)}$ extension of Theorem 24, promise problem):** For *any* function $f : \mathbb{N}_{\ge 1} \to \mathbb{R}_{\ge 0}$ (monotonicity not required) with $f(x) = x^{o(1)}$ and any class $\mathcal{C}$ of directed graphs with $\mathrm{cc\text{-}size}(G) \le f(|V(G)|)$, the promise problem $\mathrm{PlanExist}(\mathcal{C})$ is **not $\mathbf{NP}$-hard** (even under poly-time Turing reductions, using an explicit multi-tape TM $K_0 (\max(2,x))^{2c+4}$ solver and out-of-promise guard $c_\Pi > M_\varepsilon + x^{1/(2R)} \Rightarrow \mathrm{NO}$) unless ETH fails. If $\mathcal{C}$ has unbounded component sizes, then under $\mathrm{ETH} + \mathrm{W}[1] \not\subseteq \mathrm{nu\text{-}FPT}$, $\mathrm{PlanExist}(\mathcal{C})$ is **neither in $\mathbf{P}$ nor $\mathbf{NP}$-hard** (unconditional $\mathbf{NP}$-membership is *not* claimed, and fails under NETH for $\omega(\log N) \le f(N) \le N^{o(1)}$ via the `co-3SAT` binary-counter remark).
2. **Corollary 2 (Paper's explicit gap function):** $f_c(x) = 2^{(\log_2 x)^{1 - 1/(\log_2\log_2 x)^c}}$ ($0 < c < 1$), $x^{1/\log_2\log_2 x}$, and $x^{1/\alpha(x)}$ ($\alpha \to \infty$) all satisfy $x^{o(1)}$, so Theorem 1 applies.
3. **Theorem 3 (Tight converse for $x^{\Omega(1)}$):** If $f(x) \ge x^{1/k}$ for all $x \ge X_0$ (constant $k \ge 2$), the cofinite subclass $\mathcal{C} = \{G_m \in \mathcal{G}_k : m^k \ge \max(X_0, 2^k)\}$ yields $\mathbf{NP}$-hard $\mathrm{PlanExist}(\mathcal{C})$ (solving $m^k < \max(X_0, 2^k)$ in polynomial time $O(\|\Pi\|^{2X_0^{1/k}+4})$ and mapping to explicit binary-domain $\Pi^\pm_{m_0}$).

## Verification

Proof verifier: `.venv/bin/python -B -W error -u targets/backstrom-jonsson-jair3968-nonsp-causal-border/verify_border.py` (exit `0`; AST-audited pure-integer stdlib `ast`/`sys` only).

Legacy screening baseline command:
```text
.venv/bin/python -B -W error -u targets/backstrom-jonsson-jair3968-nonsp-causal-border/verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=1584 imports=['ast', 'sys'] | PROP1_TIGHT=12 | FIG7_CYCLE=True | T3_NON_SP=True | THM22_CHECKS=7 | GAP_A=(4096<65536,mid^3<2^64) | GAP_B=(1953125<33554432,mid^4<2^125) | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Status is `reported` (`2026-12-29T17:19:00Z` as `#380`, `outcome: proved` for the conditional ETH dichotomy in `PROOF.md`; `audit-2` R2 `PASS`, disjoint Gate 3 `PASS` by `watch-2` in `notes/novelty-g3-watch-2.md`).
- Does **not** claim unconditional $\mathbf{NP}$-intermediateness (requires $\mathrm{PlanExist}(\mathcal{C}) \in \mathbf{NP}$), oscillating functions ($\liminf = 0 < \limsup$), unconditional (non-ETH) separations, or arbitrary non-SP-closed classes without a component-size bound.
- Both `verify_border.py` and `verify.py` are exact, AST-audited pure-integer scripts (imports only `ast` and `sys`; zero floats, complex numbers, division, modulo, exponentiation, shifts, or bitwise ops).
- Nothing in this file has been externally peer-reviewed or formalized in Lean 4.
