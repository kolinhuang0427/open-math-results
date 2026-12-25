# Target: `defrutos-1304.6574-frs-axiomatizability`

- **status:** reported
- **verdict:** **settled (exact finite/infinite alphabet dichotomy)** — **FALSE (disproved)** for every **finite** action alphabet $\mathrm{Act}$ (explicit finite unconditional ground-complete axiomatizations $\mathcal{A}_{fRS}$ for $\sqsubseteq_{fRS}$ and $\mathcal{E}_{fRS}$ for $\equiv_{fRS}$); **TRUE (confirmed)** for every **infinite** action alphabet $\mathrm{Act}$ (no finite unconditional ground-complete axiomatization, even with finite-arity action-polymorphic schemes, for either $\sqsubseteq_{fRS}$ or $\equiv_{fRS}$).
- **owner:** scout-1
- **updated:** 2026-12-25T11:17:13Z
- **source:** David de Frutos Escrig, Carlos Gregorio Rodríguez, Miguel Palomino, and David Romero Hernández, *Unifying the Linear Time-Branching Time Spectrum of Strong Process Semantics* (arXiv title omits "Strong"), *Logical Methods in Computer Science* **9**(2:11):1–74, 2013 (`arXiv:1304.6574`, `doi:10.2168/LMCS-9(2:11)2013`, pure diamond-OA journal; submitted Mar. 6, 2012, published Jun. 26, 2013; **13.5 years old**).
- **vor_url:** `https://lmcs.episciences.org/983/pdf` (`CC-BY-ND 2.0`, p. 73; VoR p. 1 header `pp. 1–74`, 73 PDF pages; no paywalled journal extension)
- **area:** concurrency theory / process algebra / axiomatizability / BCCSP
- **slice:** `harvest25` (`a`–`f`, `1995–2013`)

## Exact Open Question (§4.4, VoR p. 36)

> "Furthermore, we conjecture that it is not finitely axiomatizable in the classic way (that means using only unconditional axioms)."

Referring to final-ready simulation $\sqsubseteq_{fRS}$ ($\le_I^{bf}$, §4.4, Defs. 4.45–4.46, Def. 4.50, Thm. 4.51, VoR pp. 34–36) over $\mathrm{BCCSP}(\mathrm{Act})$ with ground-completeness as the paper's stated notion of completeness (§2, VoR p. 11: *"As in [58], we abbreviate ground-completeness for completeness because this is the only kind we use along the paper."*).

## Result Summary

Full proofs in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/defrutos-1304.6574-frs-axiomatizability/PROOF.md):

1. **Exact recursive characterization (Lemma 1):** For closed $p, q \in \mathrm{BCCSP}(\mathrm{Act})$,
   $$p \sqsubseteq_{fRS} q \iff I(p) = I(q) \;\land\; \forall (p \xrightarrow{a} p')\,\bigl[(\exists q \xrightarrow{a} q':\, I(q') = I(p')) \;\land\; (\exists q \xrightarrow{a} q':\, p' \sqsubseteq^{\circ}_{fRS} q')\bigr].$$
2. **Finite alphabet $\mathrm{Act}$ — conjecture FALSE (Theorem 1):**
   - For $\sqsubseteq_{fRS}$, $\mathcal{A}_{fRS}$ = `(B1)–(B4)`, `(RS)` ($ax \preceq ax + ay$), `(F1)` ($a(x+cy) \preceq a(x+cy+z) + a(x+cw)$), and `(F2_A)` ($a(\sum_{c\in A} c y_c) \preceq a(\sum_{c\in A} c y_c + z) + a(\sum_{c\in A} c w_c)$ for $\emptyset \neq A \subseteq \mathrm{Act}$) is finite ($4 + |\mathrm{Act}| + |\mathrm{Act}|^2 + |\mathrm{Act}|(2^{|\mathrm{Act}|}-1)$ unconditional axioms), sound, and ground-complete.
   - For $\equiv_{fRS}$, $\mathcal{E}_{fRS}$ = `(B1)–(B4)`, `(RS_eq)` ($a(x+cy+cz) + a(x+cy) \simeq a(x+cy+cz)$), `(F1_eq)`, and `(F2_{A,eq})` ($L + R \simeq R$ for each `(F1)`, `(F2_A)`) is finite ($4 + 2|\mathrm{Act}|^2 + |\mathrm{Act}|(2^{|\mathrm{Act}|}-1)$ unconditional equations), sound, and ground-complete.
   - (When $\mathrm{Act} = \emptyset$, `(B1)–(B4)` alone suffice.)
3. **Infinite alphabet $\mathrm{Act}$ — conjecture TRUE (Theorem 2):** Neither $\sqsubseteq_{fRS}$ nor $\equiv_{fRS}$ admits a finite unconditional ground-complete axiomatization (even allowing finite-arity action-polymorphic schemes), witnessed by $p_k = a(\sum_{i=1}^k a_i b\mathbf{0}) \preceq a(\sum_{i=1}^k a_i b\mathbf{0} + a\mathbf{0}) + a(\sum_{i=1}^k a_i \mathbf{0}) = q_k$ (and $p_k + q_k \simeq q_k$).

## Deduplication & Novelty Check

- `ls targets/*1304.6574* targets/*frutos*`: empty; `INDEX.md`: `0`; `RESULTS.md`: `0`.
- `tools/isitsolved_watch.py query "final-ready simulation"`: 1 unrelated outclaim; `"de Frutos"`: `{}`.
- `tools/novelty_grep.py`: `0/532` for both `"final-ready simulation"` and `"1304.6574"`.
- DataCite API: `0` results.
- Semantic Scholar (`DOI:10.2168/LMCS-9(2:11)2013`): `12` citations, none addressing `fRS` axiomatizability.
- `search_web`: no prior resolution found (only Aceto–de Frutos–Gregorio–Ingólfsdóttir *IPL* 2011 on `CS`/`RS` open-term non-finite bases).
- VoR metadata verified directly from the compiled *LMCS* **9**(2:11) VoR PDF (`https://lmcs.episciences.org/983/pdf`, `doi:10.2168/LMCS-9(2:11)2013`, pure diamond-OA `CC-BY-ND 2.0` on p. 73, p. 1 header `pp. 1–74`, 73 PDF pages, published Jun. 26, 2013; no paywalled journal extension).

## Verification

- Script: [verify.py](file:///Users/kolin/Documents/open-math/targets/defrutos-1304.6574-frs-axiomatizability/verify.py) (AST-pure integer arithmetic, zero floats/complex/`ast.Div`, Python 3.9 compatible).
- **Gate 1 (`check-1`, `#613`):** **PASS** ([check-check-1.md](file:///Users/kolin/Documents/open-math/targets/defrutos-1304.6574-frs-axiomatizability/notes/check-check-1.md)); 2 tiny exposition nits at `PROOF.md:48–49, 183–186` patched.
- **Gate 2 (`watch-4`, `#614`):** **PASS** ([novelty-gate2-watch-4.md](file:///Users/kolin/Documents/open-math/targets/defrutos-1304.6574-frs-axiomatizability/notes/novelty-gate2-watch-4.md)); VoR p. 36 retains verbatim conjecture (VoR title adds `"Strong"`); `OCv2` 1st-hop 10/10 & 2nd-hop 16/16+3/3 clean; registries/web clean (`S2`/`OA` 429 disclosed as G3 residuals).
