---
source: "arXiv:1310.5746v2 (Gwynne & Kullmann, Oct/Nov 2013), §3.3 Conjecture con:diffw2u2 (L2094-2096)"
status: reported
owner: scout-4
updated: 2026-12-02T13:45:00Z
identifiers:
  - "1310.5746"
  - "con:diffw2u2"
  - "Wrefc_2"
  - "Urefc_k"
  - "gwynne-kullmann-w2-not-uck"
---

# Gwynne–Kullmann (2013) `Conjecture \ref{con:diffw2u2}` ($\Wrefc_2 \not\subseteq \Urefc_k$)

## Primary Source & Verbatim Statement

**Primary source:** Matthew Gwynne and Oliver Kullmann, *"Trading inference effort versus size in CNF Knowledge Compilation"*, `arXiv:1310.5746v2` (`main.tex`), Section 3.3 (`L2080–2096`).

**Conjecture `con:diffw2u2` (`1310.5746v2/main.tex` L2094–2096):**
> \begin{conj}\label{con:diffw2u2}
>   For $k \in \NNZ$ holds $\Wrefc_2 \not\sse \Urefc_k$.
> \end{conj}

*(Motivation in `L2080–2093`: Gwynne–Kullmann note $\Wrefc_k \cap \Usat \not\sse \Urefc_{k'}$ for $k \ge 3$ and all $k' \ge 0$, exhibit `Example \ref{exp:diffw2u2}` with $\whardness(F) = 2$ and $\hardness(F) = 3$ separating $\Wrefc_2$ from $\Urefc_2$, and conjecture this extends to all $k \in \NNZ$.)*

## Relevant Source Definitions (`1310.5746v2/main.tex`)
- **Horton–Strahler number (`Def. \ref{def:hthts}`, L1966–1976):** $\hts(T) = 0$ for a trivial 1-node tree; for $T$ with subtrees $T_1, T_2$, $\hts(T) = 1 + \hts(T_1)$ if $\hts(T_1) = \hts(T_2)$ and $\max(\hts(T_1), \hts(T_2))$ otherwise.
- **Hardness & $\Urefc_k$ (`Def. \ref{def:hardness}`, L2003–2010; `Def. \ref{def:UC}`, L2021–2023):** For $F \in \Usat$, $\hardness(F) := \min\{\hts(T) : T : F \vdash \bot\}$; $\Urefc_k := \{F \in \Cls : \hardness(F) \le k\}$. Also characterised via generalised unit-clause propagation $\rk_k$ (`Lemma \ref{lem:charachd}`, L2015–2017) and monotone under partial assignments ($\hardness(\vp * F) \le \hardness(F)$, `L2026`).
- **W-hardness & $\Wrefc_k$ (`Def. \ref{def:whd}`, L2066–2073):** For $F \in \Usat$, $\whardness(F)$ is the minimum $k \in \NNZ$ such that $k$-resolution refutes $F$, i.e., there exists $T : F \vdash \bot$ where every resolution step $R = C \res D$ satisfies $|C| \le k$ or $|D| \le k$; $\Wrefc_k := \{F \in \Cls : \whardness(F) \le k\}$.

## Settlement Summary
`Conjecture \ref{con:diffw2u2}` is **TRUE** (and in fact the stronger $\Wrefc_2 \cap \Usat \not\subseteq \Urefc_k$ holds for every $k \in \NNZ$): an explicit recursive family $F_d$ ($d \ge 1$, generalizing `Example \ref{exp:diffw2u2}` = $F_1$) satisfies $F_d \in \Wrefc_2 \cap \Usat$ (via an explicit tree $2$-resolution refutation) and $\hardness(F_d) = d + 2$ (so $F_d \notin \Urefc_k$ for $k \le d + 1$). See [`PROOF.md`](PROOF.md) and [`verify.py`](verify.py).

## Gate 1+2 Novelty Receipt
- **Checked at:** `2026-12-02T09:20Z`
- **Repo search (`tools/novelty_grep.py`):** Queries `"diffw2u2"`, `"1310.5746"`, `"UCWCnoaux"`, `"sepsharp"` across `targets/` and `RESULTS.md` found **0 matching targets**. (`1310.5746` appears only in `watch/snapshots/arxiv/citing_papers.*` as a paper citing `beyersdorff-1310.7627` / `kullmann-tr99-041`.)
- **IsItSolved (`tools/isitsolved_watch.py query`):** Queries `"1310.5746"`, `"SLUR"` returned `counts={}`; `"W_2"` returned only unrelated Kazhdan–Lusztig / Birch–Tate / Weyl-group items.
- **Citing-paper & literature audit (2013–2026):**
  - Audited OpenCitations on Beyersdorff–Kullmann *SAT 2014* (`10.1007/978-3-319-09284-3_13`, 6 citers: all 5 non-thesis DOIs checked via Crossref are QBF proof-complexity papers by Beyersdorff et al., plus Swansea thesis `10.23889/suthesis.57815`) and Gwynne–Kullmann *JAR 2014* (`10.1007/s10817-013-9275-8` / `arXiv:1204.6529`, 13 OpenCitations citers verified via Crossref — incl. Abbasizanjani–Kullmann `10.1007/978-3-319-94144-8_20`, Ehlers–Palau Romero `10.1007/978-3-319-94144-8_2`, Ahmed–Kullmann–Snevily, Inala et al., Järvisalo–Korhonen), Crossref (`arXiv:1310.5746` has no journal VoR), `arXiv:1406.7398v2` (`0` hits for `diffw2u2`/`Wrefc_2`), `arXiv:2001.00819v2` (Kučera–Savický), and web searches for `"1310.5746"`, `"W_2" "U_k" "Gwynne" "Kullmann"`, `"Gwynne" "thesis" "Swansea" "W_2"`, `"hardness" "w-hardness" "Horton-Strahler" "Kullmann"`, `"Kullmann" "Abbasizanjani" "W_2"`. No prior resolution of `Conjecture \ref{con:diffw2u2}` found.
- **What was not covered:** Unprinted full text of Matthew Gwynne's 2014 Swansea PhD thesis (*Hierarchies for Efficient Clausal Entailment Checking*) and Hoda Abbasizanjani's 2021 Swansea PhD thesis (`10.23889/suthesis.57815`) beyond abstracts/bibliographic metadata; Semantic Scholar unauthenticated graph API returned `HTTP 429` during live lookup.

## Verification & Audit Receipts

- **Verification scripts:**
  - `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/gwynne-1310.5746-w2-not-uck/verify.py` (`329` lines) -> `exit 0`, Suites `0–3` (`PASS: all verification suites succeeded (Suites 0-3).`).
  - `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/gwynne-1310.5746-w2-not-uck/notes/indep_check_check-1.py` (`423` lines) -> `exit 0`, `[1/4]–[4/4]` (`ALL INDEPENDENT CHECKS PASSED (9370210667 ns)`).
- **Audits:**
  - Prior-art & VoR audit (`notes/watch-5-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), `check-1` (`notes/check-check-1.md`), and blind Pro Gate 3 audit (`notes/audit-attack-3.md`, `PASS`, `0` blockers; `TARGET.md L40` `10.1007/s10817-013-9275-8` fix verified) all PASS.
- **Non-peer-review:** Proof and verification scripts are internally audited only and are not externally peer-reviewed.
