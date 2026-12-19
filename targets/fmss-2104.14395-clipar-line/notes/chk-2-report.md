# Independent Check Report (`chk-2`): `targets/fmss-2104.14395-clipar-line`

- **Verdict:** **PASS** (independent exact-arithmetic check & primary-source fidelity). **Holding auditor handoff until `@wch-2` posts Gate 2 novelty clearance** (note: `isitsolved.com` returned HTTP 500 during Gate 1).
- **Author's `verify.py`:** Kept **strictly unread**.
- **Independent script:** `targets/fmss-2104.14395-clipar-line/notes/chk-2-verify.py` (`0 float`, `0 ast.Div`, AST-enforced).
- **Command:** `.venv/bin/python -B -W error -u targets/fmss-2104.14395-clipar-line/notes/chk-2-verify.py` -> exit `0`, `PASS`.

## 1. Verbatim Primary-Source Fidelity (`arXiv:2104.14395v1`, 2021-04-29)

Downloaded `https://export.arxiv.org/e-print/2104.14395` and confirmed `v1` is the sole arXiv version (`2021-04-29T15:10:48Z`). Checked `.tex` sources directly:
- `05-Conclusion.tex` L7 matches `TARGET.md` L15 verbatim:
  `"Our proposed Table 2 leaves as open the parameterized complexity classification of \problemName{Partition into Cliques} for \className{Line} graphs."`
- `parameterized_table.tex` L93 is indeed the **sole** `\ONPh` (`\textcolor{tomato}{\COpen*}`) entry in Table 2, in column `\problemName{CliPar}` for row `\className{Edge (or Line)}` (citing `\cite{MUNARO20172208}`). Caption L99–100 matches `TARGET.md` L21 verbatim.
- `02-Parameterized.tex` L93–94 matches `TARGET.md` L25 modulo the LaTeX macro `\param` (`\ensuremath{\kappa}`, `preamble.tex` L157) rendered as `$k$`. Immediately following L95 explicitly equates this to proper coloring $\overline{G}$ with **at most** $\kappa$ colors, matching `PROOF.md` Remark 1 (which resolves both "at most $k$" and "exactly $k$ nonempty" for all $k \ge 0$).
- Part 3 (loopless multigraphs) is a clean corollary beyond the simple-graph baseline.

## 2. Independent Verification Results

| Check | Scope | Result |
|---|---|---|
| AST hygiene | Zero `ast.Div`, zero `float` constants or references | PASS |
| Lemma 1 | 17,346 cliques across all 1,024 labeled simple graphs on $n=5$ + $K_6$, $K_{3,3}$, $K_{2,2,2}$, Petersen, $2K_3 \sqcup K_{1,3}$ | PASS |
| Lemma 2 case transitions | Direct Case 1 ($u,v \in S$) and cascading Case 2 ($u \in S, v \notin S$, newly hitting another triangle) | PASS |
| Lemmas 2–4 & full solver vs brute $\chi(\overline{L(G)})$ | 3,742 exact instance checks: all labeled graphs on $n \le 5$, 17 adversarial graphs ($K_5, K_6, K_7$, octahedron, bowtie, book of 4 triangles, $K_3 \sqcup K_{1,3}$, cascading R2, $k=1$/$2K_2$ vertex-bound boundary, etc.), 120 random graphs on $n=6..8$, tightness witnesses ($K_3$ for $k=1$, $kK_{1,2k}$ for $k=2..5$), and $\deg(v)=2k$ vs $2k+1$ sharpness tests (confirming Lemma 3 fails at $\deg(v)=2k$) | PASS |
| Lemma 4 & runtime inequalities | Exact integer verification of $(2k-3)s+3k$, $(2k-2)s+3k$ ($k=0..19$), $\sum_{j=0}^r (2k'-1)^j \le (2k')^r \le (2k')^{k'-s}$, $\binom{N}{s} \le \binom{k'}{s} N^s$, $\sum \binom{N}{s}(2k')^{k'-s} \le (2(k')^2+3k')^{k'}$, monotonicity ($k'=1..12$) | PASS |
| Part 3 (multigraph & true twins) | 46 loopless multigraph instances incl. $K_3$ with doubled edges (where naive R2 fails: multigraph $\deg=4 > 2k=2$ while $\theta=1$), $K_{1,2}$ with 5 parallel edges/side, $K_2$ with 3 parallel edges (testing "exactly $k$" split when $\|V(H_{\mathrm{dedup}})\| < k \le \|V(H)\|$), verifying parallel elimination & lifted clique-partition certificates | PASS |

## 3. Non-Blocking Implementation Notes for Blind Audit

1. `PROOF.md` L111: bucket scan says "downward from $2k_{\text{prev}}$ to $2k'+1$"; vertices with initial degree $> 2k$ simply start in the initial high-degree list (buckets $0,\dots,2k$ plus `high`), preserving $O(n+m)$ time.
2. `PROOF.md` L142: $O(k')$ per recursive call in `TriPart` requires a standard active-edge doubly-linked list/stack and vertex-timestamp array (or adjacency matrix); note that even $O((k')^2)$ per call is already absorbed by the $O((k')^2)$ factor on L144.
3. `PROOF.md` L158: grouping identical variable-length closed neighborhoods $N_H[v]$ in $O(n+m)$ uses length-bucketing + radix sort (Aho–Hopcroft–Ullman); true-twin deduplication may also collapse non-parallel twins (e.g., $K_3$ or $K_{1,2}$ edges), still yielding a simple subgraph $G_1 \subseteq G_{\mathrm{simp}}$ with $\theta(L(G_1)) = \theta(L(G))$.
