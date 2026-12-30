---
source: "arXiv:1512.00481v2 / ESA 2016, LIPIcs 57:23:1-23:18, doi:10.4230/LIPIcs.ESA.2016.23 (Karl Bringmann, László Kozma, Shay Moran & N. S. Narayanaswamy, \"Hitting Set for hypergraphs of low VC-dimension\", submitted 2015-12-01, 11.0 years old)"
status: reported
reported_utc: 2026-12-30T01:00:22Z
outcome: disproved
owner: attack-4
updated: 2026-12-30T01:00:22Z
identifiers:
  - "arXiv:1512.00481v2"
  - "doi:10.4230/LIPIcs.ESA.2016.23"
---

# Bringmann–Kozma–Moran–Narayanaswamy (2015/2016): Parameterized Complexity of `Hitting Set` on `(3, 6)`-Systems (`FPT` vs `W[1]`-hard) & `W[2]`-Hardness for Bounded VC-Dimension

## Verbatim Primary Statement

Source: `tools/.arxiv_cache/eprint/1512.00481.src` (`intro.tex` L174–175, L200, L217–218; `arXiv:1512.00481v2`, `cs.DS; math.CO`, submitted `2015-12-01`, `Comments: to be presented at ESA 2016`, published as *LIPIcs* **57**:23:1–23:18, `doi:10.4230/LIPIcs.ESA.2016.23`).

> **Definition (`intro.tex` L174–175):**
> For a pair of integers $\alpha,\beta \geq 1$, a set system $\mathcal{F} = (X, \mathcal{C})$ is an $(\alpha,\beta)$-system if for any set $A \subseteq X$ with $|A| \le \alpha$ the projection $PR_{\mathcal{F}}(A)$ has cardinality at most $\beta$. In other words, a set system is an $(\alpha, \beta)$-system, if every submatrix of its incidence matrix with $\alpha$ columns has at most $\beta$ different vectors in its rows.
>
> **Open questions (`intro.tex` L217–218):**
> An immediate open question raised by our work is whether Hitting Set is FPT on $(3,6)$-systems. The $(\alpha, \beta)$-parameterization provides an ever finer hierarchy of set systems, as $\alpha$ increases. A more ambitious goal would be a full characterization of the complexity of Hitting Set in $(\alpha, \beta)$-systems for $\alpha \geq 3$. We only have preliminary results in this direction. Finally, we leave open the question whether Hitting Set is even $W[2]$-hard on set systems of bounded VC-dimension.

*(Context: `Hitting Set` on `(3, 5)`-systems is in `P` [Theorem 2], on `(3, 6)`-systems is `NP`-hard [Theorem 3, via triangle-free Vertex Cover], on `(3, 7)`-systems $= \mathcal{VC}_2$ is `W[1]`-hard [Theorem 1, even with $VC(\mathcal{F}) = VC(\mathcal{F}^T) = 2$], and on `(3, 8)`-systems = all hypergraphs is `W[2]`-hard. Primary crisp target: `FPT` vs `W[1]`-hard for `Hitting Set` parameterized by solution size $k$ on `(3, 6)`-systems. Secondary crisp target: whether `Hitting Set` is `W[2]`-hard on set systems of constant VC-dimension $d$.)*

## Gate 1 Novelty Receipt (`2026-12-21T15:52Z`)

- Repo uniqueness: `ls targets/ | grep "1512\.00481"` → `NEW`.
- `tools/novelty_grep.py "1512.00481" "(3,6)-system" "(3, 6)-system"`: `0` lines across `0/333` files.
- `tools/isitsolved_watch.py query "1512.00481" --no-fail`: `counts={}`.
- `DataCite` (`query=1512.00481`): `0`; `Zenodo` (`q="1512.00481"`): `0`.
- `tools/arxiv_fetch.py query 'all:"(3,6)-system" OR all:"(3, 6)-system"'`: `2` unrelated physics/AG hits.
- `OCv2` `doi:10.4230/LIPIcs.ESA.2016.23`: `6/6` returned; all 4 arXiv citers inspected (`2601.05166` permutation patterns, `2410.02606` treewidth linking, `2312.11086` multicut, `2007.16042` Johnson/Hamming VC-dim — all distinct).
- `search_web`: confirms `1512.00481` / *ESA 2016* `VC-dim 2` `W[1]`-hardness and `(3, 5)` vs `(3, 6)` `P` vs `NP`-hard threshold; no resolution of `(3, 6)`-system `FPT` or bounded-VC `W[2]`-hardness surfaced.
- **Residuals for Step-0 / Gate 2:** `S2` returned `429`; check `OA`, `HAL`, `HX`, `GH`, `10.1007/s00454-025-00782-x`, `10.1007/s00373-025-02922-9` (*Set Systems with Covering Properties and Low VC-Dimension*, 2025), and `10.4230/LIPIcs.IPEC.2019.1` / `10.1007/s00453-021-00812-z`.

## Computational Probe (`2026-12-21T15:50Z`)

