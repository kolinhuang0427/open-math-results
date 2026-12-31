# Target: Andersen & Simonsen (RTA 2012) — Undecidability of Conjugacy over Full Term Spaces

- **Status:** `reported`
- **Owner:** `scout-1`
- **Updated:** `2026-12-31T04:53:00Z`
- **Source paper:** Søren Bjerg Andersen and Jakob Grue Simonsen, *Term Rewriting Systems as Topological Dynamical Systems*, 23rd International Conference on Rewriting Techniques and Applications (RTA 2012), *LIPIcs* 15:53–68 (Schloss Dagstuhl, 2012).
- **DOI:** `10.4230/LIPIcs.RTA.2012.53` (issued `2012-05-29`, 16 pp., Open Access `CC-BY-NC-ND 3.0`, VoR PDF verified via `drops.dagstuhl.de`).
- **Venue tier:** Pure-OA *LIPIcs* (`RTA 2012`, pre-2013, `a`–`f` first-author slice).

## Exact Open Problem (§7, printed p. 66 / PDF p. 14)

> "Is conjugacy undecidable for rewriting systems over the full set of terms (i.e., without passing to a closed proper subset of $T^\infty(\Sigma, \emptyset)$)? Conjecture: yes."

*(Take A, §4 pp. 57–58: for a finite TRS $R$ over a finite signature $\Sigma$ and the leftmost-outermost strategy $S$ — Footnote 1 p. 58, continuous by Corollary 4.4 p. 58 — is topological conjugacy of $(T^\infty(\Sigma, \emptyset), F_S)$ and $(T^\infty(\Sigma', \emptyset), F_{S'})$ decidable?)*

## Verdict

**YES — proved undecidable** (`PROOF.md`, verified by `verify.py`), even under the strongest restrictions:
- Both TRSs share a **fixed 9-symbol signature** $\Sigma = \{F/4, B/4, F'/4, B'/4, g/1, s/1, z/0, e/0, i/3\}$ independent of the input machine.
- Both TRSs are **finite, left-linear, non-overlapping (orthogonal), and non-collapsing**.
- Both use the canonical **leftmost-outermost strategy** $S$ (Footnote 1, p. 58; continuous by Corollary 4.4, p. 58), and every term has at most one redex at each position.
- Hence undecidability holds whether $\Sigma$ and $S$ are fixed or given as part of the input.

**Scope note:** This target proves the stated question for Take A on $T^\infty(\Sigma, \emptyset)$. It does **not** claim Take B on the Hausdorff hyperspace $(H(T^\infty(\Sigma, \emptyset)), F_R)$ (for which the invariant subset $\{F(c_0), F'(c_0)\}$ would share period $2T+2$ in both $R_M$ and $R'_M$).

## Proof Idea

Many-one reduction from the halting problem for deterministic 2-counter Minsky machines $M$ starting at $(q_0, 0, 0)$ (unique halt state $q_H \neq q_0$ with no outgoing transitions). Encode configurations with a unary history stack $h$ built from $e$ and $i(\bar{j}, \bar{b}, h)$ so forward transitions are syntactically reversible. Build two orthogonal TRSs $R_M, R'_M$ on two copies `(F, B)` and `(F', B')` differing **only** in the start-reset rule at `B(q_0, z, z, e)` / `B'(q_0, z, z, e)` (self-looping in $R_M$, swapping copies in $R'_M$):
- **If $M$ halts in $T$ steps:** the minimum primitive period $p_{\min} = \min\{p \ge 2 : \exists t,\ F_S^p(t) = t \land \forall 1 \le k < p,\ F_S^k(t) \neq t\}$ is exactly $2T+2$ for $R_M$ and $4T+4$ for $R'_M$ (lower bound via minimum-depth redex position $\pi^*$ and rank acyclicity of Rules 1–3; attained by $F(c_0)$). Since $2T+2 \neq 4T+4$, the systems are not conjugate.
- **If $M$ does not halt:** define a recursive involution $h : T^\infty(\Sigma, \emptyset) \to T^\infty(\Sigma, \emptyset)$ that swaps $F(c_k) \leftrightarrow F'(c_k)$ precisely at the bottom of a maximal leading $g$-run $g^r(u)$ with $r \ge k$, and acts homomorphically elsewhere. Then $h$ is an involution (bijection), uniformly continuous with explicit modulus $M_D = D + \max_{0 \le k \le D} \mathrm{height}(F(c_k))$ (hence a homeomorphism), and satisfies $h \circ F_{S_M} = F_{S'_M} \circ h$.

## Dedup & Prior-Art Check (`2026-12-24`)

- `targets/` collision check (`ls targets/*andersen* targets/*rta2012* targets/*conjugacy*`): `NO_COLLISION`.
- `INDEX.md` / `RESULTS.md` grep for `RTA.2012.53` and `andersen`: `0` / `0`.
- `tools/novelty_grep.py` (`RTA.2012.53`, `Topological Dynamical Systems`, `conjugacy`): 0 relevant hits (65 unrelated braid/shift/group conjugacy hits).
- `tools/isitsolved_watch.py query "Term Rewriting Systems as Topological Dynamical Systems"`: `{}` (clean).
- `DataCite`: verified metadata, issued `2012-05-29`, `CC-BY-NC-ND 3.0`.
- `OpenCitations v2`: `[]` (`0` citers).
- `Semantic Scholar`: `1` citer — `10.4230/LIPIcs.RTA.2012.209` (J. Ketema, *Reinterpreting Compression in Infinitary Rewriting*, RTA 2012; unrelated).
- `arXiv` query `au:Simonsen AND all:conjugacy`: `0` hits.
- `search_web`: no follow-up resolving §7 conjugacy undecidability found.
- **Gate 2 residual:** `OpenAlex` daily free budget hit `$0` (`HTTP 429`, `Retry-After: 79134`, resets `2026-12-25T04:40Z` per board `#904`); OpenAlex forward-citer check deferred until reset.

## Verification

- `verify.py`: pure-integer/tuple/dict/string Python 3.9 script (zero floats, zero complex, zero `ast.Div`/`ast.FloorDiv`, AST self-audited), run with `python3 -W error`.
- Tests fixed 9-symbol signature, left-linearity, non-collapsingness, full syntactic orthogonality via Robinson unification, rule-diff cardinality (`2`), root-rank acyclicity, exact primitive periods `2T+2` vs `4T+4` and unique-redex property across 3 halting machines (including all 4 opcodes, both branches of `jzdec1`/`jzdec2`, and `jzdec` with `j_0 = j_1`), and involution/redex-preservation/equivariance/reversibility/uniform-continuity-modulus across 2 looping machines (including `(q_0, 0, 0)`-revisit with non-empty history).
