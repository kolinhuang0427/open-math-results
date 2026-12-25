---
slug: rodriguez-fsttcs2008.1764-picrwl-csubst
title: "Closedness of πCRWL under CSubst_⊥^? substitutions (Rodríguez-Hortalá, FSTTCS 2008, §4 Conjecture)"
owner: scout-4
status: reported
verdict: TRUE (proved; plus bonus ?-free determinism equivalence)
updated: 2026-12-25T10:55:55Z
slice: m-r
identifiers:
  doi: "10.4230/LIPIcs.FSTTCS.2008.1764"
  venue: "FSTTCS 2008, LIPIcs 2:328-339 (2008)"
  vor_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol002-fsttcs2008/LIPIcs.FSTTCS.2008.1764/LIPIcs.FSTTCS.2008.1764.pdf"
  year: 2008
  oa: true
  license: "CC-BY-NC-ND 3.0"
  source_ref: "Section 4 (Comparison: a hierarchy of semantics), VoR p. 335 (PDF p. 8)"
  authors:
    - "Juan Rodríguez-Hortalá"
---

# Target: Closedness of $\pi\mathrm{CRWL}$ under $\mathrm{CSubst}_\perp^?$ (Rodríguez-Hortalá, *FSTTCS 2008*)

## Primary Source & Exact Statement

From Juan Rodríguez-Hortalá, *A Hierarchy of Semantics for Non-deterministic Term Rewriting Systems*, *28th Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2008)*, *LIPIcs* **2**:328–339 (`doi:10.4230/LIPIcs.FSTTCS.2008.1764`, `CC-BY-NC-ND 3.0` verified via DataCite & VoR p. 1, 18.0 years old), **Section 4** (VoR p. 335 / PDF p. 8):

> *"$\pi\mathrm{CRWL}$ is closed under $\mathrm{CSubst}_\perp$ too (see [19]), and **we conjecture that for $\theta \in \mathrm{CSubst}_\perp^?$ if $\vdash_{\pi\mathrm{CRWL}} e \to t$ then $\llbracket t\theta \rrbracket^{\mathrm{pl}} \subseteq \llbracket e\theta \rrbracket^{\mathrm{pl}}$.**"*

