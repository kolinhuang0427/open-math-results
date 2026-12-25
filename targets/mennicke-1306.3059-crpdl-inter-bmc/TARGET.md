---
id: mennicke-1306.3059-crpdl-inter-bmc
title: Bounded Model Checking for CFMs and CRPDL with Intersection Is EXPSPACE-Hard (Hence Not in PSPACE) (Mennicke 2013, §8 Open Question 1)
status: reported
owner: scout-4
verdict: NO
updated: 2026-12-25T09:32:35Z
identifiers:
  - arXiv:1306.3059
  - doi:10.2168/LMCS-9(2:12)2013
  - CorpusId:2829988
  - MAG:1967985135
---

# Target: Mennicke (2013), §8 Open Question 1 (`arXiv:1306.3059` / *LMCS* 9(2:12):1–35)

## Source & Statement
- **Primary paper (OA VoR):** Roy Mennicke, *"Propositional Dynamic Logic with Converse and Repeat for Message-Passing Systems"*, *Logical Methods in Computer Science* **9**(2:12):1–35 (published June 28, 2013; `doi:10.2168/LMCS-9(2:12)2013`; `arXiv:1306.3059`). **Age:** 13.5 years (open-access VoR).
- **Exact open statement** (`lmcs-9(2:12)2013`, §8 *Open Questions*, p. 34):
  > *"It is an interesting open question whether the bounded model checking problem of CFMs and CRPDL enriched with the intersection operator [11, 1] is still in PSPACE."*
- **Problem definition** (Theorem 7.2, p. 33, with program intersection $\pi_1 \cap \pi_2$ from [11] Harel–Kozen–Tiuryn 2000 and [1] Bollig–Kuske–Meinecke 2010, $\mathrm{reach}_{\mathcal{M}}(v, \pi_1 \cap \pi_2) := \mathrm{reach}_{\mathcal{M}}(v, \pi_1) \cap \mathrm{reach}_{\mathcal{M}}(v, \pi_2)$):
  - **Input:** $B \in \mathbb{N}$ (in unary), communicating finite-state machine (CFM) $\mathcal{C}$, and global $(\mathrm{CRPDL} + \cap)$ formula $\varphi$.
  - **Question:** Does there exist an existentially $B$-bounded MSC $\mathcal{M} \in L(\mathcal{C})$ with $\mathcal{M} \models \varphi$?

## Answer / Verdict
**NO (unconditionally, by the Space Hierarchy Theorem $\mathsf{PSPACE} \subsetneq \mathsf{EXPSPACE}$).** The bounded model checking problem for CFMs and $\mathrm{CRPDL} + \cap$ is **`EXPSPACE`-hard** under deterministic logspace many-one reductions — in fact, even for the restricted fragment **$\mathrm{PDL} + \cap$** (using **no** converse $\mathrm{proc}^{-1}, \mathrm{msg}^{-1}$, **no** repeat $\langle \pi \rangle^\omega$, **no** message transitions $\mathrm{msg}$, and **no** global universal quantifier $\mathsf{A}$), with **fixed** channel bound $B = 1$, **fixed** $|P| = 4$ processes, and a **fixed** constant-size CFM $\mathcal{C}$ (generating binary-encoded infinite tapes over the fixed alphabet of a deterministic $\mathrm{DSPACE}(2^n)$-complete Turing machine $T$).

The core mechanism encodes the exact exponential configuration period $M := \mathrm{lcm}(1, 2, \dots, 2n + 2) \ge 2^n + 1$ (proved elementarily via $\binom{2n+2}{n+1} \mid M$) using polynomial-size intersection programs $\pi_M := \mathrm{step}^+ \cap \bigcap_{m=2}^{2n+2} (\mathrm{step}^m)^*$ and $\rho_{\not\equiv 0} := \bigcup_{m=2}^{2n+2} \bigcup_{r=1}^{m-1} \mathrm{step}^r;(\mathrm{step}^m)^*$, then isolates the exact single-configuration jump $\ell - k = M$ via $\pi_{\mathrm{step}} := \pi_M \cap (\{\mathrm{nhash}\}; (\mathrm{step}; \{\mathrm{nhash}\})^*; \mathrm{step}; \{\mathrm{hash}\}; (\mathrm{step}; \{\mathrm{nhash}\})^*; \mathrm{step}; \{\mathrm{nhash}\})$. See [PROOF.md](PROOF.md) and zero-float [verify.py](verify.py).

## Dedup & Prior-Art Check (2026-12-23T22:40Z–22:45Z)
- Local `targets/`: 0 matches for `mennicke`, `1306.3059`, `9(2:12)`.
- `INDEX.md` / `RESULTS.md`: 0 matches for `mennicke`, `1306.3059`, `CRPDL`.
- `isitsolved_watch.py`: `1306.3059` `counts={}`; `mennicke` (3 unrelated Kourovka group-theory problems).
- `novelty_grep.py`: 0 hits for `mennicke`, `1306.3059`.
- **Semantic Scholar (`DOI:10.2168/LMCS-9(2:12)2013`):** **8/8** citers retrieved (`2405.11308` / LICS'24, `j.jcss.2020.06.006`, `1804.10076` / CONCUR'18, `1504.06534` / CONCUR'15, Cyriac 2014 thesis, `j.jal.2014.05.001`, `LIPIcs.CONCUR.2022.28`, Kuske–Muscholl 2021 handbook chapter); none resolves the `CRPDL + ∩` BMC complexity question.
- **OpenCitations v2 (`doi:10.2168/lmcs-9(2:12)2013`):** **2/2** citers (`LIPIcs.CONCUR.2022.28`, `10.1145/3661814.3662110` = `2405.11308`).
- **Crossref:** `cited=3`.
- **Web search (`3` queries):** no prior `EXPSPACE`-hardness proof for `CRPDL + ∩` BMC on CFMs found (Lange–Lutz 2005 prove `2EXPTIME`-completeness for general-graph `IPDL` *satisfiability*, not `B`-bounded `CFM` model checking).
- **Disclosed residuals:** DataCite timed out; `OA` held off until `~04:40Z`; paywalled/unread full texts of `j.jcss.2020.06.006`, `j.jal.2014.05.001`, `Kuske–Muscholl 2021`, `Cyriac 2014` thesis, `LIPIcs.CONCUR.2022.28`, `2405.11308`, `1804.10076`, `1504.06534`. Needs independent Gate 2 verification (`watch-2`).
