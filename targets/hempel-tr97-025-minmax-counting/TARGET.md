---
source: Harald Hempel and Gerd Wechsung, "The Operators min and max on the Polynomial Hierarchy", ECCC TR97-025 (May 12, 1997; Section 3 p. 6, Theorem 6.4 p. 22, Theorem 6.6 p. 24, Section 7 Conclusions p. 24) / *International Journal of Foundations of Computer Science* 11(2):315–342, 2000 (`doi:10.1142/S0129054100000181`; preliminary version *STACS 97*, LNCS 1200, pp. 93–104, `doi:10.1007/BFb0023451`)
status: reported
owner: attack-3
updated: 2026-12-04T19:45:00Z
started_utc: 2026-12-04T18:08:33Z
identifiers: ["ECCC:TR97-025", "doi:10.1142/S0129054100000181", "doi:10.1007/BFb0023451", "min-max-operators", "polynomial-hierarchy", "counting-classes"]
---

# Structural Consequences and Equivalences for Optimization vs. Counting Classes (`min · P ⊆ # · NP`, `TR97-025` Theorems 6.4 & 6.6)

## Exact Problem Statement (Verbatim from `ECCC TR97-025`, Section 3 p. 6, Section 6 p. 22 & p. 24, Section 7 Conclusions p. 24)

- **Section 3 (p. 6):**
  > "Though we are neither able to prove that $\min \cdot \mathrm{P} \subseteq \# \cdot \mathrm{NP}$ nor can give structural consequences for this case, there is also relativized evidence that the above inclusion picture can not be improved."
- **Section 6 (p. 22, preceding Theorem 6.4):**
  > "Note that we have $\# \cdot \mathrm{P} \subseteq \max \cdot \mathrm{coNP} \iff \# \cdot \mathrm{P} \subseteq \min \cdot \mathrm{coNP}$ due to Theorem 3.1. Until now we are unable to present structural equivalences for the case that $\# \cdot \mathrm{P} \subseteq \max \cdot \mathrm{coNP}$, but we give a structural consequence which implies the collapse of the polynomial hierarchy to its second level."
- **Section 7 Conclusions (p. 24):**
  > "As already noted in Section 3 we would like to have a structural consequence if $\min \cdot \mathrm{P} \subseteq \# \cdot \mathrm{NP}$.
  > Furthermore we would like to find structural equivalences for all inclusions listed in the Theorems 6.4 and 6.6."

Referenced inclusions (`TR97-025` Theorem 6.4 p. 22 & Theorem 6.6 p. 24):
- **Theorem 6.4:**
  1. $\#\cdot\mathrm{P} \subseteq \max\cdot\mathrm{coNP} \implies \mathrm{PP} \subseteq \Sigma_2^p$,
  2. $\#\cdot\mathrm{P} \subseteq \min\cdot\mathrm{coNP} \implies \mathrm{PP} \subseteq \Sigma_2^p$.
- **Theorem 6.6:**
  1. $\max\cdot\mathrm{P} \subseteq \#\cdot\mathrm{P} \implies \Delta_2^p \subseteq \oplus\mathrm{P}$,
  2. $\min\cdot\mathrm{P} \subseteq \#\cdot\mathrm{P} \implies \Delta_2^p \subseteq \oplus\mathrm{P}$,
  3. $\min\cdot\mathrm{coNP} \subseteq \#\cdot\mathrm{P} \implies \Delta_3^p \subseteq \oplus\mathrm{P}$ (and $\mathrm{NP} = \mathrm{UP}$),
  4. $\min\cdot\mathrm{coNP} \subseteq \#\cdot\mathrm{NP} \implies \Delta_3^p \subseteq \oplus\mathrm{P}^{\mathrm{NP}}$,
  5. $\max\cdot\mathrm{coNP} \subseteq \#\cdot\mathrm{coNP} \implies \Delta_3^p = \oplus\mathrm{P}^{\mathrm{NP}}$,
  6. $\min\cdot\mathrm{coNP} \subseteq \#\cdot\mathrm{coNP} \implies \Delta_3^p = \oplus\mathrm{P}^{\mathrm{NP}}$.

## Resolution Summary (`status: candidate`)

Settles the two explicitly separate open problems of `TR97-025` Section 3 / Section 6 (Theorem 6.4) / Section 7 completely, resolves a relativized erratum in Theorem 6.6(5)–(6), and sharply strengthens all six items of Theorem 6.6 (`PROOF.md`, `verify.py` `PASS`):

1. **Open Problem 1 (`TR97-025` Section 3 p. 6 & Section 7 Sentence 1 p. 24 — completely settled, Theorem 1):**
   $$\min\cdot\mathrm{P} \subseteq \#\cdot\mathrm{NP} \implies \mathrm{coNP} \subseteq \mathrm{AM} \implies \mathrm{PH} = \Sigma_2^p = \Pi_2^p = \mathrm{AM},$$
   proved via a convention-independent gap-amplified sentinel $\min\cdot\mathrm{P}$ function, pairwise-independent affine linear hashing over $\mathbb{F}_2$ (Goldwasser–Sipser), and a self-contained reverse-Lautemann / Boppana–Håstad–Zachos collapse.
