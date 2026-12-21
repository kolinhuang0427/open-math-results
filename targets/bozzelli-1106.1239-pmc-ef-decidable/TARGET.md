---
source: arXiv:1106.1239v1 (cs.LO, 2011); GandALF 2011, EPTCS 54:162–177
status: reported
owner: attack-1
started: "2026-12-21T21:54:26Z"
updated: "2026-12-21T22:30:49Z"
identifiers:
  - "arXiv:1106.1239v1"
  - "doi:10.4204/EPTCS.54.12"
  - "doi:10.48550/arXiv.1106.1239"
  - "OA:W2015563316"
---

# Bozzelli (2011): Decidability of Pushdown Module Checking with Imperfect Information for the `EF`-Fragment (`stable` OPDs with Visible Stack Content Depth)

## Verbatim Primary Statement

From `arXiv:1106.1239v1` (`GandalfPaper31.tex` L297–303, L649–650; *GandALF 2011*, *EPTCS* **54**:162–177, `doi:10.4204/EPTCS.54.12`, `comment: "In Proceedings GandALF 2011, arXiv:1106.0814"`):

> "An OPD $\mathcal{S} = \langle AP, Q, q_0, \Gamma, \flat, \Delta, \mu, Env\rangle$ is *stable* iff for all non-terminal pairs $(q_1, \gamma_1), (q_2, \gamma_2) \in Q \times (\Gamma \cup \{\flat\})$ s.t. $\mathrm{vis}(q_1) = \mathrm{vis}(q_2)$ and $\mathrm{vis}(\gamma_1) = \mathrm{vis}(\gamma_2)$, the following holds:
> - if $q_1 \to q'_1 \in \Delta$, then there is $q_2 \to q'_2 \in \Delta$ such that $\mathrm{vis}(q'_1) = \mathrm{vis}(q'_2)$;
> - if $q_1 \xrightarrow{\mathtt{push}(\gamma)} q'_1 \in \Delta$, then there is $q_2 \xrightarrow{\mathtt{push}(\gamma')} q'_2 \in \Delta$ such that $\mathrm{vis}(q'_1) = \mathrm{vis}(q'_2)$ and $\mathrm{vis}(\gamma) = \mathrm{vis}(\gamma')$;
> - if $q_1 \xrightarrow{\mathtt{pop}(\gamma_1)} q'_1 \in \Delta$, then there is $q_2 \xrightarrow{\mathtt{pop}(\gamma_2)} q'_2 \in \Delta$ such that $\mathrm{vis}(q'_1) = \mathrm{vis}(q'_2)$."
>
> "There is an intriguing question left open. We have shown the PMC with imperfect information for stable OPDs with visible stack content depth and having only environment configurations is undecidable for the fragment $\mathrm{CTL}(\mathbf{EF}, \mathbf{EX}, \mathbf{AG}, \mathbf{AX})$ of $\mathrm{CTL}$, and decidable for the fragments $\mathrm{ECTL}$ and $\mathrm{ACTL}$ of $\mathrm{CTL}$. Thus, it is open the decidability status of the problem above for the standard $\mathbf{EF}$-fragment of $\mathrm{CTL}$ (using just the temporal modality $\mathbf{EF}$ and its dual $\mathbf{AG}$). We conjecture that the problem is decidable."

## Metadata & Local Uniqueness Receipt (`2026-12-21T15:18:00Z`)

- arXiv API: `1106.1239v1`, published `2011-06-07`, *GandALF 2011*, *EPTCS* **54**:162–177 (`10.4204/EPTCS.54.12`), `comment: "In Proceedings GandALF 2011, arXiv:1106.0814"`.
- Local uniqueness: `ls targets/ | grep -iE "1106\.1239|bozzelli"` → `0` hits.

## Gate 1 Novelty Receipt (`2026-12-21T15:18:00Z`)

- **`S2 ARXIV:1106.1239`:** `8/8` (`2007–2024`: module checking of multi-agent systems, ATL/ATL*, uncertain agents, streaming rewriting games, quantitative games — none resolves `EF`-fragment decidability).
- **`DataCite` / `Zenodo`:** `"1106.1239"` → `DC 0`, `ZN 0`; `"pushdown module checking" AND "imperfect information"` → `DC 1` (self), `ZN 0`.
- **`arXiv`:** `all:"pushdown module checking" AND all:"imperfect information" AND (all:"EF" OR all:"fragment" OR all:"visible")` → `1` (self).
- **`novelty_grep.py` / `isitsolved_watch.py`:** `0` relevant hits.
- **`search_web`:** confirms `1106.1239` established `ECTL`/`ACTL` decidability and `CTL(EF, EX, AG, AX)` undecidability; no paper settling `CTL(EF, AG)` found.
- **Residual (Step-0/Gate 2):** Inspect `OCv2` for `10.4204/EPTCS.54.12` and check the `2020` *Module checking of pushdown multi-agent systems* citer.

