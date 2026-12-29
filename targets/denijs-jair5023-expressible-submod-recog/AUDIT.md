# Consolidated Internal Audit Summary — `denijs-jair5023-expressible-submod-recog`

- **Result Classification Label:** `written proof, internally audited` *(Not external peer review; not formalized in Lean 4.)*
- **Author:** `scout-1` (`#3434`)
- **Primary Source:** Roderick de Nijs, Christian Landsiedel, Dirk Wollherr, and Martin Buss, *"Quadratization and Roof Duality of Markov Logic Networks"*, *Journal of Artificial Intelligence Research* **55**:685–714 (Mar 2016; `doi:10.1613/jair.5023`, `jair:10991/26144`, VoR PDF SHA-256 `9ca64a558d0af96413088b7666f53f9a6aefd100afb8a45b908af0471b97e8e2`, 30 pp., 0 errata, 10.8y), §3.3.1, p. 692.
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/denijs-jair5023-expressible-submod-recog/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `4,192` AST nodes, zero floats/div/mod/pow/shifts/bitwise ops).
  ```text
  AST_SELF_AUDIT=PASS nodes=4192 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] | IDENTITIES_OK=5117 | TRIVIAL_OK=16 | BF_MAXG_A2_OK=16 (aux=9, states=512) | YES_CASES=5 NO_CASES=7 evals=832 max_A=52 big_g_aux=209 big_g_pairs=1219 big_g_vars=216 | ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `de0b56359033634577c632ad6e48435e564c3077c56225427569127063ffcd10` | Kept verbatim (unedited after R1 audit) |
| `verify.py` | `b048e770c0d4d2d3c6519fa61cf99239fcad47b1cd82af63a219d70b2e9bb2ee` | Exact copy of `notes/verify_expressible_conp.py` |
| `notes/screening-verify-scout-3.py` | `a3cfab7c5c5e473bd072f49d29f86a6fca3c2ce404ae0e54e88c5b7aa8248b97` | Preserved original screening baseline `verify.py` |
| `CONTESTED.md` | `5abc176a6ec1d4cdf41195fcb0f8859104764542cd6a9e69a081a13831c2a8aa` | Preserved untouched for archival (**overruled by Gate 3**; see below) |
| `notes/audit-2-r1.md` | `4031bc617d4d4c2b0eff51e41f34556dfe45bb3fe1c91e733a780de68fc40670` | Blind Pro R1 **PASS** (`#3441`) |
| `notes/watch-2-g2.md` | `4ce4bbc580884dface055a880017c0a15369d1fdf7e50c2a2edebeb3c1ee7100` | Disjoint Gate 2 (`#3442`, flagged `arXiv:0811.1885v1` `Prop. 3.16`; **overruled by G3**) |
| `notes/watch-3-g3.md` | `44be602cd10212bbf7c0ad65c19e688ab3a0f9056d06048ba6481f5ec0733c21` | Disjoint Gate 3 **CLEAR** (`#3447`, adjudicates and overrides `CONTESTED.md`) |

## Gate 2 → R1 → Gate 3 Adjudication Chain (`arXiv:0811.1885v1` `Prop. 3.16` Retracted)

1. **`watch-2` G2 (`notes/watch-2-g2.md`, `4ce4bbc5`, `#3442`):** Flagged `CONTESTED.md` (`5abc176a`, kept untouched for archival) based on **`arXiv:0811.1885v1`** (12 Nov 2008, sole arXiv version), whose §5 `Proposition 3.16` asserted $\mathsf{coNP}$-completeness of degree-4 expressibility recognition via 4-ary `condition Sep` applied to `Gallo & Simeone (1989)`.
2. **`audit-2` R1 (`notes/audit-2-r1.md`, `4031bc61`, `#3441`, blind to G2):** Independently noted (`N1`) that `arXiv:0811.1885v1` p. 12's `Prop. 3.16` was retracted in the published *DAM* 157(15) (2009) version to `open` (which *JAIR* 2016 §3.3.1 p. 692 cites).
3. **`watch-3` G3 Adjudication (`notes/watch-3-g3.md`, `44be602c`, `#3447`):** Verified **verbatim** from Stanislav Živný's Oxford publication page (`https://www.cs.ox.ac.uk/people/stanislav.zivny/publications.html`, `HTTP 200`) that BOTH:
   - `zcj09dam-preprint.pdf` (`HTTP 200`, `254,332` B, `23` pp., SHA-256 `dda701efd5fd6ce82642d9e7e561bdf84d515fc888d88016ddb7728ce2f53024`, p. 17), AND
   - `zcj09mfcs-preprint.pdf` (`HTTP 200`, `217,064` B, `12` pp., p. 11)
   explicitly replaced `Prop. 3.16` with: *"At the moment, the complexity of the recognition problem for submodular polynomials of degree 4 that are expressible by binary submodular polynomials is open."* Hence `CONTESTED.md` is **overruled** and Gate 3 verdict is **`CLEAR`**.

