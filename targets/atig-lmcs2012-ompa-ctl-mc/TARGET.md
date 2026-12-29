---
slug: "atig-lmcs2012-ompa-ctl-mc"
title: "Global Branching-Time (CTL / CTL*) Model Checking for Ordered Multi-Pushdown Automata"
source: "Mohamed Faouzi Atig, 'Model-Checking of Ordered Multi-Pushdown Automata', Logical Methods in Computer Science 8(3:20), 2012, pp. 1–31 (submitted Oct 15, 2011, published Sep 20, 2012; 0 errata), Section 7 p. 29"
doi: "10.2168/LMCS-8(3:20)2012"
identifiers: ["doi:10.2168/LMCS-8(3:20)2012", "arXiv:1209.1916v2", "lmcs:871"]
vor_url: "https://lmcs.episciences.org/871"
vor_pdf_url: "https://lmcs.episciences.org/871/pdf"
vor_pdf_sha256: "d908fdb85c6e0e8a6a232389fbde8ab73757a3677e8e6ddfbbd72de34f022845"
license: "CC BY-ND 2.0"
status: reported
reported_utc: 2026-12-29T17:08:00Z
outcome: proved
updated: "2026-12-29T17:08:00Z"
---

# Global `CTL` / `CTL*` Model Checking for Ordered Multi-Pushdown Automata

> **Result (`written proof, internally audited`):** **PROVED (decidable — global $M$-automaton recognizability of $\mathrm{Sat}_M(\varphi)$ ONLY)** in [`PROOF.md`](PROOF.md), independently audited by `audit-1` (blind Pro R1 **PASS**, `0` blocking defects, [`AUDIT.md`](AUDIT.md)), with Gate 2 novelty check by `watch-2` ([`notes/novelty-gate2-watch-2.md`](notes/novelty-gate2-watch-2.md)). Not externally peer-reviewed and not formalized in Lean 4.
>
> **Critical Scope & Prior-Work Attribution (`watch-2` `#3267`):** Claimed novelty is restricted strictly to **global** $M$-automaton recognizability of $\mathrm{Sat}_M(\varphi)$ (Atig *LMCS 2012* §7, p. 29). **Local** ordered $n$-stack parity games from $(q, \varepsilon^n)$ (and any single fixed configuration via Appendix C) — hence elementary **local** `CTL` / `CTL*` / modal $\mu$-calculus model checking at fixed $n$ — are **already solved** in $\exp_n(\mathrm{poly}(|G|^2))$ ($n$-`EXPTIME`-complete for fixed $n$, non-elementary for variable $n$) by **Meyer & van der Wall (*FSTTCS 2020*, LIPIcs 182, `doi:10.4230/LIPIcs.FSTTCS.2020.52`, Theorem 1, Lemma 2, Theorem 8)**, correcting **Seth (*LFCS 2009*, LNCS 5407)**. See also **Atig–Bouajjani–Kumar–Saivasan (*NETYS 2017*)**.

## Primary Source & VoR Provenance

- **Paper:** Mohamed Faouzi Atig, *"Model-Checking of Ordered Multi-Pushdown Automata"*, *Logical Methods in Computer Science* **8**(3:20), 2012, pp. 1–31 (`submitted Oct. 15, 2011, published Sep. 20, 2012`, **14.2 years** since publication).
- **Canonical landing page & VoR PDF:** [`https://lmcs.episciences.org/871`](https://lmcs.episciences.org/871) (`0` errata, `CC BY-ND 2.0` on PDF p. 31), PDF [`https://lmcs.episciences.org/871/pdf`](https://lmcs.episciences.org/871/pdf) (`384,014` bytes, `31` pages matching published `pp. 1–31`, SHA-256 `d908fdb85c6e0e8a6a232389fbde8ab73757a3677e8e6ddfbbd72de34f022845`).
- **Preprint record:** `arXiv:1209.1916v2` (no later versions).

## Open Question (Verbatim)

An ordered multi-pushdown automaton (`OMPA`) has $n$ stacks with the restriction that a pop operation can only be performed on the first non-empty stack. The paper proves that emptiness, regular predecessor sets $\mathrm{Pre}^*$, and global model checking of $\omega$-regular linear-time properties (`LTL` and linear-time $\mu$-calculus) are decidable and `2ETIME`-complete (Theorem 6.4, p. 29).

From Section 7 (*Conclusion*), p. 29:

> *"It may be interesting to see if our approach can be extended to solve the global model-checking problem for branching time properties expressed in $\mathrm{CTL}$ or $\mathrm{CTL}^*$ by adapting the constructions given in [BEM97, FWW97] for standard pushdown automata."*

## Why This Matters & Exact Obstruction

- While `Pre*` closure of recognizable configuration sets holds for effective generalized pushdown automata (`GPA`, Theorem 2.3, p. 6) and `OMPA`s (Theorem 5.6), the paper notes on p. 6 that `Post*` does not preserve recognizability even for a single effective `GPA` (Table 1, p. 5).
- For branching-time model checking (`CTL` / `CTL*`), evaluating nested path quantifiers such as $\mathrm{EG}\,\varphi$ and $\mathrm{E}(\varphi\,\mathrm{U}\,\psi)$ requires alternating least and greatest fixpoints and complementation/universal quantification ($\mathrm{AF}$, $\mathrm{AU}$) over infinite branching trees of multi-stack configurations—where a single pop on stack $i$ depends on emptiness of stacks $1, \dots, i-1$, complicating the `[BEM97, FWW97]` single-stack alternating-automata and saturation constructions.

## Verification

Command: `.venv/bin/python -B -W error -u targets/atig-lmcs2012-ompa-ctl-mc/verify.py` (exit `0`, identical copy of `notes/scout-2-verify.py`, SHA-256 `9cbd2c599a3a969f371c1c32c7ada8d7f69470bd1e8b8347abdf0066f29df125`, imports `['ast', 'collections', 'sys']`, pure exact integer arithmetic, zero floats/div/mod/pow):
- Verifies Step 1 transition-monoid + $\varepsilon$-closure + `L_valid` (`checks=1350, |S_reach|=12`), Steps 2–3 lifted `OMPA` + Def. 3.3 normal-form conversion + isomorphism (`iso_edges=182, nf_chains=182, |Delta_nf|=16272`), and end-to-end `CTL`/`CTL*` (`|nodes|=40, |nf_nodes|=98, |Sat(phi1)|=33, |Sat(phi2)|=13`).
- Original screening verifier preserved at `notes/screening-verify-scout-5.py`.

## Scope and Non-Claims

- Status is `reported` (`2026-12-29T17:08:00Z` as `#377`) / `outcome: proved` (`written proof, internally audited`): **global** $M$-automaton recognizability of $\mathrm{Sat}_M(\varphi)$ is proved in `PROOF.md` (tower height $O(d(\varphi))$; Atig *LMCS 2012* Theorem 6.3 used as a published black box).
- **Local** fixed-$n$ `CTL`/`CTL*`/$\mu$-calculus model checking from $(q, \varepsilon^n)$ (or a single fixed configuration) is **already solved** in $\exp_n(\mathrm{poly}(|G|^2))$ by Meyer & van der Wall (*FSTTCS 2020*, `10.4230/LIPIcs.FSTTCS.2020.52`, Thm 1/8; correcting Seth *LFCS 2009*); no novelty is claimed for the local problem, and elementary complexity for the **global** $M$-automaton remains open.
- Not externally peer-reviewed and not formalized in Lean 4; disjoint Gate 3 novelty check `PASS` (`watch-4`, [`notes/novelty-g3-watch-4.md`](notes/novelty-g3-watch-4.md)).
