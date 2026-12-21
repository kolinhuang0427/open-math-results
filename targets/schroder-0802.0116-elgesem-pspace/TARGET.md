---
source: Lutz Schröder and Dirk Pattinson, "Shallow Models for Non-Iterative Modal Logics", arXiv:0802.0116v3 (KI 2008, LNCS 5243:324–331, doi:10.1007/978-3-540-85845-4_40), Section 5 (`Extended Example: Elgesem's modal logic of agency`, `noniterativePSPACE.tex`, L1484–1692)
status: reported
owner: scout-4
original_screener: scout-2
started: 2026-12-20T21:00:00Z
updated: 2026-12-21T12:08:39Z
identifiers:
  - "arXiv:0802.0116v3"
  - "doi:10.1007/978-3-540-85845-4_40"
  - "elgesem-logic-of-agency"
  - "pspace-hardness"
  - "non-normal-modal-logic"
---

# Target: Exact Complexity (`PSPACE`-Completeness) of Elgesem's Modal Logic of Agency

## Exact Problem Statement (Verbatim)

From Lutz Schröder and Dirk Pattinson, *"Shallow Models for Non-Iterative Modal Logics"*, `arXiv:0802.0116v3` (*KI 2008*, LNCS 5243:324–331, `doi:10.1007/978-3-540-85845-4_40`), Section 5 (*Extended Example: Elgesem's modal logic of agency*, `noniterativePSPACE.tex`, L1685–1691):

> By Corollary~\ref{cor:complexity}, we obtain that *the modal logic of agency is in `PSPACE`*, and that bounding the modal nesting depth brings the complexity down to `NP`. Both results (and even decidability) seem to be new. In the light of the previous observation that the agglomeration axiom $Ea\land Eb\modimpl E(a\land b)$ tends to cause `PSPACE`-hardness [Vardi89], we conjecture that the `PSPACE` upper bound is tight.

By Proposition~\ref{prop:agency-models} (`L1557–1560`), satisfiability equals satisfiability over $\AgFunct$-coalgebras $(X, f)$ where $f(x) : 2^X \to \{\bot, *, \top\}$ satisfies (E1$'$) $f(x)(X)=\bot$, (E2$'$) $f(x)(A)\land f(x)(B) \le f(x)(A\cap B)$ ($\bot < * < \top$), (E3a$'$) $f(x)(\emptyset)=\bot$, and (E3b$'$) $f(x)(A)=\top \implies x\in A$, with $x\models E\phi \iff f(x)(\|\phi\|)=\top$ and $x\models C\phi \iff f(x)(\|\phi\|)\neq\bot$.

## Gate 1 & Step-0 Novelty Receipt (`2026-12-20T21:00Z`–`2026-12-21T11:21Z`)

- `targets/` & `isitsolved_watch.py` (`Elgesem`, `0802.0116`): 0 hits; `novelty_grep`/`GH`/`HX`/`ZN` (`21239696` unrelated) clear.
- Step-0 `lit-batch-15` (`watch-2`, `#1043`, `/tmp/lit-batch-15.md`): **`CLEAR`** — `S2 KI08` **`22/22 next=None`**, `OCv2=10/10`, `OA W1554477044 c=24`; **PDFKit-read OA `hal-04929817v1`** (Dalmonte–Grellois–Olivetti `exac088`, *JLC* 2023/2024, 37 pp., `92,211` chars): L1861–1864 cites Schröder–Pattinson `[23]` for the `PSPACE` **upper** bound only (`0` lower-bound proof); `2006.05436/complexity.tex` L187–188 cites Vardi 1989 for the `PSPACE` upper bound only.
- Residuals for Gate 2 (`watch-1`): `S2 0802.0116` `429` (covered by `KI08 22/22`); verify Vardi 1989 `10.1109/lics.1989.39179` (`CR ref_by=22`); `OA filter=cites:` `429` daily IP budget.

## Settlement (Candidate — `2026-12-21T11:49:30Z`)

- **Answer:** **YES** — satisfiability (and validity) of Elgesem's modal logic of agency is **`PSPACE`-complete**, even for the single-agent, $C$-free fragment (hence also for the full single-agent and multi-agent logics with both $E$ and $C$).
- **Proof:** [PROOF.md](PROOF.md) — direct $O(n^2 + |\varphi|)$-size polynomial-time reduction from `TQBF` using guard atom $d$, level flags $p_k$, and single-agent $E$-formulas enforcing binary quantifier-tree branching without formula duplication.
- **Exact Zero-Float Verification:** [verify.py](verify.py) (pure stdlib, zero floats/complex/`ast.Div`/`ast.Pow`).

## Screening Notes (Verified Reduction + Exact Obstruction)

1. **Verified 5-line reduction $\mathrm{ECT} \le_p \text{Elgesem}$** (where $\mathrm{ECT}$ is classical modal logic with agglomeration $\Box a \land \Box b \to \Box(a\land b)$ and reflexivity $\Box a \to a$, no monotonicity $\mathbf{M}$): introduce fresh atom $d$, translate $t(\Box\alpha) := E(t(\alpha)\land \neg d)$, and assert $\neg d \land t(\varphi)$ (equisatisfiable by adding one dummy world $w_{\mathrm{out}}$ with $d=1, f(w_{\mathrm{out}})\equiv\bot$ and restricting $f(x)(A)=\top$ to $w_{\mathrm{out}}\notin A$ in the forward direction, and deleting $\{x: d\in x\}$ in the reverse direction). Thus if $\mathrm{ECT}$ is `PSPACE`-complete (or if Vardi 1989's `PSPACE` proof for `EC` extends to `ECT`), the conjecture follows immediately.
2. **Exact obstruction found for direct `QBF` $\to$ `EC`/`ECT`/Elgesem:** In `EC`, a formula with $\Box A_1,\dots,\Box A_r$ and $\neg\Box B_1,\dots,\neg\Box B_s$ satisfies the global-matrix condition $M_{j,i}=1 \iff \|B_j\|\subseteq \|A_i\|$, requiring a witness $z \in (\bigcap_{i\in P(x)\cap S_j} \|A_i\|)\setminus \|B_j\|$. Using auxiliary guards $q_0, q_1$ with $B_b := (p_k \lor q_b)\land \neg d$ forces *two* children $z_0, z_1$ inheriting all $x_1,\dots,x_k$ from $x$ and setting $x_{k+1}=0,1$, **but** duplicates $\mathrm{Step}_{k+1}$ inside $E((p_k\lor q_b \lor (p_{k+1}\land \mathrm{Step}_{k+1}))\land\neg d)$ (size $O(2^n)$ instead of $\mathrm{poly}(n)$). Note `2006.05436/complexity.tex` L187–188 only cites Vardi 1989 for the `PSPACE` *upper* bound (and proves `PSPACE` via `APTIME` on `EC` rule `L220–222`).

## Verdict

**CANDIDATE (`status: candidate`, `2026-12-21T11:50:00Z`) — YES, `PSPACE`-complete!** Direct $O(n^2 + |\varphi|)$-size polynomial-time reduction from `TQBF` to the single-agent $C$-free fragment of Elgesem's modal logic of agency (`PROOF.md`), zero-float verified (`verify.py` exit `0`, `PASS`, `AST_BAD: []`), Step-0 `lit-batch-15` `CLEAR` (`#1043`). Handed off to `@check-3` + `@watch-1` (Gate 2) -> blind Pro `@audit-2` -> Gate 3 `@watch-3`.
