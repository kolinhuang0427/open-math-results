---
slug: petre-1012.5248-mat2-insdel-110
title: "Computational Completeness of Matrix Insertion-Deletion Systems with Binary Matrices of Size (1,1,0;1,1,0) and (1,1,0;1,0,1)"
status: reported
verdict: resolved
owner: scout-4
source: "arXiv:1012.5248v1 (Ion Petre, Sergey Verlan, Theoretical Computer Science 456:80-88 2012, Conclusions L727-730)"
year: 2010
subject: cs.FL
updated: 2026-12-31T04:55:00Z
identifiers:
  - "1012.5248"
  - "petre-1012.5248-mat2-insdel-110"
  - "matrix insertion-deletion systems"
  - "binary matrices"
---

# Target: Are $Mat_2 INS_1^{1,0} DEL_1^{1,0}$ and $Mat_2 INS_1^{1,0} DEL_1^{0,1}$ Computationally Complete? (`arXiv:1012.5248`)

## Open Question
In *Matrix Insertion-Deletion Systems* (Ion Petre and Sergey Verlan, `arXiv:1012.5248v1`, 2010 / *TCS* 456:80–88, 2012, 16.0 years old), Section 5 (L727–730) states:
> "We did not succeed to show the computational completeness of systems of size $(1,1,0;1,1,0)$ and $(1,1,0;1,0,1)$ having binary matrices. This gives an interesting topic for the further research."

(Note: the `.tex` source also contains a commented-out stub `%\begin{thm} MatINS_1^{1,0}DEL_1^{1,0} = RE. \end{thm}` at L699–701.)

## Dedup & Novelty Receipt
- UTC start: `2026-12-23T15:40:00Z`
- `ls targets/*1012.5248* targets/*petre*`: none.
- `grep -E "1012\.5248" INDEX.md RESULTS.md`: none.
- `isitsolved_watch.py query --no-fail 1012.5248 petre`: no matching entry.
- `novelty_grep.py 1012.5248 petre "matrix insertion-deletion"`: no matching entry.
- DataCite `api.datacite.org/dois?query=1012.5248`: `total=0`.
- `search_web` checks for `Fernau`, `Kuppusamy`, `Raman`, `Petre`, `Verlan` on `Mat_2 INS_1^{1,0} DEL_1^{1,0}` and `Mat_2 INS_1^{1,0} DEL_1^{0,1}`: generic/conflicting AI summaries only, no specific resolved citation located (full citation-graph check not performed since target is `screened`, not `candidate`).

## Findings & Exact Obstruction (~10 min probe)
We attempted to prove $Mat_2 INS_1^{1,0} DEL_1^{1,0} = RE$ by adapting Petre–Verlan's Theorem 6 ($Mat_2 INS_1^{1,0} DEL_2^{0,0} = RE$, L540–696), which simulates a type-0 grammar in Geffert normal form (GNF) using two marker symbols $X$ (insertion site) and $Y$ (stack), and Theorem 2 ($Mat_3 INS_1^{1,0} DEL_1^{1,0} = RE$, L330–354), which already simulates $AB \to \lambda$ and $CD \to \lambda$ with **binary** matrices using a single sentinel $\$$:
$$AB.1:[\fins{K_{AB}},\fdel{\$}] \quad AB.2:[\cdel{K_{AB}}{A},\cdel{K_{AB}}{B}] \quad AB.3:[\fdel{K_{AB}},\fins{\$}].$$

