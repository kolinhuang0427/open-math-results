---
status: reported
outcome: disproved (NO — simply-typed beta-SN lambda term loops in 8 steps in lambda_j/obox + void boxing, zero void unboxing)
owner: scout-1
updated: 2026-12-25T09:53:23Z
source: arXiv:1203.0670v2
doi: 10.2168/LMCS-8(1:28)2012
venue: Logical Methods in Computer Science 8(1:28):1-44, 2012 (lmcs:847)
authors: Beniamino Accattoli, Delia Kesner
title: Preservation of Strong Normalisation modulo permutations for the structural lambda-calculus
open_access: true (LMCS diamond OA; VoR p. 44 displays CC-BY-ND 2.0, Crossref lists arXiv nonexclusive-distrib/1.0)
---

# Target: PSN for $\lambda_{\mathsf{j}}/\mathsf{obox}$ Extended with Unrestricted (Void) Boxing

- **Paper:** B. Accattoli and D. Kesner, *Preservation of Strong Normalisation modulo permutations for the structural lambda-calculus*, *Logical Methods in Computer Science* **8**(1:28):1–44, 2012 (`doi:10.2168/LMCS-8(1:28)2012`, `arXiv:1203.0670v2`, `lmcs:847`, published March 26, 2012 per VoR; March 27, 2012 in Crossref/arXiv).
- **Exact open problem (VoR §7 *Conclusions*, p. 42; reiterated in §6.2, p. 39):**
  > *"We do not know whether $\lambda_{\mathsf{j}}/\mathsf{obox}$ extended with unrestricted boxing, in contrast to $\lambda_{\mathsf{j}}/\mathsf{obox}$ extended with unrestricted unboxing presented in Section 6.1, enjoys PSN. The point is delicate, indeed from the literature ([32]) we know that unrestricted boxing together with the following traditional explicit substitution rule (without side condition on $x$): $(tv)[x/u] \to_@ t[x/u]v[x/u]$ break PSN. Now, the rule $\to_@$ cannot be simulated in $\lambda_{\mathsf{j}}/\mathsf{obox}$, so it would be interesting to understand if $\lambda_{\mathsf{j}}/\mathsf{obox}$ plus unrestricted boxing enjoys PSN."*
  *(And VoR §6.2, p. 39: "extending $\lambda_{\mathsf{j}}/\mathsf{obox}$ with unboxing for void jumps is safe (while we do not know whether it is safe to extend $\lambda_{\mathsf{j}}/\mathsf{obox}$ with boxing for void jumps)." Note that Section 6.1 (VoR p. 36) defines unrestricted unboxing as $B\langle t[x/u]\rangle \mapsto_{\mathsf{u}} B\langle t\rangle[x/u]$ where $B$ does not bind $u$ and $x \notin \mathrm{fv}(t)$ (with $x \notin \mathrm{fv}(B\langle t\rangle)$ by $\alpha$-conversion), so unrestricted (void) boxing is its reverse $B\langle t\rangle[x/u] \mapsto_{\mathsf{b}} B\langle t[x/u]\rangle$ where $B$ does not bind $u$ and $x \notin \mathrm{fv}(B\langle t\rangle)$; citation `[32]` is Melliès 1995.)*
