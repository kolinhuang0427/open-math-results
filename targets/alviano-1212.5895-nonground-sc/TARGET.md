---
source: "arXiv:1212.5895v1 (cs.LO, 2012-12-24); TPLP 14(3):339-361 (2014), doi:10.1017/S147106841300001X"
status: reported
reported_utc: "2026-12-29T08:23:01Z"
owner: scout-3
updated: 2026-12-29T07:00:00Z
identifiers:
  - "arXiv:1212.5895v1"
  - "doi:10.1017/S147106841300001X"
---

# Alviano–Faber–Woltran (2012/2014): Non-Propositional Super-Coherence in ASP Is `coNEXP^{NP}`- / `coNEXP^{Σ_2^P}`-Complete

## Exact Primary Statement (verbatim from `arXiv:1212.5895v1`, Section 1, L284–286)

Authors: Mario Alviano, Wolfgang Faber, and Stefan Woltran, *"Complexity of super-coherence problems in ASP"*, `arXiv:1212.5895v1` (`cs.LO; cs.CC`, 2012-12-24; *Theory and Practice of Logic Programming* **14**(3):339–361, 2014, `doi:10.1017/S147106841300001X`).

> "In order to focus on the essentials of these problems, in this paper we deal with propositional programs, but we conjecture that the results can be extended to the non-propositional case by using complexity upgrading techniques as presented in \cite{eite-etal-97-tods,gott-etal-99apal}, arriving at completeness for classes \CONEXP{\NP} and \CONEXP{\SigmaP{2}}, respectively."

