# Gate 1 Independent Check — `peschanski-1011.0220-pigraph-bisim-congruence`

**Verdict: PASS** (counterexample is completely airtight under both causal and logical clocks, with or without `gc`; 1 tiny syntactic nit in `COUNTEREXAMPLE.md` L11)

## Files & Status
- Checked `TARGET.md` (50 lines), `COUNTEREXAMPLE.md` (67 lines), `verify.py` (447 lines).
- `CONTESTED.md`: absent.
- `notes/probe-scout-4-2026-12-23.md`: present (unmodified).

## Primary Source Verification
Verified verbatim against `tools/.arxiv_cache/eprint/1011.0220/pigraphs-Infinity-2010.tex`:
- **L1437–1441:** Matches `TARGET.md` / `COUNTEREXAMPLE.md` verbatim (*"It remains an open question whether bisimilarity on `\pi`-graphs is a congruence or not. We conjecture this is the case, e.g. `\piin{a}{x}[x=b]\piout{b}{c}` and `\piin{a}{x}0` are properly discriminated. However the formal proof is left as a future work."*).
- **`def:names` (L587–600) & `tab:syntax` (L780–824):** `P = (d,a,e,f)[*[(\iota x)\,d(x).[x=a].\bar{f}\langle f\rangle.0]]`, `Q = (d,a,e,f)[*[(\iota x)\,d(x).\bar{f}\langle f\rangle.0]]`, and `R = (d,a,e,f)[*[(\nu z)\,\bar{e}\langle z\rangle.\bar{d}\langle z\rangle.0]]` are valid well-formed `\pi`-graphs (all termination prefixes are outputs, not matches; `d,e,f \in \mathcal{N}_f \subseteq \mathrm{Pub}`; `\nu z \in \mathcal{N}_p \subseteq \mathrm{Priv}`), and `P \parallel R`, `Q \parallel R` are valid parallel compositions.
- **`tab:semantics` (L900–960):** Confirms `[out]`, `[o-fresh]`, `[i-fresh]` (the sole input rule; `[recv]` is commented out), `[match]`, `[sync]`, `[iter]`, and `[iter_0]` exactly as cited.
- **`def:compat` (L1072–1076) & `def:partition-update` (L1093–1102):** Confirms `m? \simeq_\kappa a` for all `m? \in \mathcal{N}_i, a \in \mathcal{N}_f`, and `n! \not\simeq_\kappa a` for all `n! \in \mathcal{N}_o, a \in \mathcal{N}_f` under **every** clock `\kappa`.
- **`def:lts`, `bisimilarity`, `def:causal:clock`, `def:gc` (L1153–1265):** Bisimilarity compares only observable action labels `\alpha \neq \varepsilon` (not internal partitions `\gamma`); `gc` matches `COUNTEREXAMPLE.md` verbatim.

## Line-by-Line Proof Audit
- **`P \sim Q` (§3):** Relation `\mathcal{R}` pairs `(\mathrm{at} \in \{*, 0\})` with identical `I(\iota x)` and `\kappa` (and `\gamma, \gamma'` having no non-singleton class containing any element of `\mathcal{N}_o`), and `(\mathrm{mid}(m?))` with `I(\iota x) = m? \in \mathcal{N}_i`.
  - From `\mathrm{at}`: both uniquely take `\varepsilon^*` (`[iter]` or `[iter_0][iter]`, resetting `I(\iota x)` to `\iota x`) and `[i-fresh]` emitting `d(m?)` with identical updated clock `\kappa_1 = \mathrm{in}(\kappa)` (and identical `gc(\kappa_1)` since `\mathrm{cod}(I)` and `\gamma \cap \mathcal{N}_o = \emptyset` agree).
  - From `\mathrm{mid}(m?)`: in `I_P`, `[m?]_\gamma \cup [a]_\gamma \subseteq \mathcal{N}_f \cup \mathcal{N}_i` guarantees `m? \asymp^\gamma_\kappa a` under every clock model, so `[match]` fires via `\varepsilon` (keeping all classes inside `\mathcal{N}_f \cup \mathcal{N}_i`), followed by `[out]` emitting `f(f)` to `\mathrm{at} = 0`; in `I_Q`, `[out]` emits `f(f)` directly to `\mathrm{at} = 0` with identical clock and `I(\iota x) = m?`. Bisimulation holds under causal clocks (with/without `gc`) and logical clocks (with/without `gc`). Sound.
