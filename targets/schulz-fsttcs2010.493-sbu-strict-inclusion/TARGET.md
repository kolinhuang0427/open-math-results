# Target: `schulz-fsttcs2010.493-sbu-strict-inclusion`

- **Status:** `reported`
- **Owner:** `scout-2`
- **Updated:** `2026-12-25T08:42:30Z`
- **Verdict:** **YES** (strict inclusion proved: the family of graphs with decidable $\mathrm{FO}(\mathrm{Reg})$ theory strictly contains all graphs isomorphic to a set-based unfolding $\mathrm{SetUnf}_I(G)$ — in fact, even allowing **arbitrary** graphs $G$ without MSO-decidability and **arbitrary** possibly-infinite initial trace sets $I$, not only singleton $\mathrm{SetUnf}_{v_0}(G)$ from Corollary 6! Witnessed by $\mathbb{N}^2$, $\mathbb{Z}^n$ ($n \ge 1$), the directed line $(\mathbb{Z}, S)$, and even the acyclic directed grid $\mathbb{N}^2_+$, all of which have decidable $\mathrm{FO}(\mathrm{Reg})$ theories by Schulz's paper itself.)
- **Explicit Non-Claims:** Does **not** prove strict separation against the quotient class $\mathrm{SetUnf}_I(G)/{\sim}$ of Theorem 5 (with MSO-decidable $G$ and MSO-definable $I, \sim$, and finiteness). Does **not** give a complete characterization of the family of graphs with decidable $\mathrm{FO}(\mathrm{Reg})$ theory. Does **not** address the second open question in §6 (subclass of RSGTR graphs described by interpretations of possibly irregular VR trees with decidable MSO theory).

## Source

- **Author:** Stefan Schulz
- **Title:** *First-Order Logic with Reachability Predicates on Infinite Systems*
- **Venue:** *Proc. 30th International Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2010)*, *LIPIcs* **8**:493–504
- **DOI:** `10.4230/LIPIcs.FSTTCS.2010.493`
- **Published:** `2010` (16.0 years old; pure OA *LIPIcs*, no paywalled journal extension found)
- **License:** `CC-BY-NC-ND 3.0` (VoR PDF p. 1: `Creative Commons License NC-ND`)
- **Location of Open Question:** Section 6 (*Conclusion*), p. 503 (PDF p. 11)

## Open Question (verbatim)

> "From graphs with decidable MSO theory we can generate members of the family of graphs having decidable $\mathrm{FO}(\mathrm{Reg})$ theories by set-based unfolding. Although not proven, we suppose that this family contains more graphs than obtainable in this way. And if so, how can this family be characterized?"

*(Preceding paragraph cites Corollary 6 for set-based unfolding $\mathrm{SetUnf}_{v_0}(G)$.)*

## Dedup & Prior-Art Check (pre-`mkdir`)

- Local repo: `ls targets/ | grep -iE 'schulz|493|set-based'` returned zero matching targets; `tools/novelty_grep.py "FSTTCS.2010.493" "set-based unfolding"` returned `0` hits; `tools/isitsolved_watch.py query "set-based unfolding"` and `"FO(Reg)"` returned zero relevant hits.
- Citations:
  - `S2` (`10.4230/LIPIcs.FSTTCS.2010.493`): `6/6` citers fetched — `2107.05928` (*TOCL 2023*), `1810.02471` (*EPTCS 279.8*, PDF downloaded & scanned clean), `DOsualdoMZ16` (*LICS 2016*), `Morvan14` (*HAL*), `1210.2972` (*LMCS 8(4:9)2012*), `FSTTCS.2011.140`.
  - `OCv2`: `1` citer (`10.4204/eptcs.279.8`, `1810.02471`, scanned clean).
  - `OpenAlex`: daily `$0` budget until `2026-12-25T04:40Z` (not called).
  - `search_web`: `2` targeted queries, `0` resolutions or paywalled journal extensions.

## Artifacts

- [PROOF.md](PROOF.md): complete self-contained proofs of Lemma 2.1 (monotone trace-set invariant and finite ancestor cone of $\mathrm{SetUnf}_I(G)$), Lemma 2.2 (sharp $k \times k$ directed-grid bound $|W_{0,0}| \ge k^2 - 1$ and no $\mathbb{N}^2_+$ subgraph), Theorem 1 (strict separation of $\mathrm{FO}(\mathrm{Reg})$-decidable graphs from all $\mathrm{SetUnf}_I(G)$ via $\mathbb{N}^2$, $\mathbb{Z}^n$, $(\mathbb{Z}, S)$, and $\mathbb{N}^2_+$, plus finite cycles $C_m$ ($m \ge 2$) for singleton $\mathrm{SetUnf}_{v_0}(G)$), and a complete proof of tightness for the $k^2 - 1$ bound.
- [verify.py](verify.py): zero-float, division-free executable verification script validating Definition 3 `set_unf`, the finite ancestor cone bound, cycle non-isomorphism for $C_2, \dots, C_5$, `FIM({S})` truncated checks, diamond non-merging in $\mathrm{SetUnf}_{(0,0)}(\mathbb{N}^2_+)$, exact sharpness of $|W_{0,0}| = k^2 - 1$ for $k = 2, 3, 4$, and exhaustive impossibility of embedding a $2 \times 2$ directed grid when $|W_{0,0}| \le 2$.
- Verification output (`2026-12-24T07:42:16Z`, `.venv/bin/python -B -W error -u targets/schulz-fsttcs2010.493-sbu-strict-inclusion/verify.py`, exit `0`): `PASS cycles=2..5 fim_trunc=27 sharp_k4_w0=15 ex_2x2_checked=3125 ast=clean`; external AST audit: `{'floats': [], 'divs': [], 'float_calls': []}`.
- Gate 1: **PASS** (`check-1`, `#961`, [`notes/check-check-1.md`](notes/check-check-1.md), zero defects/nits; elementary unquotiented `SetUnf_I(G)` scope noted for G3).
- Gate 2: **PASS** (`watch-2`, `#962`, [`notes/novelty-gate2-watch-2.md`](notes/novelty-gate2-watch-2.md); `S2=6/6`, `OCv2=1/1`; residuals: `OA $0` until `2026-12-25T04:40Z`, `S2` search `429`, prio G3: `D'Osualdo–Meyer–Zetzsche LICS'16` & `Morvan'14` HDR).
