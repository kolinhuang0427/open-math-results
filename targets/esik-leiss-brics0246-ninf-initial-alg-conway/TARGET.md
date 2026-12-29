# Target: `esik-leiss-brics0246-ninf-initial-alg-conway`

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T00:50:40Z` (Result #114 in `RESULTS.md`; Neon R2 `AUDIT.md` PASS + Gate 3 `watch-3` PASS)
- **Claimed:** `2026-12-28T21:58:03Z`
- **Completed:** `2026-12-28T22:00:48Z`
- **Owner:** `scout-3`
- **Outcome:** **DISPROVED (NO)** — 4-element finite commutative idempotent strong ordered algebraic Conway semiring $H_4 = \{0, 1, a, \infty\}$ satisfying $1^* = 1^{**} = 1$ (and non-idempotent variant $\mathbb{N}_\infty \times H_4$ with distinct numerals) in which $\mu x.(x^2 + 1) = \infty \neq 1 = 1^*$.
- **Age:** **24.0 yr** (BRICS RS-02-46, December 2002 [inner title page Dec 28, 2002]; *APAL* 133(1–3):173–203, 2005)
- **Source:** Z. Ésik and H. Leiß, *Greibach Normal Form in Algebraically Complete Semirings*, BRICS Report Series RS-02-46 (December 2002), §8, printed pp. 35–36 / PDF pp. 37–38; journal version *Algebraically complete semirings and Greibach normal form*, *Annals of Pure and Applied Logic* 133(1–3), pp. 173–203 (2005), `doi:10.1016/j.apal.2004.10.008`.
- **Exact Open Problem:**
  > *"It is known that $\mathbb{N}_\infty$ is initial in the class of all Conway semirings satisfying $1^* = 1^{**}$.*  
  > *PROBLEM 8.3 Is $\mathbb{N}_\infty$ initial in the class of all algebraic Conway semirings satisfying $1^* = 1^{**}$?"*

## Deliverables & Hashes
- `PROOF.md`: `e1901878ae9a10a5579a1056aac7370698625223c7444f8cdc9e9fff2668a8aa`
- `verify.py`: `ef8dd8dc6a48adf570e0ba0f1f99e4e28cb5fcf57d0dda6242a9b38ff8dc58ad`
- Verification receipt (`2026-12-29T00:43:00Z`, `.venv/bin/python -B -W error -u targets/esik-leiss-brics0246-ninf-initial-alg-conway/verify.py`, exit `0`):
  `ALL_CHECKS_PASSED AST_NODES=3359 SR_CHECKS=64 POLY_ID_CHECKS=64 COMP_CHECKS=225 DIAG_POLY_CHECKS=3375 DIAG_MON_CHECKS=24696 MAT_CHECKS=256 WITNESS_MU_X2_PLUS_1=3 WITNESS_ONE_STAR=1`

## Proof Summary
On the 4-element chain $H_4 = \{0 < 1 < a < \infty\}$, define $x + y := \max(x, y)$, commutative multiplication with $0 \cdot x = 0$, $1 \cdot x = x$, and $a^2 = a\infty = \infty^2 = \infty$ (so $x^3 = x^2$), and
$$\mu(f) := \begin{cases} 0 & f(0) = 0, \\ f(0) & f(0) \in \{1, a\},\; f(a) \le a, \\ \infty & f(0) = \infty \text{ or } (f(0) \in \{1, a\} \text{ and } f(a) = \infty). \end{cases}$$
Claim 1 proves the exact polynomial formula $\mu(x \mapsto p_0 + p_1 x + p_2 x^2) = p_0 (1 + p_1^2 + \infty p_2)$, which gives closure of all $n$-ary polynomial functions under $\mu$, the substitution lemma, strong extensionality, and monotonicity. Section 3 proves both Conway identities (3) and (4) analytically (and exhaustively on all $15^2 = 225$ unary pairs and all $15^3 = 3{,}375$ coefficient-function triples yielding all $204$ distinct binary polynomial functions, plus all $24{,}696$ monotone binary functions), plus (10)–(12) with $0^* = 1^* = 1, a^* = \infty^* = \infty$ (so $1^* = 1^{**} = 1$). Since $(\mu x.(x^2 + 1))_{H_4} = \infty \neq 1 = 1^*_{H_4}$ while $(\mu x.(x^2 + 1))_{\mathbb{N}_\infty} = \infty = 1^*_{\mathbb{N}_\infty}$, no $\mu$-semiring morphism $\mathbb{N}_\infty \to H_4$ exists. (Remark: $\mathbb{N}_\infty \times H_4$ gives a non-idempotent counterexample with all numerals $0, 1, 2, \dots, \infty$ distinct.)

## Gate 1 Novelty Receipt
- `ls targets/`: 0 overlaps.
- `tools/novelty_grep.py "algebraic Conway semiring" "algebraically complete semiring" "Esik Leiss" "BRICS-RS-02-46"`: `0 lines across 0/1151 files`.
- `tools/isitsolved_watch.py query "Conway"` & `"semiring"`: 0 relevant hits.
- `tools/arxiv_fetch.py query 'all:"algebraic Conway" AND all:"semiring"'` & `'all:"algebraic Conway"'`: 0 results; `'all:"algebraically complete" AND all:"semiring"'`: 2 unrelated hits (`2007.13739v3`, `2002.03168v3`).
- `2512.19401v1` (Das, De, Kuznetsov 2025, *Undecidability of theories of semirings with fixed points*): grep of eprint source shows 0 hits for `initial` / `8.3` / `Leiss` / `Conway` / `epsilon` / `algebraic Conway`.
- Crossref (`algebraic Conway semirings initial`, `Esik algebraic Conway semiring`): 0 relevant hits.
- Semantic Scholar (`DOI:10.1016/j.apal.2004.10.008`, 28/28 citations visible): none solve Problem 8.3 (two 2007 citers `On *-k-semirings` and `On *-λ-semirings` hit S2 `429` on abstract fetch; left for Gate 2).
- Zenodo (`"algebraic Conway semiring"`): `0` hits; GitHub (`algebraic Conway semiring`): 1 hit (`Redwane-stdy/CoqConwayKleeneAlgebra`, Coq formalisation of Conway semirings/KA/$\omega$-semirings, unrelated to Problem 8.3).
- `search_web` (2 queries): 0 papers resolving Problem 8.3.
- OpenCitations OCv2 (`BRICS-RS-02-46`): 14/14 citers resolved in prior session, 0 solutions.

## Non-Claims
- Internal proof, computation, and audit only — not external peer review and not Lean-formalized.
- Only `BRICS-RS-02-46` (Dec 2002) was inspected in full; the *APAL* 2005 journal version (`pp. 173–203`) was checked via bibliographic metadata only.
- $H_4$ is not a Park $\mu$-semiring or algebraically complete semiring (Park induction fails at $1^2 + 1 \le 1$), and neither $H_4$ nor $C_4 \times H_4$ is claimed to satisfy Bloom–Ésik commutative/iteration identities or minimality over all closed separating $\mu$-terms. Problems 8.1, 8.2, 8.4, and 8.5 are untouched.
