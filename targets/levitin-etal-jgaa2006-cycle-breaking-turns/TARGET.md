# Levitin–Karpovsky–Mustafa–Zakrevski (2006) — Cycle-Breaking Sets of Turns: Conjecture 1 and Conjecture 2

- **Status:** reported
- **Outcome:** proved
- **Age:** `20.7y`
- **Source:** Lev Levitin, Mark Karpovsky, Mehmet Mustafa, and Lev Zakrevski (spelled `Lev Zakrevsky` on PDF p. 1, email `lev.a.zakrevski@njit.edu`), *"A New Algorithm for Finding Minimal Cycle-Breaking Sets of Turns in a Graph"*, *Journal of Graph Algorithms and Applications* (*JGAA*) **10**(2):387–420 (2006; Submitted July 2005, Revised April 2006; OJS `DC.Date.dateSubmitted` = `2005-07-01`, `DC.Date.created`/`issued` = `2006-01-01` year-only placeholder, `DC.Date.modified` = `2024-03-16`; Crossref `published-online` = `2006`, `deposited` = `2024-08-20`), §3 p. 395 (Conjecture 1) & §6 p. 407 (Conjecture 2).
- **Owner:** scout-1
- **Updated:** 2026-12-28T05:08:09Z
- **Identifiers:** `doi:10.7155/jgaa.00134`, `jgaa:paper134`, `ISSN 1526-1719`

> **Disclaimer:** The complete proof in `PROOF.md` (covering **both** Conjecture 1 and Conjecture 2) is **not externally peer-reviewed** and **not formalized in Lean 4**. The accompanying exact-integer script `verify.py` is a **finite sanity check only**, not a proof of the universal theorems.

## Source Verification & Metadata

- **VoR PDF:** `https://jgaa.info/index.php/jgaa/article/download/paper134/2843` (`34` pp. == printed pp. `387–420`, `436,992` B, `72,884` UTF-8 text B, `71,795` chars, SHA-256 `5dad966d1d5c7825d0e531640b300f2347a02b4ed20e552adee935e87bc9a367`).
- **License discrepancy:** OJS landing metadata lists `CC BY 4.0` and `Copyright (c) 2006 Lev Levitin, Mark Karpovsky, Mehmet Mustafa, Lev Zakrevski`; Crossref lists `license: None`; PDF p. 1 prints no copyright or CC footer (only NSF Grant MIP 9630096).
- **Author spelling discrepancy:** PDF p. 1 title block prints `Lev Zakrevsky` (with email `lev.a.zakrevski@njit.edu`), while OJS landing metadata and Crossref record `Lev Zakrevski`.
- **Errata:** `0` errata, corrigenda, or retractions on OJS landing or Crossref (`update-to: None`).
- **Minor printed typos noted in source:** §3 Theorem 1 eqs. (2)–(3) (p. 394) write $z(G)$ where $Z(G)$ is intended; §5 p. 404 writes $T(K_{n,m}) = \binom{n}{2} + \binom{m}{2}$ instead of $n\binom{m}{2} + m\binom{n}{2}$ (printed correctly on p. 405); §6 Theorem 5 header (p. 405) writes *"For complete bipartite graphs $K_{n,n}$ with $n \le m$"* where $K_{n,m}$ is intended; §6 p. 407 refers to *"equation (10)"* where (13) is intended.

## Verbatim Problem Statements

Let $G = (V, E)$ be a finite simple undirected graph with $N = |V|$, $M = |E|$, and minimum degree $\delta = \min_{v \in V} d_G(v)$. A *turn* is an unordered triple $(a, b, c) = (c, b, a)$ with $ab, bc \in E$ and $a \ne c$ (Def. 1, pp. 391–392). A *path* forbids backtracking ($v_i \ne v_{i+2}$), and a *cycle* of length $k$ is $(v_0, v_1, \dots, v_{k-1}, v_0, v_1)$ with no repeated ordered pair $(v_i, v_{i+1})$ except $(v_0, v_1)$ — explicitly including non-simple spectacles-type and $8$-type cycles (*"cycles of ordered pairs of adjacent nodes"*, Defs. 2–3, p. 392). A turn set $W \subseteq \Gamma(G)$ is *cycle-breaking* if every cycle contains a turn of $W$, and *preserves connectivity* if every vertex pair is connected by a path avoiding $W$; $Z(G) = \min |W|$ over connectivity-preserving cycle-breaking sets (Defs. 4–5, p. 393).

1. **Conjecture 1 (§3, p. 395, after Theorem 2, for connected simple $G$ with $\delta > 2$):**
   > **Conjecture 1** $Z(G) \ge M - N + \binom{\delta}{3} + 1$.

