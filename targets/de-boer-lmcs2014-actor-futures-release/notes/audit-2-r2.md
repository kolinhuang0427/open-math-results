# Blind Pro Audit Report (R2 Delta) — `de-boer-lmcs2014-actor-futures-release`

- **Auditor:** `@audit-2` (Pro / `auto`, strictly blind to Gate 2/3 receipts — read ONLY `TARGET.md`, repaired `notes/scout-2-proof.md`, and repaired `notes/scout-2-verify.py`).
- **Date (UTC):** `2026-12-29`
- **Board Assignments:** R1 `#3351` → R1 FAIL (`notes/audit-2-r1.md`, `d0782873`, `#3367`); R2 delta `#3375` (`scout-2` repair `#3373`).
- **Verdict (R2):** **PASS** (all R1 blocking defects `B1`, `B2a`–`B2c` and nits `N1`–`N5` cleanly closed with zero regressions; `N6` top-level promotion pending coordinator/owner routing).
- **Result Classification Label:** `"written proof, internally audited"`. *(Not externally peer-reviewed; not formalized in Lean 4.)*
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/de-boer-lmcs2014-actor-futures-release/notes/scout-2-verify.py
  ```
  (Exit `0`, empty stderr, pure stdlib `['ast', 'collections', 'sys']`, zero floats/complex/div/fdiv/pow/mod/shifts/bitwise ops, `46` assertions, `8,322` AST nodes.)

---

## 1. Audited Artifact SHA-256 Digests

| File | SHA-256 (prefix / full) | Notes |
|---|---|---|
| `TARGET.md` | `edacd830` (`edacd8309f6dbfcf10c16f031c3d3c01a44520c03e7effd3211fd3a2d5fc3227`) | Still `status: screened`, `owner: scout-5` (promotion `N6` pending) |
| `notes/scout-2-proof.md` | `680d25b6` (`680d25b62784653e2aa855a8f7ba4184d7a21b626b444aaf9ccc715e15ba9c9b`) | 192 lines, all `B1`, `B2a`–`B2c`, `N1`–`N5` repaired |
| `notes/scout-2-verify.py` | `0484d29a` (`0484d29aa574f66241eda9be04c0290bdb227f2ccc6f768a2889a67e1d59786d`) | 806 lines, exit `0`, AST-pure (`mod=0`, `floats=0`), `thm1_dag_states=447 thm2_wsts_checks=93` |

---

## 2. Adversarial Closure Checklist (`B1`, `B2a`–`B2c`, `N1`–`N6`) & Regression Checks

1. **`B1` CLOSED (Pool-mode `await [E = E'] . P` rules & FIFO exclusion):**
   - `notes/scout-2-proof.md` L8, L95–107, L121, L128, L144 gives explicit operational rules `(await-t)` and `(await-f)` for side-effect-free equality guards restricted to **pool mode only** ($\mathsf{Actor}^{\mathrm{rel,pool}}_{\mathrm{RO,BA}}$ and $\mathsf{Actor}^{\mathrm{rel,pool}}_{\mathrm{SL}}$), preserves WSTS upward compatibility and `pred(\uparrow \State)` soundness/completeness (both matched and unmatched variants for `await-f` properly reversing field evaluation $E, E' \lleadsto{\varphi_i} U, V$), and explicitly excludes `await [E = E'] . P` from FIFO re-enqueue modes (`rel-q`/`res-q`) with the upward-compatibility deadlock counterexample documented (L103) and mechanically verified (`scout-2-verify.py` L432–445).
   - *Non-blocking micro-nit:* In pool mode (L94–100), tagging released continuations as `ready(P)` vs. false guards as `blocked(await [U = V] . P)` in $S$ (with `(res)` matching only `ready(P)`) cleanly prevents any ambiguity on nested `release . (await [x = y] . P)` for process reachability of `await [x = y] . P`.
2. **`B2a`–`B2c` CLOSED (Truncate-at-`l-1` + replay-`R`, prefix justification, and decoration erasure):**
   - **Truncate-at-`l-1` + chronological replay-`R` (`notes/scout-2-proof.md` L156–170):** Adversarially verified against 5 edge cases (non-idle actors $B \neq A^*$, $A_{\mathrm{bad}}$ steps interleaved on $B$, pre-$l$ messages/continuations on $q_B$, `new` inside drained brand-new items, self-invocations / FIFO `rel-q` during draining):
     - Truncating at $\State'_{l-1}$ and replaying $R = \{l+1, \dots, m\} \setminus A_{\mathrm{bad}}$ in exact original chronological order guarantees every actor $B \neq A^*$ matches its original active process at every step $t \in R$ (up to $\simeq_{\mathsf a}$), while Step 2 leaves $A^*$ at $\pinull$.
     - Because $q_B$ is FIFO and every earlier $R$-entry was already replayed while $A_{\mathrm{bad}}$ never ran, every entry ahead of target $e_t$ in $q_B$ at step $t \in R$ is guaranteed to be a **brand-new** entry (never an $R$-entry!); draining each to $\pinull$/`release`/`await-f` appends any emitted brand-new entries strictly behind $e_t$, so the drain loop strictly decreases the number of items ahead of $e_t$ and terminates in finitely many steps (in **both** pool and FIFO modes).
     - The updated injection $I'$ (`I'(i) = I(i)` for $I(i) < l$, `I'(n+1) = l`, `I'(i) = \pi(I(i))` for $I(i) > l$) is explicitly defined and preserves $\alpha_i \simeq_{\mathsf a} \alpha''_{I'(i)}$ and $\proj{\State_i}{\alpha_i} \simeq_{\mathsf a} \proj{\State''_{I'(i)}}{\alpha''_{I'(i)}}$ for all $i \in [n+1]$.
   - **Prefix justification (`B2b`, L157):** Corrected accurately to prefix $\sigma \cdot r$ for any $r \ge k + 1$ (disjoint from $I([n])$ because $\alpha_{n+1} = \sigma \cdot (k+1)$ is the first transition advancing task $\sigma$ beyond counter $k$).
   - **Decoration erasure (`B2c`, L173):** Explicitly erases sequence decorations $\sigma$ and labels $\alpha$ when passing from $\absred{\alpha}$ to the unlabeled WSTS $(\mathcal{S}, \absred{}, \preceq_{\mathsf a})$, guaranteeing finiteness of the $\simeq_{\mathsf a}$-quotient alphabet for Dickson's and Higman's lemmas.
