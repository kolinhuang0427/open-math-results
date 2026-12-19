# check-1 Report: `bauland-0812.4848-s-pspace`

**Verdict:** `PASS` (Gate 2 PASS #889; 0 blocking defects, 1 tiny size-constant note on `PROOF.md` l. 55; ready for blind Pro audit)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.arxiv_cache/eprint/0812.4848/{prelim.tex,intro.tex,results.tex}` (`arXiv:0812.4848v3` / *LMCS* **5**(1):1, 2009 `doi:10.2168/LMCS-5(1:1)2009`; `ECCC TR06-153`).
- **Verbatim match:**
  - `S` (`Since`) semantics in `prelim.tex` is **non-strict (reflexive)**: $(S, s_i) \models \varphi_1 \mathbin{\mathsf{S}} \varphi_2 \iff \exists k \le i : (S, s_k) \models \varphi_2 \land \forall k < j \le i : (S, s_j) \models \varphi_1$. Matches `PROOF.md` l. 6 and $\mathsf{P}\alpha := 1 \mathbin{\mathsf{S}} \alpha$ verbatim.
  - Satisfiability in `prelim.tex` is evaluated at an **arbitrary state** $s_k$ (*"there exists a structure $S$ such that $S, s_i \models \varphi$ for some state $s_i$ from $S$"*). Matches `PROOF.md` l. 5 verbatim.
- **Scope check (`CHARTER.md` L15):** Exact `PSPACE`-completeness for ALL `8/8` remaining open $\mathsf{S}$-without-$\mathsf{U}$ cells over $\mathcal{L} = [\{\oplus, 1\}]$, completing `30/30 = 100%` of the $\mathcal{L}$-row of `LMCS 2009` Table 3 alongside Report `#158`. Explicitly disclaims `#158`'s `26` cells, all `26` $\mathcal{L}_0$-row cells, modal affine cases, model-checking, and CTL/CTL*. Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `0812.4848/prelim.tex` and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division — pure `int`/`tuple` + `z3`).
- Command: `.venv/bin/python -B -W error -u targets/bauland-0812.4848-s-pspace/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Lemmas 1–3: exact `L_S` (`49/49` pairs), `Y(b)` (`343/343` triples), `STAMP_S` soundness (`64/64` arbitrary `z` vectors) and completeness (all witness `(R_Y, j)` pairs).
  - Corollary 1 + sentinel/prefix masking: full `Z3` `UNSAT` soundness proof on arbitrary non-step Boolean traces (length `7`), proving `P(STAMP_S(Y(b), z))[k] = 1` forces $0 \le \min_k p_{\mathrm{start}} < \min_k p_{\mathrm{acc}} < \min_k b \le k$ and `br[t] = 0` for all $t \in [t_{\mathrm{start}}, t_{\mathrm{acc}}]$.
  - Stutter-invariant `S`-`AND` gate, `cyc_bad` (incl. `c_r = c_{r-1} = 0` case), and `plat_bad` verified exhaustively across all `(u, v) ∈ {0,1}^2` and all phase stutter lengths `s_0, s_1, s_2, s_3 ∈ {1, 2}` (plus wrong-output negative check).
  - Lemma 5 read-once `XOR` construction verified on 3 distinct $\mathcal{L}$-bases (`{XNOR, 0}`, `{x⊕y⊕z, 0, 1}`, `{x⊕y⊕z⊕1, x⊕y}`).

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/bauland-0812.4848-s-pspace/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`; `[1]–[6]` all PASS incl. `|psi| = 2,036,307` literal formula evaluations and Z3 `L=14` rejecting/looping DTM zero-cheat proofs).

## 4. Tiny Constant Note for Blind Auditor
- **`PROOF.md` l. 55:** `size(L_S(A, B)) = 2 size(A) + 2 size(B) + 5` — counting each `1 S` as 2 symbols (`⊕` × 3 + `1 S` × 2 = 7), the exact constant is `+ 7` (yielding `(C + 4) · 4^l`, still `O(r^2 · max_j size(b_j))`). Zero mathematical impact.