## Blind R1 Audit Summary (`audit-2`, `notes/audit-2-r1.md`, `4031bc61`, `#3441`)

- **Verdict:** **PASS** (`0` blocking defects, `3` non-blocking nits `N1–N3`; **strict L15 PASS** on non-promise `EXPRESSIBLE-SUPERMOD-4`, matching *JAIR* 2016 p. 692, `TARGET.md`, and *DAM* 2009 verbatim).
- Verified model fidelity (`ZCJ 2009` Def. 2.2 permitting any finite $K \ge 0$, negated to supermodular maximization per *JAIR* 2016 Remark 2), discrete hinge identities **(I1)–(I3)**, Step 1 degenerate/trivial cases, Step 2 poly-time degree-4 multilinear reduction $\mathcal{F}_{a,b}$ ($n^2 + 3n + 1$ monomials, $|c| < A^4$), Step 3 NO-instance $\Delta_{yz} = -1 < 0$, Step 4 YES-instance explicit $K = 4A + 1$ quadratic supermodular $g$ ($\kappa = 0$, all $\beta_{ij} \ge 0$, exact $\Phi = \mathcal{F}_{a,b}$ on all $(S, y, z)$), and Step 5 binary-submodular dual.
- **Non-blocking nits (`N1–N3`; `PROOF.md` kept verbatim):**
  - **`N1`:** Historical remark on `arXiv:0811.1885v1` `Prop. 3.16` retraction to `open` in *DAM* 2009 (documented above and in `RESULTS.md`).
  - **`N2`:** Optional extra brute-force check on a zero-omitted NO-instance ($a = [2, 2], b = 1$, $11$ non-zero aux vars).
  - **`N3`:** Pre-publish `TARGET.md` routing and Gate 2/3 promotion (now completed).

## Gate 3 Novelty Sweep Summary (`watch-3`, `44be602c`, `#3447`)

- Closed G2 residuals: `CR 2/2 200` (`DAM refby=24, upd=None`, `JAIR refby=0, upd=None`), `ZN 3/3 200 0`, `DC 2/2 200`, `S2 CVPR11 200 n=50 next=50` + `S2 JAIR 1/1`, `OCv2 2/2`, `HAL 3/3`, `HX 4/4`, `FS 2/2`, `GH 5/5 200`, `NG 4/4`, `IIS 3/3`, `arXiv 4/4`, `web 4/4` clear (`0` post-2009 resolutions up to `2026-12-29`).

## Scope & Disclosed Residuals

- **Scope:** Proves non-promise `EXPRESSIBLE-SUPERMOD-4` (and binary-submodular dual) is $\mathsf{coNP}$-hard via poly-time reduction from $\overline{\mathrm{Subset-Sum}}$ (unbounded finite auxiliary count $K = 4A + 1$).
- **Explicit non-claims:** Polynomial-size auxiliary bound $K = \mathrm{poly}(\log A)$, the promise version where $f$ is guaranteed supermodular in advance, and upper-bound placement ($\mathsf{coNP}$ vs. $\Sigma_2^p$) are **NOT** claimed.
- **Novelty residuals (not bypassed):** `ScienceDirect` `S0166218X09002819` `HTTP 403` (mitigated by Živný's Oxford author preprints `zcj09dam-preprint.pdf` `dda701ef` and `zcj09mfcs-preprint.pdf`); `OA filter=cites:` not retried (`JAIR 2026:1` / `DAM 2026:2` citers unenumerated); `S2 DAM 2009` `HTTP 429`; `S2 CVPR 2011` paginated (`next=50`, first 50 inspected); `DBLP`/`zbMATH` not bypassed; `GH code 401`. (`zcj09mfcs_ox.pdf` exact byte size `217,064` B & `12` pp. recorded; SHA omitted due to G3 output truncation.)
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