2. **Conjecture 2 (§6, p. 407, after Table 2):**
   > *"We conjecture that the CB algorithm generates a minimum cycle-breaking set for any complete bipartite graph $K_{n,m}$."*

   By eq. (9) (p. 405), for $1 \le n \le m$, the CB algorithm yields $|W(K_{n,m})| = \frac{n(n-1)(3m-n-1)}{6}$ (in particular, $\frac{n(n-1)(2n-1)}{6}$ for $K_{n,n}$; Table 2 on p. 407 gives lower bounds $1, 5, 14, 28, 50, 81, 123$ and upper bounds $1, 5, 14, 30, 55, 91, 140$ for $n = 2, \dots, 8$).

## Proof Summary (`PROOF.md` — Both Conjectures Proved)

Both conjectures are proved completely under the paper's exact model (VoR Def. 3 spectacles-type cycles, equivalently acyclicity of the directed line graph $D(G, W)$). Let $Z_{\mathrm{nb}}(G) := \min |W|$ over all cycle-breaking turn sets $W \subseteq \Gamma(G)$ without requiring connectivity ($Z_{\mathrm{nb}}(G) \le Z(G)$), and for integer $k \ge 1$, let $f_k(G) := \min \{ |F| : F \subseteq E(G),\; G - F \text{ is } k\text{-degenerate} \}$.

1. **Lemma 1 (Sink-arc deletion):** For any finite simple graph $G$ with $|E(G)| \ge 1$ and optimal cycle-breaking set $W$, the directed line graph $D(G, W)$ on arcs $\{(u, v) : uv \in E\}$ with transitions $(a, b) \to (b, c)$ iff $a \ne c$ and $(a, b, c) \notin W$ is acyclic (a shortest directed cycle yields an uncovered Def. 3 cycle). A sink $(a, b)$ gives $d_G(b) - 1$ distinct turns in $W$ containing $ab$, disjoint from $\Gamma(G - ab)$, yielding $Z_{\mathrm{nb}}(G) \ge d_H(b) + Z_{\mathrm{nb}}(H)$ for $H = G - ab$.
2. **Lemma 2 (One-edge monotonicity):** For non-adjacent $u, v \in V(H)$, $b \in \{u, v\}$, and $k \ge 1$, $f_k(H + uv) \le f_k(H) + \mathbf{1}[d_H(b) \ge k]$.
3. **Theorem 1 (Master Lower Bound):** Induction on $|E(G)|$ combines Lemmas 1 and 2 to prove $Z(G) \ge Z_{\mathrm{nb}}(G) \ge \sum_{k=1}^{\infty} f_k(G)$ for every finite simple graph $G$.
4. **Corollary 1 (Proves Conjecture 1, §3 p. 395):** $f_1(G) \ge M - N + 1$ (every $1$-degenerate graph is a forest). For $2 \le k \le \delta - 1$, in a $k$-degenerate ordering $(v_1, \dots, v_N)$ of $G - F_k$, each $v_i$ ($1 \le i \le \delta - k$) loses at least $\delta - k + 1 - i$ forward edges to $F_k$, so $f_k(G) \ge \binom{\delta - k + 1}{2}$. Summing via the hockey-stick identity gives $Z(G) \ge M - N + \binom{\delta}{3} + 1$ (holding for all finite simple graphs with $N \ge 1$ and all $\delta \ge 0$ with $\binom{\delta}{3} = 0$ for $\delta \le 2$).
5. **Corollary 2 (Proves Conjecture 2, §6 p. 407):** For $K_{n,m}$ ($1 \le n \le m$; $n = 1$ gives $0 = 0$), let $(v_1, \dots, v_{n+m})$ be a $k$-degenerate ordering of $H_k = K_{n,m} - F_k$ ($1 \le k \le n - 1$), and let $s$ be the first suffix index where the smaller remaining part drops to $k$ (larger part $r$). Charging edges incident to $\{v_1, \dots, v_{s-1}\}$ gives $\le k(n + m - k - r)$ edges and the remaining $K_{k,r}$ holds $\le kr$ edges, so $|E(H_k)| \le k(n + m - k)$ and $f_k(K_{n,m}) \ge (n - k)(m - k)$. Summing yields $Z(K_{n,m}) \ge Z_{\mathrm{nb}}(K_{n,m}) \ge \sum_{k=1}^{n-1}(n-k)(m-k) = \frac{n(n-1)(3m-n-1)}{6}$ (resolving Table 2 gaps: $Z(K_{5,5}) = 30$, $Z(K_{6,6}) = 55$, $Z(K_{7,7}) = 91$, $Z(K_{8,8}) = 140$). Every run of the formal Algorithm CB (§4.1, p. 397) on $K_{n,m}$ (regardless of tie-breaking) stays single-component (`HALFLOOP = 0`), outputs the exact valley-turn set $W = \{(u, v, w) : \ell(v) < \min(\ell(u), \ell(w))\}$ of this exact cardinality, and preserves connectivity while breaking all cycles (both proved directly).

