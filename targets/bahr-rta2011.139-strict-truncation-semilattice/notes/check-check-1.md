# Gate 1 Independent Verification — `bahr-rta2011.139-strict-truncation-semilattice`

**Verdict: PASS** (zero blocking defects; 3 minor non-blocking wording/source nits noted below)

## 1. Files, Local Dedup & Primary Source

- Directory contains `TARGET.md` (48 lines), `PROOF.md` (294 lines, 49,785 B), `verify.py` (908 lines, 33,191 B), and `notes/novelty-gate2-watch-3.md`; no `CONTESTED.md`.
- Local dedup clean across `targets/`, `INDEX.md`, and `RESULTS.md` (only unrelated `bahr-1403.5644-prs-compression`, *LMCS 2014* PRS compression).
- Primary source: `LIPIcs.RTA.2011.139.pdf` (`497K`, 16 pp., VoR pp. 139–154, `CC-BY-NC-ND 3.0`), downloaded to `scratch/bahr11/paper.pdf` and read in full (all 16 pages).
- Verbatim §7 pp. 153–154 open question and Prop. 5.7 (p. 151) match `TARGET.md` and `PROOF.md`. (Note: *RTA 2011* p. 151 prints `"in G^∞_C(Σ)"` rather than `G^∞_C(Σ_⊥)` in Prop. 5.7; both Theorem 1 and Theorem 3 prove the stronger `G^∞_C(Σ_⊥)` version matching Theorem 6.3.)

## 2. Line-by-Line Proof Audit

