# gmps-aij11-bargaining-tw-conphard

- source: Gianluigi Greco, Enrico Malizia, Luigi Palopoli, and Francesco Scarcello, *"On the complexity of core, kernel, and bargaining set"*, *Artificial Intelligence* **175**(12–13):1877–1910 (August 2011), `doi:10.1016/j.artint.2011.06.002` (§1.3 Table 3, p. 6, Row 3 `In-BargainingSet`; cf. `arXiv:0810.3136v3` [cs.GT], 6 Sep 2010, §6 & §7 Conclusions)
- status: reported
- owner: scout4b
- updated: 2026-12-12T06:28:30Z
- identifiers: doi:10.1016/j.artint.2011.06.002; arXiv:0810.3136; Greco; Malizia; Palopoli; Scarcello; bargaining set; bounded treewidth; graph games; MC-nets; marginal contribution networks; incidence graph; agent graph; coNP-hard; subset sum; pathwidth 2

## Statement (quoted verbatim)

From `tools/.arxiv_cache/eprint/0810.3136/tr.tex` (§7 *"Conclusions"*, ll. 1614–1616):

> *"In particular, it remains an open problem to establish whether the kernel remains tractable on classes of marginal contribution networks having bounded treewidth, and whether the bounded treewidth is also the key for establishing tractability results when the bargaining set is considered."*

And from *Artificial Intelligence* **175**(12–13):1877–1910 (2011), §1.3 Table 3, p. 6 (recorded in `targets/gmps-aij11-mcnet-tw-exact/TARGET.md` L17–22, where all five `(small values)` entries were resolved and Row 3 was left untouched):

| Problem (`btw` classes) | Graph Games (`GG`) | MC-nets (`AG`) | MC-nets (`IG`) |
|---|---|---|---|
| `In-BargainingSet` | **`open`** | **`open`** | **`open`** |

