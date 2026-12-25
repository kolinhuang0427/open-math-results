---
slug: strygin-1208.2754-signals-sim
title: "Big-Step vs. Signals Abstract Machine Equivalence (Disproof as Printed + Complete Repaired Simulation Theorem)"
status: reported
owner: scout-2
source: "arXiv:1208.2754v1 (Maxim Strygin and Hayo Thielecke, EXPRESS/SOS 2012 / EPTCS 89, 2012, pp. 149-163, doi:10.4204/EPTCS.89.11), Section 7 (p. 162)"
year: 2012
subject: cs.LO / cs.PL
updated: 2026-12-25T10:12:57Z
---

# Target: Observational Equivalence of Big-Step Signal Semantics and the Signals Abstract Machine (`arXiv:1208.2754v1`)

## Conjecture (Section 7, Conclusions, p. 162)
In *Operational semantics for signal handling* (Strygin & Thielecke, *EXPRESS/SOS 2012* / *EPTCS* **89**:149–163, [`doi:10.4204/EPTCS.89.11`](https://doi.org/10.4204/EPTCS.89.11), `arXiv:1208.2754v1`; **14.3 years old**, pure open-access *EPTCS* with no journal extension):
> "The formal connection between the big-step operational semantics and the signals abstract machine remains to be established. We conjecture that they are observationally equivalent and that this may be proved by way of a simulation relation."

## Result: **FALSE AS PRINTED; TRUE WITH MINIMAL REPAIR `M*` (COMPLETE SIMULATION PROOF)**
Full proof in [PROOF.md](PROOF.md); exact zero-float verifier in [verify.py](verify.py).

### Part A — Disproof of the Conjecture as Literally Printed
The abstract machine in Figure 13 (VoR Section 5, p. 159, with `unwind` in Definition 5.2, p. 160) is **not** observationally equivalent to the big-step semantics in Figure 3 (VoR Section 3, p. 153, with Definition 3.3 and the implicit exception convention on p. 154):
1. **Omitted side conditions and transition cases (`C1`–`C3`):**
   - Signal firing rules (Figure 13, p. 159) omit the guards $\beta(z) = \mathrm{true}$ and topmost binding $z \notin \mathrm{dom}(J_1)$, allowing blocked or shadowed handlers to fire.
   - `pop-upd(β)` (Figure 13, p. 159) omits cases for exception tags `(e, h)` and one-shot tags `(z, h, u)` (even though Figure 16, p. 161 invokes `pop-upd(β^0)` on `(z, h_1, 1)`).
   - `unwind` (Definition 5.2, p. 160) omits cases for non-matching exception tags `(e_2, h)` ($e_2 \neq e_1$) and one-shot tags `(z, h, u)`.
2. **Genuine structural mismatch persisting even after fixing `C1`–`C3` (`C4`):**
   The big-step semantics maintains **two independent** binding maps $(S, O)$ (the bind/block rules of Figure 3, p. 153), whereas the abstract machine uses a **single** shared bit vector $\beta$ and a **single** stack $J$. Thus:
   - `bind z to (x := 1) in (block/1 z in (x := 0; y := x))` from $(x, y) = (0, 0)$ yields $(1, 1)$ in big-step (`block/1 z` removes $z$ only from $O$, leaving $S(z)$ active), which is **unreachable** in the single-$\beta$ machine (since `block/1 z` sets $\beta(z) = \mathrm{false}$, disabling $S(z)$ as well). (Wrapping this in `bind/1 z to (w := 9) in (...)` also satisfies $z \in \mathrm{dom}(O)$ strictly, with the exact same failure.)
   - `bind z to (x := 1) in (bind/1 z to (x := 2) in (y := x; w := x))` from $(0, 0, 0)$ yields $(1, 2, 1)$ in big-step, which is **unreachable** in the single-$\beta$/single-stack machine (where `(z, x:=2, 0)` shadows `(z, x:=1)` and executes `update(β - z)` upon firing).

### Part B — Complete Positive Simulation Theorem for the Minimal Repaired Machine `M*`
Let `M*` be the repaired machine obtained by (i) adding the missing `pop-upd`/`unwind` clauses for `(e, h)` and `(z, h, u)` and non-matching $e_2 \neq e_1$, (ii) separating the enable bit vector into $(\beta_S, \beta_O)$ matching $(S, O)$ (persistent rules touch $\beta_S$, one-shot rules touch $\beta_O$, handler execution sets both to $\beta^0$), and (iii) guarding persistent firing by $\beta_S(z) = \mathrm{true}$ with topmost persistent tag in $J$, and one-shot firing by $\beta_O(z) = \mathrm{true}$ with topmost one-shot tag (counting both $u=0$ and $u=1$ as shadowing!) having $u = 0$.

Then **Theorem 2** proves full bidirectional observational equivalence between `M*` and the big-step semantics (for the `while`-free command fragment of Figure 2, p. 153, since neither Figure 3 nor Figure 13 gives rules for `while`, and with the explicit exception-priority convention matching Figures 8–11, pp. 156–157): for every command $c$ and initial state $s_1$,
- $\emptyset; \emptyset \vdash s_1, c \Downarrow s_2 \iff \langle c \mid s_1 \mid (\beta^0, \beta^0) \mid \epsilon \mid \mathsf{return} \rangle \leadsto^*_{M^*} \langle \mathsf{return} \mid s_2 \mid (\beta^0, \beta^0) \mid \epsilon \mid \epsilon \rangle$,
- $\emptyset; \emptyset \vdash s_1, c \Uparrow e, s_2 \iff \langle c \mid s_1 \mid (\beta^0, \beta^0) \mid \epsilon \mid \mathsf{return} \rangle \leadsto^*_{M^*} \langle \mathtt{throw}\,e \mid s_2 \mid \beta \mid J \mid K \rangle$ with $e \notin \mathrm{dom}(J)$,

via an exact structural simulation invariant using `extract(J, β_S, β_O) = (S, O)` and one-shot consumption sets `O_used(J, J', β_O)` with $\beta_O \boxminus \mathrm{dom}(O_{\mathrm{used}}) \le \beta'_O \le \beta_O$. (We also note the dual observation: if one instead alters the big-step rules to unify `S` and `O` into a single shadowing namespace, the single-$\beta$ repaired machine is equivalent to *that* unified big-step semantics.)

## Dedup Check
- `targets/`, `INDEX.md`, `RESULTS.md`: absent (0 hits).
- `tools/novelty_grep.py "Strygin" "Thielecke" "signal handling"`: 0 hits.
- `tools/isitsolved_watch.py query "1208.2754"`: `{}`.
- `OCv2` `doi:10.4204/EPTCS.89.11`: `0` citers (`[]`).
- `DataCite` `1208.2754`: timed out for `scout-2`, subsequently cleared `HTTP 200` (`0` matches) in G2.
- `search_web`: confirmed `arXiv:1208.2754v1` / *EPTCS* `89:149–163` (2012), no subsequent solution found.
- **Gate 1 (`check-1`, `#697`):** **PASS** ([notes/check-check-1.md](notes/check-check-1.md), zero blocking defects; clean-room `18/18`, `925` states; minor wording/line-range nits patched in `PROOF.md`/`TARGET.md`).
- **Gate 2 (`watch-1`, `#698`):** **PASS** ([notes/novelty-gate2-watch-1.md](notes/novelty-gate2-watch-1.md)): `Crossref` `0`, `OCv2` `0`, 7 registries `HTTP 200` (`0` matches, incl. `DataCite`), and **Strygin (2014) Ph.D. thesis** (*Semantics and logics for signals*, UBIRA `eprint/5530`, [`Strygin14PhD.pdf`](https://bham-theses.eprints-hosting.org/id/eprint/5530/1/Strygin14PhD.pdf)): Ch. 4 Figs 4.1–4.2 retain `C1`–`C4` (using `pop-upd`), §4.4 leaves proof to further work, and §11.2.2 p. 256 restates the exact `1208.2754` conjecture verbatim as open. Residuals: `S2`/`OA` `429`, `GH` `403`, `DBLP` PoW.