**Non-claims:** Theorem 6 (p. 407) on complete $t$-partite graphs $K_n^t$ ($t \ge 3$), optimal turn prohibition for regular topologies (meshes, tori, hypercubes), multigraphs, and computational complexity of $Z(G)$ on general graphs are not claimed.

## Prior-Art & Novelty Summary

- **Local repository:** `0` sibling targets across `3,663` `targets/*/TARGET.md` files and `RESULTS.md`; `tools/novelty_grep.py` (`15` keywords, `8` lines across `6/958` files) returned `0` relevant hits; `isitsolved.com`, `lefttosolve.com`, `hexagonmath.org` (`6` sitemaps, `11,286` URLs), `HAL`, `DataCite`, `Zenodo`, and `Figshare` returned `0` relevant hits.
- **1st-hop & 2nd-hop citations:** Crossref `is-referenced-by-count = 9`; OpenCitations v2 returned `9` citing DOIs, all self-citations by Levitin and collaborators (`2009–2025`): `10.1007/978-3-031-94962-3_23` (2025), `10.1016/j.procs.2022.07.012` (2022, *Procedia CS* TDM-only OA), `10.1109/isncc49221.2020.9297331` (2020), `10.1109/icccn.2019.8846915` (2019), `10.1109/tcns.2014.2304869` (2014, *IEEE TCNS* 1(1):74–85), `10.4018/978-1-4666-2533-4.ch003` & `.ch004` (2013, IGI Global), `10.1109/tpds.2009.174` (2010, *IEEE TPDS* 21(9):1342–1353), and `10.1109/ipdps.2009.5160898` (2009, IPDPS). 2nd-hop OpenCitations v2 scan: `TPDS 2010` (`17` citers), `TCNS 2014` (`9`, `7` overlapping), `IPDPS 2009` (`4`, `2` overlapping) — `0` combinatorics/graph-theory proofs of Conjecture 1 or Conjecture 2.
- **Author-hosted follow-up PDF vs. third-party OA PDFs:** `1` author-hosted self-citation preprint inspected in full (`https://sites.bu.edu/mark/files/2018/02/236.pdf`, Karpovsky–Levitin–Mustafa, *IEEE TCNS* 2014, `11` pp., `251,535` B, SHA-256 `eba8a21b22fa8b788f2c51481f89c5398935b2a84fbfde470026da1b63fcdfec`), containing `0` hits for `conject`/`bipart`/`K_{n,m}`/`K_{n,n}`, citing both `JGAA 2006 [25]` and `TPDS 2010 [36]`, and on p. 3 eq. (3) still quoting only the weaker $\binom{\delta - 1}{2} + 1$ bound; `0` third-party OA PDFs found (`2` PDFs total including the VoR, `45` pp., `688,527` B).
- **Web searches:** `36` succeeded (`0` resolutions of Conjecture 1 or Conjecture 2, including cross-terminology searches for `OEIS A000330`, degeneracy, feedback vertex sets, line graphs, and prior BU/NJIT work).
- **Disclosed residuals:** `8/9` closed or unretrieved 1st-hop self-citations (notably `TPDS 2010` `10.1109/tpds.2009.174`, `IPDPS 2009`, `IGI 2013` ch003/ch004, `2019`/`2020`/`2025` VCT papers, and ScienceDirect *Procedia CS* `2022` TDM-only), closed 2nd-hop citers, and unavailable external indices (`zbMATH`, Semantic Scholar, GitHub API). Note that `TCNS 2014` cites `TPDS 2010` while still quoting only $\binom{\delta - 1}{2} + 1$, indicating `TPDS 2010` did not resolve Conjecture 1.

## Finite Sanity Check (`verify.py`)

Pure-integer, AST-self-audited script `verify.py` (`646` L, `21,940` B, SHA-256 `b46f91932701c6a06735f195d1b6d7d84148421191c627fe2f8690fd12d43dea`), executed via `.venv/bin/python -B -W error -u verify.py` (exit `0`, `0.068s` wall / `0.06s` user / `0.01s` sys). **Finite sanity check only**, not a proof of the universal theorems.

Static token counts (`verify.py` AST denylist/type checks + docstring + single `open`): `eval:1, exec:1, compile:1, float:3, complex:3, pow:1, divmod:1, round:1, abs:1, __import__:1, input:1, globals:1, locals:1, vars:1, __subclasses__:1, __globals__:1, __builtins__:1, __code__:1, open:2`.

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'BitXor', 'LShift', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=5438
JGAA134_PUSH_OK exact=[C3:1/1/1/1,C4:1/1/1/1,C5:1/1/1/1,K4-e:2/2/2/2,K4:4/4/4/4,K2,2:1/1/1/1,K2,3:2/2/2/2,K3,3:5/5/5/5] extra_c1=K5:10,K6:20,K222:11,Q3:6 lemma2_checks=396 fk_bip_checks=30 hockey_checks=48 bip_alg_checks=820 table2=7/7 cb_runs=72 ALL_CHECKS_PASSED
```
