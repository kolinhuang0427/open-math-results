---
source: "Pascal Koiran (2009/2010), 'A Hitting Set Construction, with Application to Arithmetic Circuit Lower Bounds', arXiv:0907.5575v2 (2009), Section 6 Item 1 (L636–645), Item 2 (L657–663), & Acknowledgments (L667); prior partial progress in KPT12/15 (arXiv:1205.1015v3) & CGKPS13/21 (arXiv:1311.5694v2 / JSC 2021, Thm 3.7)"
status: reported
owner: attack-2
started: 2026-11-29T19:24:44Z
updated: 2026-11-29T20:40:00Z
identifiers:
  - "arXiv:0907.5575"
  - "arXiv:1205.1015"
  - "arXiv:1311.5694"
  - "supersparse-varying-binomial-PIT"
---

# Deterministic PIT & Lower Bounds for Supersparse Sums $\sum_{j=0}^t c_j X^{\alpha_j}(a_j + b_j X)^{\beta_j}$ (`koiran-0907.5575-varying-binomial-pit`)

## Exact Verbatim Statements

From Pascal Koiran, *"A Hitting Set Construction, with Application to Arithmetic Circuit Lower Bounds"* (`tools/.arxiv_cache/eprint/0907.5575/main.tex`, Section 6 `Further Remarks`, Item 2, lines 657–663, and Acknowledgments, line 667):

> **Open Question (§6, Item 2, lines 657–663):**
> "2. Consider now expressions of the form
> $$\sum_{j=0}^t c_j X^{\alpha_j} (a_j + b_j X)^{\beta_j}.$$
> In~(\ref{expression}) we have $a_j = a$ and $b_j = b$ for all $j$.
> Is deterministic identity testing feasible, either in a black-box or non-black-box way~? Is it possible to derive lower bounds for this form of polynomial representation~?"

> **Related Kaltofen Question (line 667):**
> "can the polynomial $(X^n-1)/(X-1)$ be represented efficiently under form~(\ref{expression}) ?"