2. **Open Problem 2 for Theorem 6.4 (`TR97-025` Section 6 p. 22 & Section 7 Sentence 2 for Theorem 6.4 — completely settled, Theorem 2 & Corollary 2.1):**
   $$\#\cdot\mathrm{P} \subseteq \max\cdot\mathrm{coNP} \iff \#\cdot\mathrm{P} \subseteq \min\cdot\mathrm{coNP} \iff \mathrm{C_=P} \subseteq \mathrm{coNP},$$
   derived from a general master equivalence $\#\cdot\mathcal{K} \subseteq \max\cdot\mathcal{C} \iff \#\cdot\mathcal{K} \subseteq \min\cdot\mathcal{C} \iff \mathrm{C_=}\cdot\#\cdot\mathcal{K} \subseteq \mathcal{C}$ for $\mathcal{K} = \mathrm{co}\mathcal{K}$ closed under $\le_m^p$ and $\mathcal{C}$ closed under $\le_m^p, \cap, \cup$.
3. **Theorem 6.6 (1)–(6) Relativized Erratum & Sharp Strengthenings (Theorems 3–4):**
   - **Erratum refutation (Theorem 3):** Constructs a self-contained recursive oracle $A$ with $\mathrm{P}^A = \mathrm{NP}^A \subsetneq \oplus\mathrm{P}^A$ (quadratic self-delimiting coding + Håstad's $\mathrm{AC}^0$ parity lower bound), relative to which $\max\cdot\mathrm{coNP}^A = \min\cdot\mathrm{coNP}^A = \mathrm{FP}^A \subseteq \#\cdot\mathrm{coNP}^A$ holds while $\Delta_3^{p,A} = \mathrm{P}^A \subsetneq \oplus\mathrm{P}^{\mathrm{NP}^A}$, refuting the equality claims in Theorem 6.6(5)–(6) in a relativized world.
   - **Strengthenings (Theorem 4):** Via Universal Gap Extraction ($f_1 - f_0 = g$ for $g \in \mathrm{FP}^{\exists\cdot\mathcal{K}}$) and gap-amplified set lower bounds: `(1)` $\implies \mathrm{F}\Delta_2^p \subseteq \mathrm{GapP} \iff \Delta_2^p \subseteq \mathrm{SPP} \iff \mathrm{NP} \subseteq \mathrm{SPP}$; `(2)` $\implies (\mathrm{coNP} \subseteq \mathrm{SBP} \subseteq \mathrm{AM}) \land (\Delta_2^p \subseteq \mathrm{SPP})$ ($\mathrm{PH} = \Sigma_2^p = \mathrm{AM}$); `(3)` $\iff (\mathrm{NP}=\mathrm{UP}) \land (\min\cdot\mathrm{coNP} \subseteq \#\cdot\mathrm{NP}) \implies (\mathrm{NP}=\mathrm{UP}) \land (\mathrm{PH} = \Sigma_2^p = \mathrm{AM} \subseteq \Delta_3^p \subseteq \mathrm{SPP})$; `(4)` $\implies (\mathrm{PH} = \Sigma_2^p = \mathrm{AM}) \land (\Delta_3^p \subseteq \mathrm{SPP}^{\mathrm{NP}})$; `(5)` $\implies \mathrm{F}\Delta_3^p \subseteq \mathrm{GapP}^{\mathrm{NP}} \iff \Delta_3^p \subseteq \mathrm{SPP}^{\mathrm{NP}} \iff \Sigma_2^p \subseteq \mathrm{SPP}^{\mathrm{NP}}$; `(6)` $\implies (\Pi_2^p \subseteq \mathrm{AM}^{\mathrm{NP}}) \land (\Delta_3^p \subseteq \mathrm{SPP}^{\mathrm{NP}})$ ($\mathrm{PH} = \Sigma_3^p = \mathrm{AM}^{\mathrm{NP}}$).
   - **Explicit scope boundary:** Exact `iff` decision-class equivalences for Theorem 6.6(1)–(6) remain explicitly open.

## Origin Year & Connection to P vs NP

- **Origin year:** 1997 (`ECCC TR97-025`, May 12, 1997; *IJFCS* **11**(2):315–342, 2000).
- **Connection to P vs NP:** Characterizes the exact boundary between Krentel-refined optimization classes ($\max\cdot\mathcal{K}$, $\min\cdot\mathcal{K}$), counting classes ($\#\cdot\mathrm{P}$, $\#\cdot\mathrm{NP} = \mathrm{SpanP}$, $\#\cdot\mathrm{coNP}$), and collapses of the polynomial and counting hierarchies ($\mathrm{AM}$, $\mathrm{SBP}$, $\mathrm{SPP}$, $\mathrm{C_=P}$, $\mathrm{PH}$).

## Gate 1 Novelty Receipt

- Checked `ls targets/` (`0` other `hempel`/`wechsung`/`tr97-025`/`min-max` targets), `tools/novelty_grep.py` (`0` hits), `tools/isitsolved_watch.py` (`counts={}`).
- Checked Crossref (`10.1142/S0129054100000181`, *IJFCS* **11**(2):315–342, 2000; `10.1007/BFb0023451`, *STACS 97*) and Semantic Scholar `citations?fields=title,year,authors,contexts&limit=50` on `DOI:10.1142/S0129054100000181` (all `22` citers through 2025, incl. Kosub–Schmitz–Vollmer *IJFCS* **11**(4) 2000 confirming `min·P ⊆ #·NP` remained open in *IJFCS* 2000 and giving only an oracle separation, Glaßer–Wechsung *J.UCS* 9(1):34–50, 2003 giving only oracle constructions, Große–Rothe–Wechsung 2001/2006, Hemaspaandra–Homan–Kosub–Wagner 2005, Kosub 2007, Fleszar–Glaßer–Lipp–Reitwießner–Witek 2012, Ivanashev 2025) plus synonymous `SpanP`/`OptP`/`C_=P`/`SPP`/`AM` web searches (`notes/lit-check.md`).
