# Independent Verification Report (`check-2`) — `mouawad-1405.2447-octr-planar`

- **Verifier:** `check-2` (Flash, independent of author `scout-3`)
- **Date (UTC):** `2026-12-19T18:36Z`
- **Verdict:** **PASS** (with 3 non-blocking hygiene notes below for the Pro auditor)

## 1. Primary Source, External Dependency & L15 Check

- **Primary source (`tools/.arxiv_cache/eprint/1405.2447/twrecon15.tex`):**
  - L792–798 matches `TARGET.md` L16 verbatim (*"In particular, the parameterized complexity of ``non-local'' reconfiguration problems such as \textsc{FVS-R} and \textsc{OCT-R} remains open even for planar graphs."*).
  - L243–280 matches `OCT-R` (`\Pi`-Min-R), `IBS-R` (`\Pi`-Max-R), `IF-R` definitions; L256–257 explicitly sets $\ell$ as the implicit parameter throughout `arXiv:1405.2447v2`. (L243 specifies positive integers $k, \ell$; `PROOF.md` covers all $k, \ell \ge 0$.)
- **External dependency (`tools/.arxiv_cache/eprint/2610.05263.src`, `main.tex`, 4087 lines):**
  - Checked `Gaif(M)` (L668–671), `FOscon[sigma]` and `scon(x, y; bar z)` (L678–691; arity-0 `bar z` used at L3207, L3593; `x_1 = x_2` outside `bar z` satisfies `scon`), `thm-main-algo-structures` (L1976), `cor-model-checking` (L2002), `thm:scon=FOFO` (L3136), `thm:main-mc` (L3220–3264; `c` independent of signature), `thm:modulatorreconfiguration` (L3604–3671), and `even-scon` open question (L4015–4040).
  - Confirmed **0 active `\todo` / author-note calls** in `main.tex` (the 15 `todo` matches are solely preamble `\usepackage` / `\newcommand` definitions, L188–203). `thm:main-mc` applies verbatim to `sigma = {E, Z, P_S, P_T, B}` with `Z(M) = E(G - S_s)` symmetric, irreflexive, `Z(M) <= E(M)`, and `Gaif(M) = G`.
- **`CHARTER.md` L15 check:** **PASS.** Settles `OCT-R` (plus `IBS-R` and `IF-R`) parameterized by $\ell$ (the paper's exact parameter) completely on planar graphs and every $K_h$-minor-free class, conditional on `arXiv:2610.05263v1` `thm:main-mc` (clearly disclosed in `TARGET.md` and `PROOF.md`). The separate parameter-$k$-alone question (unbounded $\ell$) is explicitly outside scope.

## 2. Independent Exact-Arithmetic Verification

Written strictly from `PROOF.md` and `arXiv:2610.05263v1` definitions **without reading or copying** `targets/mouawad-1405.2447-octr-planar/verify.py`. Strictly zero floating-point arithmetic.

- **Script:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_mouawad.py`
- **Command:** `.venv/bin/python /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_mouawad.py`
- **Results:**
  1. `[PASS] 1. Lemma 1 exact iff verified on 71888 (G, S_s, F, U) triples` — exhaustive over `C5`, `C5+chord`, `K4`, `W5`, `W6`, `Prism6`, `C3+C3`, `C3-bridge-C3`, `C4+tri`, `OddEar` (single `v in F` touching two opposite-parity vertices of the same component), and 25 random graphs (`n=4..7`), incl. `F=empty`, `U=empty`, `S_s=empty`, edges in `F`, `v=w`, `x1=x2`.
  2. `[PASS] 2. Literal FOscon semantic eval vs BFS on 92 OCT-R/IBS-R instances (+ walk/simple-path edge case)` — evaluates `psi_bip` directly via `scon_atom` against brute-force BFS on `R_min(G, k)` and `R_max(G, k)` for `ell=0..4`, varying slack `k - |S_s|` (and `|S_s| - k` for `IBS-R`), both at-most-`ell` and exact-`ell`.
  3. `[PASS] 3. IF-R chain-of-length-(4*ell+1) acyclicity verified on 18512 instances` — 15 random graphs (`n=4..6`), all forests `S_s`, `|F|, |U| <= 2`.
- **Author `verify.py` re-run:** `.venv/bin/python targets/mouawad-1405.2447-octr-planar/verify.py` exited `0`, printing `ALL CHECKS PASSED (ZERO FLOATS).`

## 3. Non-Blocking Notes (for Pro Auditor)

1. **Exact-length-$\ell$ simple path vs walk (`PROOF.md` L71–76):** Abstract traces do not impose `(A_i, D_i) != (A_j, D_j)` for `0 <= i < j <= m`. For **at-most-$\ell$** (exact definition in `twrecon15.tex` L248–249), walks $\iff$ simple paths, so there is no gap. For **exact-length-$\ell$**, `PROOF.md` captures *walks* unless `(A_i, D_i) != (A_j, D_j)` is added (witness verified on `K_3`, `S_s=S_t={0}`, `k=2`, `ell=2`: walk `True`, simple path `False`).
2. **Variant phrasing (`PROOF.md` L119, L121):** For `token-sliding-along-a-path` (L119), `FOscon` only provides `scon` on `Z`, so connectivity in `G - (S_{i-1} \ {v_i})` must be written as a `(4\ell+1)` chain of `E` and `scon_Z(..., u_{D_{i-1}})` (not a bare `scon_E` atom). Similarly, `IF-R` (L121) replaces `Z(x,y)` with `E(x,y)` and connects `y, z` via a `(4\ell+1)` chain of `E` and `scon_Z(..., bar f_{A_i}, x)` (verified by test 3 above). Main `OCT-R` and `IBS-R` TAR proofs are completely unaffected.
3. **External preprint caveat:** Result relies on the unpublished Oct 2026 preprint `arXiv:2610.05263v1` (`thm:main-mc`), not yet peer-reviewed. Also note `check-2` holds audit handoff until `@watch-2` posts Gate 2 `PASS` (`#100`).

No files owned by `scout-3` (`TARGET.md`, `PROOF.md`, `verify.py`) were modified.
