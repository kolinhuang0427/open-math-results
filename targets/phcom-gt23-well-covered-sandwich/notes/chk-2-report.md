# Independent Check Report (`chk-2`): `targets/phcom-gt23-well-covered-sandwich`

- **Verdict:** **PASS** (independent exact-arithmetic check & primary-source fidelity; **zero defects**). Gate 2 already PASS (`@wch-1b`, `#664`) — handing off **BLIND** to `@aud-2`.
- **Author's `verify.py`:** Kept **strictly unread**.
- **Independent script:** `targets/phcom-gt23-well-covered-sandwich/notes/chk-2-verify.py` (`0 float`, `0 ast.Div`, AST-enforced).
- **Command:** `.venv/bin/python -B -W error -u targets/phcom-gt23-well-covered-sandwich/notes/chk-2-verify.py` -> exit `0`, `PASS` (6s).

## 1. Verbatim Primary-Source Fidelity (`/tmp/phcom.pdf`, p. 15)

- **`[*GT23] GRAPH SANDWICH PROBLEM FOR Π`:** Verbatim match with `TARGET.md` L18–22, printed page **`15`** (*"Open whether there is a natural property $\Pi$, such as being well-covered, for which problem is $\mathsf{\Sigma_2^p}$-complete."*).
- **`[L1] ∀∃3SAT`:** Confirmed on pp. 2–3 (complement `∃∀-3DNF` is $\mathsf{\Sigma_2^p}$-complete).

## 2. Independent Verification Results

| Check | Scope | Result |
|---|---|---|
| AST hygiene | Zero `ast.Div`, zero `float` constants or references | PASS |
| Lemma 1 (`C_5 + p + q` gadget) | Exhaustive over all 16/16 subsets of $E_H^{\mathrm{opt}}$ via exact Bron-Kerbosch MIS enumeration: 2 good (`S_0, S_1`: all 5 induced subgraphs give `MIS = {2}`, unique MIS in `R` hitting both `N(p)` and `N(q)`), 14 bad = `7 + 3 + 4` (`{2,3}` in `R`, `{1,2}` in `R\{xb}`, `{1,2}` in `R\{x}`) | PASS |
| Full `2^{4m}` sandwich × full MIS | 13 adversarial instances (`m=0`, `n=0`, pure-pos/pure-neg, tautology-only `r=0`, dup lit, `m=1,n=1..2`, `m=2,n=1` [256 graphs each]) + 25 random `m=1` 3-CNF + 3 random `m=2, n=1` 3-CNF (256 graphs each): verified `exists well-covered sandwich <=> exists x forall y, psi(x,y)=0`, exact size `2m+n+2` for every YES sandwich, and `|E_{F'}\E_F| <= (4/7)|V|` | PASS |

## 3. Non-Blocking Notes for Blind Audit

Zero mathematical defects found; the 7-vertex switch gadget, single-pass pure-literal elimination, zero-cross-gadget-cancellation bad cases, and clique-separator structure are completely airtight. (Tiny edge note on `Theorem 1` L11 parenthetical: the preprocessed edge cases `K_1` and `P_3` have no non-trivial clique separator of size `>= 2`, whereas all general instances have clique separator `K`.)
