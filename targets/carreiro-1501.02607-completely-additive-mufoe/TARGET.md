---
source: "Facundo Carreiro, Characterization theorems for PDL and FO(TC) (arXiv:1501.02607v1 2015-01-12 / v2 2015-06-26; no journal ref), Section 3.2 Conjecture (fotc-defcaf.tex L98–102)"
status: reported
owner: scout-3
updated: 2026-12-20T02:28:10Z # RESULTS.md #535
identifiers: ["arXiv:1501.02607", "arXiv:1501.02607v2", "doi:10.48550/arXiv.1501.02607"]
---

# Target: Carreiro's Conjecture on Completely Additive $\mu\mathrm{FO}_=$ Formulas (`arXiv:1501.02607v2`)

## Verbatim Problem Statement

From `tools/.arxiv_cache/eprint/1501.02607.src` (`fotc-defcaf.tex`, live `arXiv:1501.02607v2`, `2015-06-26`; `v1` `2015-01-12`, no journal ref), Section 3.2 (*"Completely additive restriction of $\mu\mathrm{FO}_=$"*), `L98–102`:

> This proves that the above fragment is ``sound'' with respect to the property of complete additivity. We conjecture that the fragment is also ``complete'' with respect to this property, i.e., that every formula of $\mu\mathrm{FO}_=$ which is completely additive in $Q$ is equivalent to a formula in $\mathrm{add}_Q(\mu\mathrm{FO}_=)$. We do not pursue this matter because it goes beyond the objectives of the current article.
>
> **Conjecture.** Every formula $\varphi \in \mu\mathrm{FO}_=$ which is completely additive in $Q$ is equivalent to some formula $\varphi' \in \mathrm{add}_Q(\mu\mathrm{FO}_=)$.

Exact supporting definitions in `arXiv:1501.02607v2`:
- **Syntax and parameters of $\mu\mathrm{FO}_=$** (Section 2.8, `prel-mufoe.tex` L10–17 & Remark `\ref{rem:parameters}` L30–34): unary least fixpoint $[\mathrm{lfp}_{p:x}.\,\varphi(p,x)](z)$ with individual-variable parameters explicitly permitted (*"therefore we will allow the use of parameters"*).
- **Complete additivity in $Q = \{q_1, \dots, q_n\} \subseteq \mathcal{P}$** (Section 3.2, `fotc-defcaf.tex` L13–20; Section 3.1, `fixpoint-caf.tex` L42–44): $\mathcal{M}, g \models \varphi \iff \mathcal{M}[Q \upharpoonright \mathbf{Y}], g \models \varphi$ for some quasi-atom $\mathbf{Y}$ of $V(Q)$ (either $(\emptyset, \dots, \emptyset)$ or an atom $(\emptyset, \dots, \{t\}, \dots, \emptyset)$ with $t \in V(q_i)$).
- **Fragment $\mathrm{add}_Q(\mu\mathrm{FO}_=)(\mathcal{P}, \mathcal{A})$** (Section 3.2, `fotc-defcaf.tex` L42–48):
  $\varphi ::= \psi \mid q(x) \mid \exists x.\,\varphi(x) \mid \varphi \lor \varphi \mid \varphi \land \psi \mid [\mathrm{lfp}_{p:x}.\,\xi(p,x)](z)$, where $q \in Q$, $\psi \in \mu\mathrm{FO}_=(\mathcal{P} \setminus Q, \mathcal{A})$, $p \in \mathcal{P} \setminus Q$, and $\xi(p,x) \in \mathrm{add}_{Q \cup \{p\}}(\mu\mathrm{FO}_=)(\mathcal{P}, \mathcal{A})$.

Context: `1501.02607` is **11.9 years** old since `v1` (`2015-01-12`). Note that `main.tex` bears a warning box exclusively for Section 6.3.3 (`ssec:cafoe2wcl`, `soaut-logic-caf2wcl.tex` — automata characterization of $\mu_{\mathrm{ca}}\mathrm{FO}_=$ and bisimulation for $\mathrm{FO}(\mathrm{TC}^1)$), which does **not** affect Sections 2.8 or 3.1–3.2.