- **Theorem 1 (`≤_⊥^2`, Bahr's §4 order):** Sound.
  - **Claim 1.1:** Equivalence with `(a)–(c)` exact (tiny quantifier-header nit noted below).
  - **Claim 1.2:** Partial order (`Prop. 2.6, Cor. 3.6, Prop. 3.7`), conservative extension of `(T^∞(Σ_⊥), ≤_⊥)`, maximality of every `g ∈ G^∞_C(Σ)`, and converse for `Σ ≠ ∅` (replacing one `⊥`-node with `f(⊥, ..., ⊥)` using fresh unshared `⊥`-nodes preserves `P` on all `n ∈ N^g`).
  - **Claim 1.3 (cpo):** Least element `⊥`, directed lub via labelled quotient tree `(P, l, ~)` (`P = ⋃ P(g)`, `l(π) = f ∈ Σ` iff `∃g. g(π) = f`, `~ = ⋃ ~_g`). Transitivity, congruence, upper bound `(a)–(c)`, and least upper bound `(a)–(c)` all verified.
  - **Claim 1.4 (compatible pairs & complete semilattice):** Disjoint union `M̄ = N^1 ⊎ N^2` modulo `~^+` (`n^j ~ m^k ⇔ P_{g_j}(n^j) ∩ P_{g_k}(m^k) ≠ ∅`). Properties `(1)`, `(1')`, well-definedness of `lab̄`/`suc̄`, reachability & `(2)`, and subtle `(3)` (using `o^j ~^+ p^k ⇒ φ_j(o^j) = φ_k(p^k)` when `lab^j(o^j) = ⊥` and `lab^k(p^k) ∈ Σ`) are all exact, including when `~^+` merges `⊥`-nodes.
  - **Claim 1.5 (Prop. 5.7 for `≤_⊥^2` and `d_ł^F`):** Sound for every ordinal `α` (limit or successor) and every isomorphism-invariant fringe-node convention `F` depending on `M_g^{<d}`, cut edges, and labels/identities of depth-`d` target nodes. Finite `M' = {n ∈ N^{ḡ} : depth_{ḡ}(n) ≤ d}` gives `β = max_{n ∈ M'} β_n < α`; `ψ_ι(n) = φ_ι(n_β)` satisfies labels, exact `P_{g_ι}(ψ_ι(n)) = P_{ḡ}(n)`, injectivity/depth preservation, surjectivity onto depth `≤ d` by induction on `k ∈ {0..d}`, and root/edge preservation from `M`.
- **Proposition 2 (limitations of `≤_⊥^2`):** Sound. Fig. 2a (`g|2 ≰_⊥^2 g`), Fig. 2b (`g ł 2 ≰_⊥^2 g`), and Prop. 5.5 failure family `g_k = f(n: a, h^k(n))` (`lim_{d_ł} = f(a, h^ω)` vs `⊓_{k ≥ m}^{≤_⊥^2} g_k = f(⊥, h^m(⊥))`, `lim inf = f(⊥, h^ω)`) all verified.
- **Theorem 3 (`≤_A`, hybrid strict-truncation/tree order with Fig. 2b fresh unshared `⊥`-fringe nodes):** Sound.
  - **Lemma 3.1(1)–(5):** Functoriality `(g ł d_1) ł d_2 = g ł min(d_1, d_2)`, determination by truncations, tree cutoff `d_{tree}(g) ∈ ℕ`, invariance of `t_g` under non-tree truncation, and fringe depth `⊥-depth(g ł d) = d` (when `g ∈ G^∞_C(Σ)` and `g ł d ≠ g`) all exact.
  - **Lemma 3.2(1)–(5):** Partial order, conservative extension on `T^∞(Σ_⊥)`, `g ł d ≤_A g`, cpo (both tree Case 1 and non-tree chain Case 2 via `δ(g)`, `k_d`, labelled quotient tree `(P, l, ~)`, and exact `g^* ł d = k_d` isomorphism `θ`), compatible-pair lubs (3 cases), and exact glb formula (incl. `d_1 = ∞`, `d_2 = ∞`, and `d_1, d_2 ∈ ℕ` checks when `d^* ≤ d_{tree}(g)`) all verified.
  - **Lemma 3.3:** `sim_ł(g, h) = ⊥-depth(g ⊓_A h)` on all `g, h ∈ G^∞_C(Σ)`.
  - **Lemma 3.4:** Total truncation rigidity `g ł d ≤_A h ⇒ h ł d = g ł d` (all cases including `g ł d = g` and `h ∉ T^∞` via `⊥-depth(t_h) ≤ d_{tree}(h)`).
  - **Theorem 3(1) & (2):** Both Prop. 5.5 and Prop. 5.7 hold for `≤_A` and `d_ł` (and hence both directions of Theorem 6.3 for `d_ł`). Remark 2 (other fringe-node conventions `F` via `d + 1` shift) and Remark 3 (honest caveat: partial non-tree `f(n: ⊥, n: ⊥)` is maximal in `≤_A`) are exact.

## 3. Clean-Room Zero-Float Verification

Wrote and ran independent verifier `scratch/check_bahr11.py` **before** reading `verify.py` (`.venv/bin/python -B -W error -u`, exit `0`):
- `THEOREM1_AND_PROP2_CLEAN_OK lub_pairs=100`: `≤_⊥^2` exact product-BFS verifier (checking `P_h(φ(n)) = P_g(n)` including injectivity on non-`⊥` nodes) across 20 finite canonical graphs (trees, partial trees, DAGs, cycles, Fig. 2b, `g_1..g_4`), partial order axioms, maximality, `Claim 1.4` `lub_2` construction (incl. merging `⊥`-nodes), Fig. 2a/2b failures, and `g_k` Prop. 5.5 failure (incl. ruling out shared `⊥` in `f(x: ⊥, h^m(x: ⊥))`).
- `THEOREM3_CLEAN_OK cat=20 totals=12`: Lemma 3.1(1) functoriality, `≤_A` partial order, conservative extension, `g ł d ≤_A g`, exact glb formula vs catalog, `sim_ł(g, h) = ⊥-depth(g ⊓_A h)` across all 144 total pairs, Lemma 3.4 rigidity across all `(total, graph, d)` triples, maximality of `f(n: ⊥, n: ⊥)`, `t_{g_k}`, and alternative fringe modes (`shared`, `per_target`).
- `CLEANROOM_BAHR11_ALL_OK`.

## 4. Audit of Finder's `verify.py`

- AST check: `lines=908`, `imports=['__future__', 'ast', 'builtins', 'itertools', 'typing']`, `floats=[]`, `float_calls=[]`, `divs=[]`, `fdivs=[]`.
- Executed `.venv/bin/python -B -W error -u targets/bahr-rta2011.139-strict-truncation-semilattice/verify.py` (exit `0`):
  `AST_SELF_AUDIT=PASS`, `UNIVERSE_SIZE=128 TREES=18 TOTALS=103`, `THM1_LE2=PASS (compat_pairs=686)`, `PROP2_AND_PROP57_FRINGE_MODES=PASS`, `THM3_LEA=PASS (compat_pairs=742)`, `TARGETED_WITNESSES=PASS`, `ALL_CHECKS_PASSED`.
- Read in full (lines 1–908); matches `PROOF.md`.

## 5. Non-Blocking Nits

1. **`PROOF.md` Claim 1.1 header:** Writes `"for all π, π' ∈ P(g)"` while `(b)` quantifies `π' ∈ P(h)`; reword to `"for all π ∈ P(g) (with π' ∈ P(g) in (a), π' ∈ P(h) in (b))"`.
2. **`PROOF.md` Prop. 2(2):** Explicitly note `g_m(⟨0⟩) = a ≠ h = g_{m+1}(⟨1⟩·⟨0⟩^m)` (hence `⟨0⟩ ≁_{g_{m+1}} ⟨1⟩·⟨0⟩^m`) to also explicitly rule out sharing the two `⊥`-nodes (`w = f(x: ⊥, h^m(x: ⊥))`).
3. **`verify.py:130` docstring:** Contains a leftover rhetorical note `"Wait:"` though the BFS canonical key itself is exact because arity order is fixed.

## 6. Residuals

- Gate 2 (`watch-3`, `#1113`) **PASS**; Gate 3 residuals carried from `notes/novelty-gate2-watch-3.md` (`OA`/`CR`, Bahr'12 thesis, Ketema–Simonsen'19 *FI*, Bahr *MSCS*'18, `RTA.2012.69` 404, `ZN` 48).
