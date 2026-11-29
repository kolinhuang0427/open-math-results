---
source: arXiv:cs/0409015v1 (Cook–Thapen 2004 / ACM TOCL 2006, §1 L561-584)
status: reported
owner: attack-5
updated: 2026-11-29T19:09:00Z
identifiers: ["arXiv:cs/0409015", "doi:10.1145/1183278.1183283"]
---

# Target: Separating Strong $\Delta^b_1$-Comprehension from $C^0_2 = \Sigma^b_0\text{-LIND} + \mathrm{BB}(\Sigma^b_0)$ (`cook-2004-cs0409015-dcr-bb0`)

## Exact Quoted Problem Statement

From Stephen Cook and Neil Thapen, *"The strength of replacement in weak arithmetic"*, [arXiv:cs/0409015v1](https://arxiv.org/abs/cs/0409015) (LICS 2004; *ACM TOCL* 7(4):749–764, 2006), `tools/.arxiv_cache/eprint/cs_0409015/neil.tex` lines 561–584:

> "The theory of strong $\Db_1$ comprehension is like $\DCR$, except that rather than having a rule that if a formula is provably $\Db_1$ then comprehension holds for it, we have the ``$\Db_1$ comprehension axiom scheme''
> $$\A x (\phi(x) \leftrightarrow \neg \psi(x)) \implies \E w \as{i}{|a|} (\phi(i) \leftrightarrow (w)_i=1)$$
> where $\phi, \psi \in \Sb_1$ (and may contain other parameters); so comprehension holds for $\phi$ in a structure, if $\phi$ is $\Db_1$ in that structure.
> The question is raised in [Johannsen–Pollett 2000], whether this theory is strictly stronger than $\DCR$. We show that it is, under a cryptographic assumption. We consider a principle not shown on the diagram, which we call ``unique replacement''. We show that if RSA is secure against probabilistic polynomial time attack then $\PV$ does not prove unique replacement, and that it follows that $\PV$, and hence $\DCR$, does not prove the $\Db_1$ comprehension axiom scheme.
>
> We have not looked for a separation between this last theory and $\S^b_0-\LIND + \BB(\S^b_0)$."

## Origin Year & `P vs NP` / Bounded Arithmetic Connection

- **Origin year:** 2004 (`arXiv:cs/0409015v1`, LICS 2004; 22 years open).
- **Bounded Arithmetic / `TFNP` / `P vs NP` relevance:** Characterizes the exact gap between two canonical weakenings of $S^1_2$ around $\mathrm{TC}^0$ (`DCR` / $\mathrm{VTC}^0$) and $\mathrm{P}$ ($\mathrm{PV}$): the $\Delta^b_1$-comprehension axiom scheme ($\mathrm{NP}\cap\mathrm{coNP}$-style bit comprehension inside a structure) versus sharply bounded replacement $\mathrm{BB}(\Sigma^b_0)$ (whose provability in $\mathrm{PV}$ or $\mathrm{V}^0$ captures uniform $\mathrm{KPT}$ preimage collection and implies factoring/parity lower-bound breaks).

## Gate 1 Novelty Receipt (`2026-11-28T21:37:32Z`)

- `targets/` directory: no prior `cook-2004`, `thapen`, `dcr`, or `bb0` target.
- `tools/novelty_grep.py` & `tools/isitsolved_watch.py`: no match resolving strong $\Delta^b_1$-comprehension vs $C^0_2$ (`IIS-O-7255` lists bounded arithmetic separations as open).
- `gh search repos "Cook Thapen" "weak arithmetic"`, `"cs/0409015"`, `"Delta^b_1" "comprehension"`: 0 hits.
- Intervening literature (2004–2026): Johannsen–Pollett (`2000`, `2002`) introduced $\mathrm{DCR}$ and $C^0_2$ and showed $C^0_2$ is $\forall\Sigma^b_1$-conservative over $\mathrm{DCR}$; Nguyen / Cook–Nguyen (`2010`) established $\mathrm{VTC}^0 \equiv_{\mathrm{RSUV}} \mathrm{DCR}$; Cook–Thapen (`2004`/`2006`) separated strong $\Delta^b_1$-comprehension from $\mathrm{DCR}$ assuming RSA security, leaving its separation from $C^0_2 = \Sigma^b_0\text{-LIND} + \mathrm{BB}(\Sigma^b_0)$ open through 2026.

## Screening Summary & Verdict

- **Verified reduction & scripts (`exit 0`):**
  - Proved syntactically (and verified on `100/100` finite witness-encoding trials in [explore_dcr_vs_bb0.py](file:///Users/kev/Documents/open-math/targets/cook-2004-cs0409015-dcr-bb0/notes/explore_dcr_vs_bb0.py)) that **$C^0_2 \vdash \mathsf{str\text{-}\Delta^b_1\text{-CA}}$** (since $\mathrm{BB}(\Sigma^b_0)$ reduces $\Sigma^b_1$ formulas to strict $\Sigma^b_1$ and collects bit-tagged witnesses into a sequence), sharpening the open question to $\mathsf{str\text{-}\Delta^b_1\text{-CA}} \subsetneq^? C^0_2$ (whether `str-\Delta^b_1-CA` proves $\mathrm{BB}(\Sigma^b_0)$).
  - Showed via half-interval Rabin squaring ([test_half_rabin.py](file:///Users/kev/Documents/open-math/targets/cook-2004-cs0409015-dcr-bb0/notes/test_half_rabin.py): `72/72`, `609/609`, `2550/2550` 100% collision factoring) that `Cor 1292` strengthens from RSA to factoring, while `(\ref{compre})` evades direct KPT witnessing due to its unbounded universal hypothesis $\forall x(\phi(x)\leftrightarrow\neg\psi(x))$ (Detailed notes: [notes/scout-10-screen.md](file:///Users/kev/Documents/open-math/targets/cook-2004-cs0409015-dcr-bb0/notes/scout-10-screen.md)). *(Supersession note: the legacy RSA-to-factoring claim here and below is superseded by `PROOF.md` Corollary 3.2(2), which proves the exact KPT sorted-tuple query-factoring obstruction preventing that transfer.)*
- **Two-line verdict for triage:**
  1. Genuinely open 2004 problem (`arXiv:cs/0409015`); sharpened to $\mathsf{str\text{-}\Delta^b_1\text{-CA}} \subsetneq^? C^0_2$ by proving $C^0_2 \vdash \mathsf{str\text{-}\Delta^b_1\text{-CA}}$ syntactically and strengthening `Cor 1292` from RSA to factoring via half-interval Rabin squaring *(superseded by `PROOF.md` Cor. 3.2(2))*.
  2. Screening complete (`screened`): resolving the converse separation requires a model construction/forcing or relativized query separation respecting unbounded $\forall x(\phi(x)\leftrightarrow\neg\psi(x))$; moving to an older 1990s problem next.

## Resolution

Settled across syntactic inclusion, relativized separation, and unrelativized structural barriers in `PROOF.md` (Pass-2 audited PASS in `AUDIT.md`, verified zero-float in `verify.py` Suites 1–5 & `notes/indep_check_check-3.py` Checks 1–3, Gate 3 novelty PASS in `notes/novelty-gate3-watch-1.md`):
- **Theorem 1:** Unconditional syntactic inclusion $C^0_2 \vdash \mathsf{str\text{-}\Delta^b_1\text{-CA}}$ and $C^0_2(\alpha) \vdash \mathsf{str\text{-}\Delta^b_1\text{-CA}}(\alpha)$ for all general $\Sigma^b_1$ formulas.
- **Theorem 2:** Unconditional **relativized** separation $\mathrm{PV}(\alpha) + \mathsf{str\text{-}\Delta^b_1\text{-CA}}(\alpha) \not\vdash \mathrm{BB}(\alpha, \beta)$ for every unbounded nondecreasing $\mathrm{PV}$-definable $\beta(x) \le |x|$ via the Sample-Query Random-Variable Model $K(F_{\mathrm{samp}})$, establishing $T_{\mathrm{str}}(\alpha) \subsetneq C^0_2(\alpha)$ and $\mathrm{PV}(\alpha) + \mathsf{str\text{-}\Delta^b_1\text{-CA}}(\alpha) \subsetneq \mathrm{PV}(\alpha) + \mathrm{BB}(\Sigma^b_0(\alpha))$.
- **Theorem 3 & Open Scope:** Exact-$k$-to-$1$ replacement collapse (Prop. 3.1), constant-multiplicity barrier & exact KPT sorted-4-tuple/2-tuple query-factoring obstruction (Cor. 3.2), and Valiant–Vazirani simultaneous $\mathbb{F}_2$-affine-hash isolation equivalence over $\mathrm{PV} + \mathsf{str\text{-}\Delta^b_1\text{-CA}}$ (Prop. 3.3); the **unrelativized** separation $T_{\mathrm{str}} \not\vdash C^0_2$ remains open (`PROOF.md` §4.3).
