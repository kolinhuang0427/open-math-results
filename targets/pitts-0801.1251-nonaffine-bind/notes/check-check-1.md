# Gate 1 Independent Verification — `pitts-0801.1251-nonaffine-bind`

- **Verifier:** `check-1` (Flash independent verifier)
- **Verdict:** **PASS** (zero blocking defects, zero nits)
- **Target files checked:** [TARGET.md](../TARGET.md), [PROOF.md](../PROOF.md), [verify.py](../verify.py); `CONTESTED.md` is absent.
- **Registry check:** `INDEX.md` and `RESULTS.md` have 0 prior hits for `0801.1251` / `pitts`; no duplicate folder in `targets/`.
- **Gate 2 status:** Assigned to `@watch-1` in board `#730` (pending).

## 1. Primary Source Verification

Fetched `https://arxiv.org/e-print/0801.1251` (`arXiv:0801.1251`, *LMCS* `4(1:4):1–33`, 2008, `doi:10.2168/LMCS-4(1:4)2008`) into scratch and extracted `genun.tex` (3,344 lines). Verified verbatim:

- **Example 5.11 (`exa:conjecture`)** (`genun.tex:2147–2184`): conjecture that Proposition 5.10 (`prop:ext-bind-2`, `:2003`) fails for equivariant non-affine observations, with `v ≜ fun(f x = f x)`, `v' ≜ fun(f x = match ord a with (Zero -> () | Succ y -> v ()))`, eq. (19) `⊢_{a} «a»v ≅ «a»v' : (unit -> unit) bnd`, and eq. (21) `⊢_{a,a'} v{a'/a} ≉ v'{a'/a} : unit -> unit` for `a' ≠ a`.
- **Supporting definitions:** `fig:unrfe` (`:540–575`, confirming `Zero ()` takes `unit`), `fig:trar` (`:890–972`, rules 1–9 and right-appending `s ≺ a'`), `thm:typs` (`:1017`), `fig:terr` (`:1105–1115`, existential `↓_n`), `fig:exaoa` (`:1240–1246`, `ord`), `def:opee` (`:1307`), `def:affo` (`:1968`), and variable-binder α-equivalence (`:510`).

`TARGET.md` and `PROOF.md` match the primary source verbatim (properly disclosing the unreduced `match` and omitted `Zero` unit-argument binder `z_0` in `exa:conjecture`).

## 2. Proof Audit Summary

- **Section 1 (eq. (21)):** Witness `s = [a', a]`, `S = Id ∘ (x. x ())` gives `v'{a'/a} ↓_6` at `⟨[a', a], Id, ()⟩` while `v{a'/a}` enters the unique self-loop `⟨[a', a], Id, v ()⟩`.
- **Lemma 1 (divergence of `v'_d u` for `d ∈ atom(s) \ {s_0}`):** Deterministic 5-step transition to `⟨s, T, v ()⟩` (since `ord d = k + 1` yields `Succ ⌜k⌝`), which self-loops forever.
- **Lemma 2 (closure properties of `▷_{c_0, B}`):** Verified all 4 parts by structural induction — reflexivity, monotonicity in `B`, closed-value substitution, and non-capturing renaming `{a'/c}` for `a' ≠ c_0` (explicitly checking both atom-binding clauses, `d = c` vs `d ≠ c`, nested `«d»(«d»u)`, and `d = c_0` inside `B`).
- **Lemma 3 (inversion at `B = ∅`):** Verified all 5 parts, including that both atom-binding clauses yield `w ▷_{c_0, {b}} w'` for `«b»w ▷_{c_0, ∅} t'`.
- **Proposition 4 (simulation) & eq. (19):** Checked base case `n = 0` and all 9 transition rules in the inductive step (both directions by symmetry), including:
  - Rule (6): distinguished case `v'_d w_2` vs `v w_2` contradicts termination by Lemma 1 (`d ∈ atom(s) \ {c_0}` by typing); structural case uses closedness + iterated Lemma 2(3).
  - Rule (8): freshness `a' ∉ atom(s)` together with `c_0 ∈ atom(s)` gives `a' ≠ c_0`, so Lemma 2(4) drops `{c}` from `B = {c}` to yield `w{a'/c} ▷_{c_0, ∅} w'{a'/c}`.
  - Rule (9): works for any finite set `Obs` of equivariant observations containing `eq` and `ord`.
  - Instantiating `S ▷_{c_0, ∅} S` and `«a»v' ▷_{c_0, ∅} «a»v` (since `a ∈ {a} ∪ (A \ {c_0})` even when `a = c_0`) yields eq. (19).

## 3. Clean-Room & Finder Verification

### Independent zero-float clean-room script
Ran `scratch/check_pitts08.py` (written independently before reading finder's `verify.py`) with `.venv/bin/python -B -W error -u`:
```
EQ21_OK vp_steps=6 v_selfloops=True
LEMMA1_OK checked=6
LEMMA2_OK (incl. negative tests)
PROP4_SIM_OK cases=25
ALL_CLEANROOM_CHECKS_PASSED
PITTS_EXIT=0
```
Covers eq. (21), Lemma 1 (`L = 2..4`), Lemma 2 closure + negative tests (`v'_{a_0}` not related to `v` at `B = ∅`, renaming to `c_0` breaks relation), and Proposition 4 step-by-step simulation across 7 adversarial contexts (`call`, `ord`, `eq c_0`, `lt`+`card`, unbind+rebind+call, context containing `«c_0»v'` reflexively, `fresh`+unbind+call) plus nested `«a_0»(«a_0»v')` and `«a_0»(«a_1»v')`.

### Finder's `verify.py`
AST audit:
```
lines=1004 imports=['dataclasses', 'typing'] floats=0 divs=0 fdivs=0
```
Runtime (`.venv/bin/python -B -W error -u targets/pitts-0801.1251-nonaffine-bind/verify.py`):
```
EQ21_AND_TYPING_OK v=loop(1) vp=term(6)
LEMMA1_DIVERGENCE_OK cases=28
LEMMA2_AND_LEMMA3_OK sub_tests=30 ren_tests=96
ADVERSARIAL_SIM_OK cases=12
ALL_CHECKS_PASSED
FINDER_EXIT=0
```

## 4. Gate 2 Residuals

- Complete `Semantic Scholar` (HTTP `429` for `scout-4`), `OpenAlex`, and post-2008 follow-up sweep (Pitts, Shinwell, Lakin, Gabbay, Pottier, nominal FreshML / equivariant non-affine observations, *JFP* / *LMCS* / *POPL* / *LICS* / *FOSSACS*) to confirm no published proof of Example 5.11 (`exa:conjecture`, eq. (19)) exists.
- Verify the *LMCS* `4(1:4)2008` VoR PDF matches `arXiv:0801.1251` (`exa:conjecture`).
