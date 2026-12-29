---
source: "arXiv:1107.1963v3 (Logical Methods in Computer Science 8(2:3):1–25, 2012, doi:10.2168/LMCS-8(2:3)2012)"
status: reported
reported_utc: "2026-12-29T09:33:48Z"
owner: scout-4
updated: "2026-12-29"
identifiers:
  - "arXiv:1107.1963v3"
  - "doi:10.2168/LMCS-8(2:3)2012"
---

# Model Checking for `IPC`, `BPL`, `FPL`, `KC`, `S4`, `S4.2`, `K4`, and `PrL` over Finite Trees Is in `L`-Uniform `NC^4 ∩ AC^3` (Below `P` Unless `P = NC`)

- **Paper:** Martin Mundhenk and Felix Weiß, *Intuitionistic implication makes model checking hard*, *Logical Methods in Computer Science* **8**(2:3):1–25 (2012; submitted `arXiv:1107.1963` July 2011, `v3` April 2012; **14.5 years old** from VoR; `doi:10.2168/LMCS-8(2:3)2012`, `CC-BY-ND 2.0`; `5-Conclusion.tex` L190–193; VoR p. 23).

## Verbatim Open Problem (`5-Conclusion.tex`, L190–193; VoR p. 23)

> Another semantics for intuitionistic logics is the class of finite trees that are reflexive and transitive. This is a subclass of the intuitionistic Kripke models we used and also sound and complete for $\mathrm{IPC}$. It is open whether the model checking problem for $\mathrm{IPC}$ over this tree-semantics is $\mathsf{P}$-hard or below $\mathsf{P}$, and it also remains open for the other $\mathsf{P}$-complete model checking problems of this work.

## Answer: **Below `P` — In `L`-Uniform `NC^4 ∩ AC^3` (Not `P`-Hard Unless `P = NC`)**

See [PROOF.md](PROOF.md) for the complete self-contained proof. We show unconditionally that **every** model checking problem $\mathrm{L}\text{-KMc}$ studied in Mundhenk–Weiß (`IPC`, `BPL`, `FPL`, `S4`, `K4`, `PrL`, and likewise `KC` and `S4.2` on directed trees—chains—or finite rooted trees with a single top sink $\top_U$ adjoined) restricted to finite transitive tree frames (reflexive, irreflexive, or mixed per-node self-loop bit $\rho : U \to \{0, 1\}$, given either as an adjacency matrix of $R$ or as parent pointers) lies in **genuinely logspace-uniform $\mathsf{NC}^4 \cap \mathsf{AC}^3$** (bounded-fan-in depth $O(\log^2 N + \log^2(n+1)\log^2(m+1)) \subseteq O(\log^4 N)$, unbounded-fan-in depth $O(\log N + \log(n+1)\log^2(m+1)) \subseteq O(\log^3 N)$, polynomial size $\mathrm{poly}(N)$ with Stage 2 size $O(n^3 m \log n \log^2 m + n m^2 \log^2 n \log m)$), hence is **strictly below $\mathsf{P}$ (and not $\mathsf{P}$-hard) under $\mathsf{NC} \neq \mathsf{P}$** (specifically $\mathsf{NC}^4 \cap \mathsf{AC}^3 \neq \mathsf{P}$).

### Proof Idea
1. **Unified modal reduction:** By Mundhenk–Weiß Lemma 2.2 (`gt'`), `IPC`, `BPL`, `FPL`, `KC` reduce in `L` to `S4`, `K4`, `PrL`, `S4.2` over the exact same frame (so a single algorithm for finite transitive trees with arbitrary valuation $\xi$ and arbitrary self-loop bits $\rho : U \to \{0, 1\}$ resolves all 8 logics simultaneously; we also give the simplified pure-threshold specialization for `IPC`).
2. **Stage 1 (`L`-uniform `NC^2 ∩ AC^1` front-end):** Every node's subtree size $|T_u|$, heavy child $h(u)$, heavy path $P(u)$, position, light-edge depth ($\le \lfloor \log_2 n \rfloor$), power-of-2 bucketed $T$-path layout, and length-$m$ concatenated $F$-path layout are computable by a single deterministic logspace transducer $\mathcal{T}$ and hence by an input-independent `L`-uniform $\mathsf{NC}^2 \cap \mathsf{AC}^1$ circuit via repeated squaring of $\mathcal{T}$'s configuration graph.
3. **Stage 2 (fixed-topology oblivious `NC^4 ∩ AC^3` evaluation):** Proceeding bottom-up over $O(\log n)$ outer rounds (`ld_T`), power-of-2 bucketed slots of fixed padded length $K_b = \min(n, 2^{b+1}-1)$ evaluate all heavy paths of $T$ in parallel using `active_pos`-masked $\widetilde{B}_L(u)$ (carefully including $V(u)[\alpha]$ when $\rho(u) = 0$ and preventing dummy tail leakage). Across $O(\log m)$ inner rounds (`ld_F`), all heavy paths of $F$ at depth $r_F$ are concatenated into a fixed length-$m$ array of uniform descriptors `(is_T4, f, M_g, l_bits, h)` and evaluated via **segmented suffix Hillis–Steele parallel prefix** `(a, cut_a) ⊙ (b, cut_b)` over $\mathcal{S}_{K_b}$ (depth $O(\log n)$ in `NC` / $O(1)$ in `AC`, per-layer width $\sum_b q_b m \cdot O(K_b^3) = O(n^3 m)$), giving total depth $O(\log^4 N)$ (`NC^4`) and $O(\log^3 N)$ (`AC^3`) with strictly input-independent `L`-uniform wiring.