*(Prior partial progress: Koiran–Portier–Tavenas, `arXiv:1205.1015v3` / *J. Symb. Comput.* **68**, 2015, settled the **real-root** and **$\mathbb{R}$-black-box query** regime via `Thm_model2` / `cor_blackbox2`: $Z_{\mathbb{R}}(f) = O(t^4)$, giving $O(t^4)$-query black-box hitting sets over $\mathbb{R}$ and exponential lower bounds for $\prod_{i=1}^{2^n}(X-i)$, while `pro_whitebox1` took $\tilde{O}(C 2^{4mk^2\log t})$. Chattopadhyay–Grenet–Koiran–Portier–Strozecki, `arXiv:1311.5694v2` / *J. Symb. Comput.* **104**, 2021, **Theorem 3.7** (`CGKPS13/21`), subsequently proved deterministic polynomial-time white-box PIT over any number field for arbitrary **monic** sums of products of powers $\sum_j a_j \prod_i f_i^{\alpha_{i,j}}$ — subsuming monic varying binomials — and gave a non-monic oracle reduction to $\sum_j a_j \prod_i \lambda_i^{\alpha_{i,j}} = 0$ (which combined with Lenstra 1999 in Theorem 3.5 also implies single-base deterministic $\mathsf{P}$ PIT). Still left open through Nov 2026: Kaltofen's $(X^N-1)/(X-1)$ question, unconditional complex/char-$0$ lower bounds for varying binomials and for $\prod_{i=1}^M(X^i-1)$ in §6 Items 1–2, unconditional non-monic $\mathsf{P}$ PIT for multi-root/mixed components and $\le 2$-base single-root components, and exact $\mathsf{P}$-Turing equivalences to shared-exponent $\mathsf{PowSumZero}$ / $\mathsf{MultiPowSumZero}$.)*

## Origin Year & P-vs-NP Connection

- **Origin year:** **2009** (`arXiv:0907.5575`).
- **Connection to P vs. NP:** By Heintz–Schnorr (1980) and Kabanets–Impagliazzo (2004), deterministic polynomial identity testing (`PIT`) for depth-3/4 supersparse polynomial models translates directly into explicit arithmetic circuit lower bounds (`VP` vs `VNP`, algebraic analogue of `P` vs `NP`). Koiran (`0907.5575`) proved this "hardness-from-derandomization" paradigm for fixed-binomial supersparse sums $\sum c_j X^{\alpha_j}(a+bX)^{\beta_j}$, and posed Item 2 for varying linear forms $(a_j + b_j X)^{\beta_j}$, a direct univariate precursor to Koiran's real $\tau$-conjecture (`1004.4960`).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-11-29T15:34:33Z`
- **`targets/` check:** Unclaimed (`koiran-1004.4960-real-tau` covers the general real $\tau$-conjecture; `0907.5575` varying-binomial PIT and Kaltofen's $(X^N-1)/(X-1)$ question are distinct).
- **Local snapshots (`tools/novelty_grep.py` & `tools/isitsolved_watch.py`):** Queried `"0907.5575"`, `"Kaltofen-Koiran"`, `"supersparse"`, `"Brownawell-Masser"`, `"a_j + b_j"` across `1,865` files -> `0` resolutions of deterministic polynomial-time white-box PIT for `0907.5575` §6 Item 2.
- **GitHub (`gh search code`) & Intervening Literature (2009–2026):** Directly audited `1205.1015v3` (`KPT12/15`), `1107.1434` (`GKPS11`), and `1311.5694v2` / *J. Symb. Comput.* **104**, 2021 (`CGKPS13/21`, Theorems 2.6, 3.5, 3.7). While `CGKPS13/21` Theorem 3.7 settles **monic** white-box PIT and the unrestricted non-monic $\mathsf{MultiPowSumZero}$ upper reduction (and single-base PIT with Lenstra 1999), Kaltofen's $(X^N-1)/(X-1)$ question, complex/char-$0$ lower bounds for §6 Items 1–2 (including $\prod_{i=1}^M(X^i-1)$), non-monic multi-root/two-base $\mathsf{P}$ PIT refinements, and exact $\mathsf{P}$-Turing equivalences (`PowSumZero` / `MultiPowSumZero`) remain open through Nov 2026.

## Settlement Summary (`attack-2`, Pass-2 revised `2026-11-29T20:27:19Z`)

See [`PROOF.md`](PROOF.md), zero-float [`verify.py`](verify.py) (`PASS`, `2.15s`), [`notes/lit-check-h6.md`](notes/lit-check-h6.md), and Pass-1 blind audit [`AUDIT.md`](AUDIT.md) (all Pass-1 items resolved):

1. **Core Self-Contained Wronskian Engine (`Lemmas 1–3`, `Theorems 1–2`):** Following the classical Wronskian $S$-unit / multiplicity lineage (Voloch 1985; Brownawell–Masser 1986; Zannier 1993/1995; Kayal–Saha 2011; `CGKPS13/21` Theorem 2.6), gives short self-contained char-$0$ proofs of (i) the quadratic pairwise $S$-unit height bound $\operatorname{ht}(f_a/f_b) \le (m-2)^2 \max(0, |S_0|-1)$ for arbitrary rank $r \le m-1$ via shortest-hyperedge-path odd/even disjointness (`Theorem 1`), and (ii) the high-multiplicity root bound $\sum_{\xi \notin S_0} \max(0, \operatorname{ord}_\xi(f)-(r-1)) \le \binom{r}{2}\max(0,|S_0|-1)$ (`Theorem 2`).
2. **Novel Unconditional Settlement of Kaltofen's $(X^N-1)/(X-1)$ Question & Sparse-Multiple Lower Bounds (`Theorem 3`, Acknowledgments L667):** Over any char-$0$ field (including $\mathbb{C}$, zero bit-size/height restrictions), representing $(X^N-1)/(X-1)$ requires $N \le 2(t+1)^2$, i.e. **$t \ge \sqrt{N/2}-1 = \Omega(N^{1/2})$** in Koiran's fixed-binomial model `(\ref{expression})`, and $N \le (t+1)^2(t+2)$, i.e. **$t > N^{1/3}-2 = \Omega(N^{1/3})$** in §6 Item 2 varying binomials (both tight at $t=0$: $N \le 2$; generalizes to $(X^N-c)/Q(X)$ for any $Q \mid (X^N-c)$ of degree $d \ge 1$, giving exponential lower bounds in $\log p$ for prime cyclotomics $\Phi_p(X)$).
3. **Novel Unconditional Char-$0$ Lower Bounds for Koiran's $P_M(X) = \prod_{i=1}^M (X^i - 1)$ and All Its Multiples (`Theorem 4` & `Proposition 5`, §6 Item 2 Lower Bounds & §6 Item 1 L643–644):** Eliminating all rational/bit-size hypotheses of `0907.5575` Theorem 1 and the real-root barrier of `KPT12/15`, proves **$M < 12(t+1)^{3/2}$ ($t = \Omega(M^{2/3})$)** for `(\ref{expression})` and §6 Item 1 $\sum c_j(a+bX)^{\alpha_j}(c+dX)^{\beta_j}$, and **$M < 10(t+1)^2$ ($t = \Omega(M^{1/2})$)** for §6 Item 2 varying binomials. Also shows (`Proposition 5`, verified by exact rational Sturm sequences) that $(1+iX)^N - (1-iX)^N$ ($t=1$) has $N$ distinct real roots for every odd $N$, breaking `KPT12/15`'s real-root bound at $t=1$ over $\mathbb{C}$.
4. **Novel Non-Monic White-Box PIT Refinements & Exact $\mathsf{P}$-Turing Equivalences (`Theorems 6, 7(c), 8`, §6 Item 2 PIT):** Refining `CGKPS13/21` (`arXiv:1311.5694v2` / *JSC* 2021, Theorem 3.7 — which already settled monic PIT `Theorem 7(a)`, the unrestricted $\mathsf{MultiPowSumZero}$ upper reduction of `Theorem 8(2)`, and with Lenstra 1999 the single-base case `Theorem 7(b)`, here given a factor-free rational proof via `Lemma 4`):
   - Every non-degenerate **Type-2** component (multi-root or mixed with monomials) has all Case-4 exponents $B_j \le D_C = O(t^4)$ and is decided **unconditionally in deterministic $\mathsf{P}$ even with arbitrarily many distinct non-monic scaling factors $b_j$** (eliminating oracle queries on Type-2 components);
   - Every non-degenerate **Type-1** component reduces from `CGKPS13/21`'s multi-exponent oracle to **shared-exponent $\mathsf{PowSumZero}$**, yielding unconditional deterministic $\mathsf{P}$ whenever each Type-1 component has $\le 2$ distinct scaling magnitudes $|b_j|$ (`Theorem 7(c)`);
   - Matching $\mathsf{P}$-many-one lower reductions establish **exact $\mathsf{P}$-Turing equivalences**: non-degenerate varying-binomial PIT $\equiv_T^{\mathsf{P}} \mathsf{PowSumZero}$ and unrestricted varying-binomial PIT $\equiv_T^{\mathsf{P}} \mathsf{MultiPowSumZero}$ (`Theorem 8`, both inside $\mathsf{EqSLP} \subseteq \mathsf{coRP} \cap \mathsf{CH}$).

## Screening Summary & Verdict for Triage

See [`notes/scout-4-screen.md`](notes/scout-4-screen.md) and [`notes/probe_varying_binomial_pit.py`](notes/probe_varying_binomial_pit.py) (`PASS`).

- **Verdict:** `screened` — **Strong breakthrough signal** on both open halves of `0907.5575` §6 Item 2:
  1. **Polynomial-Time White-Box PIT (via Wronskian $S$-Unit Height Gap):** Proved a self-contained Wronskian bound $\operatorname{ht}(u_i/u_j) \le t(t-1)(t+2)$ on minimal vanishing subsums, partitioning $\sum_{j=0}^t c_j X^{\alpha_j}(a_j+b_j X)^{\beta_j}$ into components of degree $\le O(t^4)$. Gives **deterministic $\mathsf{P}$ white-box PIT** for monic/normalized ($b_j=1$), distinct-root, or $\le 2$-base clusters, and reduces general same-root varying-$b_j$ clusters to diagonal integer power-sum zero testing $\sum E_j b_j^{\beta_{\min}} = 0 \in \mathsf{coRP}$ (`probe_varying_binomial_pit.py` `PASS` on $10^{12}$-degree cases).
  2. **Unconditional Kaltofen $(X^N - 1)/(X - 1)$ Lower Bound over $\mathbb{C}$:** Multiplying by $(X-1)$ keeps pairs $(X u_j, -u_j)$ adjacent at height $1$, forcing $+1$ and $-X^N$ into one component of size $\le 2t+4$ and proving $t = \Omega(N^{1/4})$ over $\mathbb{C}$ with **no bit-size assumptions** (verified tight at $N=5 \implies t \ge 2$ via exact SymPy elimination).