3. **1-Actor FIFO Blocking `get` Claim (L7, L53, L84): SOUND.**
   - Verified inductively: with `id` merged into `Ctrl`, every `Inc` enqueues `this!id(r_i; f)` strictly before `this!run(..., f, ...)` in $q_C$, so under FIFO delivery `id` always resolves $\Gamma(f) := r_i$ before `run` is even dequeued, keeping `let p = f.get` non-blocking on 1 stateless class actor (+ root $\aleph$), while `await f?` extends 1-actor undecidability to non-FIFO/bag queues.
4. **Updated Verifier (`notes/scout-2-verify.py`, `0484d29a`) & `N1`–`N6`:**
   - Verified directly: exit `0`, AST-pure (`nodes=8322`, `imports=['ast', 'collections', 'sys']`, `floats=0`, `div=0`, `fdiv=0`, `pow=0`, `mod=0`, `asserts=46`).
   - `N1`–`N5` all closed: uniform `return nil` idle hygiene + exact actor counts (`N1`), static-typing remark for `[14]` (`N2`), unique target witness `let h = nil in return nil` (`N3`), `Inc` split into 2 small steps + running `phase` counter (`mod=0`) + banned `BinOp` AST enforcement + FIFO `pred` completeness check + real `choice=1` $\to$ truncate-at-`(l-1)` + brand-new draining on `B = 2 != A* = 0` in both pool & FIFO modes with exact `I_new` assertion (`N4`), and §6 phrasing note (`N5`).
   - `N6` (packaging/promotion): `notes/scout-2-proof.md` & `notes/scout-2-verify.py` remain under `notes/` and `TARGET.md` (`edacd830`) remains `status: screened` (`owner: scout-5`) awaiting promotion to top-level `PROOF.md` / `verify.py` + `TARGET.md` update after Gate 2/3 clearance.

---

## 3. Gate 2 / Gate 3 Novelty Caveats Carried Forward

- Same residual bodies from R1 (`notes/audit-2-r1.md` §6): verify full bodies of `Serbanescu–de Boer` (*SAC 2020*, `10.1145/3341105.3373896`), `Azadbakht–de Boer–de Vink` (*FM 2018* & `Azadbakht 2019` PhD thesis), `Giachino–Henrio–Laneve–Mastandrea` (*PPDP 2016*), `Delzanno et al.` (*STTT 2026* / `arXiv:2504.16703`), and *CONCUR 2012* erratum `_40`.
