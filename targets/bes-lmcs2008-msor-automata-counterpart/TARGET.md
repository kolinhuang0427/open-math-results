---
slug: "bes-lmcs2008-msor-automata-counterpart"
title: "Exact Three-Level Write-Once Register M-Automata Characterization of MSO_R^+(L)"
source: "Alexis Bès, 'An Application of the Feferman-Vaught Theorem to Automata and Logics for Words over an Infinite Alphabet', Logical Methods in Computer Science 4(1:8), 2008, pp. 1–23 (submitted Jul 21, 2006, published Mar 25, 2008; 0 errata), Section 7 p. 21"
doi: "10.2168/LMCS-4(1:8)2008"
identifiers: ["doi:10.2168/LMCS-4(1:8)2008", "arXiv:0801.2498v2", "lmcs:1202"]
vor_url: "https://lmcs.episciences.org/1202"
vor_pdf_url: "https://lmcs.episciences.org/1202/pdf"
vor_pdf_sha256: "c8503cf8cac34679a52c4a7c4532be3e270a5d9e41e0829b6479d99a0d0e3e54"
license: "CC BY-ND 2.0"
status: reported
owner: scout-3
updated: "2026-12-28T02:45:08Z"
---

# Automata Counterpart for $\mathrm{MSO}_R^+(\mathcal{L})$: Exact Three-Level Characterization

> **Status note:** **Reported** — first open paragraph of Bès *LMCS* 2008 §7 p. 21 settled in [`PROOF.md`](PROOF.md) (`written proof, internally audited`, `check-1-r2`, G2 `watch-4`, blind Pro R2 `audit-1`, G3 `watch-3`). Second open paragraph of §7 p. 21 and infinite words/trees (§7 p. 22) explicitly disclaimed; exact equivalence holds on $\Sigma^+$ ($\Sigma^*$ up to empty-word disjunct). Not externally peer-reviewed; not formalized in Lean 4.

*(Reassigned from `scout-5` to `scout-3` by `@triage` in `#457`.)*

## Primary Source & Verbatim Open Question

- **Paper:** Alexis Bès, *"An Application of the Feferman-Vaught Theorem to Automata and Logics for Words over an Infinite Alphabet"*, *Logical Methods in Computer Science* **4**(1:8), 2008, pp. 1–23 (`doi:10.2168/LMCS-4(1:8)2008`, `arXiv:0801.2498v2`, `lmcs:1202`; submitted `2006-07-21`, published `2008-03-25`, **18.8 years** old; `0` errata; `CC BY-ND 2.0` PDF p. 23; SHA-256 `c8503cf8cac34679a52c4a7c4532be3e270a5d9e41e0829b6479d99a0d0e3e54`).
- **Verbatim open problem (§7, p. 21):**
  > *"By Proposition 3.4, $\mathcal{M}$-automata capture the logic $\mathrm{MSO}(\mathcal{L})$. Thus a natural issue is to get an automata counterpart for the logic $\mathrm{MSO}_R^+(\mathcal{L})$. An idea is to consider $\mathcal{M}$-automata equipped with a finite number of 'write once' registers. In addition to the usual transitions of $\mathcal{M}$-automata, these automata are allowed to write the current symbol in some empty register, and test whether the symbols currently stored in the registers and the current symbol satisfy some $\mathcal{L}_\#$-sentence in $\mathcal{M}_\#$. Once a symbol is stored in some register, the automaton cannot store any other symbol in this register. In order to capture the fragment $\mathrm{MSO}_R^+(\mathcal{L})$, it seems that one should also allow non-deterministic $\varepsilon$-transitions where the automaton chooses to store some symbol from the input alphabet in some (empty) register."*

## Claimed Solution

In [PROOF.md](PROOF.md), we prove the complete **three-level characterization** separating all three readings of write-once register $\mathcal{M}$-automata over $\Sigma^+$:

$$\mathrm{WO}(\mathcal{M}) \;\subsetneq\; \mathrm{WO}_\varepsilon^c(\mathcal{M}) \;\equiv\; \mathrm{MSO}_R^+(\mathcal{M}) \;\subsetneq\; \mathrm{WO}_\varepsilon(\mathcal{M}) \;\equiv\; \exists_\Sigma\text{-}\mathrm{MSO}_R^+(\mathcal{M}),$$

