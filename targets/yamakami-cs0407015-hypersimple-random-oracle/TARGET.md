---
source: "arXiv:cs/0407015v2 (cs_0407015.tex / simple--webposting-final.tex, L1438; Section 6); Theoretical Computer Science 347(1-2), pp. 90-129 (2005)"
status: reported
owner: scout-7
updated: 2026-12-01
identifiers:
  arxiv: cs/0407015
  doi: 10.1016/j.tcs.2005.03.055
---

# Yamakami–Suzuki (2004/2005) — Honest $\Sigma_k^p$-Hypersimple Sets Relative to a Random Oracle

## Verbatim Open Problem Statement

From Tomoyuki Yamakami and Toshio Suzuki, *"Resource bounded immunity and simplicity"*, `arXiv:cs/0407015v2` (`simple--webposting-final.tex`, Section 6 "Hyperimmunity and Hypersimplicity", `L1438`, following Propositions `exist-hypersimple` and `prop:hyper-random`; published in *Theoretical Computer Science*, vol. 347, issues 1–2, pp. 90–129, November 2005, DOI `10.1016/j.tcs.2005.03.055`):

> "An important open problem is to prove that, at each level $k$ of the polynomial hierarchy, an honest $\Sigma_k^p$-hypersimple set exists relative to a random oracle."

Definitions (`simple--webposting-final.tex`, `L1201–1257`):
- A $\Sigma_k^p(X)$-array $\mathcal{D} = \{D_s\}_{s \in \Sigma^*}$ via a supporting partial single-valued function $f \in \Sigma_k^p(X)\mathrm{SV}$ (with $\mathrm{dom}(f)$ infinite, $D_s \neq \emptyset$ represented by $f(s)$ for $s \in \mathrm{dom}(f)$, and $D_s = \emptyset$ outside $\mathrm{dom}(f)$) is *honest* if there exists a polynomial $p$ with $|s| \le p(|x|)$ for all $s \in \mathrm{dom}(f)$ and $x \in D_s$, and *eventually disjoint* if for every $x \in \mathrm{dom}(f)$ there exists $y \in \mathrm{dom}(f)$ with $y \ge x$, $D_x \cap D_y = \emptyset$, and $D_y$ surpassing $D_x$.
- $S \subseteq \Sigma^*$ is *honestly $\mathcal{C}$-hyperimmune* if $S$ is infinite and no honest, eventually disjoint $\mathcal{C}$-array intersects $S$ (i.e., $D_s \cap S \neq \emptyset$ for all $s \in \mathrm{dom}(f)$).
- $S$ is *honestly $\mathcal{C}$-hypersimple* if $S \in \mathcal{C}$ and $\overline{S}$ is honestly $\mathcal{C}$-hyperimmune.

## Gate 1 Novelty & Relation to Prior Art

- `targets/` check: `targets/yamakami-2004-ph-immune-simple-oracle` covers the later custom-measure problem (`L1793` of `cs/0407015v2`) and explicitly leaves the uniform random oracle open; `novelty_grep.py` found zero targets covering `L1438` or honest $\Sigma_k^p$-hypersimplicity.
- `isitsolved_watch.py`: `IIS-C-2409` corresponds to `yamakami-2004-ph-immune-simple-oracle` (`L1793` only); zero claims for `hypersimple` or `L1438`.
- Citing literature (`10.1016/j.tcs.2005.03.055`, Crossref: 4, OpenAlex: 7, Semantic Scholar: 10): none address `L1438` (detailed in `notes/lit-check.md`).
- **Crucial recent prior art (October 2026):** Gabriel Istrate (`arXiv:2610.05315v1`, *"Separations with Immunity Relative to a Random Oracle in Computational Complexity"*, Oct 2026; ECCC TR26-318) proves `Theorem 1(b)`: with probability 1 over a random oracle $A$, simultaneously for every $k \ge 1$ there exists an infinite language $R_k^A \in \Pi_k^{P,A}$ that is $\Sigma_k^{P,A}$-immune, using Rossman–Servedio–Tan's (`arXiv:1504.03398`) average-case depth hierarchy via a poly-time reparameterized Sipser family $G_{d,m}$ and the rare-or-wrong / conditional Borel–Cantelli method on $t_j = 2^{j!}$.
- **Exact remaining gap resolved here:** `2610.05315` does not cite `cs/0407015` and does not state or prove honest $\Sigma_k^p$-hypersimplicity; moreover, its support lengths $t_j = 2^{j!}$ do not satisfy Yamakami–Suzuki's doubly-exponential tower hypothesis $\hat{2}_{j+1} = 2^{2^{\hat{2}_j}}$ needed for `Lemma tower-selective` (`cs/0407015`, `L1412`). In `PROOF.md`, we modify the tower lengths in Istrate's construction to $\hat{2}_j \in \hat{T}$, verify all poly-time decidability, spacing, and summability hypotheses for $\hat{T}$, and chain the resulting $\Sigma_k^p(X)$-immunity of $\hat{R}_k^X \in \Pi_k^p(X) \subseteq \mathrm{DEXP}^X$ with Yamakami–Suzuki's relativized `Lemma tower-selective` and `Lemma lemma:selective` (completing edge-case handling on off-tower inputs) to obtain an honest $\Sigma_k^p(X)$-hypersimple set $S_k^X = \overline{\hat{R}_k^X}$ simultaneously for all $k \ge 1$ with probability 1 over a random oracle $X$.
- **Verification & Audit Receipts:** [`verify.py`](verify.py) (`YAMAKAMI_HYPERSIMPLE_RANDOM_ORACLE_VERIFY_PASS`, Suites 0–3, AST-clean, exit 0), [`notes/indep_check_check-3.py`](notes/indep_check_check-3.py) (`INDEP_CHECK_3_YAMAKAMI_HYPERSIMPLE_RANDOM_ORACLE_PASS`, AST-clean, exit 0; [`notes/check-check-3.md`](notes/check-check-3.md)), blind Pro Gate 3 audit PASS on Pass 1 with zero blocking defects ([`notes/audit-audit-2.md`](notes/audit-audit-2.md)), Gate 2 novelty audit ([`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md)), and specialist 2004–Nov 2026 prior-art audit ([`notes/watch-2-prior-art.md`](notes/watch-2-prior-art.md)).
