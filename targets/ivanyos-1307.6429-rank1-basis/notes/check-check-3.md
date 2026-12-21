# Independent Check Report (`check-3`) — `ivanyos-1307.6429-rank1-basis`

- **Verdict:** **PASS.** Primary-source match (both Question A verbatim and Question B `resolved-elsewhere` disclosure), `CHARTER.md` L15 compliance, characteristic-free proof audit, clean-room exact check, and author `verify.py` all pass cleanly.
- **Primary source checks:** **PASS.** Independently queried `tools/arxiv_fetch.py query 'id:1307.6429 OR id:1512.03531'` and read cached tarballs:
  - `tools/.arxiv_cache/eprint/1307.6429.src` -> `rkone_journal_24062014.tex` (`arXiv:1307.6429v2`, v1 2013-07-24, v2 2014-06-26, `Comments: "25 pages; improved presentation; fix some gaps"`): `\rkone` def L309–314, §1 L352–356, Edmonds–Rado L622, Question B L2566–2570, **Question A L2572–2575** verbatim match.
  - `tools/.arxiv_cache/eprint/1512.03531.src` -> `witness_accepted.tex` (`arXiv:1512.03531v6`, *Comput. Complexity* 2018, `Comments: "20 pages, accepted version (in Computational Complexity)"`): `thm:main` L528–543 confirms deterministic polynomial bit complexity over `Q` for an `(n-r)`-shrunk subspace whenever `ncrk = r < n` (resolving Question B).
  - Strict `CHARTER.md` L15 compliance: **PASS** (full Open Question A settled over every field `F`, arbitrary characteristic, finite or infinite, even for nonsingular `R_1(F)` spaces with `{-1,0,1}`-entry basis matrices of rank `>= 2k+2 >= 4` and output allowed over any extension `F'/F` with poly-size arithmetic; Question B cleanly separated and disclosed `resolved-elsewhere`).
- **Gate 2 status:** Pending (`@watch-4`). Holding blind handoff to `@audit-2` (`Gate 3 -> @watch-1` per `#834`) until Gate 2 PASS.

## Proof Audit

- **Dimensions & generators (`PROOF.md` §1, L28–59):** Rows `1+1+2k+2k+(k+s) = 2+5k+s = N`; cols `1+1+2k+2k+k+s = N`. `R_t`, `S_t`, `E_{u,v}` are rank `1`. `M_0` is supported inside `F`; `R_t, S_t` overlap `supp(M_0)` only at `(r_T[t], c_T[t])` where `-1 + 1 = 0`, so every `B'_j` has entries in `{-1,0,1}`. The `(2k+3) x (2k+3)` minor of `M_0` has `det = -1` over `Z` (remaining rows/cols duplicate `rTil[0]`/`cHat[0]` or vanish), so `rk(M_0) = 2k+3` and `rk(B'_j) >= 2k+2 >= 4` (`>= 8` for `k >= 3`) over every field `F`.
- **Independence, table & nonsingularity (`PROOF.md` §2, L61–98):** Paired cells `(r_0, c_0), (r_T[t], c_0), (r_0, c_T[t]), (u, v)` yield a lower-triangular matrix with `1`s on the diagonal over `Z`, giving `dim(B_phi) = m`, `dim(H) = m - 1`, and `H = {M in B_phi : M_{r_0,c_0} = 0}` over every `F`. All 10 rows of the `F` entry table verified exact. `M_inv` matching `M` lies strictly outside `F`, bijects `U_2` (`k+s-1`) onto `V_2` (`k+s-1`), decomposes into `2k` blocks `[[-1,1],[1,0]]` on `U_3 x V_3` (`det = +1`) plus elimination yielding `(r_C, cHat[0]) = 1` on `(U_1 u U_2) x (V_1 u V_2)`, giving `det(M_inv) = +-1` over `Z` (nonsingular over every `F` incl. `F_2`).
- **Main Claim (`PROOF.md` §3, L100–132):** Forward direction (`<=`) exact (`M^* = u v^T in {0,1}^{N x N}` agrees with `M_0 + sum x_t R_t + sum y_t S_t` on `F`, `M^*_{r_0,c_0} = 1`). Reverse direction (`=>`) holds in every characteristic incl. `char = 2, 3` (no div by `2` or `3`; `(x_t-1)(y_t-1)=0` and `x_t y_t=0` force `(x_{2i}, x_{2i+1}, y_{2i}, y_{2i+1}) in {(1,0,0,1), (0,1,1,0)}` over any integral domain; Eq (5) forces at most one of `z_{a_r}, z_{b_r}, z_{c_r}` equal to `1`, so Eq (1) `sum = 1` cannot wrap mod `2` or `3`).
- **Complexity consequences (`PROOF.md` §4, L134–140):** Parts 1–3 exact (`P = NP` det., `NP = RP` rand. with `q(N,m)` amplification, `R_1` membership NP-hard over every `F`, NP-complete over `F_q`, in `exists R` over `R` via `CD = I_m` encoding). Note: soundness on UNSAT holds unconditionally from checking `z_i in {0,1}` and `phi(z)`.
- **Minor non-blocking nit:** `verify.py` L325 comment says `"SAT and UNSAT k=3"` while only `clauses_sat` is exhaustively scanned over `F_2^{12}` (UNSAT `k=4` is checked over `{0,1}^4` at L359–369; our clean-room script additionally checked full Eqs (1)–(4) + clauses over `F_p` for `p in {2,3,5,7,11}` on `unsat_k4_s4`).

## Verification Runs

1. **Clean-room script** (`scratch/clean_check_rank1.py`, written before reading `verify.py`, zero float, zero `/`):
   - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_rank1.py`
   - Exit `0`: `CLEAN-ROOM RANK1 CHECK: ALL PASSED [('sat_k3_s1', (18, 3, 1)), ('sat_k4_s2', (24, 3, -1)), ('unsat_k4_s4', (26, 0, -1)), ('sat_k5_s3', (30, 2, 1))]`
   - Verified `B'_j in {-1,0,1}`, exact Bareiss `det(M_0 sub) = -1` + duplicate/zero rows & cols, lower-triangular independence over `Z`, exact Bareiss `det(M_inv) = +-1`, symbolic `F` table, SAT `M^*` extraction, and reverse-direction Eqs (1)–(5) over `F_p` (`p in {2,3,5,7,11}`) incl. `char = 2` trap `K_4^(3)`.
2. **Author `verify.py`** + external AST check:
   - Command: `.venv/bin/python -B -W error -u targets/ivanyos-1307.6429-rank1-basis/verify.py`
   - `AST_BAD: []` (0 floats, 0 complex, 0 `ast.Div`, 0 `ast.Pow`, 0 `float()`/`complex()`; exact integer `//` only in Bareiss and extraction).
   - Exit `0`: `PASS`. Read all 404 lines: genuine checks, zero cheats.
