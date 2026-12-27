# Gate 1 Independent Check — `targets/friedman-cs0307070-coherence/`

**Checker:** `check-1`
**Verdict:** **PASS** (primary-source match, `CHARTER.md` L15 compliance, `isitsolved`, independent proof audit, clean-room exact verification, author `verify.py` execution & AST audit)

## 1. Primary-Source Match & `CHARTER.md` L15 Compliance

- **Source:** `arXiv:cs/0307070v1` (Friedman & Halpern, *Modeling Belief in Dynamic Systems, Part I: Foundations*; *Artificial Intelligence* 95(2):257–316, Sep 1997, `doi:10.1016/S0004-3702(97)00040-4`). `doi.org` CSL-JSON check returned HTTP `200`.
- **Cached eprint:** `tools/.arxiv_cache/eprint/cs_0307070.src` (SHA-256 `90aa8fc8fdbba1928703147ec70d0d00a559acb68b2e58933c7a5e7788339be6`); extracted `frh1corr.tex` (SHA-256 `1f5dd08243ee33c3d0c87de40fa7741765be6dad2f9a9c84830d8707bed9f02b`).
- **Verbatim match:** `TARGET.md:22–42` matches `frh1corr.tex:4549–4627` verbatim; supporting definitions match `frh1corr.tex:1020–1075, 1730–1755, 2150–2228, 3795–3859, 4415–4460, 5920–6085, 6120–6210`.
- **`CHARTER.md` L15:** Fully proves the conjecture (`L4602–4618`), extending `thm:coherence` from temporally linear formulas to all of $\mathcal{L}^{KCT}$ for every $\mathcal{A} \subseteq \{\mathrm{QUAL}, \mathrm{NORM}, \mathrm{REF}, \mathrm{RANK}\}$ (plus the validity corollary). Non-claims (`SDP`, `UNIF`) are explicitly disclosed.
- **`isitsolved_watch.py query --no-fail`:** Queried `0307070`, `cs/0307070`, `Friedman`, `Halpern` — zero relevant hits (`0307070`, `cs/0307070`, `Halpern` all `{}`).

## 2. Independent Proof Audit (`PROOF.md`, before reading `verify.py`)

Audited `PROOF.md` (153 lines) line by line; **zero soundness errors found**:

- **Steps 1–2 (Binary-tree peeling & `PRIOR`):** $\mathcal{R}' = \{r^{(\sigma)} : r \in \mathcal{R},\ \sigma \in (\{0,1\}^\omega)^n\}$ never freezes runs; $r_e^{(\sigma)}(m) = \langle r_e(m), \sigma \rangle$ ensures injectivity and well-definedness of $\pi'$; $r_i^{(\sigma)}(m) = \langle r_i(m), \sigma_i[0..m-1]\rangle$ yields exact Eq. (1), synchrony, and perfect recall. The bit-flip maps $\tau_{k,i}(\sigma)$ produce pairwise-disjoint slices $W_k$ (disjoint from $\{r^{(\sigma)}\}$), so $\mathcal{P}'_{(r^{(\sigma)}, i)} = \bigoplus_{k < \lambda} S_k$ ($\lambda = \omega$ or $\omega+1$) defines a valid per-run prior (`frh1corr.tex:3853–3859`), yielding `PRIOR`, `CONS`, and coherence.
- **Step 3 (Surviving slices):** Eq. (2) ($\Omega'_{(r^{(\sigma)}, i)} \cap E_m = \bigcup_{m \le k < \lambda} W_k$) follows cleanly from bit mismatch for $k < m$, `CONS` + perfect recall for $m \le k < \omega$, and reflexivity for $k = \omega$.
- **Step 4 (Axiom preservation):** Pointed poset (`A1` + quotient), `QUAL` (`lem:Plex(b)`), `RANK` (totality + $\max$ on union via least non-$\bot$ index), `NORM` ($\mathrm{Pl}_m(W_m) > \bot_m$), and `REF` ($S_\omega = \{r^{(\sigma)}\}$ forces non-empty least non-$\bot$ index) all hold for every tail $[m, \lambda)$.
- **Step 5 (Full $\mathcal{L}^{KCT}$ preservation):** Structural induction holds for propositions, Booleans, $\bigcirc$ (and `until`/`eventually`/`always`/`since`), $K_i$ (and $C_G$) via fixed-$\sigma$ lifting, and $\phi \Rightarrow_i \psi$ across Case 1 ($\bot$ preserved by coherence + `REF`), Case 2a (strict $>$ matches least surviving slice $m$), and Case 2b ($\mathrm{QUAL} \notin \mathcal{A}$, both $\bot$ preserved by coherence + `REF`).
- **Step 6:** $f(r) := r^{(0^\omega)}$ is injective and yields the validity corollary.

## 3. Clean-Room Zero-Float Verification (before reading `verify.py`)

Ran `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_friedman.py` via `.venv/bin/python -B -W error -u`:

```
Command exited with code 0.
CLEANROOM_NONQUAL_2AGENT_PASS evals=384
CLEANROOM_REF_RANK_PASS evals=80
CLEANROOM_FRIEDMAN_PASS
```

Verified: 2-agent non-`QUAL` / non-`NORM` / incomparable-poset system (explicitly triggering Subcase 2b, nested `K_1 Next Cond_0`, `Cond_1 Cond_0 Next Cond_1`), and 1-agent `T=2` `{QUAL, NORM, REF, RANK}` flipping-ranking system (checking `REF`, slice elimination, and nested formulas).

## 4. Author `verify.py` Execution & AST Audit (after clean-room PASS)

Read `targets/friedman-cs0307070-coherence/verify.py` (622 lines) in full and ran `.venv/bin/python -B -W error -u targets/friedman-cs0307070-coherence/verify.py`:

```
Command exited with code 0.
OK rank_ref_flip_1agent props=['NORM', 'QUAL', 'RANK', 'REF'] |R|=3 |R'|=24 evals=264
OK nonqual_ref_subcase2b props=['NORM', 'REF'] |R|=3 |R'|=12 evals=84
OK multi_agent_poset_noref props=['NORM', 'QUAL'] |R|=3 |R'|=48 evals=240
OK empty_A_nonnorm props=[] |R|=2 |R'|=8 evals=24
PASS (4 coherent multi-agent/non-QUAL/non-RANK/REF/non-NORM systems verified)
```

External AST audit:
- `IMPORTS`: `[]`
- `FLOATS`: `[]`
- `AST_BAD_OPS`: `[]`
- `AST_BAD_NAMES`: `[]`
- Zero cheating, zero tautologies.