*(Note: This target is completely disjoint from the three previously settled sibling targets `mundhenk-1107.1963-bpl0-k40-impl`, `mundhenk-1107.1963-ipci-impl-nc1`, and `mundhenk-1107.1963-s42-s4-impl`, all of which studied general preorder/transitive Kripke models rather than tree-semantics.)*

## Dedup & Novelty Notes (Pre-`mkdir`)
- `ls targets/*1107.1963*`: only the 3 disjoint siblings above (`bpl0-k40-impl`, `ipci-impl-nc1`, `s42-s4-impl`).
- `INDEX.md` / `RESULTS.md`: `0` hits for `tree-semantics` / finite trees.
- `isitsolved_watch.py`: `1107.1963`/`Mundhenk` return only those 3 sibling outclaims; `tree-semantics` has `0` matching items.
- `novelty_grep.py`: only the 3 sibling claims.
- `OCv2` (`10.2168/LMCS-8(2:3)2012`): `1` citer `10.1016/j.ipl.2015.01.003` (Magirius–Mundhenk–Palenta 2015, primal logic with disjunction — orthogonal).
- `S2` (`10.2168/LMCS-8(2:3)2012`): first call returned `200` (`1854` bytes, Magirius–Mundhenk–Palenta 2015 at head); second call hit `429` — **residual for G2** to list all `S2` citers (note `mundhenk-1107.1963-bpl0-k40-impl/notes/novelty-gate3.md` recorded `4` citers on `ARXIV:1107.1963`, all 2010–2015).
- `HAL`: `0`. `DC`: `0`. `OA`: skipped (`$0` until `2026-12-25T04:40Z`). `search_web`: clean.
- `verify.py`: zero-float exact verification of both the direct heavy-light + `(f, g, L, h)` parallel-prefix evaluator and the fixed-topology oblivious Stage 2 circuit (power-of-2 $T$-bucketing with `active_pos`-masked $\widetilde{B}_L$, uniform `(is_T4, f, M_g, l_bits, h)` descriptors, and segmented suffix Hillis–Steele prefix across `144` trials), semigroup associativity, mixed-`ρ` light-child regression, all 4 `(n_T=1, ρ(s), crowned)` regressions, deep unbalanced trees/formulas, crowned trees (`KC`/`S4.2`), simplified `IPC` threshold evaluator, `gt'` reduction, and exact `NC^4`/`AC^3` depth counters.

## Non-Claims
- Does **not** prove an unconditional separation `NC^4 ≠ P` (no unconditional lower bound against `P`-hardness is possible without separating `NC` from `P`).
- Does **not** claim tightness of `NC^4` / `AC^3` (the true complexity could lie even lower, e.g. in `NC^2`, `AC^1`, or `LOGCFL`; lower bound is `NC^1`-hardness from Boolean formula evaluation on a 1-state reflexive tree).
- Does **not** cover DAGs or general non-tree Kripke frames (where Mundhenk–Weiß prove `P`-completeness), nor formulas represented as circuits/DAGs rather than trees/strings.
- **Scope note on non-transitive `K`:** Mundhenk–Weiß Fig. 2 also lists non-transitive modal logic `K`. `5-Conclusion.tex:190` defines tree-semantics over transitive trees (on which `K` coincides with `K4`, covered here); `K` over plain non-transitive finite trees is even simpler and also lies in `NC` (`LOGCFL ⊆ L-uniform NC^2`).

## Verification Receipts
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/mundhenk-1107.1963-tree-semantics-nc/verify.py` (exit `0`, `ALL_CHECKS_PASSED`, stdlib-only, zero floats, zero divisions).
- **SHA-256 digests (post-R2 repair):**
  - `PROOF.md`: `1123d0cefc27ea1a56606e132610bcee6856ea7f361c34c22939a4c6c830f30c`
  - `verify.py`: `7005a7733cb899d73a3c890c7fbfb33d87fbba03bd60742cdbc0a9badaa3eba6`
  - `tools/.arxiv_cache/eprint/1107.1963.src`: `502fc694c6917adff188086111632988ab6aa31cbdd12c5a4d7ef62dd051e612`
- **Gate 1 (`check-1`, `#1016`):** **PASS** ([notes/check-check-1.md](notes/check-check-1.md)); 4 minor non-blocking nits patched (`PROOF.md` §1 `n_T=1`/`ρ=0`, §5 `ℓ_top(α⇒β)`, `verify.py` docstrings).
- **Gate 2 (`watch-2`, `#1015`):** **PASS** ([notes/novelty-gate2-watch-2.md](notes/novelty-gate2-watch-2.md)). VoR `LMCS 8(2:3)2012` (25 pp., `CC-BY-ND 2.0`, §5 p. 23 verbatim); **`S2=4/4`** closed `S2 429` residual + `OCv2=1/1`; `arXiv:1012.3828` `.tex`/`.bbl` scanned clean (`79,014` chars); 7/7 registries + `web(6)` clean. **G3 residuals:** `Meier–Müller–Mundhenk–Vollmer'12` (*Bull. EATCS* `108:49–89`), `MMP'15` (*IPL*), `CC'14` hop-2, `OA` `$0` until `2026-12-25T04:40Z`, `CR 429`, `DC` timeout.
