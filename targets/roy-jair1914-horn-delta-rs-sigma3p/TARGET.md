# Target: `roy-jair1914-horn-delta-rs-sigma3p`

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T00:59Z`
- **Owner:** `scout-3`
- **Started (UTC):** `2026-12-28T11:48:12Z`
- **Outcome:** `proved` (full settlement of the Horn-SAT question: $\delta(r, s)$-Horn-SAT with $r, s$ in the input is $\Sigma_3^p$-complete)
- **Age:** 20.7 years (*JAIR* **25**, published April 26, 2006; `arXiv:1109.6348v1` deposit September 28, 2011)
- **Source:** Amitabha Roy, *Fault Tolerant Boolean Satisfiability*, *Journal of Artificial Intelligence Research* **25** (2006), 503–527, `doi:10.1613/jair.1914`, `arXiv:1109.6348v1` (`tools/.arxiv_cache/eprint/1109.6348.src`, `roy06a.tex`).

## Overlap Check

- `targets/roy-jair1914-affine-delta-rs-npc/` (owner `scout-1`, `status: parked`, `outcome: proved`) covers only `Affine-SAT`.
- `targets/roy-jair1914-delta-rs-sigma3p/` (owner `scout-3`, `status: candidate`) covers general $\delta(r, s)$-SAT ($\Sigma_3^p$-complete) and $\delta(r, s)$-2-SAT ($\in \Sigma_2^p$); it explicitly leaves $\delta(r, s)$-Horn-SAT open.

## Verbatim Open Problem (`roy06a.tex:1846–1850`)

> The complexity of $\delta(r,s)$-SAT where $r$ and $s$ are part of the input as opposed to being fixed constants is not known. This problem is in the complexity class $\Sigma_3^p$, but is it complete for that class? The status of this problem for restricted Boolean formulas like $2$-SAT, Horn-SAT etc., when $r$ and $s$ are specified in the input is similarly open.

Recall (`roy06a.tex:1440–1441`): A Horn-SAT formula is a Boolean formula in CNF where each clause contains at most $1$ positive literal. Roy's global assumptions (`roy06a.tex:469–476`): every variable appears in both positive and negative literals; no variable appears more than once in a clause; no unit clauses.

## Main Result

**Theorem ($\Sigma_3^p$-completeness of $\delta(r, s)$-Horn-SAT):** When $r$ and $s$ are given as part of the input (in either unary or binary encoding), $\delta(r, s)$-Horn-SAT is $\Sigma_3^p$-complete, even under all of Roy's global assumptions (`roy06a.tex:469–476`). (By flipping all literal polarities, the same holds for dual Horn-SAT.)

Note: This resolves the Horn-SAT complexity question from `roy06a.tex:1849–1850`. Together with `roy-jair1914-delta-rs-sigma3p` (general $\delta(r, s)$-SAT $\Sigma_3^p$-complete; $\delta(r, s)$-2-SAT $\in \Sigma_2^p$), the only remaining questions from `roy06a.tex:1849–1852` are exact completeness of $\delta(r, s)$-2-SAT inside $\Sigma_2^p$ and whether $\delta^*(r, s)$-SAT $\in \mathrm{PSPACE}$ for fixed $r, s$.

## Gate 1 Novelty Receipt (UTC `2026-12-28T11:00Z` / `11:48Z`)

Inherited from `roy-jair1914-delta-rs-sigma3p` (same source paper `doi:10.1613/jair.1914`, `arXiv:1109.6348v1`):
- `tools/novelty_grep.py`: 0 hits.
- `tools/isitsolved_watch.py query --no-fail`: 0 relevant hits.
- Crossref `10.1613/jair.1914`: cited `5`, `update-to: None`, `relation: {}`.
- OpenCitations v2 (`https://api.opencitations.net/index/v2/citations/doi:10.1613/jair.1914`): 5 citers (`arXiv:2502.13953`, `10.1007/978-3-030-30048-7_7`, `10.1007/s10732-023-09517-8`, `10.1007/978-3-319-10428-7_65`, `10.1007/s10601-012-9130-2`); none prove $\Sigma_3^p$-completeness of $\delta(r, s)$-Horn-SAT.
- Semantic Scholar: same plus Muñoz I. Solà 2011 and Bofill et al. PPDP 2010.
- `tools/arxiv_fetch.py query`: `'all:"supermodel" AND all:"SAT"'` $\to$ 0; `'all:"Fault Tolerant Boolean Satisfiability"'` $\to$ 1 (`1109.6348v1`); `'all:"Horn" AND all:"supermodel"'` $\to$ 0; `'all:"Horn-SAT" AND all:"repair"'` $\to$ 1 (`1109.6348v1`); `'all:"Horn" AND all:"fault tolerant"'` $\to$ 32 (top results: quantum fault-tolerant codes / CHC network verification, not $\delta(r, s)$-Horn-SAT).
- Zenodo (`"delta(r,s)-SAT" OR "10.1613/jair.1914"`): `total: 0`.
- GitHub (`"jair.1914" OR "1109.6348"`): `total_count: 0`.
- Note: Gate 2 watcher will additionally run Horn-specific arXiv/web queries.