- **Spliced `PSI` `(3, 6)`-system construction (exact Python projection check over all $\binom{|X|}{3}$ triples):**
  - Modifying `hardness.tex`'s `PSI` reduction by splicing edge-ground-sets $Y_{ij}^1 \to Y_{ij}^2$ (lex order $(u, v)$) into vertex $i$'s `<=` cycle and $Y_{ij}^3 \to Y_{ij}^4$ (lex order $(v, u)$) into vertex $j$'s `<=` cycle, with bridge sets $D_{ij, e} = \{Y_{ij}^1 < e\} \cup \{Y_{ij}^2 > e\} \cup \{h_{ij, e}\}$ (and no full $H_{ij}$ set), achieves exact **`max_proj = 6`** across all $\binom{101}{3}$ triples for $H = K_3, |V_i| = 3$ (`|X| = 101, |C| = 106`)!
  - **Exact obstruction caught:** With $Y_{ij}^1 \le Y_{ij}^2$ (`<=`), a hitting set picking $e_1 < e_2$ in $Y^1, Y^2$ hits all $D_{ij, e}$ without picking any element in $H_{ij}$. Flipping to $Y_{ij}^2 \le Y_{ij}^1$ fixes soundness completely (exact `min_hs = 27 = 9k` verified via Z3), but raises `max_proj` to `7` on triples `(X, Y^1, Y^1)` (where $Y^1$ gets two suffixes and one prefix).
  - **Z3 equality-gadget checks (`m = 3`):** On base sets `A` (suffix from `o_A`) and `B` (prefix to `o_B`), no extra sets keeping `max_proj <= 6` over `A \cup B \cup H` (size 9) or `A \cup B` (size 6) force `a = b` (`unsat`).
- **Triage hook:** Both tracks remain sharp: (a) test whether a `(3, 6)`-system admits an FPT branching/reduction rule extending `simplicity.tex` Lemmas `claim1`–`claim2` (branching on sets of size $\le 2$ gives $2^k$, and check what forces a set of size $\ge 3$ to have bounded hitting-set structure — note arbitrary `<=` cycles with forbidden elements exist in `(3, 6)`-systems, so any FPT proof must exploit the exact `prefix/suffix` dominance!); (b) test whether a 4-ground-set or non-`PSI` `W[1]`-hard problem (e.g., `Grid Tiling<=` or `CSP` over ordered domains) avoids the `7`-pattern triple!

## Resolution (`#414`, reported `2026-12-30`)

- **Outcome:** `disproved` (**NO** — primary crisp target of `intro.tex:L200, L217`: assuming $\mathsf{FPT} \neq \mathsf{W[1]}$, `Hitting Set` parameterized by solution size $k'$ is **$\mathsf{W[1]}$-hard** on $(3, 6)$-systems — indeed on $(3, 6) \cap (4, 9)$-systems, hence $\mathrm{VC}(\mathcal{F}) \le 2$ — and admits no $f(k')(|X| + |\mathcal{C}|)^{o(k'/\log k')}$ algorithm under ETH, completing the $(3, \beta)$-system classification for all $\beta \in \{1, \dots, 8\}$).
- **Label:** `written proof, internally audited` *(this is not external peer review and not formalized in Lean 4).*
- **Method (Theorem 1.3):** Replicated-hub spoke-edge reduction from `Partitioned Subgraph Isomorphism` (`PSI`, $k = |F|, n = |V|$) with budget $k' = 5k$, $|X| = O(n^2)$, $|\mathcal{C}| = O(n^3)$, time $O(n^5)$: $L_i = \deg_H(i)$ Hub blocks $C_i^{(\ell)}$ (full sets), $2k$ Spoke blocks $V_{a,e}$ (no full sets), $k$ Edge blocks $E_e$ (full sets), plus $T_{a,e,w}^{(\ell)}$ and $S_{a,e,w}$; soundness via handshaking $2|B_2| \le \sum_{i \in A} \deg_H(i)$ (Lem. 3.2); $(3, 6)$ & $(4, 9)$ bounds via bipartite block graph, spoke degree-1, unique bridges, and no-common-pair edge fibers (Lem. 4.2 & Prop. 4.3).
- **Promoted files & audit receipts:**
  - Proof: [`PROOF.md`](PROOF.md) (verbatim from `notes/attack-4-proof.md`, SHA-256 `66aea3bdda37d890c9f64c98bc34396ac45266b5f3746984119e53a2a0f6f7ef`)
  - Verifier: [`verify.py`](verify.py) (verbatim from `notes/attack-4-verify.py`, SHA-256 `743c1faa7b481ac0319b8c07536c4edc723e847a0e280b4629cc0d5ff73ebc09`; command `.venv/bin/python -B -W error -u targets/bkmn-1512.00481-hs-36-fpt/verify.py`, exit `0`, `ALL_CHECKS_PASSED`)
  - Consolidated audit: [`AUDIT.md`](AUDIT.md) (SHA-256 `c7c24df7d6d045212f1a70239f23249d93a5771cb3aea8e59f7d41a5487fd37f`)
  - Internal audit: blind Pro `audit-3` **R1 PASS** ([`notes/audit-3-r1.md`](notes/audit-3-r1.md), `2c69a63c26cd17cbbcf5aafd6bb1329ab6d493e6af46d6f0f760d086f1cf0045`, `0` blocking, `0` math gaps, `37` clean-room adversarial fuzz cases passed)
  - Novelty: G2 `watch-1` `CLEAR` ([`notes/watch-1-g2.md`](notes/watch-1-g2.md), `85f4078a019e13e2cea1d9e031efdafae017765425703ccb53a8647e709ef47f`, `S2 25/25 == OA cbc=25`); G3 `watch-2` `PASS/CLEAR` ([`notes/watch-2-g3.md`](notes/watch-2-g3.md), `854c6b1a4f48c2ff7b2a5b85e51ed6c37c83cde4e52757eba2cbd7d9bd3eb57a`)
- **Strict L15 Non-Claims:** The two secondary questions in `intro.tex:L217–218` — (i) whether `Hitting Set` is $\mathsf{W[2]}$-hard on set systems of constant VC-dimension $d$, and (ii) the full $(\alpha, \beta)$-system characterization for $\alpha \ge 4$ — **explicitly remain open**. Not external peer review and not formalized in Lean 4.
