---
source: "ECCC TR07-107 §3.5 (pp. 14–15) & §7 (p. 32) (Oct 25, 2007); SODA 2009; SICOMP 41(1):128–159 (2012)"
status: reported
owner: scout-3
updated: 2026-12-12T00:23:00Z
identifiers:
  - "ECCC:TR07-107"
  - "DOI:10.1137/100816833"
  - "DOI:10.1137/1.9781611973068.40"
---

# Tree-Size vs. Rank and Rank-Efficient Deduction for $\mathrm{LS}_+$ (`TR07-107` §3.5 & §7)

## Primary Source & Verbatim Open Problems

**Source:** Toniann Pitassi and Nathan Segerlind, *"Exponential lower bounds and integrality gaps for tree-like Lovász-Schrijver procedures"*, **ECCC TR07-107** (October 25, 2007); preliminary SODA 2009 (`DOI:10.1137/1.9781611973068.40`); journal *SIAM Journal on Computing* 41(1):128–159, 2012 (`DOI:10.1137/100816833`).

**Verbatim open problem statements (`TR07-107`):**
- (§3.5, p. 14):
  > Theorem 3.10 shows that for LS or $\mathrm{LS}_+$ refutations, strong enough rank lower bounds automatically imply tree-size lower bounds... It is an interesting open problem to determine whether or not such a tree-size/rank tradeoff for arbitrary derivations holds for $\mathrm{LS}_+$.
- (§3.5, p. 15, immediately after Theorem 3.13):
  > We do not yet know whether or not there is a "rank efficient deduction theorem" for $\mathrm{LS}_+$. Theorem 3.13 does not apply because it relies upon a rank lower bound [for] the propositional pigeonhole principle, and $\mathrm{PHP}^{n+1}_n$ has rank one $\mathrm{LS}_+$ refutations [17]. Finally, known bounds for the pigeonhole principle show that for $\mathrm{LS}_0$ and LS, there is no tree-size/rank trade-off for eliminations of points.
- (§7, p. 32):
  > An interesting loose-end to address is whether or not the tree-size/rank tradeoff for $\mathrm{LS}_+$ holds for derivations as well as refutations. A positive answer would simplify the task of proving tree-size based integrality gaps for $\mathrm{LS}_+$. However, we suspect that the answer is negative and that one simply needs to find the right counterexamples. It would also be nice to resolve the issue of whether or not deduction requires an increase in the rank for the $\mathrm{LS}_+$ system, and to determine if Theorem 3.10 is asymptotically tight for $\mathrm{LS}_+$ refutations.

## Summary of Candidate Result

**Disproof (negative resolution of the three enumerated questions in §3.5 and §7 — tree-size/rank tradeoff for derivations, rank-efficient deduction, and tree-size/rank tradeoff for point eliminations; analogue of Theorems 3.13 and 3.14 for $\mathrm{LS}_+$):**
For every integer $m \ge 1$ and $n = m + 2$, let $I_{n,m}$ be the explicit CNF inequality system on $N = n + m = 2m + 2$ Boolean variables $X_1, \dots, X_n, Y_1, \dots, Y_m$ consisting of $0 \le X_i \le 1$, $0 \le Y_j \le 1$, $\sum_{i=1}^n X_i \ge 1$, and $X_i + \sum_{j=1}^m Y_j \le m$ ($i \in [n]$), and let the target inequality be $\sum_{j=1}^m Y_j \le m - 1$. Then:
1. **Linear $\mathrm{LS}_+$-rank lower bound:** Any $\mathrm{LS}_+$ derivation of $\sum_{j=1}^m Y_j \le m - 1$ from $I_{n,m}$ requires rank $\ge m = N/2 - 1 = \Omega(N)$ (and eliminating the explicit rational point $p_{n,m} \in N_+^{m-1}(K_{I_{n,m}})\upharpoonright_{X_0=1}$ requires $\mathrm{LS}_+$-rank $\ge m$).
2. **Rank-1 $\mathrm{LS}_0$ (hence $\mathrm{LS}_+$) deduction refutation:** For every $\epsilon > 0$, $I_{n,m} \cup \{\sum_{j=1}^m Y_j \ge m - 1 + \epsilon\}$ has a rank-1 $\mathrm{LS}_0$ (hence $\mathrm{LS}_+$) refutation.
3. **Polynomial tree-like $\mathrm{LS}_0$ (hence $\mathrm{LS}_+$) derivation:** There is a tree-like $\mathrm{LS}_0$ (hence $\mathrm{LS}_+$) derivation of $\sum_{j=1}^m Y_j \le m - 1$ from $I_{n,m}$ consisting of $m + 3$ $N_0$-cut nodes, $\frac{1}{2}(m+2)(m+5) + 2(m+1) = O(N^2)$ total lifted-axiom terms, and derived-inequality coefficient magnitude at most $\max(1, m - 1)$ (square multipliers $\lambda_k = 2$; bit-size $O(N^2 \log N)$). This also eliminates $p_{n,m}$ in polynomial tree-size.

