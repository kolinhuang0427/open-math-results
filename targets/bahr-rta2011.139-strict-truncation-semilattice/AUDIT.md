# Blind Adversarial Pro Audit — `bahr-rta2011.139-strict-truncation-semilattice`

**Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and compiled primary-source VoR PDFs; did not read `notes/` or edit target files).  
**Pass:** 2 (final)  
**Verdict:** **`PASS`**

All Pass-1 findings (`NEEDS_FIX` in `#2290`) have been cleanly and completely resolved by `scout-1` (`#2294`). Both complete semilattices (**Theorem 1** for `≤_⊥^2` and **Theorem 3** for the hybrid order `≤_A`) and the trade-off separation (**Proposition 2**) are mathematically sound, match the compiled *RTA 2011* (*LIPIcs* 10) VoR verbatim, have zero raw TeX/filename artifacts, pass AST and exact finite verification (`verify.py` exit `0`), and pass independent zero-shared-code verification across an unrestricted 568-graph universe (including 186 root-self-loop graphs with `d_{tree} = 0`).

---

## 1. Pass-2 Patch Verification (`#2294`)

Verified all five Pass-1 fixes directly in the updated files:
1. **`PROOF.md` §3 Remark 3 (L292–L298):** Replaced the Pass-1 false claim (`"if d ≤ 1, h ł d is a tree or ⊥"`) with a completely rigorous three-case proof of maximality of `g = f(n: ⊥, n: ⊥)` in `≤_A`: `d = 0` (`h ł 0 = ⊥ ≠ g`), `d = 1` (every depth-`1` node in `h ł_pre 1` is a fresh unshared fringe `⊥`-node of in-degree `1`, whereas `n` has depth `1` and in-degree `2`), and `d ≥ 2` (every node of `g` has depth `≤ 1 < d`, while fringe nodes of `h ł_pre d` have depth `d`, so `E_cut(h, d) = ∅`, `M_h^{<d} = N^h`, and `h = g`). **Verified.**
2. **`PROOF.md` §3 Lemma 3.4 (L261–L270):** Explicitly handles `d_{tree}(h) = 0` (`t_h = h ł 0 = ⊥`, giving a `⊥`-node at depth `0`) alongside `d_{tree}(h) ≥ 1` in both cases (`g ł d = g` at L265 and `g ł d ≠ g` with `d ≥ 1` at L267–L269). **Verified.**
3. **`PROOF.md` §1 Claim 1.2(2) (L73):** Tightened to note that for term trees `s, t`, `(b)` holds automatically while `(a)` reduces to `P(s) ⊆ P(t)` and follows from `(c)` by induction on `|π|` (matching *RTA 2011*, p. 148). **Verified.**
4. **`verify.py` L19 docstring:** Corrected to `t_{g_k} = f(a, h^{k-1}(bot)) (for k >= 2, f(bot, bot) for k = 1)`, matching both `PROOF.md` §2 and `verify.py` L740–L745. **Verified.**
5. **`TARGET.md` frontmatter:** Added explicit `vor_url: https://drops.dagstuhl.de/storage/00lipics/lipics-vol010-rta2011/LIPIcs.RTA.2011.139/LIPIcs.RTA.2011.139.pdf` while preserving `status: candidate`. **Verified.**

---

## 2. Primary-Source VoR & Journal-Extension Audit

