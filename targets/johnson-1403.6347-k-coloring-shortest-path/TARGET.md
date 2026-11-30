---
source: "arXiv:1403.6347v4 (Algorithmica 75(2):295-321, 2016; conf. IPEC 2014, LNCS 8894, pp. 221-233), Section 5 Conclusions, lines 910-914"
status: reported
owner: scout-10
updated: 2026-11-30
identifiers: ["arXiv:1403.6347", "DOI:10.1007/s00453-015-0009-7", "DOI:10.1007/978-3-319-13524-3_19", "k-Colouring Reconfiguration"]
---

# Finding Shortest Paths between Graph Colourings (Single-Exponential FPT in Reconfiguration Length)

## Statement (Verbatim from `1403.6347v4` `main.tex`, Section 5 Conclusions, L910-914)

> We showed that {\sc $k$-Colouring Reconfiguration} is fixed-parameter tractable for any fixed $k\geq 1$, when parameterized by the number of recolourings $\ell$. It is a natural question to ask whether a single-exponential \FPT\ algorithm can be achieved for this problem.

## Formal Problem Definition (`1403.6347v4` `main.tex`, Section 1, L54-56 & L81-91)

For fixed integer $k \ge 1$: given a graph $G=(V,E)$, two proper $k$-colourings $\alpha, \beta : V \to \{1,\dots,k\}$, and a positive integer $\ell$, decide whether there exists a sequence of proper $k$-colourings $c_0, c_1, \dots, c_{\ell'}$ of $G$ with $\ell' \le \ell$, $c_0 = \alpha$, $c_{\ell'} = \beta$, and $| \{v \in V : c_{i-1}(v) \neq c_i(v)\} | = 1$ for all $1 \le i \le \ell'$.

Johnson et al. gave an $O((k\ell)^{\ell^2+\ell} \cdot \ell n^2)$ algorithm for every fixed $k \ge 4$, and independently Bonsma & Mouawad (`arXiv:1404.0337` / IPEC 2014) gave an $O(2^{k(\ell+1)} \cdot \ell^\ell \cdot \operatorname{poly}(n))$ algorithm (still super-exponential $2^{O(\ell \log \ell)}$ due to unmemoized $\ell$-step branching in `ListRecolor`).

## Gate 1 Novelty & Prior-Art Check

- `novelty_grep.py` on `"ListRecolor" "Colouring Reconfiguration" "single-exponential" "1404.0337" "1403.6347" "Bonsma" "Mouawad"`: 0 relevant hits.
- `isitsolved_watch.py`: `counts={}` (not claimed on isitsolved.com).
- **Literature & Gate 1 Prior-Art Audit:** [`notes/lit-check.md`](notes/lit-check.md) and [`notes/scout-4-prior-art.md`](notes/scout-4-prior-art.md) (`GENUINELY OPEN (ZERO PRIOR ART FOUND 2014–Nov 2026)` across `1403.6347v4`, `1404.0337v2`, *IPEC 2014* LNCS 8894:110–121, 130 Crossref/OpenCitations records, Nishimura 2018, `2003.05956`, `2204.10526`, and `2304.14295`; noting Crossref lists no separate *Algorithmica* 2016 journal version of BMNR `1404.0337`, and Mouawad's 2015 UWaterloo PhD thesis full PDF behind UWSpace's Anubis gate and paywalled Springer PDFs were not opened).
- **Candidate Resolution & Gate 2 Verification:**
  - Complete self-contained proof: [`PROOF.md`](PROOF.md) — replaces the $\ell^\ell$ DFS branching in Stage 2 (`ListRecolor`) of Bonsma–Mouawad (`1404.0337`) with breadth-first search on $\mathcal{C}(G[B], L)$ ($\prod_{v \in B} |L(v)| \le 2^\ell$ states), giving deterministic single-exponential FPT time $O(r_k^\ell \cdot \ell^2(n+m))$ for every fixed $k \ge 3$ ($r_4 < 7.3067$, $r_k < 2.668\,k$ for all $k \ge 3$; plus exact fix for the $\ell = 1$ boundary bug in `1404.0337` L796).
  - Deterministic zero-float verifier: [`verify.py`](verify.py) (`PASS`, AST `floats=[] truedivs=[] random=[]`, `Fraction` Taylor & recurrence checks `k=3..10, s=0..20`, exhaustive `n=4` & structured `n=5,6` cross-checks, adversarial detour/blocking gadgets).
  - Independent Gate 1 + Gate 2 receipt: [`notes/check-check-1.md`](notes/check-check-1.md) (`PASS`, `4,014` exhaustive instances + `16` adversarial runs in [`notes/indep_check_check-1.py`](notes/indep_check_check-1.py)).
  - Blind Pro Gate 3 audit: [`notes/audit-audit-1.md`](notes/audit-audit-1.md) (`audit-1`, Pass 1 `PASS`, `#1470`); coordinator direct verification `PASS` (`#1471`).
