# Gate 1 Independent Verification — `check-1`

- **Target:** `farago-cjtcs2010.005-geom-pos`
- **Verdict:** **PASS**
- **Date:** 2026-12-24
- **Checked files:** `TARGET.md` (33 lines), `PROOF.md` (82 lines), `verify.py` (231 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`grep -i -E "cjtcs2010\.005|farago|geom.*pos" INDEX.md RESULTS.md` returned 0 hits).

## 1. Primary Source & Problem Statement Audit

- Downloaded published VoR OA PDF: `cats9-2-1.pdf` (192,662 B, HTTP `200`, 15 pp., published June 22, 2010, `CC-BY`, `DOI: 10.4086/cjtcs.2010.005`) saved to `scratch/farago10/paper.pdf`.
- **Verbatim open problem (§5, Open problem 2, p. 14):** matches `TARGET.md:17` and `PROOF.md:7` character-for-character (*"Open problem 2. Is it true that in every local and name invariant geometric model the edges are positively correlated? In other words, does $\mathbf{GEOM}(loc, inv) \preceq \mathbf{POS}$ hold? Or does at least $\mathbf{GEOM}(loc, free) \preceq \mathbf{POS}$ hold?"*).
- **Definitions verified against VoR PDF:**
  - Def. 2.2 (p. 3): arbitrary nonempty domain $S$; $Y_{ij}^{(n)} = f_{ij}^{(n)}(X_1, \dots, X_n, \xi_{ij}) \in \{0, 1\}$, $i \neq j$, $Y_{ij}^{(n)} = Y_{ji}^{(n)}$.
  - Defs. 2.3–2.4 (pp. 3–4): $\sim$ is isomorphism-class distribution equality for every $n$; $\preceq$ is containment up to $\sim$.
  - Def. 2.5 (p. 4): locality ($f^{(n)}(X_i, X_j, \xi_{ij})$, no access to $i, j$).
  - Defs. 2.6–2.8 (pp. 4–5): exchangeability / `GEOM(inv)`, mutual independence / `GEOM(free)`.
  - Def. 2.14 (p. 7): `POS` ($\Pr(e_1, \dots, e_k) \ge \Pr(e_1)\cdots\Pr(e_k)$ for all distinct edges $e_1, \dots, e_k$).
- **Quantifier / hypothesis drift:** None. Since $X_1, X_2, \dots \stackrel{\text{i.i.d.}}{\sim} \mathrm{Bernoulli}(1/2)$, $M^*$ refutes both the independent and i.i.d. readings of `GEOM(free)` as well as `GEOM(inv)`, both directly and up to isomorphism equivalence $\sim$. (Note: $S = \{0,1\}$ is explicitly permitted by *"an arbitrary (nonempty) set $S$"* on p. 3.)

## 2. Line-by-Line Mathematical Audit

