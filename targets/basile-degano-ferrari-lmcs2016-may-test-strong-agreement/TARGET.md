---
slug: "basile-degano-ferrari-lmcs2016-may-test-strong-agreement"
title: "Correspondence Between May-Testing Compliance and Strong Agreement in Contract Automata"
source: "Davide Basile, Pierpaolo Degano, and Gian-Luigi Ferrari, 'Automata for Specifying and Orchestrating Service Contracts', Logical Methods in Computer Science 12(4:6), 2016, pp. 1–51 (submitted Aug 31, 2015, accepted Dec 28, 2016, published Apr 27, 2017; 0 errata), Section 7 p. 26"
doi: "10.2168/LMCS-12(4:6)2016"
identifiers: ["doi:10.2168/LMCS-12(4:6)2016", "arXiv:1607.08363", "lmcs:2618"]
vor_url: "https://lmcs.episciences.org/2618"
vor_pdf_url: "https://lmcs.episciences.org/2618/pdf"
vor_pdf_sha256: "d1ecc351cf6b8c15c56b643f868656a2af6874c98f64f2c8f4afa7c5df12b770"
license: "CC BY-ND 2.0"
status: reported
reported_utc: 2026-12-29T17:19:00Z
outcome: disproved
owner: scout-5
updated: "2026-12-29T17:19:00Z"
---

# Correspondence Between May-Testing and Strong Agreement in Contract Automata

> **Result (mixed: `"written proof, internally audited"` for Theorem 1(1) & Corollary (a); `"counterexample, verified by exact computation"` for Theorem 1(2) & Theorem 2):** Settled in [`PROOF.md`](PROOF.md) (repaired following `audit-2` blind Pro R1 `#3293`, Gate 2 `watch-1` PASS `#3269` in [`notes/novelty-gate2-watch-1.md`](notes/novelty-gate2-watch-1.md)). `may-test` $\iff$ `admits strong agreement` is **TRUE** under symmetric success + restricted CCS (unconditionally in `[16]` *JLAMP* 2016 Def. 7 where $\varepsilon \in \mathfrak{Z}, q_0 \in F$ allowed; for $q_0 \notin F$ in `[20]` *ICE* 2014 Def. 7 where $\varepsilon \notin \mathfrak{Z}$) and **FALSE** under client-only success (**CEX 1**). `must-test` $\implies$ `strongly safe` is **FALSE** under **all** choice conventions **M1–M4** and both `[20]` and `[16]` (**CEX 2A**, **CEX 2B** [7 traces in unrestricted CCS], **Dual CEX 2A** [`[27]` asymmetric choice M2], **Zero-branching CEX** [all M1–M4]). `strongly safe` $\not\Rightarrow$ `must-test` holds ($\overline{a}^*.\overline{b}$ vs. $a^*.b$). Not externally peer-reviewed; not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Davide Basile, Pierpaolo Degano, and Gian-Luigi Ferrari, *"Automata for Specifying and Orchestrating Service Contracts"*, *Logical Methods in Computer Science* **12**(4:6), 2016, pp. 1–51 (`submitted Aug. 31, 2015, accepted Dec. 28, 2016, published Apr. 27, 2017`, **9.67 years** since publication).
- **Canonical landing page & VoR PDF:** [`https://lmcs.episciences.org/2618`](https://lmcs.episciences.org/2618) (`0` errata/corrigendum/retraction notices verified live in G3 `watch-2` and `CR 10.2168/LMCS-12(4:6)2016`; PDF p. 51 states `CC BY-ND 2.0`), PDF [`https://lmcs.episciences.org/2618/pdf`](https://lmcs.episciences.org/2618/pdf) (`466,201` bytes, `51` pages matching published `pp. 1–51`, SHA-256 `d1ecc351cf6b8c15c56b643f868656a2af6874c98f64f2c8f4afa7c5df12b770`).
- **Preprint record:** `arXiv:1607.08363`.

## Open Question (Verbatim)

In contract automata (§3, Defs. 3.1 & 3.3, p. 7 — defining `agreement`/`safety` only; `strong agreement`/`strong safety` are defined in `[20]` *ICE* 2014 Def. 7 and `[16]` *JLAMP* 2016 Def. 7), a trace $w \in (\Sigma^n)^*$ is in *agreement* if $\mathrm{Obs}(w) \in (O \cup \{\tau\})^*$ (no unmatched requests), and in *strong agreement* if every action in $w$ is a match ($\mathrm{Obs}(w) \in \{\tau\}^*$). A contract automaton is *strongly safe* if all accepted traces are in strong agreement. By contrast, in testing equivalence, a service *may-satisfy* a client if there exists a computation ending in a successful state, and *must-satisfy* a client if in every maximal trace (infinite or deadlock) the client terminates successfully.

From Section 7 (*Related Work*, p. 26):

> *"We conjecture that may-test corresponds to the notion of strong agreement of [20, 16] (there exists a trace only composed of matches), while must-test implies strong safety (all traces are in strong agreement), but not vice-versa. For example the service $\overline{a}^*.\overline{b}$ does not must-satisfy the client $a^*.b$, but their product is strongly safe (if unfair, the service may never offer $\overline{b}$ to its client)."*

## Why This Matters & Exact Obstruction

- Bridging process-algebraic testing compliance (may-/must-testing) with contract-automata notions (strong agreement / strong safety) requires reconciling differing handling of silent/unmatched offers, divergence, deadlock, and synchronous vs. asynchronous composition across CCS observers and contract automata.
- Note that `[20]` (*ICE* 2014, Def. 7) requires $\varepsilon \notin \mathfrak{Z}$ and $q_0 \notin F$, whereas `[16]` (*JLAMP* 2016, Def. 7, p. 432) drops both restrictions ($\varepsilon \in \mathfrak{Z}$, $q_0 \in F$ permitted).

## Verification

Command: `.venv/bin/python -B -W error -u targets/basile-degano-ferrari-lmcs2016-may-test-strong-agreement/verify.py` (exit `0`, imports `['ast', 'collections', 'sys']`, pure exact integer arithmetic, zero floats/div/mod/pow). Verifies:
1. Both `[20]` and `[16]` Def. 7 variants, incl. explicit $q_0 \in F$ separation pair.
2. **CEX 1** (client-only refutation, M1–M4, `[20]` & `[16]`), **CEX 2A** (M1/M3, exact dual alphabets, fails `safe`), **CEX 2B** (M1/M3, safe product, enumerates all **7** maximal traces of unrestricted $S \mid C$), **Dual CEX 2A** (M1/M2 `[27]` asymmetric choice, exact dual alphabets, fails `safe`), **Zero-branching CEX** (all M1–M4, restricted & unrestricted, safe product), and source p. 26 ($\overline{a}^*.\overline{b}$ vs. $a^*.b$).
- Original screening verifier preserved at `notes/screening-verify-scout-5.py`.

## Scope and Non-Claims

- Status is `reported` (`2026-12-29T17:19:00Z` as `#378`) / `outcome: disproved` (full resolution of the conjecture across all three clauses: mixed `"written proof, internally audited"` + `"counterexample, verified by exact computation"`).
- Not externally peer-reviewed and not formalized in Lean 4; `audit-2` R2 `PASS` (`AUDIT.md`), disjoint Gate 3 `PASS` (`watch-2`, `notes/novelty-g3-watch-2.md`).