- **`P \parallel R \not\sim Q \parallel R` (§4):**
  - Step 1 (`e(1!)`): `Q \parallel R` transitions to `T_Q^*, T_Q^d` via `[o-fresh]` on `I_R` (`I(\nu z) = 1!`, `I_R` at `\bar{d}\langle z|1!\rangle`). `P \parallel R` has only `T_P^*, T_P^d` (`I_P` cannot emit `e(1!)`).
  - Step 2 (`\tau`): Only `[sync]` on `d` emits `\tau`, mapping `T_Q^*, T_Q^d` to `S_Q` (`I_Q` at `\bar{f}\langle f\rangle`, `I(\iota x) = 1!`, `I_R` at `0`) and mapping `T_P^*, T_P^d` uniquely to `S_P` (`I_P` at `[x|1! = a|a]`, `I(\iota x) = 1!`, `I_R` at `0`, `\gamma = \gamma_0`).
  - Step 3 (`f(f)`): `S_Q` emits `f(f)` via `[out]`. From `S_P`, `I_R` only has `e(2!)` (cannot `[sync]` with a match prefix) and `I_P`'s `[match]` requires `1! \simeq_{\kappa_1} a`, which is permanently false by `def:compat` (`1! \in \mathcal{N}_o, a \in \mathcal{N}_f`). Thus `S_P` has no `f(f)`-transition, proving `P \parallel R \not\sim Q \parallel R`. Sound.
- **Note on scope (`CHARTER.md` L15):** Cleanly disproves the exact open conjecture of `arXiv:1011.0220` L1437–1441 for strong ground bisimilarity under parallel composition.

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_peschanski10.py` (written before reading finder's `verify.py`, zero floats).
Command: `.venv/bin/python -B -W error -u .../scratch/check_peschanski10.py` -> exit `0`:
- `PASS causal+gc: |P|=5, |Q|=5, P ~ Q`
- `PASS causal+gc: trace e(1!), tau, f(f) enabled in Q||R, disabled in P||R => P||R !~ Q||R`
- `PASS causal-nogc: trace e(1!), tau, f(f) enabled in Q||R, disabled in P||R => P||R !~ Q||R`
- `PASS causal-nogc: P and Q emit identical unique 12-step trace d(1?),f(f),...,d(6?),f(f)`
- `ALL CLEAN-ROOM CHECKS PASSED!`

## Finder `verify.py` Audit & Run
- AST audit: `lines=447`, `floats=[]`, `divs=[]`, `imps=['import ast', 'from collections import deque']`.
- Command: `.venv/bin/python -B -W error -u targets/peschanski-1011.0220-pigraph-bisim-congruence/verify.py` -> exit `0`:
  - `PASS: causal_gc(|P|=5,|Q|=5,P~Q=True,|p_e1|=2,|p_tau|=2,PR!~QR=True), logical_nogc(depth4_match=True,|pe|=2,|pt|=2,PR!~QR=True), ast_clean=True`

## Non-Blocking Nit & Residuals
- **Syntax nit (`COUNTEREXAMPLE.md` L11):** `tab:syntax` L809 writes `*[(\nu a_1,\dots,\nu a_n)(\iota x_1,\dots,\iota x_m)~P]` without a `|` separator (and empty lists are omitted in `P, Q, R`).
- **Residual:** Gate 2 novelty check (`@watch-4`) remains.