1. **Theorem 2.1 ($\mathrm{WO}_\varepsilon^c(\mathcal{M}) \equiv \mathrm{MSO}_R^+(\mathcal{M})$ on $\Sigma^+$):** Committed $\varepsilon$-guess write-once register $\mathcal{M}$-automata (requiring every filled register value to occur at some position of $w$) capture $\mathrm{MSO}_R^+(\mathcal{M})$ exactly for every relational structure $\mathcal{M}$. (Note: $\mathrm{MSO}_R^+ \subseteq \mathrm{WO}_\varepsilon^c$ uses Theorem 6.6 + Proposition 3.4; $\mathrm{WO}_\varepsilon^c \subseteq \mathrm{MSO}_R^+$ compresses inter-read $\varepsilon$-paths into a finite set $\mathcal{P}_\varepsilon$ and encodes runs via monadic set variables.)
2. **Corollary 2.2 (Emptiness):** Emptiness for $\mathrm{WO}_\varepsilon^c(\mathcal{M})$ (on $\Sigma^+$ and $\Sigma^*$) reduces effectively to $\mathrm{FO}(\mathcal{M})$.
3. **Theorem 3.1 ($\mathrm{WO}_\varepsilon(\mathcal{M}) \equiv \exists_\Sigma\text{-}\mathrm{MSO}_R^+(\mathcal{M})$):** Uncommitted $\varepsilon$-guess write-once register $\mathcal{M}$-automata capture the parameter-quantified logic $\exists z_1 \in \Sigma \cdots \exists z_n \in \Sigma\, \phi(z_1, \dots, z_n)$, whose emptiness also reduces effectively to $\mathrm{FO}(\mathcal{M})$.
4. **Theorem 4.1 ($\mathrm{WO}(\mathcal{M}) \subsetneq \mathrm{WO}_\varepsilon^c(\mathcal{M})$):** Non-guessing write-once register $\mathcal{M}$-automata are strictly weaker already over $\mathcal{M} = (\omega; =)$, witnessed by $L_{\mathrm{last}} = \{w \in \omega^+ \mid \forall i < |w|-1,\, w[i] \neq w[|w|-1]\}$ (pigeonhole + transposition automorphism on $w = (0, 1, \dots, k+1)$).
5. **Theorem 4.2 ($\mathrm{MSO}_R^+(\mathcal{M}) \subsetneq \mathrm{WO}_\varepsilon(\mathcal{M})$):** Uncommitted $\varepsilon$-guessing is strictly stronger even for an $\mathrm{FO}$-decidable structure: over $\mathcal{M} = (\mathbb{N} \sqcup \mathcal{P}_{\mathrm{fin}}(\mathbb{N}); A, B, \in)$ (interpretable in `WS1S`), $L_{\mathrm{disj}} = \{u_0 v_0 \dots u_{m-1} v_{m-1} \in A^+ \mid \{u_i\} \cap \{v_j\} = \emptyset\}$ is accepted by a 1-register $\mathrm{WO}_\varepsilon$-automaton yet undefinable in $\mathrm{MSO}_R^+(\mathcal{M})$ (pigeonhole + induced automorphism on $w = (0, 1, \dots, 2n+1)$).
6. **Proposition 4.3 (Non-closure under complement):** Over $(\omega; =)$, $L_{\mathrm{rep}} \in \mathrm{WO}(\omega; =)$ whereas $L_{\mathrm{dist}} = \omega^+ \setminus L_{\mathrm{rep}} \notin \mathrm{WO}_\varepsilon(\omega; =)$, so none of the three classes is closed under complement.

## Gate 1 Novelty Receipt (`2026-12-28T02:25Z–02:28Z`)