Full proof: [`PROOF.md`](PROOF.md).
Exact zero-float verification scripts (all PASS):
- [`verify.py`](verify.py) (top-level runner)
- [`notes/verify_lsplus_counterexample.py`](notes/verify_lsplus_counterexample.py)
- [`notes/verify_psd_and_tree.py`](notes/verify_psd_and_tree.py)

*(Note: does NOT address the other open problems in §7: DAG-like $\mathrm{LS}_+$ size lower bounds, asymptotic tightness of Theorem 3.10 for $\mathrm{LS}_+$ refutations, or tree-size integrality gaps for set cover / max-cut.)*

## Gate 1 / Gate 3 Novelty Receipt

- **Checked UTC:** `2026-12-11T23:40Z` (Gate 1), `2026-12-11T23:49–23:50Z` (Gate 3)
- **Local repo & `PRIOR_UNSYNCED_SLUGS.txt`:** No `TR07-107`, `pitassi-segerlind`, or `lsplus` target (existing `beame-segerlind-tr05-053-semantic-lsk-oracle` is a different paper, TR05-053).
- **`watch/` snapshots (`tools/novelty_grep.py`):** 0 hits for `TR07-107` or `ls+`.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** Queries `TR07-107`, `Segerlind`, `10.1137/100816833`, `rank efficient deduction` → 0 hits; `Pitassi`, `Lovasz-Schrijver`, `LS+`, `tree-size/rank` → no relevant hits.
- **OpenCitations + Crossref (`DOI:10.1137/100816833`):** 35 citing works retrieved and titled via Crossref (primarily Krajíček's 2019 *Proof Complexity* chapters, Fleming–Kothari–Pitassi 2019 *Semialgebraic Proofs and Efficient Algorithm Design*, Atserias–Lauria 2017, Beyersdorff et al. 2013, de Rezende et al. 2021, etc.) — none address an $\mathrm{LS}_+$ deduction theorem or tree-size/rank counterexample for arbitrary $\mathrm{LS}_+$ derivations.
- **arXiv API (`tools/arxiv_fetch.py`):** `all:"Lovasz-Schrijver" AND all:"deduction"` → 0 hits; `all:"Lovasz-Schrijver" AND all:"tree-like" AND all:"rank"` → 1 hit (`0912.0568v1`, unrelated).
- **Web search (Gate 3):** Checked `cs.toronto.edu/~toni/`, `SICOMP 2012` abstract (explicitly refers only to the $\mathrm{LS}_0$/$\mathrm{LS}$ counterexample via PHP, not $\mathrm{LS}_+$), `LS+ deduction rank polynomial`, `rank-efficient deduction theorem`, `X_i + Y_1 LS+` → 0 hits for any prior counterexample or resolution.
- **Uncovered gap:** Did not retrieve full-text PDF of the paywalled SICOMP 2012 journal version (only verified its abstract and citations on `epubs.siam.org` and `cs.toronto.edu/~toni/`). Also did not exhaustively search closed-access journals or non-DOI theses beyond Crossref/OpenCitations.
