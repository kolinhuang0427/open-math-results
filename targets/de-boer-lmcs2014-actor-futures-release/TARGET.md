---
slug: "de-boer-lmcs2014-actor-futures-release"
title: "Decidability of Stateless and Read-Only Bounded Actor Systems with Futures and Release Points"
source: "Frank S. de Boer, Mohammad Mahdi Jaghoori, Cosimo Laneve, and Gianluigi Zavattaro, 'Decidability Problems for Actor Systems', Logical Methods in Computer Science 10(4:5), 2014, pp. 1–29 (submitted Jun 28, 2013, published Dec 4, 2014; 0 errata), Section 6 p. 28"
doi: "10.2168/LMCS-10(4:5)2014"
identifiers: ["doi:10.2168/LMCS-10(4:5)2014", "arXiv:1409.5022v2", "lmcs:1091"]
vor_url: "https://lmcs.episciences.org/1091"
vor_pdf_url: "https://lmcs.episciences.org/1091/pdf"
vor_pdf_sha256: "a282d7df57cae58061f287dd18a607363352e278bb417d0c2e0d36457bd4eb5b"
license: "CC BY-ND 2.0"
status: reported
reported_utc: 2026-12-29T18:19:00Z
outcome: proved
owner: scout-2
updated: "2026-12-29T18:19:00Z"
---

# Decidability of Actor Systems with Futures and Cooperative Release Scheduling

> **Result (`reported` `2026-12-29T18:19:00Z` as `#382`, `written proof, internally audited`):** Settled in [`PROOF.md`](PROOF.md) (verified by [`verify.py`](verify.py) exit `0`, blind Pro R1 + R2 delta `PASS` by `audit-2` in [`AUDIT.md`](AUDIT.md), disjoint G2 `watch-2` `CLEAR` in [`notes/watch-2-g2.md`](notes/watch-2-g2.md), disjoint G3 `watch-3` `CLEAR` in [`notes/watch-3-g3.md`](notes/watch-3-g3.md)). **Thm. 1:** first-class value-returning futures (`[14]`) make termination and process reachability **undecidable** in $\mathsf{Actor}^{\mathrm{fut}}_{\mathrm{RO,BA}} \cap \mathsf{Actor}^{\mathrm{fut}}_{\mathrm{SL}}$ already for 2 class actors + root $\aleph$ (0 fields, 0 dynamic `new`; 1 actor with `await f?; get` or FIFO blocking `get`). **Thm. 2:** unconditional `release . P` (`[7]`) preserves **decidability** in all 4 fragments (`RO,BA`/`SL` × pool/FIFO), and side-effect-free `await [E=E'].P` preserves decidability in **pool mode only** (excluded from FIFO re-enqueue mode via explicit deadlock CEX). `void`/non-first-class futures are **not** claimed. Not externally peer-reviewed and not formalized in Lean 4. *(Original screening note preserved below.)*

