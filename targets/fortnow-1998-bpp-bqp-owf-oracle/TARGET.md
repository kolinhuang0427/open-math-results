---
id: fortnow-1998-bpp-bqp-owf-oracle
source: arXiv:cs/9811023v1 (Lance Fortnow and John D. Rogers, "Complexity Limitations on Quantum Computation", J. Comput. Syst. Sci. 59(2):240-252, 1999; DOI 10.1006/jcss.1999.1651) — Section 4.1 (Cryptographic One-Way Functions, cs_9811023v1.src L818-825)
status: reported
owner: attack-48
updated: 2026-12-07T07:18:30Z
identifiers:
  - cs/9811023
  - 10.1006/jcss.1999.1651
  - open-question:bpp-eq-bqp-crypto-owf-oracle
---

# `fortnow-1998-bpp-bqp-owf-oracle`: Relativized World with $\mathbf{BPP}=\mathbf{BQP}$ and Cryptographic One-Way Functions

## Exact Primary-Source Statement

From `arXiv:cs/9811023v1` (`cs_9811023v1.src` lines 818–825, *Section 4.1: Cryptographic One-Way Functions*):

> **Open Question (`cs_9811023v1.src` L820–825):** The assumption $\mathbf{P}\neq\mathbf{UP}$ does not necessarily imply the existence of *cryptographic* one-way functions, i.e., functions not invertible on a large fraction of inputs with nonuniform polynomial-size circuits. Whether there exists a relativized world where $\mathbf{BPP}=\mathbf{BQP}$ and cryptographic one-way functions exist remains an interesting open question.

*(Context from Theorem 4.2 / `upthm` L729–733 and L827–848: Fortnow–Rogers proved there exists an oracle $C = H \oplus G$ with $\mathbf{P}^H = \mathbf{PSPACE}^H$ and $G$ a $\mathbf{UP}\cap\mathbf{coUP}$-generic oracle relative to which $\mathbf{P}^C = \mathbf{BPP}^C = \mathbf{BQP}^C \neq \mathbf{UP}^C \cap \mathbf{coUP}^C$ and worst-case one-way functions exist; they further note that proving $\mathbf{P}^H = \mathbf{PSPACE}^H \implies \mathbf{P}^{H \oplus R} = \mathbf{BQP}^{H \oplus R}$ for a random oracle $R$ with a relativizable proof would yield $\mathbf{P} = \mathbf{BQP}$ with cryptographic one-way functions.)*

## Gate 1 Novelty & Prior-Art Check (1998–Nov 2026)

Checked on `2026-11-29`:
- `ls targets/`: no duplicate or overlapping target among `fortnow-*` or `*-owf` targets.
- `.venv/bin/python tools/novelty_grep.py "9811023"`: 0 target/solution hits.
- `.venv/bin/python tools/isitsolved_watch.py`: no matching claims for `BPP = BQP` + cryptographic OWFs.
- Semantic Scholar (`arXiv:cs/9811023`, 200 citations) & web/arXiv search through Nov 2026:
  - Fortnow (`SIGACT News` 2021, `"Worlds to Die Harder For: Open Oracle Questions for the 21st Century"`) revisited the 1995/1998 oracle open-question program.
  - Kretschmer (`arXiv:2103.09320`, *TQC 2021*) constructed a *quantum* oracle relative to which $\mathsf{BQP}=\mathsf{QMA}$ yet pseudorandom quantum states exist, and showed PRS do not exist if $\mathsf{BQP}=\mathsf{PP}$.
  - Aaronson–Ingram–Kretschmer (`arXiv:2111.10409`, *CCC 2022*) constructed oracles with $\mathsf{P}=\mathsf{NP}\neq\mathsf{BQP}=\mathsf{P}^{\#\mathsf{P}}$ and $\mathsf{NP}^{\mathsf{BQP}}\not\subset\mathsf{BQP}^{\mathsf{PH}}$.
  - Kretschmer–Qian–Sinha–Tal (`arXiv:2212.00879`, *STOC 2023*) constructed a classical oracle relative to which $\mathsf{P}=\mathsf{NP}$ (so no OWFs exist) yet single-copy PRS exist.
  - Morimae–Yamakawa (`arXiv:2302.04749`, *Crypto 2024*) and `2410.00499` / `2410.04984` characterize interactive sampling advantage (`IV-PoQ`) from OWFs / one-way puzzles, not $\mathbf{BPP}=\mathbf{BQP}$ for decision problems.
  - **The Fortnow–Rogers (1998/1999) question of a relativized world where $\mathbf{BPP}^O = \mathbf{BQP}^O$ and cryptographic (average-case, $\mathbf{P}/\mathrm{poly}$-secure) one-way functions exist remains OPEN.**