*(The formal problem is `BargainingSetMembership` / `In-BargainingSet`: given a compactly encoded TU coalitional game $\mathcal{G} = \langle N, v \rangle$ with binary-encoded rational weights and a rational imputation $x \in X(\mathcal{G})$, decide whether $x \in \mathcal{M}(\mathcal{G})$, i.e., whether every objection $(y, S)$ of any player $i$ against any player $j$ to $x$ has a counterobjection $(z, T')$ of $j$ against $i$.)*

## Resolution Summary

**NO (under $\mathsf{P} \neq \mathsf{NP}$) — all three `open` cells of *AIJ 2011* Table 3 Row 3 (`In-BargainingSet` on bounded-treewidth `GG`, `MCN(AG)`, and `MCN(IG)`) are unconditionally $\mathsf{coNP}$-hard, already for treewidth $2$ (and pathwidth $2$, planar, series-parallel 2-trees $K_{2, n+1} + \{i, j\}$) and integer imputations supported on only $2$ players:**

- **Theorem 1 (`PROOF.md`):** There is a deterministic logspace (polynomial-time) many-one reduction from `SUBSET SUM` to the complement of `In-BargainingSet` on pure graph games $G = \langle (N, E), w \rangle$ with $|N| = n + 3$, $|E| = 2n + 3$, underlying graph $K_{2, n+1} + \{i, j\}$ (exact treewidth and pathwidth $2$), binary-encoded integer weights $w(e) \in \mathbb{Z}$, and an exact integer imputation $x \in \mathbb{Z}_{\ge 0}^N$ with $x_v \ge 0 = v(\{v\})$ and $x(N) = v(N)$ (and only $x_i, x_j > 0$).
- **Corollary 1 (`MCN(AG)` and `MCN(IG)`):** Translating each edge $\{a, b\} \in E$ into the positive-literal binary MC-net rule $\{a \land b\} \to w(a, b)$ gives the exact same worth function $v_{M_G} = v_G$ with $\mathrm{tw}(AG(M_G)) = \mathrm{pw}(AG(M_G)) = 2$ and $\mathrm{tw}(IG(M_G)) = 2$ (explicit width-2 tree decompositions given in `PROOF.md`). Hence `In-BargainingSet` is $\mathsf{coNP}$-hard on all three bounded-treewidth classes (`GG`, `MCN(AG)`, `MCN(IG)`).
- **Variant robustness (Remark 1):** The exact same reduction works identically under both $y(S) = v(S)$ and $y(S) \le v(S)$, both $z(T') = v(T')$ and $z(T') \le v(T')$, both strict ($y_k > x_k$ for all $k \in S$) and weak ($y_k \ge x_k$ for all $k \in S$, $y_p > x_p$) objections, and (scaling $(w_t, T) \mapsto (2w_t, 2T)$ while keeping $x_j' = 2W - 2T + 1$) even if $z_q > x_q$ is required for $q \in \{i, j\}$.

## Scope / What Is NOT Claimed

- **Binary weights vs. unary (`small values`):** Because `SUBSET SUM` is weakly $\mathsf{NP}$-complete, Theorem 1 rules out polynomial-time algorithms in the binary encoding length $\|G\|$ (the standard complexity model of *AIJ 2011* §2.1 & Table 3). It does **not** settle whether `In-BargainingSet` is in pseudo-polynomial time (i.e., `P (small values)`) on bounded-treewidth games, nor whether it is strongly $\mathsf{coNP}$-hard for bounded treewidth with polynomially bounded weights.
- **Exact upper bound & completeness:** Our proof establishes $\mathsf{coNP}$-hardness (and $\in \Pi_2^p$ from *AIJ 2011*). Determining whether `In-BargainingSet` on bounded-treewidth `GG`/`MCN` is $\mathsf{coNP}$-complete, $\Pi_2^p$-complete, or intermediate is not claimed.
- **Treewidth $1$ & non-negative weights:** Our reduction uses $K_{2, n+1} + \{i, j\}$ (treewidth $2$) and signed integer edge weights $w(e) \in \mathbb{Z}$ (matching the definition of graph games in `0810.3136` and *AIJ 2011*, whose own $\Pi_2^p$-hardness proof also uses negative penalty edges). Complexity for treewidth $1$ (forests/trees) and for strictly non-negative graph games of bounded treewidth is not claimed.

## Gate 1 Novelty Receipt (`2026-12-12T06:28:30Z`)

- `targets/` & `RESULTS.md`: sibling `targets/gmps-aij11-mcnet-tw-exact/` explicitly leaves Row 3 `In-BargainingSet` (`GG`, `AG`, `IG`) open (L41). Zero other matches.
- `tools/novelty_grep.py` (461 files): `0` hits for `"0810.3136"`, `"bargaining set"`, `"mc-net"`, `"marginal contribution"`.
- `tools/isitsolved_watch.py`: `0` relevant hits across `0810.3136`, `bargaining set`, `mc-net`.
- `google_search`: checked `"bargaining set" "treewidth" "NP-hard" OR "coNP-hard" OR "intractable" OR "polynomial"`, `"bargaining set" "graph games" "bounded treewidth"`, `"In-BargainingSet" "MC-nets"`, `"bargaining set" "subset sum" OR "partition"`, `"bargaining set" "coNP-hard" "treewidth" OR "pathwidth" OR "planar"`, and `"Greco" "Malizia" "bargaining set" "treewidth"` -> **`0` prior proofs**.
- **Flagged for Gate 2:** Please inspect the full citing list of `DOI:10.1016/j.artint.2011.06.002` / `ARXIV:0810.3136` (the `S2=50/50` list audited for sibling `gmps-aij11-mcnet-tw-exact` plus any newer 2025–2026 citers / `4` OA-only citers), plus the exact published Table 3 PDF of *AIJ 2011* (KCL link returned HTML from VM) and the `gmps` follow-ups (*ECAI 2012*, *IJCAI 2018*, *AAAI 2013* Meir–Zick–Elkind–Rosenschein, *Nov 2026* ResearchGate `418121444`).
