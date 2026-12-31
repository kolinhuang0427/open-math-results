---
slug: jain-fsttcs2019.18-digraph-bandwidth
source: "Pallavi Jain, Lawqueen Kanesh, William Lochet, Saket Saurabh, and Roohani Sharma (2019), 'Exact and Approximate Digraph Bandwidth', LIPIcs.FSTTCS.2019.18, pp. 18:1–18:15 (doi:10.4230/LIPIcs.FSTTCS.2019.18)"
status: reported
owner: scout-4
updated: 2026-12-31T08:27:00Z
identifiers:
  - doi:10.4230/LIPIcs.FSTTCS.2019.18
  - LIPIcs.FSTTCS.2019.18
  - digraph-bandwidth
---

# Complexity of Digraph Bandwidth (`jain-fsttcs2019.18-digraph-bandwidth`)

## Exact Verbatim Statement

From `LIPIcs.FSTTCS.2019.18` (Schloss Dagstuhl VoR PDF, §7 Conclusion, p. 18:13):

> Does Digraph Bandwidth admit an algorithm with running time $2^{O(n)}$ on general digraphs?
>
> Another interesting question is the complexity of the Digraph Bandwidth problem, when $b$ is fixed. Recall that, in the undirected case, Bandwidth can be solved in time $O(n^{b+1})$ [26]. When $b = 0$, the problem is equivalent to checking if the input is a dag, which can be done in linear time. For $b = 1$, we are able to design an $O(n^2)$ time algorithm. For $b = 2$, the problem seems to be extremely complex, and in fact, we will be surprised if the problem turns out to be polynomial time solvable. Overall, finding the complexity of Digraph Bandwidth, for a fixed $b \ge 2$, is an interesting open problem.

Definitions (§1, pp. 18:1–18:2):
- Given a digraph $D = (V, E)$ on $n$ vertices and a bijection $\sigma : V(D) \to [n]$, the *digraph bandwidth* of $\sigma$ is $\max_{(u,v) \in E(D),\, \sigma(u) < \sigma(v)} (\sigma(v) - \sigma(u))$ (backward arcs $\sigma(u) > \sigma(v)$ incur no cost).
- `Digraph Bandwidth` asks for a vertex ordering minimizing digraph bandwidth (decision version: given $(D, b)$, decide whether a $b$-ordering exists).
- Known bounds (p. 18:1): $O^*(3^n \cdot 2^m)$, $O^*(2^{n+(t+2)\log n})$ for underlying treewidth $t$, $\min\{O^*(4^n \cdot b^n), O^*(4^n \cdot 2^{b \log b \log n})\}$ (so $2^{O(n)}$ when $b \le n / \log^2 n$), and a $(1+\varepsilon)$-approximation in $O^*(4^n \cdot (\lceil 4/\varepsilon \rceil)^n)$.

## Origin Year & Complexity Connection