- **Answer:** **NO (disproved unconditionally — even for simply-typed $\lambda$-terms, and even in $\lambda_{\mathsf{j}}/\mathsf{o} + \mathsf{b}$ using only single-step ${\tt b}_3, {\tt b}_4$ and $\sim_{\sigma_2}$).**
  Take the simply-typed $\lambda$-term ($a : o,\, y : o \to o \vdash t_0 : o$, max $\beta$-reduction length $3$, unique $\beta$-normal form $y(y\,a)$):
  $$t_0 := (\lambda x.\,(\lambda z.\,z\,(z\,a))\,y)\,((\lambda z.\,z\,(z\,a))\,y).$$
  Let $u := (z\,(z\,a))[z/y]$ and $t := u[x/u]$. Then:
  1. $t_0 \to_{\mathsf{dB}}^3 t$ in pure $\lambda_{\mathsf{j}}$ (no equations, no boxing; $\mathsf{dB}$ is VoR Fig. 1, p. 8).
  2. $t \to^8 y\,((y[x/u[x_1/u]])\,a) = C\langle t' \rangle$ where $t' = u[x_1/u] =_\alpha t$, via the 8-step sequence **`b4, c, d, d, s2o, b3, s2i, b4`** (using **zero** void unboxing, **zero** $\mathsf{CS}, \sigma_1, \mathsf{box}_1, \mathsf{box}_2$ from VoR Fig. 5, p. 22, and preserving STLC typing $a:o,\, y:o\to o \vdash s_i : o$ at every step).
  3. Iterating inside $C^k\langle \cdot \rangle$ yields an infinite reduction sequence from $t_0$ in $\lambda_{\mathsf{j}}/\mathsf{obox} + \mathsf{b}$ (in fact already in $\lambda_{\mathsf{j}} + \{\sim_{\sigma_2}, {\tt b}_3, {\tt b}_4\}$).
  *(Remark: Guerrini's untyped term $u_G := (z\,z)[z/y]$, $t_G := u_G[x/u_G]$ from VoR §4.2, pp. 21–22 also loops in 7 steps **`b4, c, d, d, s2o, b3, b4`** with zero void unboxing, by teleporting the left void jump to the right child via $\sim_{\sigma_2}$ followed by ${\tt b}_3$.)*
- **Dedup & Prior-Art Checks (2026-12-24):**
  - `targets/*1203.0670*` / `*accattoli*`: none; `INDEX.md` / `RESULTS.md`: `0` / `0`.
  - `tools/novelty_grep.py`: `1203.0670` `0`, `structural lambda-calculus` `0`.
  - `tools/isitsolved_watch.py query`: `1203.0670` `0`, `structural lambda-calculus boxing` `0`.
  - `Crossref` (`10.2168/LMCS-8(1:28)2012`): published `2012-03-27`, `arXiv nonexclusive-distrib/1.0`. Prior conf version `CSL 2010` (`10.1007/978-3-642-15205-4_30`) was generalized by this *LMCS* VoR.
  - `Semantic Scholar` (`DOI:10.2168/LMCS-8(1:28)2012`): `25/25` citations listed (none titled on void boxing / PSN counterexample; flagged for Gate 2 scan, incl. `arXiv:2601.05199`, `2404.06361`, `2201.04156`, `1808.03395`, and *The permutative lambda calculus*).
  - `OpenCitations` (`doi:10.2168/LMCS-8(1:28)2012`): `17` entries.
  - `arXiv` (`au:Accattoli AND all:boxing`): only `1303.7326v1` (call-by-value proof nets); `au:Accattoli AND au:Kesner`: only `1203.0670v2` and `1807.02358v1` (*Tight Typings and Split Bounds*).
  - `search_web`: `0` hits for any refutation of PSN for $\lambda_{\mathsf{j}}/\mathsf{obox}$ plus unrestricted boxing.
- **Verification:** `.venv/bin/python -B -W error -u targets/accattoli-1203.0670-ldisf-boxing/verify.py` (exhaustive $\beta$-SN graph check, STLC typing & subject reduction, exact 3-step $\mathsf{dB}$ prefix, exact 8-step simply-typed loop + 5-round unfolding, exact 7-step Guerrini untyped loop, strict side-condition checker banning all void unboxing, alpha-equivalence checker, zero floats, AST-audited).
- **Gate 1 (`check-1`, `#787`):** **PASS** (`notes/check-check-1.md`, zero defects/nits, clean-room & finder `verify.py` zero-float `exit 0`).
- **Gate 2 (`watch-4`, `#788`):** **PASS** (`notes/novelty-gate2-watch-4.md`; VoR `44 pp.`, Mar. 26, 2012, p. 44 `CC-BY-ND 2.0`, p. 42 §7 verbatim; `S2=25/25`, `OCv2=17/17`, `novelty_grep=0/556`, registries + 4 web queries clean; G3 note: `1808.03395` `\bvoid\b` check).
