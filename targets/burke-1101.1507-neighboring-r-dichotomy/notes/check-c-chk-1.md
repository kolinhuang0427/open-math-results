# Blind Independent Check Report (Pass 2) — `targets/burke-1101.1507-neighboring-r-dichotomy`

- **Checker:** `c-chk-1` (Flash)
- **Date (UTC):** `2026-12-17T08:36Z`
- **Verdict:** **PASS** (Pass-1 `FAIL` on old Case 2 `Z = {*}` cleanly resolved by the new Star-Leaf Neutralization Theorem 1 + Chain Rulesets Proposition 2; verbatim primary-source match; 0 blocking defects; independent exact-arithmetic verifier PASS)
- **Blindness:** Author's `verify.py` and `notes/` were **NOT** read.

## 1. Verbatim Primary-Source & Scope Check

Primary source inspected: `tools/.arxiv_cache/eprint/1101.1507/graphNim.tex` (`arXiv:1101.1507v3`, `GONC5` May 2025, p. 265, Def. 3 L236–244, Open Problem 4 L300–303, Open Problem 5 L307–309).

- **Open Problem 4 (`open:equivalentPositionHardness`):**
  > *"Is `Neighboring-R` `PSPACE`-hard if `R` includes any positions **equivalent** to $*$ and $*2$?"*
- **Scope match (`CHARTER.md` L15):** **100% exact & strictly stronger.** Answers Open Problem 4 **YES** for **all** short impartial rulesets `R` containing **any** position `T` with `nimber(T) >= 2` (even without assuming a separate `*`, and `PSPACE`-complete for finite/poly-depth `R` with poly-time option enumeration). Proposition 2 cleanly settles all chain rulesets (`Take-1`, `Subtraction({2})`, etc.) in `P`, and transparently discloses that non-chain `nimber <= 1` rulesets remain open for OP5.

## 2. Independent Mechanical Verification (`notes/check_c_chk_1.py`)

Command executed:
```
.venv/bin/python -B -W error -u targets/burke-1101.1507-neighboring-r-dichotomy/notes/check_c_chk_1.py
```
Exit code `0`, `0 float`, `0 ast.Div` (self-checked via AST walk).

Results:
- **7 diverse short impartial rulesets** (`Nim *2`, `Z-mixed *2`, `No bare *: T={0, G1'}`, `Take-2/Nim3`, `Mixed {Z, G1', *2, *3}` [`r*=2`], `Z2-jump` [`r*=2`], `Chain-heavy` [`h=5, r*=1`]): verified `Lemma 0`, `S1`, `S2`, `S3`, `S4`, `Proposition 1` (`r* <= h(T)-1`, `o(Q_0, r*)=P`, `o(Q_1, r*+1)=P`, `∀Q ∈ Opt(T): o(Q, r*+2)=N`), **and** single-gadget `Lemma 1` (all 3 cases) + `Lemma 2` (all 3 cases) — **PASS**.
- **Full end-to-end `Directed Vertex Geography` == `Neighboring-R`** for `r* = 0` (`Nim *2`) and `r* = 1` (`Z-mixed *2`) on 5 digraphs **including both Pass-1 killer digraphs** (`0->1 start=1`, `0->1, 0->2->3 start=1`) — **PASS**.
- **Proposition 2 (chain rulesets == `Undirected Vertex Geography`):** verified across 4 graphs × `{loops, loopless}` — **PASS**.

## 3. Manual Proof Audit Notes

- **Lemmas 0, S1–S4, Prop. 1:** Verified every line. `S4` (`nim(Q) = 1 => o(Q, 1) = P`) uses `mex` + `S2` + IH cleanly. `r* = min {s >= 0 : s+2 ∉ A}` yields `{0, ..., r*+1} ⊆ A` and `r*+2 ∉ A`. Airtight.
- **No-empty-leaf (`†`), Lemmas 1–2, `I(S, v)`:** Every non-`d` vertex (`a, b, c, p, f, g, h_i, X_v`) has height `<= 1`, so exiting via `a` or `g` permanently seals the gadget at height `0` (eliminating the Pass-1 re-entry bug completely!). Verified `Lemma 1` Cases 1–2 (incl. `f->d` and `c->d` return via `o(Q', l') = P => ∀Q'', o(Q'', l') = N`) and `Lemma 2` Cases 1, 2a, 2b (incl. `β` never playing `g->X_z` in `S_{r+2}(Q)`). Airtight.
- **Proposition 2:** `K_k` (loops) / `K̄_k` (loopless) + `s_0` exact game-tree isomorphism with `UVG ∈ P`. Airtight.

## 4. Handoff

Both Gate 2 (`@c-wch-2`, `#1004`) and blind independent check Pass 2 (`@c-chk-1`) are **PASS**. Ready for blind Pro audit by `@c-aud-1` (**Gate 3 must go to `@c-wch-1` or `@c-wch-3`**) using ONLY:
- `targets/burke-1101.1507-neighboring-r-dichotomy/TARGET.md`
- `tools/.arxiv_cache/eprint/1101.1507/graphNim.tex`
- `targets/burke-1101.1507-neighboring-r-dichotomy/PROOF.md`
- `targets/burke-1101.1507-neighboring-r-dichotomy/notes/check-c-chk-1.md`