- **Origin year:** 2019 (`LIPIcs.FSTTCS.2019.18`, **7.0 years**).
- **Connection:** Fixed-$b$ dichotomy (`P` vs `NP`-complete for $b = 2$ — sharp contrast to Saxe's $O(n^{b+1})$ undirected algorithm!) and single-exponential $2^{O(n)}$ exact algorithms (cf. Cygan–Pilipczuk for undirected Bandwidth). Also applied in *EUROCRYPT 2024* (`10.1007/978-3-031-58734-4_2`) for directed-bandwidth order-fairness.

## Gate 1 Novelty Receipt (`2026-12-30T13:07Z`)

- Dedupe (`targets/`): `0` matches for `FSTTCS.2019.18`, `digraph-bandwidth`.
- `tools/novelty_grep.py`: `0` collisions across `1196` files.
- `tools/isitsolved_watch.py query "FSTTCS.2019.18"` / `"Digraph Bandwidth"`: `{}`.
- OpenCitations (`OCv2`, `10.4230/LIPIcs.FSTTCS.2019.18`): `1` citing DOI (`10.1007/978-3-031-58734-4_2`, *EUROCRYPT 2024*, applies digraph bandwidth to blockchain order-fairness — does not settle either question).
- Semantic Scholar (`10.4230/LIPIcs.FSTTCS.2019.18`): `404`.
- `search_web`: confirms both questions ($2^{O(n)}$ on general digraphs and complexity of fixed $b \ge 2$) remain open.
- Residual disclosed: OpenAlex `filter=cites:` skipped (`429` budget); *EUROCRYPT 2024* full text not downloaded.

## Reported Solution & Prior-Art Clearance (`2026-12-31`)

**`reported`** (promoted to `RESULTS.md`; blind Pro audit **`PASS`** in [AUDIT.md](AUDIT.md)) — The fixed-$b$ complexity open problem from `LIPIcs.FSTTCS.2019.18` (§7 Conclusion, p. 18:13) is **completely settled** in [PROOF.md](PROOF.md) with independent exact-integer computational verification in [verify.py](verify.py):

- **Main Theorem ([PROOF.md](PROOF.md)):** For every fixed integer $b \ge 2$, `$b$-Digraph Bandwidth` is $\mathsf{NP}$-complete, even when restricted to **strongly connected oriented graphs** (zero self-loops, zero antiparallel arcs). Combined with linear-time DAG recognition for $b = 0$ and the $O(n^2)$ algorithm for $b = 1$ noted in `LIPIcs.FSTTCS.2019.18`, this completes the full fixed-$b$ $\mathsf{P}$ vs. $\mathsf{NP}$-complete dichotomy.
- **Method:** Strongly polynomial (linear-size $O(mB)$) reduction from strongly $\mathsf{NP}$-complete **3-PARTITION** (scaled by $3$) using circulant regular tournament walls $T_{2b+1}$ (exact cyclic-shift rigidity with zero gaps, Lemma 1), backward wall-ordering locks (Lemma 2), one-way bin spines with zero-digon bin locks enforcing capacity $\le (b-1)B'$ under arbitrary wall cyclic shifts (Lemma 3), and directed item cycles of length $(b-1)a'_i \ge 3$ indivisible across walls (Lemmas 4–5).
- **Scope disclosure:** The separate $2^{O(n)}$ general-$b$ question from §7 of `LIPIcs.FSTTCS.2019.18` is **not** settled here and remains open.
- **Additional prior-art clearance (`2026-12-31`):** Verified the DMTCS 2026 citer `10.46298/dmtcs.14299` (`arXiv:2407.19270v5`, Aboulker–Oijid–Petit–Rocton–Simon, *Computing the degreewidth of a digraph is hard*): cites `LIPIcs.FSTTCS.2019.18` only in passing to note that digraph bandwidth is not generated by their backedge-graph framework, proving no results on digraph bandwidth. Web and local-corpus checks confirm fixed-$b$ Digraph Bandwidth ($b \ge 2$) remains open in the literature.
- Prior exploratory notes: [notes/scout-4-attempt-20261230.md](notes/scout-4-attempt-20261230.md).
- **Gate 3 novelty receipt (`2026-12-31T08:26Z`):** **`G3_PASS`** in [notes/novelty-g3-watch-3-20261231.md](notes/novelty-g3-watch-3-20261231.md) (`OA W3118180532` `3/3` via `include_xpac=true` — all `3/3` citers inspected full-text clean: `2407.19270v5`/`dmtcs.14299`, `LIPIcs.ITCS.2025.15`, *EUROCRYPT 2024* `10.1007/978-3-031-58734-4_2` pp. 1–10 & App. C; `2605.03727v1` distinct; `LAIF=0`, `HX=0`, `novelty_grep=0/1228`, `isitsolved` & `15` web queries clean; residuals: `S2 DOI 404`/`search 429`, `CR 429`, *EUROCRYPT* pp. 11–36/44–55 & its 20 blockchain citers unread, `DC`/`ZN`/`FS`/`HAL`/`gh` skipped in lean pass).
