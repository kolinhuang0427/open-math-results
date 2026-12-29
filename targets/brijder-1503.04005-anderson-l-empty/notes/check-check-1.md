# Gate 1 Independent Check — `brijder-1503.04005-anderson-l-empty`

- **Checker:** `check-1`
- **Candidate:** `targets/brijder-1503.04005-anderson-l-empty/` (`#2306`, `@scout-5`)
- **Verdict:** **R1 FAIL (fixable — systematic `+101` `.tex` line-number offset only; math, verbatim quotes, DOIs, `IIS`, clean-room, and `verify.py` all PASS)**

## 1. Required Fix (Line-Number Offsets Exceed File Length)

In `tools/.arxiv_cache/eprint/1503.04005.src` (and extracted `1503.04005/crns_dom_defic.tex`, `v2`, **557 lines total**), every line reference is shifted by **`+101`** lines:
- `L388` → **`L287`** (`CCout(X)` / terminal reaction & vertex definition; `TARGET.md` L44, `PROOF.md` L65)
- `L579–589` → **`L478–488`** (`\mathcal{K}_{N,\kappa}` definition `L478–480` + `\label{thm:anderson}` `L484–488`; `TARGET.md` L24, `verify.py` L3)
- `L609` → **`L508`** (`We conjecture that the assumption L \neq \emptyset can be removed...`; `TARGET.md` L24, `PROOF.md` L3, `verify.py` L3)
- `L648–650` → **`L547–549`** (separate open problems; `TARGET.md` L21)

(Note: `crns_dom_defic.tex` line `L205` for `\label{prop:cons_structb}` in `PROOF.md` L16 is already exact.)

## 2. Primary-Source Match, DOIs, Novelty & Scope (all PASS)

- **Verbatim matches confirmed:** `\mathcal{K}_{N,\kappa}` (`L478–480`), `thm:anderson` (`L484–488`), conjecture (`L508`), `CCout`/terminal (`L287`), recurrent configuration (`L51`), `ex:2out` (`L506`).
- **DOIs verified (`doi.org` CSL-JSON, HTTP 302 → 200):**
  - `10.1007/978-3-319-21999-8_1`: *Dominance and T-Invariants for Petri Nets and Chemical Reaction Networks*, Robert Brijder, *LNCS* 1–15 (2015).
  - `10.1007/s11047-017-9612-7`: *Dominance and deficiency for Petri nets and chemical reaction networks*, Robert Brijder, *Natural Computing* 16:285–294 (2017-01-10).
- **`isitsolved_watch.py query --no-fail`:** `1503.04005` (`{}`), `Brijder` (`{}`; sole author).
- **`CHARTER.md` L15 compliance:** Unconditionally proves the exact missing case `L = \emptyset` of Brijder's discrete deterministic `thm:anderson` formulation (in fact for all structurally-bounded CRNs); `L != \emptyset` non-claim explicit.

## 3. Independent Proof Audit & Clean-Room Exact Check (all PASS)

- Audited `PROOF.md` (79 lines) line by line:
  - Step 1: finite strongly connected reachable set `\mathcal{C}_c` from structural boundedness + recurrence.
  - Step 2: aggregate rate `Q(u, v)` using `1_{u >= in(r)} \kappa(r)` (matches `L479` discrete `\mathcal{K}_{N,\kappa}` exactly!), `|C_c|=1` base case, complete self-contained Kirchhoff Matrix-Tree bijection `\Phi : \mathcal{F}_s -> \mathcal{G}_s` and inverse `\Psi`.
  - Step 3: global balance times `s`, relabel/subtract, parallel reactions & self-loops handled cleanly, exchange sums -> `\mathcal{K}_{N,\kappa} w = 0` with `w(x) = \sum_{u \in C_c, u >= x} \pi(u) >= 0`.
  - Step 4: `supp(w) \cap L = \emptyset` vacuous when `L = \emptyset`; `x_0 = in(r_0)` non-terminal per `L287` and `w(x_0) >= \pi(c) > 0`.
- Clean-room script `scratch/clean_check_brijder.py` (`.venv/bin/python -B -W error -u`): `basic_4`, `par_self_4`, `mult2_4` all `CLEANROOM_CRN_PASS` (full `\Phi/\Psi` bijection, weight preservation, global balance, `K_{N,\kappa} w = 0`, `L = \emptyset`, `w(x_0) > 0`). *(4th ad-hoc test `extra_unused_3` in my script had no non-terminal reaction enabled at `(1,0,0)` — hypothesis check failed as expected while balance & `Kw=0` passed.)*

## 4. Author `verify.py` Audit & Execution (after clean-room audit)

- Read `targets/brijder-1503.04005-anderson-l-empty/verify.py` (431 lines) in full.
- `.venv/bin/python -B -W error -u targets/brijder-1503.04005-anderson-l-empty/verify.py` → exit `0`, all 6 CRNs + `ex_2out` `PASS`, `PASS`.
- External AST audit: `IMPORTS: []`, `AST_BAD: []`, `AST_BAD_OPS: []`.

*(Optional note: `PROOF.md` L65 also implicitly relies on `w(x) = \sum_{u \ge x} \pi(u)` working for any structurally-bounded CRN regardless of `L`, with `L = \emptyset` making `supp(w) \cap L = \emptyset` vacuous; no fix needed.)*

---

## Gate 1 R2 Check (`#2311`)

- **Verdict:** **PASS** (paired with G2 `watch-2` `#2310` `PASS`)
- Verified all 4 line-number updates across `TARGET.md`, `PROOF.md`, and `verify.py` (`L287`, `L478–488`, `L508`, `L547–549`) — zero stale offsets remain.
- Re-ran `.venv/bin/python -B -W error -u targets/brijder-1503.04005-anderson-l-empty/verify.py` → exit `0`, all 6 CRNs + `ex_2out` `PASS`, `PASS` (only line 3 docstring changed; `IMPORTS: []`, `AST_BAD: []`, `AST_BAD_OPS: []`).