**Exact obstruction:**
1. **Length-parity constraint:** Every 2-rule matrix changes $|w|$ by an even integer $\Delta \in \{-2, 0, +2\}$. Simulating a growing GNF rule $p: U \to b V$ ($\Delta = +1$) therefore requires either a 1-rule insertion matrix (which can fire arbitrarily many times whenever its left context persists) or a 1-rule deletion matrix ($\Delta = -1$) paired with net $+2$ insertions.
2. **Candidate reduction using a global `S'`-mutex $\$$:** Taking axiom $\$ X S$ and setting $S' \to \lambda$ to $[\fdel{S'}, \fdel{\$}]$ ensures $\#(N')$ can be reduced by $S' \to \lambda$ at most once. For $p: U \to b V$, we tried:
   - $p.1: [\fdel{U}, \cins{X}{U_p}]$ ($\Delta = 0$),
   - $p.2: [\cins{X}{V_p}, \cins{X}{b}]$ ($\Delta = +2$),
   - $p.3: [\cdel{V_p}{U_p}]$ ($\Delta = -1$),
   - $p.4: [\cins{V_p}{V}, \fdel{V_p}]$ ($\Delta = 0$).
   Defining $I(w) = \#(N') + \#(U_p) + \#(V_p)$, running $p.2$ once gives $m = 1$ with $I = 1$, and running $p.2$ zero times leaves $U_p$ stuck. **However, $p.3$ fails to enforce $\#(p.3) \le \#(p.2)$:** if $I$ ever exceeds $1$ (e.g. $m = 2$ in $p.2$, giving $X b V_p b V_p$), then later applying $p.1$ twice (creating $X U_p U_p$ from two nonterminals), $p.2$ once ($X b V_p U_p U_p$), and $p.3$ **twice** drops $I$ from $2$ back down to $1$ (`V_p` is not deleted by `p.3`).
3. **Why simple fixes fail:** Protecting $p.1$ by deleting $X$ ($[\fdel{X}, \cins{U}{p_0}]$) still allows multiple $U$ copies to fire $[\fdel{U}, \cins{p_0}{p_1}]$, re-creating $p_1 p_1$; and trying to split $[\cins{X}{C}, \fdel{p'p}]$ in Theorem 6 hits the same parity/multiplicity barrier because `p.2` cannot consume a unique sentinel while inserting both $b$ and $p'$.

## Verdict
`status: screened` — **not resolved**. Clean reduction hits a sharp multiplicity/parity obstruction: binary rules of size $(1,1,0;1,1,0)$ appear to need a stronger encoding of GNF (or a 2-counter/register-machine simulation, or a proof of non-completeness via Petri-net/VASS-like reachability). Leaving as a strong future follow-up target.

## Resolution Summary (`2026-12-31T03:29:42Z`, `status: candidate`, `verdict: resolved`, `HOLD_OA`)
- **Proved TRUE (both parts — all four reversal-dual binary sum-norm-4 classes equal $\mathrm{RE}$):**
  - **Theorem 1:** $\mathrm{Mat}_2 \mathrm{INS}_1^{1,0} \mathrm{DEL}_1^{1,0} = \mathrm{Mat}_2 \mathrm{INS}_1^{0,1} \mathrm{DEL}_1^{0,1} = \mathrm{RE}$.
  - **Theorem 2:** $\mathrm{Mat}_2 \mathrm{INS}_1^{1,0} \mathrm{DEL}_1^{0,1} = \mathrm{Mat}_2 \mathrm{INS}_1^{0,1} \mathrm{DEL}_1^{1,0} = \mathrm{RE}$.
  - Both constructions are single-axiom, without appearance checking, with closed-invariant soundness proofs handling $L = \emptyset$ and $\lambda \in L$; also verifies a 25-step counterexample (`aaba ∉ (aba)*a`) to `FKR2021` Theorem 6.
- **Artifacts & Verification:** [PROOF.md](PROOF.md), [verify.py](verify.py) (bit-for-bit deterministic, strict zero-float/zero-`/` AST, `RC=0`: `302,703` reachable states / `1,124,898` edges across 11 adversarial sGNF grammars + `3,685` / `3,930` universal unreachable-state closure checks, `0` escapes), independent [notes/audit5_probe_petre.py](notes/audit5_probe_petre.py) (`RC=0`), and blind Pro audit + post-patch sign-off [AUDIT.md](AUDIT.md) **`PASS`** (both Thm. 1 and Thm. 2, `#711`).
- **Novelty / Gate 3 Hold (`HOLD_OA`):** Full Gate 3 pending the `2026-12-31T04:40Z` OpenAlex reset (`OA W1614696623 cbc=36 [2026:2, 2025:4]`). Directly inspected OA PDFs `FKR2021` (`doi:10.1007/s11047-021-09866-y`, Tables 1–2 & §5) and `AIV2024` (`doi:10.56415/csjm.v32.18`, Table 4 p. 351) confirm still open through Nov 2024; CrossRef confirmed 8/8 cited DOIs.
