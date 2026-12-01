---
id: araujo-1511.03184-r-closure-strong-2-closure
title: Coincidence of R-Closure and Strong 2-Closure for Finite Permutation Groups
source: "João Araújo, Peter J. Cameron, Benjamin Steinberg (2015), 'Between primitive and 2-transitive: Synchronization and its friends', arXiv:1511.03184v1 Conjecture 7.1 (L3202–3205) / Problem 12.22 (L4351–4353); EMS Surveys in Math. Sci. 4(2):101–184 (2017)"
domain: math.GR / Finite Permutation Groups & Synchronization
status: reported
owner: scout-5
created: 2026-11-30
updated: 2026-12-01T13:38:00Z
---

# Target: `araujo-1511.03184-r-closure-strong-2-closure`

- **Status:** `reported`
- **Source:** João Araújo, Peter J. Cameron, Benjamin Steinberg, *"Between primitive and $2$-transitive: Synchronization and its friends"*, `arXiv:1511.03184v1` (2015-11-10), Section 7 (*Representation theory*), **Conjecture 7.1** (`SynchGroups.tex` `L3202–3205`, also restated as **Problem 12.22**, `L4351–4353`).
- **Published VoR:** *EMS Surveys in Mathematical Sciences* **4** (2017), no. 2, 101–184, `doi:10.4171/EMSS/4-2-1`.
- **Age:** 11 years old (`2015` arXiv / `2017` *EMSS*).
- **Subject:** Finite Permutation Groups / Representation Theory / Synchronization (`math.GR`, `math.CO`).

## Exact Statement (`SynchGroups.tex` `L3072–3079`, `L3123`, `L3202–3208`, `L4351–4353`)

Let $G \le \mathrm{Sym}(\Omega)$ be a finite permutation group on $\Omega$ (`|\Omega| = n`, `L3123`).
- The **strong $2$-closure** $G^{\{2\}}$ is the set of all permutations of $\Omega$ preserving the $G$-orbits on the set $\binom{\Omega}{2}$ of unordered $2$-element subsets of $\Omega$ (`L3031–3034`).
- For a field $\mathbb{F}$, the **$\mathbb{F}$-closure** $\overline{G}^{\mathbb{F}}$ consists of all permutations of $\Omega$ preserving every $\mathbb{F}G$-submodule of the permutation module $\mathbb{F}\Omega$ (`L3072–3079`).

**Conjecture 7.1 (`L3202–3205`):**
> *The $\mathbb{R}$-closure of a permutation group coincides with its strong $2$-closure.*

**Problem 12.22 (`L4351–4353`):**
> *Is it true that the $\mathbb{R}$-closure of a permutation group is equal to its strong $2$-closure?*

## Resolution Summary

We settle Conjecture 7.1 / Problem 12.22 completely for all finite permutation groups $G \le \mathrm{Sym}(\Omega)$ (`|\Omega| = n`):

1. **Exact General Identity (Theorem 1):** For every finite permutation group $G \le \mathrm{Sym}(\Omega)$,
   $$\overline{G}^{\mathbb{R}} = G^{\{2\}} \cap G^{(1)},$$
   where $G^{(1)} := \{\sigma \in \mathrm{Sym}(\Omega) : \sigma(\mathcal{O}) = \mathcal{O} \text{ for every } G\text{-orbit } \mathcal{O} \subseteq \Omega\}$ is the $1$-closure of $G$.
2. **Affirmative Settlement for $|\Omega| \ne 2$ and All Transitive Groups (Corollary 2):** For every finite permutation group $G \le \mathrm{Sym}(\Omega)$ that is either **transitive** (any $n \ge 1$) or acts on **$|\Omega| \ne 2$** points (including arbitrary intransitive groups with $n \ge 3$), every permutation preserving $G$-orbits on $\binom{\Omega}{2}$ automatically preserves $G$-orbits on $\Omega$ ($G^{\{2\}} \subseteq G^{(1)}$). Hence **$\overline{G}^{\mathbb{R}} = G^{\{2\}}$** unconditionally.
3. **Unique Degenerate Intransitive Exception (`|\Omega| = 2, G = \{\mathrm{id}\}`):** When $|\Omega| = 2$ and $G = \{\mathrm{id}\}$ (intransitive), $\binom{\Omega}{2}$ has only one element so $G^{\{2\}} = \mathrm{Sym}(\Omega)$ has order $2$, whereas $\mathbb{R}\Omega$ has $1$-dimensional $\mathbb{R}G$-submodules $\mathbb{R}e_1, \mathbb{R}e_2$ not preserved by $(1\,2)$, so $\overline{G}^{\mathbb{R}} = G^{(1)} = \{\mathrm{id}\}$ has order $1$. (This also clarifies the remark at `L3207` claiming the equality for multiplicity-free permutation characters: $G = \{\mathrm{id}\}$ on $|\Omega|=2$ has permutation character $2\cdot 1_G$, which is not multiplicity-free.)

## Scope & Access Disclosures

- **Primary source verified:** `arXiv:1511.03184v1` (`SynchGroups.tex` read and verified verbatim at `L33–50`, `L3012–3215`, `L4351–4353`). Note Section 11 (`L3936`) discusses infinite analogues separately, while Section 7 explicitly works over finite $\Omega$ with $|\Omega| = n$ (`L3123`).
- **Published VoR status:** Published in *EMS Surveys in Mathematical Sciences* **4**(2):101–184 (2017), `doi:10.4171/EMSS/4-2-1`; the publisher PDF endpoint returned HTTP 404 / subscription-gated HTML without institutional access, so exact theorem numbering (`Conjecture 7.1`, `Problem 12.22`) is cited from `arXiv:1511.03184v1`.
- **Novelty & non-peer-review:** Checked against OpenAlex (`83` citers of `1511.03184`), OpenCitations (`37` citers of `10.4171/EMSS/4-2-1`), Cameron's 2026 survey (`arXiv:2609.12811`), Bamberg–Lansdown (`arXiv:2407.07352` / *LAA* 2026), arXiv full-text queries, `novelty_grep.py`, `isitsolved_watch.py`, and web search; proof and `verify.py` are not externally peer-reviewed.
- **Verification & audit receipts (`status: reported`):** Pure-Python zero-float `verify.py` (Suites 0–4 `ALL VERIFICATION SUITES PASS`) and exact `Fraction` independent `notes/indep_check_check-3.py` (`INDEP_CHECK_3_ARAUJO_1511_03184_PASS`) exit `0` with clean ASTs; Gate 1+2 (`notes/check-check-3.md`), 2015–Nov 2026 prior-art & exact-model (`notes/watch-1-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), and blind Pro Gate 3 audit (`notes/audit-audit-2.md`, Pass 1 `PASS`, `0` blockers) all PASS.