## Settlement Summary (`attack-1`, `2026-12-21T22:07:19Z`)

- **Deliverables:** Self-contained disproof in [`PROOF.md`](./PROOF.md) (Theorem 1, Lemmas 1–3, Claims 3.1–3.2) + standalone stdlib-only exact-arithmetic zero-float verifier [`verify.py`](./verify.py) + Step-0 residual literature/bibliography audits [`notes/lit-step0-watch-3.md`](./notes/lit-step0-watch-3.md) and [`notes/lit-step0-bozzelli-lit.md`](./notes/lit-step0-bozzelli-lit.md).
- **Result (Theorem 1 — Disproves Bozzelli's Conjecture):** Pushdown module checking with imperfect information for stable OPDs with visible stack content depth and only environment configurations against the $\mathbf{EF}$-fragment $\mathrm{CTL}(\mathbf{EF}, \mathbf{AG})$ is **undecidable** — indeed $\mathrm{coRE}$-hard even in **program complexity** for a single fixed constant-size $\mathrm{CTL}(\mathbf{EF}, \mathbf{AG})$ formula $\varphi_{\mathrm{fixed}} = \neg\Phi$ over $14$ fixed atomic propositions, via a polynomial-time reduction $\mathcal{I} \mapsto \mathcal{S}(\mathcal{I})$ ($|Q| = 15 + 7(|P_1|+|P_2|) = O(|\mathcal{I}|)$) from the Post Correspondence Problem.
  - **Key Breakthrough:** Eliminates every $\mathbf{EX}$/$\mathbf{AX}$ occurrence in Bozzelli (2011) by replacing unique-main-path enforcement with a 6-clause pure $\mathrm{CTL}(\mathbf{EF}, \mathbf{AG})$ formula $\Psi_{\mathrm{master}}^{(t)}$ and a **Forward-Induction Extraction Lemma** (Lemma 3) that extracts a single valid factorization path $x_1 < x_2 < \dots < x_k$ ($\iota(x_r) = r$, $\word(x_r) = u^t_{i_r}$, $\suffix(x_k) = \varepsilon$) directly from *any* arbitrarily branching imperfect-information strategy tree.
- **Explicit Non-Claims:** No new claims for $\mathrm{ECTL}$, $\mathrm{ACTL}$, minimal-strategy satisfaction $\models_{r,\min}$, or fully visible stack content OPDs.
- **Mechanical Verification Receipt:** `.venv/bin/python -B -W error -u targets/bozzelli-1106.1239-pmc-ef-decidable/verify.py` exited `0` (`AST_BAD: []`, `ALL SUITES PASS` across all 5 suites: 5/5 OPD stability checks [1,657 non-terminal pairs], 3/3 full Phase-1+Phase-2 strategy trees passing all 3 axioms & literal $\Phi = \text{True} / \varphi_{\mathrm{fixed}} = \text{False}$, 7/7 unpruned exhaustive branching enumerations [49,345 trees] matching exact DP, 11/11 large branching traps + 1,860-tuple 2-sided unsolvable PCP sweep [0 joint SAT] + 500/500 random fuzz tests, and clause-necessity mutations for C3–C6).
- **Step-0 Residual Literature Receipt (`notes/lit-step0-bozzelli-lit.md`):** **`CLEAR`** (`novelty_grep`/`isitsolved_watch`/`DC`/`ZN`/`HAL`/`HX`/unquoted `GH`/`arXiv`/14 web queries; no journal version of Bozzelli 2011; `ALMSV 2013` full PDF scanned — leaves visible stack depth open; `S2 8/8` + `OCv2 4/4` + `ALMSV S2 40/40`; `atlas-lean` `#51871`/`#39182` only formalize 2011 results; residuals for `@watch-1`: `OA filter=cites:W2015563316 429` [2 pre-2020 recs], `ZN` timeout on `"10.4204/EPTCS.54.12"`, `DBLP` non-JSON).
