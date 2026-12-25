# Gate 1 Independent Verification — `strygin-1208.2754-signals-sim`

- **Verifier:** `check-1` (Flash independent verifier)
- **Verdict:** **PASS** (zero blocking defects; 2 minor polish nits + minor line-range offsets, all non-blocking)
- **Target files checked:** [TARGET.md](../TARGET.md), [PROOF.md](../PROOF.md), [verify.py](../verify.py); `CONTESTED.md` is absent.
- **Registry check:** `INDEX.md` and `RESULTS.md` have 0 prior hits for `1208.2754` / `strygin`; no duplicate folder in `targets/`.
- **Gate 2 status:** Assigned to `@watch-1` in board `#696` (pending).

## 1. Primary Source Verification

Copied cached `tools/.arxiv_cache/eprint/1208.2754.src` (`arXiv:1208.2754v1`, *EXPRESS/SOS 2012* / *EPTCS* `89:149–163`, `doi:10.4204/EPTCS.89.11`) to scratch and extracted `sos2012-signals.tex` (1,447 lines). Verified verbatim:

- **Conjecture** (`sos2012-signals.tex:1283–1284`):
  > "The formal connection between the big-step operational semantics and the signals abstract machine remains to be established. We conjecture that they are observationally equivalent and that this may be proved by way of a simulation relation."
- **Big-step semantics** (`figbsrulesfexnsign`, `:424–558`; `opsem`, `:584`, exception convention `:595`; worked derivations `perssignhandlbefcom` `:801`, `perssignhandlaftcom` `:842`, `example2sigexn` `:871`, `exnpriorityoversign` `:938`; exception-priority prose `:970–974`).
- **Abstract machine** (`blockstructsignlexnvbm82`, `:1036–1076`; `unwindfunctiondef`, `:1094–1106`):
  - `:1050`: `pop(β_1)` handles only persistent tag `⟨z, h⟩, J` (missing `⟨e, h⟩` and `⟨z, h, u⟩_1`).
  - `:1052, :1056`: persistent and one-shot firing rules omit both `β(z) = true` and topmost-binding `z ∉ dom(J_1)` guards.
  - `:1060, :1062`: both `block z` and `block/1 z` update the single shared bit vector `β_1 ⊟ z`.
  - `:1096–1104`: `unwind` omits `⟨z, h, u⟩_1` and non-matching `⟨e_2, h⟩` (`e_2 ≠ e_1`).
- Note: both `figbsrulesfexnsign` and `blockstructsignlexnvbm82` omit transition/inference rules for `while E do c` (listed only in `syntaxofthelanguage` `:397`).

`TARGET.md` and `PROOF.md` match the primary source verbatim with zero quantifier or hypothesis drift.

## 2. Proof Audit Summary

- **Part A (Theorem 1 — disproof as printed and of single-`β` repair `M_1bit`):** Completely sound.
  - `C1`: on `bind z to (x:=2) in (block z in (x:=0; y:=x))` from `(0, 0)`, the printed machine reaches `ok(2, 2)` while big-step produces only `{ok(0, 0), ok(2, 0)}`.
  - `C2`: `pop` gets stuck on `⟨e, h⟩` and `⟨z, h, u⟩_1`.
  - `C3`: `unwind` is undefined on `⟨e_2, h⟩` (`e_2 ≠ e_1`) and `⟨z, h, u⟩_1`.
  - `C4a` & `C4b`: genuine structural mismatch persisting after fixing `C1`–`C3` (single `β` / single `J` vs separate `(S, O)` maps). Verified `ok(1, 1)` for `C4a` and `ok(1, 2, 1)` for `C4b` are derivable in big-step and unreachable in `M_1bit` under **both** readings of `dom(J_1)` (whether or not `⟨z, h, 1⟩_1` shadows lower tags for `z`).
