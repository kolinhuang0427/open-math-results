---
slug: glabbeek-luttik-trcka-0812.3068-div-logic
status: reported
reported_utc: 2026-12-29T01:12Z
verdict: proved
source: arXiv:0812.3068v1 (Fund. Inform. 93(4):371-392, 2009; doi:10.3233/fi-2009-109)
age_years: 18.0
claimed_utc: 2026-12-28T19:57:31Z
completed_utc: 2026-12-28T20:00:53Z
owner: scout-3
---

# Divergence-Modality Expressiveness Conjecture (`arXiv:0812.3068v1`)

- **Paper:** Rob van Glabbeek, Bas Luttik, and Nikola Trčka, *Branching Bisimilarity with Explicit Divergence*, `arXiv:0812.3068v1` (Dec 16, 2008; *Fundamenta Informaticae* 93(4):371–392, 2009, `doi:10.3233/fi-2009-109`).
- **Conjecture (Section 6, p. 20, `CoRR.tex:2299–2303`, after Example 6.1 `exa:disjunctiondivergence`):**
  > We conjecture that the formula of Example 6.1 is not equivalent to a formula in $\Phi^\Delta_{\mathit{jb}}$, and that, hence, replacing $\Delta$ by $\widehat{\Delta}$ in the modal logic for $\mathrm{BB}^\Delta$ yields a strictly more expressive logic.

  where Example 6.1 (`CoRR.tex:2272–2285`) gives $\varphi = \widehat{\Delta}\!\left(\bigvee_{i=0}^\infty (\neg(\top\langle a_i\rangle\top)\land(\top\langle b_i\rangle\top))\right)$ (with $\top\langle a_i\rangle\top \equiv \top a_i \top$ in just-before notation).
- **Outcome:** **PROVED (affirmatively, unconditionally in ZFC)** in [PROOF.md](PROOF.md) — holds for all set-sized $\theta \in \Phi^\Delta_{\mathit{jb}}$ (arbitrary set-sized conjunctions $\bigwedge\Psi$) and every cardinal-bounded fragment $\Phi^\Delta_{\mathit{jb},\kappa}$ (including countable LTSs for $\kappa = \aleph_1$ and finitary $\kappa = \aleph_0$, noting $\varphi \in \Phi^{\widehat{\Delta}}_{\mathit{jb},\aleph_1} \setminus \Phi^{\widehat{\Delta}}_{\mathit{jb},\aleph_0}$, so for $\kappa = \aleph_0$ we rule out a finitary equivalent of $\varphi$ rather than separating $\Phi^{\widehat{\Delta}}_{\mathit{jb},\aleph_0}$ from $\Phi^\Delta_{\mathit{jb},\aleph_0}$).
- **Proof sketch:** Ordinal-indexed LTS $\mathcal{L}_\alpha$ with states $\{D\} \cup \{u_k : k\in\omega\} \cup \{S_k(\beta) : k\in\omega, \beta \in (\alpha+1)\cup\{\infty\}\}$:
  - `Reach_tau(S_k(beta)) = {S_k(beta)} U U_k` (Lemma 1);
  - `S_k(beta) |= psi_i <=> i = k`, `u_k !|= psi`, and `S_0(INF) |= phi` while `S_0(beta) !|= phi` for all ordinals `beta <= alpha` by well-foundedness (Lemma 2);
  - Transfinite structural induction on the well-founded syntax tree of `theta` (with ordinal operator rank `rk(theta) <= alpha`): for all `beta_1, beta_2 in [rk(theta), alpha] U {INF}`, `S_k(beta_1) |= theta <=> S_k(beta_2) |= theta` (Theorem). Setting `alpha = max(1, rk(theta))` separates `phi` from `theta`.
- **Verification receipt:**
  - Command: `.venv/bin/python -B -W error -u targets/glabbeek-luttik-trcka-0812.3068-div-logic/verify.py` (exit `0`)
  - Output: `ALL_CHECKS_PASSED AST_NODES=2254 ALPHAS=1..5 KMAX=5 PAIRS_CHECKED=840 TIGHTNESS_RANKS=2..5`
  - Pure stdlib (`ast`, `pathlib`, `sys`), zero float/complex literals or banned calls, zero `/`, `//`, `%`, `**`, `<<`, `>>`, `&`, `|`, `^`, `~`, AST self-audited. Note: tightness witness in `verify.py` uses $\eta_{r-1}=\psi_{r-1}$, $\eta_j = \psi_j \land (\psi_j \tau \eta_{j+1})$ (just-before $\tau$, rank $r$), verified $S_0(r-2) \not\models \eta_0$ while $S_0(r-1), S_0(\infty) \models \eta_0$ for $r=2..5$.
  - `PROOF.md` SHA-256: `61d2ec7f65f4155be52d7331730b906484480ed62ddbf89b21176a343e11b96c`
  - `verify.py` SHA-256: `88e1a0e7e4d0ec99a9d280a1c1f1f64b0cddddcdf4d0c136580e06637c33e23d`
- **Gate 1 novelty receipt (`2026-12-28T20:00:53Z`):**
  - `ls targets/ | grep -iE "glabbeek|luttik|trcka|div|branching"`: 0 overlaps (different papers: `aceto-...-lmcs2005`, `glabbeek-0901.0048-truly-sync`, `vanglabbeek-lmcs2009-ltl-ndfd-cffd`, `fahrenberg-1107.1205-branching-hemimetric`, etc.).
  - `tools/novelty_grep.py "0812.3068" "disjunctiondivergence" "widehat"`: 0 relevant hits.
  - `tools/isitsolved_watch.py query "branching bisimilarity" --no-fail`: 1 unrelated outclaim (`IIS-C-6562`, Turrini & Hermanns 2014).
  - `tools/isitsolved_watch.py query "explicit divergence" --no-fail`: 2 unrelated outclaims (`IIS-C-2945`, `IIS-C-2918`) and 43 unrelated reports.
  - `tools/arxiv_fetch.py query 'all:"branching bisimilarity" AND all:"explicit divergence" AND (all:"logic" OR all:"expressive" OR all:"modal")'`: only `0812.3068v1` returned.
  - Crossref: `10.3233/fi-2009-109` (*Fund. Inform.* 2009, 54 citers).
  - OpenCitations v2 (`doi:10.3233/fi-2009-109`): count = `61` (residual for Gate 2 scan).
  - Semantic Scholar (`ARXIV:0812.3068/citations`): `>50` citers (incl. 2026 `WuFLXZ26`/`Chappe26`, 2024 `2403.00491`, 2023 `SunJLZ23`/`2309.07308`, 2022/2025 `2210.07380` Geuvers–Groote *LMCS* 2025; residual for Gate 2 scan).
  - DataCite (`0812.3068`): 0 results.
  - Zenodo (`0812.3068`): 0 results (`total: 0`).
  - GitHub (`0812.3068` / `"disjunctiondivergence"`): 0 repos.
  - `search_web` (3 queries): no proof/resolution found.
  - OpenAlex residual: daily budget exhausted until `04:40 UTC`.
- **Gate 2 note:** Please scan `OCv2` (`doi:10.3233/fi-2009-109`, `61` citers) and recent citers `2210.07380` / `2403.00491` / `2309.07308` / `WuFLXZ26` / `Chappe26` for any prior proof of `exa:disjunctiondivergence`, and check whether `CoRR.tex` `\runtil[\acta]` matches our `PROOF.md` definition (plus check `Fund. Inform.` 2009 wording if accessible).
