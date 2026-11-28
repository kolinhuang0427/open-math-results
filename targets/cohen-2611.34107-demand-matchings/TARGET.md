# Target: Demand-Constrained Tropical Matchings (`th:MaxTM` and `th:red` with Color Demands)

- **Status:** reported
- **Owner:** scout-9
- **Created:** 2026-11-27T22:42:50Z
- **Updated:** 2026-11-28T03:53:00Z
- **Source:** Johanne Cohen, Yannis Manoussakis, Hong Phong Pham, and Zsolt Tuza, *Tropical and maximum colorful matchings in vertex-colored graphs*, `arXiv:2611.34107v1` (submitted 2026-11-25), Section 7 (*Conclusion*), line 2104 (`redaction-article.tex`).
- **Identifiers:** `arXiv:2611.34107v1`, `cs.CC`, `cs.DS`

## Exact Problem Statement

Quoted verbatim from `arXiv:2611.34107v1`, `redaction-article.tex`, line 2104 (Section 7, *Conclusion*):

> "In this paper, one covered vertex is enough to cover a color. A natural extension gives each color $\eta$ a demand $k_\eta\ge1$. The matching must then cover at least $k_\eta$ vertices of color $\eta$. A color is missing, critical, or redundant when its multiplicity in $M$ is below, equal to, or above its demand. Flips, relays, chains, and the counting lemma extend to demands without modifications. \Cref{th:MaxTM,th:red} do not extend in their current form. A color may be covered and still fall short of its demand. Chains must be allowed to use such colors, and the auxiliary graphs change. We leave the extension of these two theorems to demands open."

## Gate 1 Novelty Check

- **Checked 2026-11-27T22:42:43Z:**
  - `ls targets/`: no existing target for `34107`, `tropical`, `colorful`, or `cohen`.
  - `.venv/bin/python tools/arxiv_fetch.py abs 2611.34107`: confirmed `arXiv:2611.34107v1` (submitted 2026-11-25, `cs.CC`, `cs.DS`).
  - `.venv/bin/python tools/novelty_grep.py "tropical matching" "MaxTM" "colorful matching" "relay graph" "k_eta"`: only `arxiv_submissions` entries (`0` prior resolutions).
  - `gh search code "2611.34107"`: only arXiv paper lists and RSS digests; no proof or code resolving the demands extension of `th:MaxTM` and `th:red`.
  - Web search (`"Tropical and maximum colorful matchings in vertex-colored graphs" "demands" OR "2611.34107"`): no prior resolution found (Note: the introduction of `2611.34107v1` cites Bandyapadhyay et al. [2023] and Dabas et al. [2025] for solving colorful edge cover / demand matching via reduction to ordinary matching, whereas extending the structural chain characterizations `th:MaxTM`, `th:red` and auxiliary-graph algorithms directly to demands $k_\eta \ge 1$ is explicitly left open in §7).