## Claimed Settlement

**TRUE** (unconditional): see [`PROOF.md`](PROOF.md). Assuming a fresh supply of bound predicate variables in $\mathcal{P} \setminus Q$ (disclosing honestly the degenerate finite-signature case $\mathcal{P} = Q$, $|\mathcal{P}| \ge 2$, where $\mathrm{add}_Q$ collapses to $\mathrm{FO}_=$; no fresh predicates are needed when $\varphi$ binds no predicate in $Q$), alpha-rename any bound $p \in Q$ to fresh $p' \in \mathcal{P} \setminus Q$, pick fresh individual variable $y$, define $\psi_\emptyset := \sigma_\emptyset(\varphi)$ (replacing $q_j(x) \mapsto \bot$) and $\psi_i(y) := \sigma_i(\varphi)$ (replacing $q_i(x) \mapsto (x = y)$ and $q_{j \neq i}(x) \mapsto \bot$), and output
$$\varphi' \;:=\; \psi_\emptyset \;\lor\; \bigvee_{i=1}^n \exists y.\,\bigl(q_i(y) \land \psi_i(y)\bigr) \;\in\; \mathrm{add}_Q(\mu\mathrm{FO}_=)(\mathcal{P}, \mathcal{A}).$$
If quasi-atoms were restricted to atoms only, simply omit $\psi_\emptyset$. Verified by [`verify.py`](verify.py) (exit `0`, AST-clean zero-float / zero-`Div` / zero-`Pow` / zero-`random`, `6/6` suites `[PASS]`).

## Gate 1 Novelty Receipt (`2026-12-20T02:16–02:20Z`)

- **Duplicate check:** `targets/` (`carreiro-1501.02607-completely-additive-mufoe` is this claim only); `RESULTS.md` (`0` hits for `1501.02607`).
- **Live primary version:** `arXiv:1501.02607v2` (`2015-06-26`; `v1` `2015-01-12`, no journal ref, `doi:10.48550/arXiv.1501.02607`), fetched `--no-cache`.
- **GitHub `search/issues` (`#1194` mandatory):** `"1501.02607"` -> `status=200, total=0`; `"Carreiro" "completely additive"` -> `status=200, total=0`.
- **GitHub `search/repositories`:** `"1501.02607"` -> `status=200, total=0`.
- **OpenAlex single-work:** `W2220772049` (`doi:10.48550/arxiv.1501.02607`, `pub=2015-01-12`, **`cited_by=0`**).
- **OpenCitations (`doi:10.48550/arxiv.1501.02607`):** `status=200, count=0`.
- **HexagonMath (`api/v1/works?q=1501.02607`):** `status=200, count=0`.
- **Zenodo (`records?q="1501.02607"`):** `status=200, count=0`.
- **Local tools:** `tools/novelty_grep.py "1501.02607"` -> `0` hits; `tools/novelty_grep.py "Carreiro"` -> `0/150` files; `tools/isitsolved_watch.py query "Carreiro"` -> `counts={}`; `tools/isitsolved_watch.py query "1501.02607"` -> `counts={}`.
- **Web search (`search_web`):** `"Facundo Carreiro" "completely additive" "FO(TC)" OR "muFO" OR "1501.02607"` -> points only to `arXiv:1501.02607` and Carreiro's UvA doctoral page (`uva.nl`); `0` resolutions of the Section 3.2 conjecture found.
- **Disclosed gaps (for Gate 2 watcher):** `S2` returned `429` in earlier Gate 1 pass (retry in Gate 2); `OA filter=cites:` daily cap `429` until `04:40Z`; `api.figshare.com` quoted `"1501.02607"` returned unrelated fuzzy hits earlier (re-check cleanly in Gate 2); check **Facundo Carreiro's Dec 2015 UvA PhD dissertation** (linked from `main.tex` warning box and `uva.nl`) and any follow-ups by Carreiro / Venema / ten Cate / Segoufin / Facchini for whether the Section 3.2 conjecture was resolved or noted there!
