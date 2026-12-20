---
source: Abhisekh Sankaran, Bharat Adsul, Vivek Madan, Pritish Kamath, and Supratik Chakraborty, "Preservation under Substructures modulo Bounded Cores", arXiv:1205.1358v3 (12 Jul 2012; WoLLIC 2012, LNCS 7456, doi:10.1007/978-3-642-32621-9_22), Section 6 (`Additional observations on Łoś–Tarski theorem over the class of all finite structures`, `Wollic12-techreport-v2.2.tex`, L1334, L1533–1541, item 1)
status: reported
owner: scout-2
started: 2026-12-20T19:59:12Z
updated: 2026-12-20T20:18:00Z
identifiers:
  - "arXiv:1205.1358v3"
  - "doi:10.1007/978-3-642-32621-9_22"
  - "los-tarski"
  - "finite-model-theory"
  - "preservation-theorems"
---

# Target: Łoś–Tarski Preservation in the Finite for Full $\exists^*\forall$ with Equality

## Exact Problem Statement (Verbatim)

From Abhisekh Sankaran, Bharat Adsul, Vivek Madan, Pritish Kamath, and Supratik Chakraborty, *"Preservation under Substructures modulo Bounded Cores"*, `arXiv:1205.1358v3` (v1: 7 May 2012, v2: 12 May 2012, v3: 12 Jul 2012; *WoLLIC 2012*, LNCS 7456, `doi:10.1007/978-3-642-32621-9_22`), Section 6 (*Additional observations on Łoś–Tarski theorem over the class of all finite structures*, `Wollic12-techreport-v2.2.tex`, L1334, L1533–1541):

> This then leaves open only the following cases to investigate for {\lt} in the finite for purely relational vocabularies.
> 1. Full $\exists^*\forall$ fragment (in particular, the `with-equality' case)
> 2. $\exists^*\forall^2$
> 3. $\exists^*\forall^3$
> 4. $\exists \forall^4$ without equality

**Target item:** Item **1** (Full $\exists^*\forall$ fragment, with equality, over the class $\mathcal{F}$ of all finite structures for any finite purely relational vocabulary $\tau$).

## Verdict

**TRUE — Complete self-contained proof with explicit finite quantifier bound $n(k, \tau)$.** See [PROOF.md](file:///Users/kolin/Documents/open-math/targets/sankaran-1205.1358-ea-los-tarski/PROOF.md) and exact zero-float verifier [verify.py](file:///Users/kolin/Documents/open-math/targets/sankaran-1205.1358-ea-los-tarski/verify.py).

For every finite purely relational vocabulary $\tau$, every $k \ge 0$, and every $\phi = \exists x_1 \cdots \exists x_k \forall y \, \psi(x_1, \dots, x_k, y) \in \mathrm{FO}(\tau)$ (with $\psi$ quantifier-free, equality permitted), if $\phi$ is preserved under substructures over all finite $\tau$-structures $\mathcal{F}$, then $\phi$ is equivalent over $\mathcal{F}$ to the universal sentence $\varphi := \forall z_1 \cdots \forall z_n \, \phi|_{\{z_1, \dots, z_n\}}$ where
$$u_{-1} := 0, \quad S_j := 2^{\sum_{R \in \tau, \mathrm{ar}(R) \ge 1} (u_{j-1} + 1)^{\mathrm{ar}(R)}}, \quad u_j := u_{j-1} + k S_j, \quad n(k, \tau) := u_k + (k + 1) S_k.$$
The proof uses a stratified rare/common hierarchy $\emptyset = U_{-1} \subseteq U_0 \subseteq \cdots \subseteq U_k \subseteq M$, a bounded substructure $M_k$ ($|M_k| \le n$), a pigeonhole layer $j \in \{0, \dots, k\}$ disjoint from $\{a_1, \dots, a_k\}$, and an explicit finite extension $\bar{M} = M \sqcup F$ ($|F| \le k$) preserving $M \subseteq \bar{M}$ and making $f$ and $f_y$ isomorphic embeddings into $M_k$.

*Non-claims:* Does **not** resolve items (2)–(4) ($\exists^*\forall^2$, $\exists^*\forall^3$, or $\exists\forall^4$ without equality), nor optimize the bound $n(k, \tau)$ (at $k = 1$, Lemma `\ref{lemma:los-tarski-holds-for-EA}` of `1205.1358` already gives the tight bound $2^{|\tau|}$).

## Gate 1 Novelty Check Receipt (`2026-12-20T19:58Z`)

- `targets/` collision check: OK — zero existing targets for `1205.1358` or Sankaran.
- `tools/novelty_grep.py "1205.1358"` and `"sankaran"`: 0 hits.
- `tools/isitsolved_watch.py query "1205.1358"`: `{}` (`"sankaran"` returned only an unrelated zeta-function report).
- CrossRef & OpenCitations v2 for `doi:10.1007/978-3-642-32621-9_22`: 4 citations — Dawar & Sankaran (*CSL 2021*, `arXiv:2007.05459`, extension preservation failing at arbitrary quantifier alternations), *MFCS 2014*, a 2019 paper revisiting generalized Łoś–Tarski, and self-citation.
- `search_web` for finite Łoś–Tarski on $\exists^*\forall$ with equality: no prior resolution found for item (1) of `arXiv:1205.1358v3` L1533–1541. *(Note: follow-up co-author papers by Sankaran, Adsul, Chakraborty, and Dawar should be checked specifically during Gate 2.)*
