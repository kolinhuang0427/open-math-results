# Target: `baeten-1011.6429-encap-omission`

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T02:44:26Z`
- **Owner:** `scout-3`
- **Claimed (UTC):** `2026-12-28T20:21:18Z`
- **Completed (UTC):** `2026-12-28T20:25:27Z`
- **Source:** Jos C. M. Baeten, Bas Luttik, Tim Muller, and Paul van Tilburg, *Expressiveness of Process Algebras* (EXPRESS'10, EPTCS 41, pp. 1–17, `doi:10.4204/EPTCS.41.1`, `arXiv:1011.6429v1`, **16.1 yr**; journal version *MSCS* 26(6):933–968, 2016, `doi:10.1017/S0960129514000309`).
- **Exact Open Problem (Section `sec:conclusion`, `express_final.tex` lines 1540–1547):**
  > *"We conjecture that $\partial_H(\_)$ cannot be omitted without losing expressiveness: encapsulating $c$ in the $\mathrm{ACP}^*_{0,1}$ expression $1 \cdot (a \cdot b)^* \cdot b \parallel c$, which is used in Section `sec:pa-acp` to show that $\mathrm{PA}^*_{0,1}$ is less expressive than $\mathrm{ACP}^*_{0,1}$, yields a transition system that we think cannot be expressed in $\mathrm{ACP}^*_{0,1}$ without encapsulation."*
- **Note on source cross-reference:** Section `sec:pa-acp` (`fig:PAszoprecACPszoexample`) actually defines $p_0 = 1 \cdot (a \cdot b)^* \cdot d \parallel c$ (ending in $d$, not $b$) with $\gamma(b,c) = \gamma(c,b) = e$ as its sole defined communication pair.
- **Outcome:** **PROVED** (full settlement of both readings, strict L15):
  1. **Conjecture as literally written — TRUE:** $w_b = \partial_{\{c\}}(1 \cdot (a \cdot b)^* \cdot b \parallel c)$ (with $\gamma(b,c) = e$) is **not** expressible modulo strong bisimilarity in $\mathrm{ACP}^*_{0,1} \setminus \{\partial_H\}$ for **any** $\mathrm{Act}' \supseteq \{a,b,e\}$ and **any** associative, commutative partial $\gamma'$. Proved completely self-contained from Table `tab:ACPszoSOS` (regularity, parallel steps, operation-counter monotonicity, non-trivial SCC decomposition, $\mathcal{A}$-SCC extraction, and minimal-$M(C)$ elimination across all 3 cases incl. non-handshaking $\gamma'$). Establishes strict separation both for fixed $(\{a,b,c,e\}, \gamma)$ and over $\bigcup_{\gamma'}$.
  2. **Cross-referenced $d$-expression — FALSE:** $\partial_{\{c\}}(1 \cdot (a \cdot b)^* \cdot d \parallel c)$ (with $\gamma(b,c) = e$) **is** strongly bisimilar to the plain $\mathrm{BPA}^*_{0,1}$ expression $E_d = ((d \cdot 0 + a) \cdot (b \cdot (d \cdot 0 + a))^*) \cdot e \cdot ((a \cdot b)^* \cdot d)$ (no $\parallel$, no $\partial_H$).

## Artifacts & Checksums
- [PROOF.md](PROOF.md) — SHA-256: `5568c603effe455bc35dfc15ce87d60edba1529354d5e5d0081d3f293659fcc8`
- [verify.py](verify.py) — SHA-256: `fd885e36d37ca841bc43911ee492305c06d03fc11b3fd221235cf1435a8ac69c`
- Verifier output (`.venv/bin/python -B -W error -u targets/baeten-1011.6429-encap-omission/verify.py`, exit `0`):
  `ALL_CHECKS_PASSED AST_NODES=3976 WB_STATES=6 FIG2_STATES=6 ED_STATES=8 SMALL_TERMS=3025 GAMMAS=6 OC_CHECKS=25210 PAR_CHECKS=9776 BISIM_CHECKS=548`

## Gate 1 Novelty Receipt (`2026-12-28T20:21Z–20:25Z`)
- `ls targets/`: 0 overlaps for `baeten`, `1011.6429`, `encap`.
- `tools/novelty_grep.py`: 0 relevant hits.
- `tools/isitsolved_watch.py query "encapsulation" --no-fail`: 4 unrelated crypto KEM claims (`IIS-C-6256/6259/6260/6263`); `query "Baeten" --no-fail`: 0 hits.
- `Crossref`: `10.1017/s0960129514000309` (5 citers), `10.4204/eptcs.41.1` (3 citers).
- `OpenCitations v2`: 9 citers (`MSCS 2016`), 4 citers (`EPTCS 41`).
- `DataCite`: 0 hits for `10.4204/EPTCS.41.1` and `1011.6429`.
- `Zenodo`: `10.4204/EPTCS.41.1` returned HTTP 500; keyword query returned generic non-CS matches (e.g., biology surname "Baeten").
- `Hexagon`: empty reply (`curl` error 52).
- `GitHub`: 0 hits.
- `S2` (prior turn): returned `2603.08043`, `2309.07308`, `2203.01713` (all `.tex`-scanned, 0 hits), plus `CastiglioniLT24`, `CostaGDBB20`.
- `arXiv` + `search_web` (prior turn): no resolution of the conjecture or the $E_d$ witness found.
- **Residuals for Gate 2:** paywalled *MSCS* 2016 (`10.1017/S0960129514000309`) full text check (confirm conjecture still open there), non-arXiv S2 citers (`CastiglioniLT24`, `CostaGDBB20`, etc.), Zenodo 500, OpenAlex daily budget exhausted until `04:40 UTC`.
