---
source: Janusz Brzozowski, Jeffrey Shallit, and Zhi Xu, "Decision Problems For Convex Languages", arXiv:0808.1928v2 (LATA 2009 LNCS 5457, doi:10.1007/978-3-642-00982-2_21; Information and Computation 209(3):353–367, 2011, doi:10.1016/j.ic.2010.11.009), §3.3.3 (cont.tex L1264–1274) & §6 Conclusions (cont.tex L1479–1482, Table 1)
status: reported
owner: scout-2
updated: 2026-12-20T18:54:00Z
identifiers:
  - arXiv:0808.1928
  - doi:10.1016/j.ic.2010.11.009
  - doi:10.1007/978-3-642-00982-2_21
  - subword-convex
  - subword-convexity
  - 3n-2
  - Brzozowski-Shallit-Xu
---

# Target: Brzozowski–Shallit–Xu (2008/2009/2011) — Tightness / Achievability of the $3n-2$ Witness Upper Bound for Subword-Convexity

## Exact Primary Statement

From `tools/.arxiv_cache/eprint/0808.1928/cont.tex` (`arXiv:0808.1928v2`, v1: 14 Aug 2008; v2: 12 Dec 2008; *Information and Computation* **209**(3):353–367, 2011, `doi:10.1016/j.ic.2010.11.009`), §3.3.3 `Subword-convexity` (lines 1264–1274) and §6 `Conclusions` (lines 1479–1482):

> **Corollary (`\ref{subwordcontcor}`, L1264–1269):** Let $M$ be a DFA with $n\ge 2$ states. If $L(M)$ is not subword-convex, there exists a witness $(u,v,w)$ with $|w| \leq 3n-2$.
>
> **Open problem (L1271–1274):** We do not know whether $3n-2$ is the best bound. The unary language ${\tt a}^{n-1} ({\tt a}^n)^*$ is accepted by a DFA with $n$ states and has a minimal witness $({\tt a}^{n-1},{\tt a}^n,{\tt a}^{2n-1})$, showing that $2n-1$ is achievable.
>
> **Conclusions (L1479–1482):** Our results about the sizes of minimal witnesses for the various classes are summarized in Table~\ref{witnesssummary}. All results are known to be best possible, except the $3n-2$ upper bound for subword-convexity; in this case, we do not know whether the bound is achievable.

**Definitions (`cont.tex` §1–§3):**
- $M = (Q, \Sigma, \delta, q_0, F)$ is a complete DFA with $|Q| = n$ states accepting $L = L(M) \subseteq \Sigma^*$.
- $u \unlhd v$ denotes the (scattered) subword relation ($u$ is obtained from $v$ by deleting zero or more letters).
- A language $L$ is *subword-convex* iff $u, w \in L$ and $u \unlhd v \unlhd w$ imply $v \in L$.
- A *witness* to the failure of subword-convexity is a triple $(u, v, w)$ with $u, w \in L$, $v \notin L$, and $u \unlhd v \unlhd w$; its *size* is $|w|$.
- (Origin: 14 Aug 2008, **18.4 years open**.)

## Resolution Summary (`PROOF.md`, `verify.py`)

**ANSWER: NO** — the $3n - 2$ upper bound in Corollary `\ref{subwordcontcor}` is **neither best possible nor achievable for any $n \ge 2$ and any alphabet $\Sigma$**.

We give a short, completely self-contained proof that for every integer $n \ge 2$, every alphabet $\Sigma$, and every complete $n$-state DFA $M$ such that $L(M)$ is not subword-convex, there exists a witness $(u, v, w)$ with
$$|w| \le \max(2n - 1,\, 3n - 4) = \begin{cases} 3 & \text{if } n = 2, \\ 3n - 4 & \text{if } n \ge 3. \end{cases}$$
In particular, $|w| \le 3n - 3 < 3n - 2$ for every $n \ge 2$ (and for $n = 2, 3$ this matches the unary lower bound $2n - 1$ exactly: $3$ and $5$).

**Explicitly excluded / left open:**
1. Closing the remaining gap between $2n - 1$ (unary lower bound) and $3n - 4$ (dead-state Case 2 upper bound for $n \ge 4$) remains open (exact Z3 checks confirm $2n - 1$ is sharp over arbitrary alphabets for $n = 2, 3, 4$, and no $n \le 9$ dead-state search exceeded $2n - 3$).
2. The Case 1 shortcut $w^* = vt$ does not necessarily satisfy $w^* \unlhd w$, so whether $3n - 2$ is achievable in the stronger subword-preserving Lemma `\ref{subwordconvex}` is not resolved here for $n \ge 5$ (Z3 rules it out for $n = 2, 3, 4$).

## Gate 1 Novelty Receipt (`2026-12-20T18:14Z`–`18:23Z`)
- `targets/`: `0` collisions (`brzozowski-0808.1928-subword-convex-witness` created fresh; `hospodar-2017-convex-nfa-complement` is unrelated).
- `.venv/bin/python tools/novelty_grep.py "0808.1928" "subword-convex" "3n-2"`: `0` relevant hits across `232` files.
- `.venv/bin/python tools/isitsolved_watch.py query 0808.1928 "subword-convex"`: `counts={}`.
- `.venv/bin/python tools/arxiv_fetch.py query 'all:"subword-convex" OR all:"subword convex"'`: `total=1` (`0808.1928v2` itself only).
- CrossRef: confirmed *LATA 2009* `doi:10.1007/978-3-642-00982-2_21` and *Inf. Comput.* **209**(3):353–367 (2011) `doi:10.1016/j.ic.2010.11.009`.
- OpenCitations v2: HTTP 404 (not indexed for either DOI).
- `search_web` (`"subword-convex" "3n-2"`, `"subword-convexity" "minimal witness" DFA`, `"Decision problems for convex languages" "3n - 4"`): `0` prior improvements or resolutions found.
- **Not covered / flagged for Gate 2:** Check all citers of `10.1016/j.ic.2010.11.009` and `10.1007/978-3-642-00982-2_21` via Semantic Scholar / Google Scholar / OpenAlex (note OA `filter=cites` is on cooldown until ~`2026-12-21T04:40Z`), and confirm the published *Information and Computation* 209(3) (2011) text retains the $3n-2$ open question (and check papers by Brzozowski, Shallit, Xu, Cmorik, Jirásková, Han, Salomaa, Gao, Pighizzini, Okhotin, Ang, Szykuła).