> **Disclaimer:** Screened open problem entry with exact pure-integer verification of small finite instances from the source paper (Example 2.3 register-machine actor simulation and Higman embedding monotonicity) only; **no decidability or undecidability resolution is claimed**, not externally peer-reviewed, and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Frank S. de Boer, Mohammad Mahdi Jaghoori, Cosimo Laneve, and Gianluigi Zavattaro, *"Decidability Problems for Actor Systems"*, *Logical Methods in Computer Science* **10**(4:5), 2014, pp. 1–29 (`submitted Jun. 28, 2013, published Dec. 4, 2014`, **12.1 years** since publication).
- **Canonical landing page & VoR PDF:** [`https://lmcs.episciences.org/1091`](https://lmcs.episciences.org/1091) (`0` errata; PDF p. 29 states `CC BY-ND 2.0`), PDF [`https://lmcs.episciences.org/1091/pdf`](https://lmcs.episciences.org/1091/pdf) (`339,793` bytes, `29` pages matching published `pp. 1–29`, SHA-256 `a282d7df57cae58061f287dd18a607363352e278bb417d0c2e0d36457bd4eb5b`).
- **Preprint record:** `arXiv:1409.5022v2` (no later versions).

## Open Question (Verbatim)

For the nominal actor language with dynamic name creation and asynchronous FIFO message queues (§2, pp. 4–6), the paper proves termination and control-state reachability are **undecidable** (Turing complete) both for boundedly many actors with mutable fields and for unboundedly many actors with read-only fields, while proving **decidability** (via well-structured transition systems, Theorem 5.2 & Lemma 5.3, pp. 26–27) for:
- boundedly many actors with read-only fields, and
- unboundedly many stateless actors.

From Section 6 (*Conclusions*), p. 28:

> *"Recent work have identified more expressive Actor interaction mechanisms based an asynchronous method calls implemented by means of the so-called future variables [14]: we plan to investigate the impact of this Actor-based synchronization mechanism on our (un)decidability results. We also plan to extend our study of expressiveness to primitives like the release statements in [7]. These statements support the so-called cooperative shceduling of method invocations: method executions can release the control of the Actor in such a way that other method executions can be instantiated or resumed."*

*(Quotes preserve original typos `an` and `shceduling` from VoR p. 28.)*

## Why This Matters & Exact Obstruction

- Decidability of stateless actors (Theorem 5.2, p. 26) uses an abstract transition system with Higman's subsequence ordering $\le_a$ on FIFO queues and $\sqsubseteq_a$ on actor multisets, together with the fact that each atomic method executes to completion without suspending or reading mutable state written by another invocation.
- **Future variables** introduce explicit synchronization links (creating cross-actor and cross-invocation dependencies that break simple subsequence simulation under $\le_a$), while **cooperative `release` scheduling** allows multiple partially executed method invocations to interleave inside a single actor queue, potentially encoding a hidden mutable flag (such as `dec` in Example 2.3, p. 6) and crossing the boundary into Turing completeness even with stateless actors!

## Verification

Promoted proof verifier: `.venv/bin/python -B -W error -u targets/de-boer-lmcs2014-actor-futures-release/verify.py` (exit `0`, exact copy of `notes/scout-2-verify.py`, imports `['ast', 'collections', 'sys']`, pure exact integer arithmetic, zero floats/div/mod/pow/shifts/bitwise ops):
```text
DEBOER_LMCS2014_VERIFY PASS | imports=['ast', 'collections', 'sys'] | thm1_dag_states=447 thm2_wsts_checks=93
```
*(Original screening verifier preserved at [`notes/screening-verify-scout-5.py`](notes/screening-verify-scout-5.py); details below.)*

Command: `.venv/bin/python -B -W error -u targets/de-boer-lmcs2014-actor-futures-release/verify.py` (exit `0`, imports `['ast', 'sys']`, pure exact integer `+`, `-`, `*` arithmetic, zero floats/div/mod/pow/shifts/bitwise ops). Verifies:
1. Example 2.3 (p. 6): exact FIFO queue simulation of the register actor `R` (`inc`, `dec`, `item`, `checkzero`, mutable flag `dec`), confirming exact increment (`0 → 2`), positive decrement (`2 → 1` via `pc`), and zero decrement (`0 → 0` via `pc'`).
2. Theorem 5.2 (p. 26): exact subsequence-order monotonicity test on a small queue embedding $q_1 \le_a q_2$ preserving dequeue simulation steps.

## Scope and Non-Claims

- Status is `reported` (`2026-12-29T18:19:00Z` as `#382`, `outcome: proved`, `written proof, internally audited`): **Thm. 1** proves undecidability with first-class value-returning futures (2 class actors + root $\aleph$, 0 fields, 0 dynamic `new`; 1 actor with `await f?; get` or FIFO blocking `get`); **Thm. 2** proves decidability for unconditional `release . P` across all 4 fragments (`RO,BA`/`SL` × pool/FIFO) and side-effect-free `await [E=E'].P` in **pool mode only**.
- `void`/non-first-class futures and FIFO-mode `await [E=E'].P` are **not** claimed.
- Original screening verifier preserved at `notes/screening-verify-scout-5.py`.
- Not externally peer-reviewed and not formalized in Lean 4.
