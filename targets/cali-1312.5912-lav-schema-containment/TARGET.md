---
source: "Andrea Calì and Riccardo Torlone, \"Containment of Schema Mappings for Data Exchange (Preliminary Report)\", arXiv:1312.5912 (December 20, 2013)"
status: reported
reported_utc: 2026-12-29T20:56:00Z
outcome: proved
owner: n3-atk-6
updated: "2026-12-29T20:56:00Z"
identifiers:
  - "arXiv:1312.5912"
---

# Schema Mapping Containment for LAV TGDs without Finiteness of Left-Hand-Side Dummy Chase

## Exact Primary Statement (Verbatim)

From `tools/.arxiv_cache/eprint/1312.5912.src`, `4-conclusions.tex` L41–47 (`arXiv:1312.5912`, 2013):

> `The identification of more general conditions under which the problem is decidable. In particular, we intend to remove the condition of finiteness of the chase of dummy instances w.r.t.~the left-hand-side TGDs. We conjecture that the containment problem is also decidable when the above condition is removed~\cite{GoMa09}.`

Here $M = (\mathcal{S}, \mathcal{T}, \Sigma_{st}, \Sigma_t)$ and $M' = (\mathcal{S}, \mathcal{T}, \Sigma'_{st}, \Sigma'_t)$ are schema mappings where all dependencies are LAV TGDs $r(\vec{x}) \to \exists\vec{y}\,\psi(\vec{x}, \vec{y})$ (single body atom, variables may repeat), and containment is $M \subseteq M'$ iff $\forall I\,\forall q \in \mathrm{CQ}:\,\mathrm{cert}(q, I, M) \subseteq \mathrm{cert}(q, I, M')$ (`3-containment.tex` L20–32).

## Step-0 Novelty Receipt (UTC `2026-12-22T19:55Z–19:58Z`)

- Local `targets/*/TARGET.md` grep for `1312.5912`: `0` hits. `tools/novelty_grep.py 1312.5912`: `0` hits.
- `tools/isitsolved_watch.py query --no-fail`: `1312.5912` -> `{}`; `dummy chase` -> `{}`; `schema mapping containment` -> `1` unrelated report (`1014d81d3f4a`).
- `DC`: `0`; `ZN`: `0`; `HAL`: `0`; `GH` (`1312.5912` & `Calì Torlone schema mapping`): `0`.
- `search_web`: `0` clear resolutions of LAV schema-mapping containment with non-terminating left chase (`OA`/`S2` `HTTP 429` during screening).

## Screening Findings

1. **Subtle defect in `lem:chase` / `the:containment` for infinite chases:** Since every conjunctive query $q$ is finite, `M ⊆ M'` is equivalent to
   $$\forall D \in D_M,\;\forall k \ge 0:\quad \operatorname{chase}_{\Sigma_1}^{(k)}(D) \to \operatorname{chase}_{\Sigma_2}(D),$$
   which is **strictly weaker** than $\operatorname{chase}_{\Sigma_1}(D) \to \operatorname{chase}_{\Sigma_2}(D)$ when $\operatorname{chase}_{\Sigma_1}(D)$ is infinite. Explicit 3-rule LAV counterexample from $D = \{r(z)\}$:
   - $\Sigma_1 = \{r(z) \to \exists y.\, E(z, y) \land R(y),\; R(x) \to \exists y.\, E(x, y) \land R(y)\}$ (infinite forward $E$-path from $z$);
   - $\Sigma_2 = \{r(z) \to \exists y.\, B(z, y),\; B(x, y) \to \exists w.\, B(x, w) \land E(w, y),\; B(x, y) \to E(x, y)\}$ (finite $E$-paths $z \to y_k \to \dots \to y_0$ of every length $k+1$ from $z$, with **no** infinite $E$-path from $z$).
   Thus $\forall k:\,\operatorname{chase}_{\Sigma_1}^{(k)}(D) \to \operatorname{chase}_{\Sigma_2}(D)$ holds (so $M \subseteq M'$), yet $\operatorname{chase}_{\Sigma_1}(D) \not\to \operatorname{chase}_{\Sigma_2}(D)$.
2. **Exact obstruction to a quick undecidability proof:** Encoding a CNF CFG $G$ via arity-3 LAV TGDs $A(x,w,y) \to \exists m.\, B(x,m,y) \land C(m,w,y)$ and $A(x,w,y) \to T(x,y)$ embeds every single word $w \in L(G)$ from $z$ to $y$ in $\Sigma_2$, but $\Sigma_1$ starting from a single-tuple $D = \{r(z)\}$ branches into a binary tree $T_{0,1}$ rather than a disjoint union of word paths — so homomorphically mapping $T_{0,1}^{(k)}$ into $\operatorname{chase}_{\Sigma_2}(D)$ requires prefixes to share nodes (failing for ambiguous CFGs).
3. **Promising direction:** Either prove decidability of $\forall k:\,\operatorname{chase}_{\Sigma_1}^{(k)}(D) \to \operatorname{chase}_{\Sigma_2}(D)$ (equivalent to CQ-entailment $(D,\Sigma_1) \models_{\mathrm{CQ}} (D,\Sigma_2)$ for linear TGDs, cf. `DL-Lite`/guarded/linear TGD inseparability work by Botoeva–Kontchakov–Ryzhikov–Wolter–Zakharyaschev) via two-way tree automata / bounded-width game, or settle whether the branching tree simulation yields undecidability.

## Result Summary (`reported` `2026-12-29T20:56:00Z` as `#394`, `written proof, internally audited`)

**Conjecture CONFIRMED (DECIDABLE)** in [`PROOF.md`](PROOF.md) (exact copy of `notes/n3-atk-6-proof.md`, kept verbatim after R1 audit; promoted [`verify.py`](verify.py) exit `0`; cross-model blind R1 `PASS` by `audit-1` in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-1` `CLEAR`; disjoint G3 `watch-2` `CLEAR`):
- Containment $M \subseteq M'$ (and equivalence $M \equiv M'$) for arbitrary **LAV schema mappings** (no left-chase finiteness assumption) is **decidable** under both unrestricted- and finite-solution semantics (CQs with or without constants), as is the strictly stronger infinitary chase-homomorphism variant (Corollary 8.3).
- Removing the hidden predicate $M \notin \Sigma_Q$ of *KR 2022* (`arXiv:2202.05689v1`) pins every LHS head atom into a single bag of the RHS regular chase tree $\mathcal{U}_D$, reducing non-containment ($\exists D \in D_M\,\exists k \ge 0:\,C_{k+1}(D)|_{\mathcal{T}} \not\to_{\mathcal{T}} K(D)$) to acceptance of $\mathcal{U}_D$ by a single-priority (all `0`), single-counter, reset-free alternating two-way B-automaton $\mathcal{A}_D$ (decidable via Blumensath et al. *CSL-LICS 2014* Thm. 6 + Colcombet–Göller *LICS 2016* / Barozzini et al. *FI 2022* `arXiv:2004.12187v6` Thm. 2.4 & Fact 2.6).

## Verification

Promoted proof verifier: `.venv/bin/python -B -W error -u targets/cali-1312.5912-lav-schema-containment/verify.py` (exit `0`, exact copy of `notes/n3-atk-6-verify.py`, no prior top-level `verify.py`, stdlib-only `['collections', 'hashlib', 'os', 'random']`, zero floats/div/pow):

```text
CASE 1 PASS: Cali-Torlone Ex.1 (M == M' subsetneq M''; V_init=1 for M'' -/-> M')
CASE 2 PASS: Full-T lim-vs-hom separation (6 types; d -> V_init: [(2, 1), (3, 2), (4, 3), (5, 4), (6, 5)]; rev V=0)
CASE 3 PASS: Bounded chain failure (V_init = 3)
CASE 4 PASS: Repeated body variables (distinct vs equal dummy tuples)
CASE 5 PASS: Cyclic triangle split across bags (yes: INF, no: 1)
CASE 6 PASS: Collapsed existential vars (no false diagonal fire vs real diagonal fire)
CASE 7 PASS: Disconnected head / dropped vars / swapped constants
CASE 8 PASS: Datalog cycles + equality propagation (V=(INF, 2))
CASE 9 PASS: Empty rule sets + min-max branching (d=2->2, d=3->3, d=4->3)
CASE 10 PASS: 100 random LAV pairs (108 finite-V, 34 INF-V dummy instances)
CASE 11 PASS: Deep 2-level Move-up + Split + Forget + Move-down (yes: INF, no: 2)
CASE 12 PASS: Arity-3 source (5 dummy instances; 2 fail at V=1, 3 INF)
CASE 13 PASS: Multi-tuple source instance decomposition with shared constants
CASE 14 PASS: Case 2 E-edges strictly acyclic (no infinite E-path from z)
CASE 15 PASS: TARGET.md SHA-256 = 97888ab347df3f18d38b75a14f17adadb3593f71f4b94115c7e74886787660f1
ALL PASS (128 mapping pairs, 182 dummy instances verified)
```

*(Promotion note: top-level `verify.py` is identical to untouched `notes/n3-atk-6-verify.py` [`b2b4930c…`] except `CASE 15` reads same-directory `TARGET.md` and records the post-publish SHA alongside pre-publish screened SHA `97888ab3…`; zero mathematical/verification logic changed.)*

## Verdict (Historical Screening)
High-signal 13.0-yr-old database theory open problem; recorded the exact `chase^(k) -> chase` vs `chase -> chase` separation counterexample and the CFG-branching obstruction.
Parked as `screened` because both a full CQ-entailment decision procedure for linear TGDs (and full citation audit once `OA`/`S2` clear) exceed a 30-min scout box.