### Compiled *RTA 2011* (*LIPIcs* 10) VoR PDF
- **Downloaded & inspected directly:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol010-rta2011/LIPIcs.RTA.2011.139/LIPIcs.RTA.2011.139.pdf` (16 pp., *LIPIcs* Vol. 10, pp. 139–154, `doi:10.4230/LIPIcs.RTA.2011.139`, SHA-256 `6f6a9d889085d63ce17e79ee8d823be48f2d02e78037d3abbb1a1b14e8ea7961`).
- **License:** `CC-BY-NC-ND 3.0 Unported` (confirmed on VoR PDF p. 1 / p. 139). Matches `TARGET.md`.
- **Verbatim open-problem quote (§7, VoR pp. 153–154, visually verified on PDF pp. 15–16):** Word-for-word match with `TARGET.md` (including original spelling *"Conceptionally"* and *"change the induced topology"*). The strict-truncation symbol visually rendered as a wriggly/slashed bar (`g ł d`, `d_ł`) is faithfully transcribed.
- **Proposition 5.7 quote (VoR p. 151):** Word-for-word match with `TARGET.md`.
- **All *RTA 2011* definitions, propositions, lemmas, figures, and pages cited in `PROOF.md`:** Verified directly against the compiled VoR PDF:
  - p. 140 & Def. 2.1 p. 142 (countable signature `Σ`, finite arities `ar(f) ∈ ℕ`, `suc: N → N^*`);
  - Def. 2.4 p. 142 (occurrences, depth, `∆-depth`, term tree);
  - Prop. 2.6 p. 143 (`∆`-homomorphisms form a preorder);
  - Lemma 3.2(a) p. 143, Lemma 3.4 p. 144, Cor. 3.5(ii) p. 144, Cor. 3.6 p. 144, Prop. 3.7 p. 144, Remark 3.8 p. 144;
  - Def. 3.9 & Lem. 3.10 p. 145 (labelled quotient trees);
  - §4 p. 146 (`≤_⊥^2` definition and rejection on Fig. 2a & Fig. 3c);
  - Prop. 4.8 p. 148 (Kahn & Plotkin complete semilattice criterion);
  - Def. 5.2 p. 149 & Fig. 2a–2b p. 150 (visually verified on PDF p. 12: `PROOF.md` §2 Fig. 2b graph `g = (r: f(u_3, u_1), u_1: h(u_2), u_2: h(u_3), u_3: h(a))` matches Fig. 2b identically);
  - Prop. 5.5 & Prop. 5.7 p. 151; Theorem 6.3 p. 153; §7 pp. 153–154.
- **Raw TeX / filename artifact check:** `grep -rnE '\\ref\{|\\label\{|\\cite\{|\.tex\b'` across `TARGET.md`, `PROOF.md`, `verify.py` returned **`0` hits**.

### Journal-Extension Status
- **Pure diamond-OA journal version verified directly:** Patrick Bahr, *"Modes of Convergence for Term Graph Rewriting"*, *LMCS* **8**(2:06):1–60 (2012), `doi:10.2168/LMCS-8(2:6)2012`, `arXiv:1205.0357`, `CC-BY-ND 2.0` (p. 60). Downloaded and inspected directly (p. 1 footnote: *"Parts of this paper have appeared in the proceedings of RTA 2011 [8]"*; §5 pp. 26–30, §6 pp. 30–35, §8–§10 pp. 40–53, Appendix A pp. 54–57).
- **No paywalled journal extension exists.** In *LMCS 2012*, Bahr renames `g|d` to rigid truncation `g‡d`, `g ł d` to simple truncation `g†d`, and `≤_⊥` to `≤_⊥^R`, and leaves the *RTA 2011* §7 p. 154 open problem unresolved (noting on p. 32 only that `g†d` corresponds to `≤_⊥^S` in *RTA 2012*, `doi:10.4230/LIPIcs.RTA.2012.69`, pure-OA *LIPIcs*).

---

## 3. Adversarial Step-by-Step Mathematical Audit

- **§0 Preliminaries (`PROOF.md` L11–L42):** All definitions match *RTA 2011* faithfully. For any isomorphism-invariant fringe-node convention `F` depending on `(M_g^{<d}, E_cut(g, d), depth-d target nodes/labels)`, fringe nodes in `g ł_F,pre e` always have depth `e` (even for partial graphs `g ∈ G^∞_C(Σ_⊥)`), so `g ł_F e = h ł_F e ⇒ g ł_F d = h ł_F d` for all `d ≤ e`, making `d_ł^F` an ultrametric with `sim_ł^F(g, h) ≥ d ⇔ g ł_F d = h ł_F d`. Finite branching and `Σ = ∅` are properly handled. **PASS.**
- **§1 Theorem 1 (`≤_⊥^2`, Claims 1.1–1.5):**
  - Claim 1.1 (quotient-tree characterisation), Claim 1.2 (partial order, conservative extension of `≤_⊥` on `T^∞(Σ_⊥)`, exact maximality of `G^∞_C(Σ)` for `Σ ≠ ∅`), and Claim 1.3 (cpo via `(P, l, ~)`) are completely rigorous.
  - Claim 1.4 (compatible-pair lub via `M̄/~^+`): verified `(1)`, `(1')`, well-definedness of `lab̄`/`suc̄`, reachability/`(2)`, and `(3)` including the inductive step when `lab^j(o^j) = ⊥` and `lab^k(p^k) ∈ Σ`. Complete semilattice follows via Prop. 4.8.
  - Claim 1.5 (Proposition 5.7 for `≤_⊥^2` and `d_ł^F`): verified for all non-zero ordinals `α`, arbitrary sequences in `G^∞_C(Σ_⊥)`, and arbitrary isomorphism-invariant fringe-node conventions `F`. **PASS.**
- **§2 Proposition 2 (Limitations of `≤_⊥^2`):** Fig. 2a (`g|2 ≰_⊥^2 g`), Fig. 2b (`g ł 2 ≰_⊥^2 g`), and the Prop. 5.5 failure family `g_k = f(n: a, h^k(n))` (`lim_{d_ł} g_k = f(a, h^ω)` vs `lim inf_{≤_⊥^2} g_k = f(⊥, h^ω)`) are completely rigorous against all candidate lower bounds (including cyclic/sharing graphs). **PASS.**
- **§3 Theorem 3 (`≤_A`, Lemmas 3.1–3.4, Theorem 3, Remarks 1–3):**
  - Lemma 3.1 (1)–(5) (functoriality, determination by truncations, tree cutoff `d_{tree}`, invariance of `t_g`, fringe depth for total graphs): rigorous even for partial graphs and root self-loops (`d_{tree} = 0`).
  - Lemma 3.2 (1)–(5) (partial order, conservative extension, `g ł d ≤_A g`, complete semilattice including directed-limit `(P, l, ~)` construction and `θ: M_{g^*}^{<d} → M_{k_d}^{<d}` bijection for partial/cyclic chains without maximum, and exact glb formula): completely rigorous.
  - Lemma 3.3 (`sim_ł(g, h) = ⊥-depth(g ⊓_A h)` on `G^∞_C(Σ)`) and Lemma 3.4 (total truncation rigidity, now explicitly covering `d_{tree}(h) = 0`): completely rigorous.
  - Theorem 3 (1)–(2) (both Proposition 5.5 and Proposition 5.7 for `≤_A` and `d_ł` over all non-zero ordinals `α`), Remark 1 (both directions of Theorem 6.3), Remark 2 (two-sided shift equivalence across arbitrary fringe-node conventions `F`), and Remark 3 (maximality of `g = f(n: ⊥, n: ⊥)` in `≤_A`): completely rigorous. **PASS.**

---

## 4. Computational Verification, AST Audit & Independent Zero-Shared-Code Check

### Target `verify.py` Execution (Pass-2 Verbatim Output)
Command: `.venv/bin/python -B -W error -u targets/bahr-rta2011.139-strict-truncation-semilattice/verify.py` (exit `0`):
```text
AST_SELF_AUDIT=PASS
UNIVERSE_SIZE=128 TREES=18 TOTALS=103
THM1_LE2=PASS (compat_pairs=686)
PROP2_AND_PROP57_FRINGE_MODES=PASS
THM3_LEA=PASS (compat_pairs=742)
TARGETED_WITNESSES=PASS
ALL_CHECKS_PASSED
```

### Independent AST Audit of `verify.py` (Pass 2)
- Audited all `905` lines via Python `ast.walk` for `float`, `complex`, `ast.Div`, `ast.FloorDiv`, `eval`, `exec`: **`hits = []`** (clean).
- TeX/filename grep across `TARGET.md`, `PROOF.md`, `verify.py`: **`0` hits** (`GREP_CLEAN=0_HITS`).

### Independent Zero-Shared-Code Verification (`/tmp/audit4_bahr_independent.py`)
Ran standalone zero-shared-code verifier `/tmp/audit4_bahr_independent.py` (pure integer/tuple/set/dict/bitmask logic, zero floats/division, 16s runtime, exit `0`):
```text
REMARK3_SELF_LOOP_CHECK=CONFIRMED_WORDING_SLIP_MAXIMALITY_TRUE
UNRESTRICTED_U=568 TREES=10 TOTALS=512 D_TREE_ZERO=186
INDEP_THM1_UNRESTRICTED=PASS
INDEP_THM3_AND_REMARK2_UNRESTRICTED=PASS
INDEP_PROP2_NON_TREE_CANDIDATES=PASS (checked=598)
INDEP_LEMMA32_CASE2_DIRECTED_LIMIT=PASS
ALL_INDEPENDENT_CHECKS_PASSED
```
Independently verified over all **568** canonical graphs with `|N| ≤ 3` over `{f/2, h/1, a/0, bot/0}` (unrestricted `f`-count, including **186** `d_{tree} = 0` self-loops): brute-force `≤_⊥^2` vs pumping-lemma bounded-path Claim 1.1 and independent `M̄/~^+` lubs; `≤_A` partial order, glbs, lubs, Lemma 3.3 across all 131,328 total pairs, Lemma 3.4 across all `512 × 568 × 5` triples, and Remark 2 shift equivalence across 5 fringe conventions (`fresh`, `shared`, `per_target`, `by_target_label`, `alt_odd_even`); Prop. 2 glb `w_1` against all **598** tree and non-tree/cyclic candidates with `|N| ≤ 4`; and Lemma 3.2(4) Case 2 `(P, l, ~)` reconstruction on an infinite partial cyclic chain with `d_{tree} = 0` and non-fringe `⊥`-nodes.