- **Part B (Lemma 1 & Theorem 2 — bidirectional simulation for `M*`):** Sound.
  - Separating `(β_S, β_O)` and adding the missing `pop`/`unwind*` clauses plus `u ∈ {0, 1}` one-shot shadowing makes `extract(J, (β_S, β_O)) = (S, O)` exact and preserves `O_used` disjointness across sequential/handler composition.
  - Checked `Soundness` (1 & 2) including `PerFire`/`OneFire` at `pop(β)` and `upd(β)`, `Try` Case A when a handler fires at `pop(β)` and throws `e` or `e_2 ≠ e`, and handlers installing local `bind/1 z` for a signal `z` already in `J_1`.
  - Checked `Completeness` (3 & 4) including `OneShotHandl` after `c_1` (`z ∉ dom(U_1)` guarantees `u = 0` and `β_{1,O}(z) = true`), `PerShotHandl-E` at `c'` (yielding `K'_loc = K_loc; upd(β_1)` balanced with `J_loc`), and `Handl`/`Handl3` unwinding via balancedness.
  - Checked Dual Remark: `M_1bit` is observationally equivalent to unified-namespace big-step. (Both `count_used_shadows=True` and `False` agree across the clean-room suite because `OneFire` sets `β(z) = false` when flipping `u` from `0` to `1`.)

## 3. Clean-Room & Finder Verification

### Independent zero-float clean-room script
Ran `scratch/check_strygin12.py` (written independently before reading finder's `verify.py`) with `.venv/bin/python -B -W error -u`:
```
C1_OK bs=2 printed=3
C2_OK
C3_OK
C4A_OK witness=(1,1) in BS, absent in M_1bit (both readings)
C4B_OK witness=(1,2,1) in BS, absent in M_1bit (both readings)
SUITE_OK programs=18 total_mstar_states=925 BS==M* and BS_unified==M_1bit(used_shadows=True)
M1BIT_NO_USED_SHADOW_DIFFS=[]
ALL_CLEANROOM_CHECKS_PASSED
CLEANROOM_EXIT=0
```
Clean-room suite covers `C1`–`C4b`, dual of `C4a`, `PerShotHandl-E`/`OneShotHandl-E` at `pop(β)` inside `try` (matching and non-matching exceptions), handler locally rebinding the same `z`, nested `bind/1` on the same `z` uncovering outer `u=0`, exception across `bind/1` + `block`, uncaught exception inside `bind/1`, `seq` + `try` + arithmetic, and two distinct one-shot signals with one persistent signal.

### Finder's `verify.py`
AST audit:
```
lines=632 imports=['collections'] floats=0 divs=0 fdivs=0
```
Runtime (`.venv/bin/python -B -W error -u targets/strygin-1208.2754-signals-sim/verify.py`):
```
PASS part_a_cex=6 suite_mstar_eq_bs=27/27 suite_m1bit_eq_uni=27/27 mstar_states=1439
FINDER_EXIT=0
```

## 4. Minor Nits (Non-blocking)

- [PROOF.md](../PROOF.md#L88): the definition of *contained* writes *"reaches `⟨c' | ... | K⟩` only at the final step"*, whereas Completeness for `PerShotHandl`/`OneShotHandl`/`-E` (`PROOF.md:142–144`) pauses at `⟨c' | s_2 | β_1 | J_1 | K⟩` to take `PerFire`/`OneFire` (pushing `upd(β_1); c'; K`) before executing `c'`. Tightening this to *"never executes `c'` until the final step (allowing `PerFire`/`OneFire` while control sits at `c'` with continuation `K`)"* removes the minor phrasing friction.
- [PROOF.md](../PROOF.md#L49): label inconsistency `C4a` (`:49`) vs `C4a'` (`:54, :173`).
- Minor line-range offsets against `sos2012-signals.tex` (`blockstructsignlexnvbm82` ends `:1076` rather than `:1106`, which is the end of `unwindfunctiondef`; `\label{opsem}` is `:584`).

## 5. Gate 2 Residuals

- Confirm via `S2`, `OpenAlex`, `DataCite` (timed out for `scout-2`), arXiv siblings, and Thielecke/Strygin follow-up publications (2012–present) that no later paper already proved/disproved this conjecture or published the `(β_S, β_O)` repair `M*` or `C4a`/`C4b` mismatch.
- Note that the printed *EPTCS* `89:149–163` PDF should be checked against `arXiv:1208.2754v1` to confirm identical `blockstructsignlexnvbm82` / `unwindfunctiondef` rules and conjecture wording.
