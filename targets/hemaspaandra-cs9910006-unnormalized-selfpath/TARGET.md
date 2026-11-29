---
source: Lane A. Hemaspaandra, Harald Hempel, and Gerd Wechsung, "Self-Specifying Machines", arXiv:cs/9910006v1 (International Journal of Foundations of Computer Science 10(3):263–276, 1999, DOI: 10.1142/S0129054199000198), Section 6 Open Questions, lines 1709–1719
status: reported
owner: scout-9
started: 2026-11-29T22:50:00Z
updated: 2026-11-29T23:11:30Z
identifiers: ["arXiv:cs/9910006v1", "DOI:10.1142/S0129054199000198", "SelfPath", "SelfOutput", "unnormalized", "NameofMiddlePath", "P^{#P}"]
---

# Unnormalized `SelfPath` Equals $\mathrm{P}^{\#\mathrm{P}}$ (Hemaspaandra–Hempel–Wechsung 1999)

## Exact Primary-Source Statement

From `arXiv:cs/9910006v1` (`main.tex`), Section 6 (*Open Questions*), lines 1709–1719 (referencing Section 2, lines 921–926):

> "Recall that $\mathrm{SelfOutput}$ does remain the same whether defined with or without the requirement that the underlying machines be normalized. Does $\mathrm{SelfPath}$ remain the same class if its normalization requirement is removed? Clearly the resulting class contains $\mathrm{SelfPath}$, i.e., $\mathrm{P}^{\#\mathrm{P}[1]}$, and is contained in $\mathrm{P}^{\#\mathrm{P}}$ (which Vollmer and Wagner~\cite{vol-wag:j:middle} showed equals $\mathrm{P}^{\mbox{\scriptsize{}``NameofMiddlePath''}[1]}$; thus $\mathrm{P}^{\mbox{\scriptsize{}``NameofMiddlePath''}[1]}$, though it is an upper bound for the unnormalized version of $\mathrm{SelfPath}$, does not offer a tighter upper bound than $\mathrm{P}^{\#\mathrm{P}}$)."

Supporting definition (`main.tex`, lines 921–926):
> "A language $L$ is in $\mathrm{SelfPath}$ if for some normalized NPTM $M$ and every $x$, $x \in L$ if and only if (a) $\numaccm(x) > 0$ and (b) $\numaccm(x) - 1 \in iacc_M(x)$, that is, the lexicographically $(\numaccm(x))$th path of $M(x)$ is an accepting path."

## Origin Year & Connection to P vs NP

- **Origin year:** 1998/1999 (`arXiv:cs/9910006v1` / *IJFCS* 1999, 27 years old).
- **Connection to P vs NP:** Characterizes the boundary between single-query counting ($\mathrm{SelfPath} = \mathrm{P}^{\#\mathrm{P}[1]}$, containing $\mathrm{PH}$ and $\mathrm{PP}^{\oplus\mathrm{P}}$ by Toda's theorem) and full adaptive polynomial-time counting ($\mathrm{P}^{\#\mathrm{P}}$) via syntactic tree normalization of nondeterministic polynomial-time Turing machines.

## Resolution Summary (`PROOF.md`)

- **Verdict:** **SETTLED — exact characterization $\mathrm{SelfPath}_{\mathrm{unnorm}} = \mathrm{P}^{\#\mathrm{P}}$ (Theorem 1) and exact equivalence $\mathrm{SelfPath}_{\mathrm{unnorm}} = \mathrm{SelfPath} \iff \mathrm{P}^{\#\mathrm{P}[1]} = \mathrm{P}^{\#\mathrm{P}}$ (Corollary 1).**
  - Under the lexicographic path-index semantics explicitly referenced in `ll. 925–926` and `ll. 1711–1719` ($\numaccm(x) > 0$ and the lexicographically $(\numaccm(x))$-th computation path of $M(x)$ accepts), removing normalization promotes $\mathrm{SelfPath}$ all the way from its lower bound $\mathrm{P}^{\#\mathrm{P}[1]}$ to its full upper bound $\mathrm{P}^{\#\mathrm{P}} = \mathrm{P}^{\text{``NameofMiddlePath''}[1]}$ via a constructive, relativizing, alternating-parity telescoping leaf-padding hierarchy inside a polynomial-depth binary computation tree.
  - Consequently, removing normalization leaves $\mathrm{SelfPath}$ unchanged if and only if $\mathrm{P}^{\#\mathrm{P}[1]} = \mathrm{P}^{\#\mathrm{P}}$ (in every relativized world as well as unrelativized). Separating $\mathrm{P}^{\#\mathrm{P}^O[1]}$ from $\mathrm{P}^{\#\mathrm{P}^O}$ (or $\mathrm{PSPACE}^O$) remains open and hits the `hemaspaandra-1998-p-sharpp-1-vs-2` (`SYM^+`) circuit-lower-bound barrier.
- **Verification (`verify.py`):** Exact binary computation-tree construction and DFS verification (`EXIT=0 PASS`, AST `floats=[]`, `truedivs=[]`).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-11-29T22:49:40Z` – `2026-11-29T22:58:20Z`
- **Local `targets/` & snapshots (`tools/novelty_grep.py`):** Queried `"SelfPath"`, `"SelfOutput"`, `"Self-Specifying"`, `"9910006"` across `1,946` files; `targets/hemaspaandra-1998-p-sharpp-1-vs-2/` covers `P^{\#P[1]} = P^{\#P[2]}` and `P^{\#P[1]}` vs `PSPACE` oracles (`cs/9907038` / `cs/9910006` §1), whereas `cs/9910006` §6 (`ll. 1709–1719`, unnormalized `SelfPath`) has 0 targets and 0 prior settlements.
- **`tools/isitsolved_watch.py query`:** Queried `"SelfPath"`, `"SelfOutput"`, `"Self-Specifying"` -> 0 resolutions.
- **Crossref, OpenCitations, arXiv & web:** `DOI:10.1142/S0129054199000198` has 0 Crossref/OpenCitations citations recorded; `arXiv` queries `all:SelfPath` and `all:SelfOutput` return 0 results; web searches on `"SelfPath" "unnormalized"` and `"NameofMiddlePath" "SelfPath"` show no settlement through Nov 2026.