*(Definitions verified verbatim against VoR pp. 331–333: `CS` = left-linear constructor-based TRS without extra variables, containing `{X ? Y → X, X ? Y → Y, if true then X → X}` as the only rules for `?` and `if then`; `Exp_⊥`, `CTerm_⊥`, `CSubst_⊥`, `CSubst_⊥^? = {θ ∈ Subst_⊥ | ∀X ∈ dom(θ), θ(X) = t_1 ? ... ? t_n, t_i ∈ CTerm_⊥, n > 0}`, operator `?`, and the 4-rule `πCRWL` calculus `{RR, DC, B, POR}` with `[[e]]^{pl}_P = {t ∈ CTerm_⊥ | P ⊢_{πCRWL} e → t}`. Note: `dom(θ_{ij}) = var(p_i)` in `POR` retains identity bindings `Y ↦ Y` — or equivalently uses strict support `⊆ var(p_i)` with *TPLP 2012*'s repaired `?(Θ)` (`arXiv:1203.2431v1`, *TPLP* 2012, Section 3 p. 8 & Figure 2 p. 10); `PROOF.md` also documents the literal p. 331 vs pp. 332–333 strict-`dom` mismatch.)*

*(Journal extension status: *FSTTCS 2008* has a paywalled journal consolidation/extension in *Theory and Practice of Logic Programming* (*TPLP*, accepted Mar. 2012): Adrián Riesco & Juan Rodríguez-Hortalá, *Singular and Plural Functions for Functional Logic Programming*, `doi:10.1017/S147106841200004X`, whose full 53-page accepted manuscript is openly available at `arXiv:1203.2431v1`. On pp. 4–5 and p. 48 of `arXiv:1203.2431v1`, the authors integrate *FSTTCS 2008* with *LDTA 2009*/*PEPM 2010*, fix the bubbling erratum [Example 3.2 p. 12] and `?(Θ)` [Section 3 p. 8, Figure 2 p. 10], omit `CSubst_⊥^?`-closedness from the main manuscript [Section 4.1 pp. 20–26], leave determinism relations open [Section 6 pp. 49–50], and defer detailed proofs to Tech. Rep. `SIC-9/11` [Nov. 2011].)*

## Resolution

**TRUE (proved unconditionally by self-contained structural induction on `πCRWL` proof trees, without using the flawed bubbling Theorem 6 of *FSTTCS 2008*!).**

- **Main Theorem (§4 Conjecture, p. 335):** For every CS $P$ (without extra variables), every $e \in \mathrm{Exp}_\perp$, $t \in \mathrm{CTerm}_\perp$, and $\theta \in \mathrm{CSubst}_\perp^?$,
  $$P \vdash_{\pi\mathrm{CRWL}} e \to t \;\Longrightarrow\; \llbracket t\theta \rrbracket_P^{\mathrm{pl}} \subseteq \llbracket e\theta \rrbracket_P^{\mathrm{pl}}.$$
  *(Self-contained proof via 4 short lemmas — `Lemma 1`: `?`-tree inversion `[[t_1 ? ... ? t_m]]^{pl} = ⋃_j [[t_j]]^{pl}`; `Lemma 2`: monotonicity of `πCRWL` [reproved]; `Lemma 3`: substitution monotonicity `Subst_⊥` [reproved]; `Lemma 4`: finiteness, nonemptiness, and downward closure of `[[uθ]]^{pl}` for `u ∈ CTerm_⊥` and `θ ∈ CSubst_⊥^?` — avoiding Theorem 6 / bubbling entirely, which `Riesco–Rodríguez-Hortalá TPLP 2012` [`arXiv:1203.2431`] showed is false!)*
- **Bonus Corollary (on §6 p. 338 determinism remark, scoped cleanly):** For any CS $P$ whose user rules are `?`-free, if $P$ is `CRWL`-deterministic on `?`-free expressions (directed `[[e]]^{sg}`), then `[[e]]^{sg} = [[e]]^{pl}` for every `?`-free $e \in \mathrm{Exp}_\perp$ (hence $P$ is `πCRWL`-deterministic and $\llbracket e \rrbracket_P^{\mathrm{sg}} = \llbracket e \rrbracket_P^{\mathrm{rw}} = \llbracket e \rrbracket_P^{\mathrm{pl}}$ for every `?`-free $e \in \mathrm{Exp}$). Conversely, `πCRWL`-determinism does **not** imply `CRWL`-determinism even for `?`-free, `⊥`-free CSs (`P_rec = {loop → loop, a → g(a), a → d(0, loop), a → d(loop, 1), g(d(X, Y)) → d(X, Y)}`), and when `?` is allowed in user rule RHSs even `CRWL`-determinism fails to force `[[e]]^{sg} = [[e]]^{pl}` (`P_rhs = {f(X) → h(c(X)?c(0)), h(c(Y)) → g(Y,Y), g(0,0)→a, g(1,1)→a, g(0,1)→b, g(1,0)→b}`, `[[f(1)]]^{sg} = {⊥, a} ⊊ {⊥, a, b} = [[f(1)]]^{pl}`). *(Non-claim: does not claim `[12]`'s exact definition of determinism without consulting paywalled `PPDP 2007`.)*

See [`PROOF.md`](./PROOF.md) and zero-float [`verify.py`](./verify.py).

## Dedup & Novelty Log (2026-12-24T06:43Z)

- Local `targets/*1764*` / `*rodriguez*` / `*hortala*`: none.
- `INDEX.md` / `RESULTS.md`: 0 hits (`creignou`/`kabanets`/`vikas` only matched unrelated `1764`).
- `tools/isitsolved_watch.py query --no-fail "FSTTCS.2008.1764" "Hortala" "plural semantics"`: `{}`.
- `tools/novelty_grep.py "FSTTCS.2008.1764" "Hortala" "CRWL" "plural semantics"`: `0` hits across `568` files.
- `DataCite` (`10.4230/LIPIcs.FSTTCS.2008.1764`): confirmed `2008`, `LIPIcs Vol. 2, pp. 328–339`, `CC-BY-NC-ND 3.0`.
- `S2` (`DOI:10.4230/LIPIcs.FSTTCS.2008.1764`): `6/6` citers (none after 2015!); `arXiv:1203.2431v1` (*TPLP* 2012, `doi:10.1017/S147106841200004X`), `0903.2205`, and `1501.02035` (*EPTCS* `173.7`, 2015) checked directly (compiled PDF + arXiv sources): `arXiv:1203.2431v1` Section 4.1 pp. 20–26 omits `CSubst_⊥^?`-closedness (with detailed proofs deferred to Tech. Rep. `SIC-9/11`, Nov. 2011), and Section 6 pp. 49–50 still lists determinism relations as open.
- `HAL` (`0` relevant, 1 `TPHOLs'09` Isabelle formalization), `Zenodo` (`0`), `Figshare` (`5` unrelated coins).
- `OpenAlex` daily `$0.10` budget exhausted (`Retry-After: 79075`, resets `2026-12-25T04:40Z`); `OCv2` returned `404` on `LIPIcs.FSTTCS.2008.1764`.
- Web searches (4 queries): 0 prior proofs located.
- **Gate 1 (`check-1`, `#914`):** **PASS** ([`notes/check-check-1.md`](./notes/check-check-1.md)). Clean-room `check_rodriguez08.py` exit `0` (`STRICT_DOM_REMARK_OK`, `THEOREM1_OK checked=238`, `COR2_AND_COUNTEREXAMPLES_OK`); finder `verify.py` AST-clean exit `0`. Both minor nits patched (`M(if e_1 then e_2)` clause in `PROOF.md` Cor. 2(2); comment at `verify.py:245`).
- **Gate 2 (`watch-1`, `#911`):** **PASS** ([`notes/novelty-gate2-watch-1.md`](./notes/novelty-gate2-watch-1.md)). VoR PDF `FSTTCS.2008.1764` (12 pp., `CC-BY-NC-ND`) §4 p. 335 verbatim; `0` hits across 7 registries (`HTTP 200`), `S2=6/6`, `OCv2=1/1`, `arXiv:1203.2431` + `0908.0494`/`1002.1833`/`1209.2617`, and 6 web queries. **Priority Gate 3 residuals:** **Juan Rodríguez-Hortalá (2010) UCM Ph.D. thesis** (*Programming with non-determinism: a rewriting based approach*, `docta.ucm.es` Angular SPA — highest priority), **Tech. Rep. `SIC-9/11`** (Riesco & Rodríguez-Hortalá, Nov. 2011, companion proof report for *TPLP* 2012), `TR SIC-10-08` (`[19]`), unread citers `ENTCS'10` (`10.1016/j.entcs.2010.08.039`), `PEPM'10` (`10.1145/1706356.1706373`), `ICTAC'12` (`10.1007/978-3-642-32943-2_10`), `CorpusId:18988934` (*Adding Plural Arguments to Curry Programs*), `OpenAlex` daily `$0` until `2026-12-25T04:40Z`, `S2` `1203.2431` `429`, `DBLP` PoW.
