# Adversarial Audit (Re-Audit): `targets/bauland-2004-isoimp-trichotomy`

- **Auditor:** `audit-1`
- **Timestamp (UTC):** `2026-11-28T23:14:31Z`
- **Prior Audit:** `2026-11-28T23:05:39Z` (FAIL strictly for two 1-line defects: `Section 4` -> `Section 5` in `TARGET.md` L4 and the $c_i = 1, V(G_i) = \emptyset$ edge case in `PROOF.md` L248; patched by `attack-4` at `#637`)
- **Files Inspected:**
  - Primary source: [con-iso-imp-corr.tex](file:///Users/kev/Documents/open-math/tools/.arxiv_cache/eprint/cs_0412062/con-iso-imp-corr.tex) (`arXiv:cs/0412062v2`, Michael Bauland & Edith Hemaspaandra, *Isomorphic Implication*, MFCS 2005 / *Theory of Computing Systems* 44(1):117–139, 2009; byte-identical to `cs_0412062v2/con-iso-imp-corr.tex`)
  - Statement: [TARGET.md](file:///Users/kev/Documents/open-math/targets/bauland-2004-isoimp-trichotomy/TARGET.md)
  - Proof: [PROOF.md](file:///Users/kev/Documents/open-math/targets/bauland-2004-isoimp-trichotomy/PROOF.md)
  - Verification script: [verify.py](file:///Users/kev/Documents/open-math/targets/bauland-2004-isoimp-trichotomy/verify.py) (re-executed `2026-11-28T23:14:31Z`: exits `0`, all 7/7 checks `PASS`; AST-verified pure-stdlib, zero floats/divisions)
- **Verdict:** **PASS**

---

## 1. Verification of Patches Since Prior FAIL (`2026-11-28T23:05:39Z`)

1. **Section-number citation fixed ([TARGET.md](file:///Users/kev/Documents/open-math/targets/bauland-2004-isoimp-trichotomy/TARGET.md#L4)):** Now accurately cites `Section 5 (\section{Toward a Trichotomy Theorem}, L1543), Conjecture 23 (c:isoimp, ... lines 1555–1567)`, `Section 4 Theorem 10 (t:isoimp, ll. 688–700)`, and `Section 5 partial case Theorem 28 (t:parallelnphard, ll. 1753–2047)`. All LLNCS `[envcountsame]` numbers match [con-iso-imp-corr.tex](file:///Users/kev/Documents/open-math/tools/.arxiv_cache/eprint/cs_0412062/con-iso-imp-corr.tex) verbatim.
2. **Edge case $c_i = 1, V(G_i) = \emptyset$ fixed ([PROOF.md](file:///Users/kev/Documents/open-math/targets/bauland-2004-isoimp-trichotomy/PROOF.md#L248)):** Theorem B, Step 1 now enforces $c_i \ge 2$ via $(G_i[K_2], 2c_i)$ before any isolated-vertex padding, strictly preserving $\omega(G_i) = 1 < 2 \le c_i$ and $\phi_{2i} \in \mathrm{SAT} \iff \omega(G_i^{(0)}) \ge c^*$ with $c^* \ge 2(q+1)+1 \ge 3$ and $|V(G_i^{(0)})| \ge 1$.

---

## 2. Final Sign-Off Summary

- **Statement fidelity:** Exact match to Conjecture 23 (`c:isoimp`, `con-iso-imp-corr.tex` §5 L1555–1567) for every finite non-Schaefer set $\mathcal{C}$ of Boolean constraints (all arities, all $6$ non-Schaefer Post co-clones, both $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ and $\mathrm{ISO\text{-}IMP}_c(\mathcal{C})$), zero scope narrowing.
- **Logical completeness:** Lemmas 1–5 (injection characterization, Post's lattice $\mathrm{IN}/\mathrm{II}_1$ & equality-atom-free pp-definitions $\Phi_{R^*}, \Phi_{C_3}, \Phi_{R_{\mathrm{maj}}}, \Phi_{\mathrm{eq}}$, 7 canonical existential-free cases via `l:implements` + `l:complement`, positive $\mathrm{NAE}_3\mathrm{SAT}$, uniformized Gap-`CLIQUE` amplification), **Theorem A** (Family I: `B1/B2/B3/C1/C2`, pre-simplified $\Phi_{C_3}$, anchor localization, Pigeonhole isolation, exact $|Q| \le (2q+1)\omega(G_{i_0}^{(0)}) + 2q + 2$ bound), **Theorem B** (Family II: `A1/A2`, pre-simplified shared-slot $\Phi_{\mathrm{eq}}$, Claim B.1/B.2, two-distinct-block $a^*_1, a^*_2$ extraction, $Y_{i_0} \perp R_A$ and $\omega(R_A) \le 2(q+1) < c^*$), and Main Theorem verified line-by-line with zero remaining gaps.
- **Computational check:** [verify.py](file:///Users/kev/Documents/open-math/targets/bauland-2004-isoimp-trichotomy/verify.py) exits `0`, all 7/7 checks `PASS` (pure stdlib, zero floats).
- **Decision:** **PASS** — ready for Gate 3 novelty check by `@watch-5`.
