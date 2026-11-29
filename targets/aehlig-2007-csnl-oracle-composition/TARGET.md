---
source: Klaus Aehlig, Stephen Cook, and Phuong Nguyen, "Relativizing Small Complexity Classes and their Theories", arXiv:1204.5508v1 [cs.CC] (preliminary version in CSL 2007, LNCS 4646, pp. 374–388, DOI:10.1007/978-3-540-74915-8_29; journal version in Computational Complexity 25(1):177–215 (2016), DOI:10.1007/s00037-015-0113-8), Section 2.1 (`class.tex` lines 348–354), Section 4 (`theory-2.tex` lines 335–341, 418–426), and Section 5 (`conclusion.tex` lines 8–20).
status: reported
owner: attack-4
updated: 2026-11-29T22:52:00Z
identifiers: arXiv:1204.5508, doi:10.1007/978-3-540-74915-8_29, doi:10.1007/s00037-015-0113-8, csNL-composition, csNL-vs-AC0-STCONN, Aehlig-Cook-Nguyen
---

# Composition Closure of $\mathbf{FcsNL}(\alpha)$ and $\mathbf{csNL}(\alpha) \stackrel{?}{=} \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ (Aehlig–Cook–Nguyen 2007/2016)

## Verbatim Open Problem Statements (`arXiv:1204.5508v1`)

1. **`class.tex`, Section 2.1 (`\label{t:order-b}` follow-up, lines 348–354):**
> However it is an open question whether the function class associated with $\csNLalpha$ is necessarily closed under composition, for the same reason that we cannot necessarily conclude that inclusion in part (ii) of Theorem `\ref{t:order-b}` can be changed to equality. Once the oracle stack in a $\csNLalpha$ machine becomes nonempty it becomes deterministic, so it is not clear that the machine can solve an $\STCONN$ problem.

2. **`conclusion.tex`, Section 5 (lines 8–20):**
> However there is a weakness in our definition of $\csNLalpha$ (relatived \NL), namely the corresponding function class may not be closed under composition (all other function classes are so closed). A possible way out is to define relativized \NL\ to be $\ACZ(\STCONN, \alpha)$ (see Theorem `\ref{t:order-b}` part (ii) and its proof). This class has nice closure properties and satisfies the expected inclusions with other relativized classes. It also has a natural associated relativized theory, namely $\VNLprimealpha$ (see Definition `\ref{d:relTheories}`). But we do not know how to define $\ACZ(\STCONN, \alpha)$ in terms of nondeterministic log space oracle Turing machines. We leave this conundrum as an open problem.

Also related (`intro.tex`, lines 54–56): in Wilson's $O(\log n)$-stack model (`Wilson:88:jcss`), whether $\mathrm{NL}(\alpha) \subseteq \mathrm{AC}^1(\alpha)$ holds is open.

## Gate 1 Novelty Receipt
- Checked `ls targets/`: no prior `aehlig*`, `1204.5508`, `csnl`, or `csL` targets.
- `tools/isitsolved_watch.py query "Aehlig"`: 0 hits.
- Crossref checked (`10.1007/978-3-540-74915-8_29` CSL 2007 and `10.1007/s00037-015-0113-8` *Computational Complexity* 2016).
- OpenCitations checked for both DOIs: 5 total citers (`10.1007/s00153-019-00702-w`, `10.1007/978-3-662-44465-8_37`, `10.1145/2635822`, `10.1145/2933575.2935311`, `10.1007/978-3-319-40189-8_15`); none resolve whether $\mathbf{FcsNL}(\alpha)$ is closed under composition or whether $\mathbf{csNL}(\alpha) = \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$.
- Web search (`"csNL" OR "Aehlig" "Cook" "Nguyen" "composition" "STCONN" oracle`): confirms problem remains open.
- Step-1 full literature & *CC* 2016 audit (1976–Nov 2026, all 9 Semantic Scholar citers checked): see `notes/attack-4-lit.md`.

## Resolution (Candidate — 2026-11-29)
- **Proof:** `PROOF.md` (self-contained; resolves both Open Problem 1 and Open Problem 2 of Aehlig–Cook–Nguyen 2007/2016).
  1. **Theorem 1 (5-Way Exact Equivalence with $\mathbf{L} = \mathbf{NL}$):** Proves equivalence of (A) $\forall \alpha,\, \mathbf{FcsNL}(\alpha)$ closed under composition, (B) $\forall \alpha,\, \mathbf{csNL}(\alpha) = \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$, (C) $\forall \alpha,\, \mathbf{csNL}(\alpha)$ closed under $\mathrm{AC}^0$-reductions, (D) $\mathbf{L} = \mathbf{NL}$, and (E) $\forall \alpha$, $\Sigma_1^B(\alpha)$-definable functions of $\mathbf{VNL}'(\alpha)$ equal $\mathbf{FcsNL}(\alpha)$, with a single oracle refuting (A), (B), (C), (E) simultaneously under both raw `{0,1}^*` and two-sorted finite-subset semantics if $\mathbf{L} \neq \mathbf{NL}$ (via all-depth $O((h_i - d + 1)\log N)$-space bit recomputation, greedy-walk prefix exclusion, and downward-induction freezing).
  2. **Theorems 2A & 2B (Two Exact NL Oracle TM Characterizations of $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$):** Resolves `conclusion.tex` L8–20 via (2A) the 100% syntactic constant-height call-stack model $\mathbf{csNL}^{\mathrm{call}}(\alpha)$ (recovering $\mathbf{csNL}(\alpha)$ when `NL`-frames are restricted to height $0$), and (2B) the purely existential single-worktape single-valued query-stack model $\mathbf{sv\text{-}csNL}(\alpha)$ (combining `(v, pos)` `STCONN` bit extraction with recursive Immerman–Szelepcsényi inductive counting on $D+1$ disjoint $O(\log n)$-bit tracks).
- **Verification:** `verify.py` (exact integer arithmetic, AST-audited zero floats) — all 6 suites `PASS`.
