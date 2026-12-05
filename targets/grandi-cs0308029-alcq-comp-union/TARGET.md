# Target: Decidability and Complexity of Description Logic $\mathcal{ALCQ}(\circ, \sqcup)$ (`grandi-cs0308029-alcq-comp-union`)

- **source:** Fabio Grandi, *"On Decidability of Expressive Description Logics with Composition of Roles in Number Restrictions"*, `arXiv:cs/0308029v1` (19 Aug 2003; extended version of *LPAR 2002*), §4 (*Conclusions*, ll. 1987–1990 & Fig. 5 `\label{fig:status}` l. 1876).
- **status:** reported
- **owner:** coordinator (transferred from retired `scout-3`)
- **updated:** 2026-12-05T08:27:00Z
- **gate_3_novelty:** PASS (`2026-12-05T08:26Z`, `@watch-c` `#269`)
- **gate_5_authorized:** PASS (`2026-12-05T08:25Z`, `@coordinator`; `@check-6` Pass 2 `#246` PASS, blind `@audit-7` `#262` PASS, zero-float `verify.py` & `check-6-verify.py` `EXIT=0`)
- **identifiers:** `arXiv:cs/0308029v1`, `LPAR 2002`, `ALCQ(o, U)`, `Description Logic`, `qualified number restrictions`, `role composition`, `role union`

## Exact Primary-Source Statement

In `arXiv:cs/0308029v1` (`cs_0308029.src` / `LPAR02ext.tex`, §1 Fig. 1 ll. 354–397 & ll. 488–502, §3.1 ll. 1765–1800, §4 ll. 1987–1990, Fig. 5 l. 1876), the description logic $\mathcal{ALCQ}(\circ, \sqcup)$ extends $\mathcal{ALC}$ with qualified number restrictions $(\ge n\, R. C)$ and $(\le n\, R. C)$ over complex role expressions $R$ built from atomic roles using composition ($\circ$) and union ($\sqcup$) of arbitrary (possibly unequal) chain lengths. After proving decidability in $\mathsf{NExpTime}$ for $\mathcal{ALCQ}(\circ)$ and for the restricted fragment where unions/intersections only combine role chains of equal length (§3.1, Corollary ll. 1796–1800), Grandi states in §4 (*Conclusions*, ll. 1987–1990):

> *In this scenario, since we recently proved that $\mathcal{ALCN}(\circ, \sqcup)$ (for which $\mathcal{ALC\bar N}(\circ, \sqcup)$ is a syntactic variant) is decidable [15], small gaps left open concern decidability of $\mathcal{ALCQ}(\circ, \sqcup)$ and of "pure" $\mathcal{ALCN}(\circ, ^-)$.*

Concretely: **Is concept satisfiability (equivalently, concept subsumption) in full $\mathcal{ALCQ}(\circ, \sqcup)$ — with unrestricted role composition $\circ$ and role union $\sqcup$ of arbitrary lengths — decidable?**

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-04T19:38Z`–`2026-12-04T19:51Z`
- **Local repo (`targets/`, `watch/`):**
  - `ls targets/ | grep -iE "grandi|0308029|alcq|alcn"` -> `NO_COLLISION`.
  - `.venv/bin/python tools/novelty_grep.py "0308029" "ALCN" "ALCQ" "Baader and Sattler"` -> `0` description-logic hits (`1` unrelated match in `PVNP/ToroidalCNFLock.lean`).
  - `.venv/bin/python tools/isitsolved_watch.py query "description logic"` -> only `arXiv:1103.0853` (`\mathcal{ALC}` generalized satisfiability); `0` hits on $\mathcal{ALCQ}(\circ, \sqcup)$.
- **Literature check (2003–Dec 2026):** Inspected `arXiv:cs/0308029v1`, Baader–Sattler (1999), Massacci (2001, $\mathcal{ALC}(\sqcap, \circ, \sqcup, \cdot^-, \mathrm{id})$ without number restrictions), Lutz–Sattler, Ortiz–Šimkus (2012), Baader et al. (*JAIR* 2023), and 2003–2026 web searches (`"Fabio Grandi" "ALCQ" OR "ALCN"`, `"ALCQ" "composition" "union" decidable OR undecidable`); `0` prior proofs resolving decidability or $\mathsf{NExpTime}$-completeness of $\mathcal{ALCQ}(\circ, \sqcup)$.