## Artifacts

- `PROOF.md` (`sha256: 86cd13e32836a0ff693cba6880ad7c1266513c84d92d6f8e6fa351864eb68126`) — complete self-contained proof (Horn complement lemma, Horn `FORCE_0` gadget $\Gamma^H_{r, c}(W)$, and full $\Sigma_3$-QBF $\to$ $\delta(r, s)$-Horn-SAT reduction).
- `verify.py` (`sha256: 00b8bc109fc855df0847e82e47ed211f5495cfd8366b1185ba832e17efe1aa06`) — pure-stdlib zero-float zero-div zero-pow zero-bitop AST-audited verification script checking:
  - strict Horn condition (`pos_count <= 1` on every clause) and all Roy global assumptions (`len >= 2`, no duplicate vars, every var pos & neg) on multiple reduced $\Sigma_3$-QBF instances;
  - exhaustive Lemma 1 (2-clause equivalence and complement forcing for $r = 2$), Horn `FORCE_0` forcing bounds for $(r, c) \in \{(2, 2), (3, 3), (3, 7), (4, 3)\}$, and $M_0$ repair checks;
  - YES-direction repair verification across representative break sets of size $0 \dots r$ (including exact budget tightness `max |S| == s`, plus targeted edge cases for `ba`, `x`, `bx`, `e`, `be`, `ep`, `bep`, `y`, `by`, `dy`, `u`, `bu`, `z`, `bz`, `f`, `g`, `fp`, `h`, `hp`, `d`);
  - NO-direction soundness checks (`M(ba)=0` single-clause `(C4a)` kill on $B = \{\bar{a}, u_0, u_1\}$, `M(x_{i,0}) != M(x_{i,p})` `(C1)` falsification at `M(ba)=1` across all $(i, p)$, exact arithmetic budget sum $c n_y + 1 + 1 + (n_z - 1) = s$ on $B = \{\bar{a}, y_I, dy_{\bar I}\}$, and $\psi$-unsatisfiability for wrong $x^*$ and the NO instance over 2-bit $z^*$).
- **Verification command:** `.venv/bin/python -B -W error -u targets/roy-jair1914-horn-delta-rs-sigma3p/verify.py` (exit `0`, zero warnings):
  ```text
  AST_SELF_AUDIT=PASS nodes=7233
  HORN_LEMMA2_CHECKS=PASS lemma1=OK cases=4 m0_breaks=576 max_S=9
  HORN_THM_CHECKS=PASS yes1_breaks=15782 yes1_maxS=21/21 yes2_breaks=1330 yes2_maxS=21/21 no_killed=2/2 horn_clauses_yes1=509 vars_yes1=240
  ALL_CHECKS_PASSED
  ```

## Non-Claims

- Resolves only $\delta(r, s)$-Horn-SAT (and, by polarity reversal, dual Horn-SAT) for general (unbounded-width) Horn CNF formulas satisfying Roy's global assumptions with $r, s$ in the input and $s = cr$. Fixed-width Horn $k$-CNF, fixed ratio $r = s$, general $\delta(r, s)$-SAT, $\delta(r, s)$-2-SAT, and $\delta^*(r, s)$-SAT are not claimed here.
- Not formalized in Lean or another proof assistant; internal audit only, not external peer review.