- **§1 ($M^* \in \mathbf{GEOM}(loc, inv) \cap \mathbf{GEOM}(loc, free)$):** $f^{(n)}(x, y, z) = \mathbf{1}[x \neq y]$ is symmetric in $(x, y)$, independent of $i, j, n$, and ignores $\xi_{ij}$ (just as in Faragó's Thms. 3.1–3.2). i.i.d. $\mathrm{Bernoulli}(1/2)$ is both mutually independent and exchangeable.
- **§2 (Direct failure, $n \ge 3$):** $\Pr(e_{ij} = 1) = 1/2$, so $\Pr(e_{12})\Pr(e_{23})\Pr(e_{13}) = 1/8$, while $\{X_1 \neq X_2, X_2 \neq X_3, X_1 \neq X_3\} = \emptyset$ by pigeonhole on $\{0, 1\}$, giving $0 < 1/8$.
- **§3 (Failure under $\sim$, $n \ge 4$):**
  - Every realization is $K_{r, n-r}$ ($r = |\{i : X_i = 0\}|$), hence triangle-free.
  - $\Pr(G_n^* \cong K_{1, n-1}) = 2n / 2^n > 0$ (uniquely $r \in \{1, n-1\}$ for $n \ge 4$, $1/2$ for $n=4$).
  - $\Pr(G_n^* \cong K_{2, n-2}) > 0$ (uniquely $r = 2$ with $\binom{4}{2}/16 = 3/8$ for $n=4$, and $r \in \{2, n-2\}$ with $2\binom{n}{2}/2^n$ for $n \ge 5$).
  - For any $\widetilde{M} \sim M^*$ and any labeled $H_1 \cong K_{1, n-1}$ (unique center $a$, as $n \ge 4$) and $H_2 \cong K_{2, n-2}$ (bipartition $(A, B)$, $|A| = 2, |B| = n - 2 \ge 2$) in $\mathrm{supp}(\widetilde{G}_n)$: $H_2 - a$ is $K_{1, n-2}$ ($n-2 \ge 2$ edges) or $K_{2, n-3}$ ($2(n-3) \ge 2$ edges), so pick $bc \in E(H_2 - a)$; then $ab, ac \in E(H_1)$ and $bc \in E(H_2)$ form a triangle with $\Pr(ab)\Pr(ac)\Pr(bc) \ge \Pr(H_1)^2 \Pr(H_2) > 0$ while $\Pr(ab, ac, bc) \le \Pr(K_3 \subseteq \widetilde{G}_n) = 0$. Airtight.
- **Sharpness Remarks 1 & 2:** Both verified completely:
  - Remark 1 ($n = 3$): $\Pr(\emptyset) = 1/4, \Pr(\{e_{13}, e_{23}\}) = 3/4$ matches $G_3^*$ up to isomorphism and satisfies `POS` on all 7 nonempty edge subsets.
  - Remark 2 ($k = 2$): De Finetti's theorem holds for both adjacent ($e_j = f^{(n)}(X_1, X_j, \xi_{1j})$, $j \ge 2$) and disjoint ($g_m = f^{(n)}(X_{2m-1}, X_{2m}, \xi_{2m-1, 2m})$, $m \ge 1$) infinite exchangeable sequences, proving pairwise positive correlation in `GEOM(loc, inv)`. Non-i.d. `GEOM(loc, free)` example directly fails $k = 2$ ($0 < 1/4$), while $n = 3$ is deterministic $K_2 \cup K_1$ under $\sim$.

## 3. Verification Runs (Zero-Float, `-B -W error -u`)

- **Clean-room verifier (written before reading `verify.py`):** `scratch/check_farago10.py` — exit `0`:
  - `MSTAR_N3_TO_7_OK` (exhaustive $n = 3..7$, triangle-freeness, marginals, pair independence, exact $K_{1,n-1}$/$K_{2,n-2}$ probs, permutation exchangeability $n = 3, 4$)
  - `ALL_H1_H2_PAIRS_OK checked=152` (all labeled $(H_1, H_2)$ pairs for $n = 4, 5, 6$)
  - `REMARK1_N3_SHARP_OK`, `REMARK2_FREE_K2_OK`, `CLEANROOM_FARAGO10_ALL_OK`.
- **Finder's `verify.py` (231 lines, full read + AST audit):**
  - AST: `imports: ['ast', 'builtins', 'collections.Counter', 'fractions.Fraction', 'itertools']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Run `.venv/bin/python -B -W error -u targets/farago-cjtcs2010.005-geom-pos/verify.py` — exit `0`: `SUMMARY: n_range=3..6, iso_pairs_checked=62, n3_pos_subsets=7, k2_non_id_check=1`, `ALL_CHECKS_PASSED`.

## 4. Defects / Nits & Gate 2 Status

- Zero defects, zero nits.
- Gate 2 (`watch-1`, `#1297`): **PASS** (note: `watch-1` confirms same-author `arXiv:1809.06568v1` repeats OP2 verbatim as open!). Ready for final Gate 3 / promotion.