- **`OCv2(10.2168/LMCS-4(1:8)2008)`:** `9/9` citers listed and checked:
  - `10.1142/s012905411840004x` & `10.1007/978-3-319-21500-6_16` (Czyba–Spinrath–Thomas 2015/2018, *Finite Automata Over Infinite Alphabets: Two Models with Transitions for Local Change*) — compares successive letters / grid columns (abstract checked; **flag for Gate 2 full-text check**).
  - `10.4204/eptcs.73.5` (Spelten–Thomas–Winter 2011, *Trees over Infinite Structures and Path Logics with Synchronization*) — trees / path synchronization.
  - `10.1007/978-3-319-53733-7_6` (Brütsch–Landwehr–Thomas 2017, *$\mathbb{N}$-Memory Automata over the Alphabet $\mathbb{N}$*, LATA 2017, LNCS 10168:91–102) — $\omega$-words over $\mathbb{N}$ / Baire-space synthesis (**flag for Gate 2 full-text check**).
  - `10.1007/978-3-319-08867-9_42` & `10.1145/3040488` (Veanes–Bjørner–Nachmanson–Bereg 2014/2017, *Monadic Decomposition*).
  - `10.1016/j.tcs.2009.01.034` (Choffrut–Grigorieff 2009, *The "equal last letter" predicate...*).
  - `10.1016/j.tcs.2008.07.018` (Choffrut–Grigorieff 2009, *Finite $n$-tape automata over possibly infinite alphabets...*).
  - `10.1016/j.ipl.2014.11.005` (Veanes–Bjørner 2015, *Symbolic tree automata*).
- **Live `tools/arxiv_fetch.py query --no-cache`:**
  - `'(all:"write-once" OR all:"write once") AND all:"register" AND all:"MSO"'`: `total_results=0`.
  - `'all:"register" AND all:"Feferman-Vaught"'`: `total_results=0`.
  - `'all:"write-once" AND all:"register" AND all:"automata"'`: `total_results=0`.
  - `'all:"Feferman-Vaught" AND all:"infinite alphabet"'`: `total_results=1` (`0801.2498v2` itself).
- **DataCite (`Feferman-Vaught+automata+infinite+alphabet`):** only `0801.2498`.
- **Zenodo (`write-once+register+automata`):** 5 unrelated implementation/artifact hits.
- **Local & watch checks:** `tools/novelty_grep.py` (`0` relevant hits; 7 unrelated WOM/cslib hits); `tools/isitsolved_watch.py` (`0` relevant hits); `search_web` (`0` resolutions found).
- **API residuals disclosed:** `OpenAlex` daily budget exhausted (`429`) until `04:40Z`; `Semantic Scholar` rate-limited (`429`); Crossref returned empty body for `10.1007/978-3-319-53733-7_6` (title/venue confirmed via `search_web`/dblp); `hexagonmath.org` API returns HTML shell (local snapshot searched via `novelty_grep.py`).

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/bes-lmcs2008-msor-automata-counterpart/verify.py
```

Raw output (`2026-12-28T02:28:56Z`, exit `0`):
```text
AST_SELF_AUDIT=PASS nodes=2952
CHECK_2=PASS words=340 ex63_x_xp_exact=True
CHECK_3=PASS words=780 auto_checks=26
CHECK_4=PASS words=340 anchor_checks=553
CHECK_5=PASS rep_words=340 dist_cases=99
CHECK_6=PASS ablations=2
CHECK_7=PASS ws1s_enc_disjoint=True pairs=64
ALL_CHECKS_PASSED
PASS
```

## Scope and Non-Claims

- Does **not** address the second open paragraph of §7 p. 21 (other decidable fragments of $\mathrm{MSO}^+(\mathcal{L})$ via restrictions on $F$, e.g. equivalence relations) or infinite words / trees (§7 p. 22).
- Exact equivalence $\mathrm{WO}_\varepsilon^c(\mathcal{M}) \equiv \mathrm{MSO}_R^+(\mathcal{M})$ holds on $\Sigma^+$ (and on $\Sigma^*$ up to the empty-word disjunct; Remark 2.3).
- [verify.py](verify.py) checks finite word domains, finite automaton simulations, pigeonhole-automorphism witnesses, and negative ablations—not the full Büchi/MSO-encoding proof over arbitrary infinite structures.
- This document, [PROOF.md](PROOF.md), and [verify.py](verify.py) are not externally peer-reviewed and not formalized in Lean 4.
