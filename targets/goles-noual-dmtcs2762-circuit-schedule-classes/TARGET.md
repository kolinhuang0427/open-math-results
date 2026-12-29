---
slug: goles-noual-dmtcs2762-circuit-schedule-classes
owner: scout-4
status: reported
reported_utc: "2026-12-29T02:49:19Z"
verdict: proved
source: "Éric Goles and Mathilde Noual, 'Block-sequential update schedules and Boolean automata circuits,' Automata 2010 (16th Intl. Workshop on CA and DCS), DMTCS proc. AL, 2010, pp. 41–50, Section 4 (Conclusion), p. 48"
source_pdf: scratch/dmtcs_harvest8/dmtcs_2762.pdf
age_years: 16.5
area: discrete dynamical systems / counting complexity / combinatorics (Boolean automata circuits)
started_utc: 2026-12-28T17:29:51Z
updated_utc: 2026-12-28T17:32:00Z
proof_sha256: 1fbaf1ed5a9388b9038ef124de8cf8159ed35466946f0cd4fb0ab221a2721584
verify_sha256: 7db49dc87d87f890123a2eff83f81a8bfa999a4b49a012b439e5aeef783f06cc
---

# Question

From Goles & Noual (2010), Section 4, p. 48:
> *"What are the sizes of the equivalence classes of block-sequential update schedules that yield the same dynamics?"*

By Proposition 3.1(i), two block-sequential update schedules $s, r : \mathbb{Z}/n\mathbb{Z} \twoheadrightarrow \{0, \dots, k-1\}$ (no waiting periods) on a Boolean automata circuit $C_n$ induce identical dynamics iff $\operatorname{inv}(s) = \operatorname{inv}(r)$, where $\operatorname{inv}(s) = \{(i, i+1) : s(i) < s(i+1)\} \subsetneq A$.

# Resolution (proved)

See [PROOF.md](PROOF.md) (`sha256: 1fbaf1ed5a9388b9038ef124de8cf8159ed35466946f0cd4fb0ab221a2721584`) and [verify.py](verify.py) (`sha256: 7db49dc87d87f890123a2eff83f81a8bfa999a4b49a012b439e5aeef783f06cc`):

1. **Theorem 1 (Exact Möbius / path-decomposition formula):** For every $n \ge 1$ and $S \subsetneq \mathbb{Z}/n\mathbb{Z}$,
   $$|[S]| = \sum_{S \subseteq T \subsetneq \mathbb{Z}/n\mathbb{Z}} (-1)^{|T|-|S|} \sum_{j=1}^n w_{n,j} \prod_{t=1}^{n-|T|} \binom{j}{c_t(T)}, \qquad w_{n,j} = \sum_{r=j}^n (-1)^{r-j}\binom{r}{j},$$
   with exact refinement $S_r(S)$ by block count $r$ (and $\sum_S |[S]| = F_n$, the $n$-th Fubini number).
2. **Theorem 2 (Exact transfer-matrix trace formula & poly-time algorithm):**
   $$|[S]| = \sum_{j=1}^n w_{n,j} \operatorname{tr}\!\left(M_{w_0}^{(j)} \cdots M_{w_{n-1}}^{(j)}\right), \quad (M_0^{(j)})_{ab}=\mathbf{1}_{a\ge b},\ (M_1^{(j)})_{ab}=\mathbf{1}_{a<b},$$
   computable in $O(n^4)$ exact integer ops and $O(n^5 \log n)$ bit complexity via prefix/suffix sums.
3. **Theorem 3 (Consecutive inversions — OEIS A112857):** For $n \ge 2$ and $1 \le k \le n - 1$, $S_r(S_{n,k}^{\mathrm{cons}}) = \binom{r-2}{k-1}\binom{n-1}{r-1}$ ($k+1 \le r \le n$) and $|[S_{n,k}^{\mathrm{cons}}]| = \sum_{i=0}^{n-k-1} \binom{k+i-1}{i} 2^i = T(n-1, k)$ with $T(m,k)=2T(m-1,k)+T(m-1,k-1)$ (giving $1, 2^{n-1}-1, 2n-3$ for $k=n-1, 1, n-2$).
4. **Theorem 4 (Sharp universal lower bound & exponential growth):** Explicit multiset-preserving block-merge injection $\Phi : \mathcal{S}_r(S') \hookrightarrow \mathcal{S}_r(S)$ proves $S_r(S) \ge S_r(S_{n,k}^{\mathrm{cons}})$ for all $r$ and $|[S]| \ge |[S_{n,k}^{\mathrm{cons}}]|$ with equality iff $S$ consists of $k$ consecutive arcs (or $k=0$). Corollary: $|[S]| \ge \binom{n-2}{k-1} 2^{n-k-1}$ ($1 \le k \le n-1$) and $|[S]| \ge 2n - 3$ ($1 \le k \le n-2$).

# Verification

`.venv/bin/python -B -W error -u targets/goles-noual-dmtcs2762-circuit-schedule-classes/verify.py`:
- Exit code `0`, output: `ALL_CHECKS_PASSED`, `injection_paths_verified=356`, `fubini_1_to_7=[1, 3, 13, 75, 541, 4683, 47293]`.
- Self-audited pure-integer zero-float AST (`imports={'ast','sys'}`, only `+`, `-`, `*`).
- Verifies Proposition 3.1(i) on canonical `+`/`-` circuits ($n=2..4$), brute force vs Theorems 1–4 ($n=2..5$), all $2^n-1$ classes Theorems 1–4 + Fubini sums ($n=6,7$), Theorem 3 extended ($n=2..10$), Table values, and Theorem 4 injection $\Phi$ exhaustively ($a,b,c \in \{1,2,3\}, a+b+c \le 6, j=4$).

# Gate 1 Novelty Receipt (`2026-12-28T17:24Z–17:29Z`)

- `ls targets | grep -iE 'goles|noual|circuit|schedule'`: `0` collisions.
- `tools/isitsolved_watch.py query` (`Goles`, `Noual`, `update schedule`): `0` matching claims/reports (only unrelated `IIS-C-5974` Dürr–Goles–Rapaport–Rémila bar tiling).
- `tools/novelty_grep.py "Goles" "Noual" "A112857" "cyclic ascent" "dmtcs 2762"`: `0` matching targets/claims.
- `tools/arxiv_fetch.py query`: checked `all:"block-sequential" AND all:"circuit"` (only `1104.4044v1`), `au:Noual` (checked `1104.4044v1/GIG.tex`, `1104.4039v4`, `1208.2767v1`, `1605.01505v1`, `1310.5747v2`, and `2204.10686v1/00_cycles.tex` — line 1010 of `2204.10686v1` still cites `C-Goles2010` only for the parallel reduction, with no equivalence-class size formula), `au:Goles AND all:"update"`, `all:"equivalence classes" AND all:"update schedules" AND all:"circuit"` (`0`).
- `search_web`: checked Goles–Noual 2010/2012, Mathilde Noual 2012 thesis (*Updating Automata Networks*), `numdam.org`, `hal.science`, `dagstuhl.de`, OEIS `A112857` (known only for order-preserving partial transformations / 1232-avoiding set partitions, no mention of Goles–Noual), `1, 11, 289, 13931` (`0` combinatorial hits), cyclic weak orderings / surjections transfer-matrix trace (`0` direct hits).
- Note: Semantic Scholar and OpenAlex returned HTTP `429` during Gate 1; Crossref also `429`. Flagged for Gate 2 citation-graph re-check by watcher.