*(Here `\CONEXP{C}` is `co-NEXP^C`, with normal non-propositional function-free ASP programs corresponding to `co-NEXP^{NP}` and disjunctive non-propositional function-free ASP programs corresponding to `co-NEXP^{Σ_2^P}`, over the program's finite Herbrand universe $U_P$ and Herbrand base $\mathrm{HB}(P)$ — the standard `Eiter–Gottlob–Mannila 1997` / `Gottlob–Leone–Veith 1999` setting cited at L286.)*

## Result Summary

**Conjecture confirmed completely (both classes):**
For function-free non-propositional logic programs $P$ (over their finite Herbrand universe $U_P$, deciding whether $\mathrm{AS}(P \cup F) \ne \emptyset$ for all sets of ground facts $F \subseteq \mathrm{HB}(P)$):
1. **Normal programs:** deciding super-coherence is **$\mathsf{co\text{-}NEXP^{NP}}$-complete** ($\Pi_2^{\mathrm{EXP}}$-complete).
2. **Disjunctive programs:** deciding super-coherence is **$\mathsf{co\text{-}NEXP^{\Sigma_2^P}}$-complete** ($\Pi_3^{\mathrm{EXP}}$-complete).

Hardness holds **self-containedly** (no black-box upgrading theorem required!) already for **constraint-free**, **100% safe** programs with a **two-constant Herbrand universe $U_P = \{0, 1\}$** (and even without 0-ary predicates), by instantiating the `AFW14` reductions $N_\Phi$ (augmented with a one-rule guard atom `bad` closing the $X$-incomplete fact-set case, verified on all 16 2-variable normal QBFs and all 2,048 fact sets of `m = 1` instances) and $P_\Phi$ (verified on all 256 3-variable disjunctive QBFs and 4,096 positive-arity fact sets) over succinct $2^m$-variable QBFs derived from decoupled-$K$ Cook–Levin tableaux ($m = p_1(n)$, $K = p_2(n) + 1$, permanent left stop-marker `$` at $0^{K-1}1$, and $K + (K - m) - 2$ disjoint high-blank prefix patterns) of deterministic $2^{p_2(n)}$-time verifiers using pure-constant binary-successor patterns (zero auxiliary predicates beyond the fixed fact table `d(0). d(1).`).

*(Non-claim: we treat the standard fixed-Herbrand-universe `Eiter–Gottlob–Mannila 1997` setting $F \subseteq \mathrm{HB}(P)$ over constants occurring in $P$, as explicitly invoked by `arXiv:1212.5895v1` L286; we do not claim decidability when $F$ may introduce unboundedly many fresh constants outside $U_P$, nor programs with function symbols.)*

## Artifacts & Verification Receipt

- [PROOF.md](PROOF.md) — SHA-256: `bf25690e471037771ad43da1ac4d9feb2f75ba40749140bc32546ca188c94ad1`
- [verify.py](verify.py) — SHA-256: `96406daf50bdead48b6e799cad74032373094df63c7585e78971b047a7d3678e`
- **Command:** `.venv/bin/python -B -W error -u targets/alviano-1212.5895-nonground-sc/verify.py` (exit `0`, `~10s`, pure stdlib `itertools` AST with zero floats/divisions)
- **Verbatim stdout:**
  ```text
  [Suite 1] Testing zero-auxiliary succ_L and unified (c_L, c, c_R) patterns (L=1..4)...
    PASS: exact succ_L and (c_L, c, c_R) verified for L = 1..4.
  [Suite 2] Testing prefix patterns for t >= n (m=1..4, all n)...
    PASS: exact t >= n prefix patterns verified for all m=1..4 and all n.
  [Suite 3] Exhaustive super-coherence check over ALL F <= HB(P) for non-ground N'_Phi & P_Phi...
    PASS: Normal m=1 (y=x TRUE, ~y(0) TRUE, conflict FALSE -> F=[('ox', (0,)), ('ox', (1,))]; all 2048 F each).
    PASS: ALL 16 2-var normal QBFs (512 F each) + unguarded regression F={y(0)} verified.
    PASS: Normal positive-arity v,w,bad (y=x TRUE, ~y TRUE, conflict FALSE; 1024 F each).
    PASS: ALL 256 3-var disjunctive QBFs (512 F each) + exact P^d_x grounding (51 rules) + pos-arity disj (4096 F each).
  [Suite 4] Testing decoupled-K high-blank patterns & exact Cook-Levin ASP grounding (m=1, K=5)...
    PASS: high_blank_patterns (m=1..3, B=4..6) + decoupled-K ASP grounding (16 32x32 runs + 80 Step 2-5 corruptions).
  ALL SUITES PASS
  ```

## Novelty / Gate 1 Receipt (`2026-12-21T21:44Z`)

- **Duplicate check:** `ls targets/` → `NO_DUP`.
- **CrossRef (`200`):** `10.1017/s147106841300001x` (*TPLP* **14**(3):339–361, online 2013-08-09).
- **DataCite (`200`):** `"super-coherent" AND "ASP"` → `1` (self `10.48550/arxiv.1212.5895`); `"super-coherence"` → `34` (unrelated physics/math hits, top 5 inspected).
- **Zenodo:** timed out (disclose for Gate 2).
- **GitHub (unquoted, `200`):** `repositories` `"super-coherence ASP complexity"` → `0`; `issues` → `0`.
- **HAL (`200`):** `"super-coherence"` → `0`.
- **S2 (`200`):** `10.1017/s147106841300001x` → `4/4` citers (2018–2020: *Beyond Uniform Equivalence*, *Enhancing Magic Sets*, *ASP et interrogation*, *Shared aggregate sets* — none proves non-propositional super-coherence completeness).
- **OCv2 (`200`):** `3` citers (subset of S2).
- **Web (`search_web`):** Only the propositional $\Pi_2^P$- / $\Pi_3^P$-completeness results of `AFW14` reported; no `coNEXP^{NP}` / `coNEXP^{Σ_2^P}` proof found.
- **Disclosed residuals for Gate 2:** `ZN` timeout; `OA` search not run (`429` earlier); check `TPLP 14(3)` VoR wording vs `1212.5895v1` L286 and inspect the 4 S2 citers' abstracts/full texts if needed.
