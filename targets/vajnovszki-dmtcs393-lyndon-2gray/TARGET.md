---
slug: "vajnovszki-dmtcs393-lyndon-2gray"
title: "2-Gray Codes and Loopless Generation for Binary Necklaces and Lyndon Words"
source: "Vincent Vajnovszki, 'Gray code order for Lyndon words', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 9:2 (2007), pp. 145–152 (received Dec 29, 2004, revised Jun 8, 2005, accepted Jun 21, 2005; 0 errata), Section 4, p. 149"
doi: "10.46298/dmtcs.393"
identifiers: ["doi:10.46298/dmtcs.393", "hal:hal-00966527", "dmtcs:393"]
vor_url: "https://dmtcs.episciences.org/articles/393"
vor_pdf_url: "https://dmtcs.episciences.org/articles/393/download"
vor_pdf_sha256: "95e10cc275daa0a1b3cda7dd7bd630c0852e100d4c6ae450801a984d7fee74a9"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
reported_utc: 2026-12-29T19:40:00Z
outcome: proved
owner: audit-1
updated: "2026-12-29T19:40:00Z"
---

# 2-Gray Codes and Loopless Generation for Binary Necklaces and Lyndon Words

> **Disclaimer:** Reported internally audited result (`#388`, **Part 2 only**, `written proof, internally audited`): **explicit loopless $O(1)$ worst-case, $O(n)$-space generator `LooplessDualReflected` for binary `pre`, `neck`, `lyn` in exact Definition-1 dual reflected order**; Part 1 (2-Gray code existence) is attributed to prior literature and not claimed here. Not external peer review, and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Vincent Vajnovszki, *"Gray code order for Lyndon words"*, *DMTCS* Vol. **9:2** (2007), pp. 145–152 (`received 29 Dec 2004, revised 8 Jun 2005, accepted 21 Jun 2005`, **21.5 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/articles/393`](https://dmtcs.episciences.org/articles/393) (license `https://about.hal.science/hal-authorisation-v1`, `0` visible errata), PDF [`https://dmtcs.episciences.org/articles/393/download`](https://dmtcs.episciences.org/articles/393/download) (`8` pages matching `pp. 145–152` [p. 152 blank], SHA-256 `95e10cc275daa0a1b3cda7dd7bd630c0852e100d4c6ae450801a984d7fee74a9`).
- **HAL record:** `hal-00966527`.

## Open Problem Statement (Verbatim, Section 4, p. 149)

> *"It can be shown that, in general, there is no listing for length $n$ necklaces in which successive representatives differ in just one bit (23). The existence of Gray codes for necklaces or Lyndon words where successive objects differ in at most two positions and a loopless implementation ($O(1)$ in the worst case) of our algorithm remain open problems."*

*(Context, pp. 146–148: Theorem 1 proves that dual reflected order $\prec$ — defined by odd number of `0`s in the prefix up to the leftmost differing bit — yields a circular $3$-Gray code on length-$n$ binary pre-necklaces, necklaces, and Lyndon words, generated in $O(1)$ amortized time. Note: in Table 2 [p. 149, $n = 5$], the necklace and Lyndon columns indeed have max Hamming distance `2` and `1` respectively, while the pre-necklace column has step `3` between `01101` and `01010`, and the paper's `gen_Gray` pseudocode on p. 148 omits a minor parity adjustment relative to Definition 1.)*

## Screening Findings & Proof Lead

- **Dedup & novelty check:** `0` hits for `dmtcs.393` / `hal-00966527` / `"dual reflected order"` across existing entries, `RESULTS.md`, and `0` relevant hits in `907` local snapshot files (`1` unrelated Baril–Kirgizov–Vajnovszki `q`-decreasing words hit).
- **Prior-art note for follow-up review:** Check Sawada–Williams (*TCS* 2013, fixed-density necklaces), Sawada–Williams–Wong (*JDA* 2017, colex & BRGC order), and Weston–Vajnovszki (*GASCOM'06* / *PU.M.A.*) to confirm whether an unrestricted-density binary **2-Gray code** or **loopless** ($O(1)$ worst-case) dual-reflected generator was subsequently found!
- **2-line verdict:** Crisp 21.5-year-old combinatorial-generation YES/NO question (does every length $n$ admit a binary 2-Gray code for unrestricted necklaces / Lyndon words, and does dual reflected order admit a loopless $O(1)$ worst-case generator?).

## Result Summary (`reported` `2026-12-29T19:40:00Z` as `#388`, Part 2 only, `written proof, internally audited`)

Proved in [`PROOF.md`](PROOF.md) (exact copy of `notes/audit-1-proof.md`, kept verbatim after R1 audit; promoted [`verify.py`](verify.py) exit `0`; blind Pro R1 `PASS` by `audit-2` in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-1` `CLEAR`; disjoint G3 `watch-2` `CLEAR`):
- **Part 2 (proved here):** Explicit **loopless $O(1)$ worst-case, $O(n)$-space** generator `LooplessDualReflected` for all three binary families (**pre-necklaces `pre`, necklaces `neck`, Lyndon words `lyn`**) in exact Definition-1 dual reflected order ($\le 3$ bit writes per step, zero loops/recursion/div/mod/mult in `step()`, stack depth $\le n - 1$, direct 3-Gray corollary, and p. 148 `gen_Gray` period-update bug fix).
- **Part 1 (prior art, NOT claimed here):** Existence of binary 2-Gray codes for necklaces and Lyndon words is explicitly attributed to Vajnovszki (*IPL* 2008, `10.1016/j.ipl.2007.10.011`), Sawada–Williams–Wong (*JDA* 2017, `10.1016/j.jda.2017.10.002`), and Sawada–Williams–Wong (*TCS* 2022, `10.1016/j.tcs.2022.08.024` — noting `10.1016/j.tcs.2022.06.003` is Baril–Kirgizov–Vajnovszki `q`-decreasing words).

## Verification

Promoted proof verifier: `.venv/bin/python -B -W error -u targets/vajnovszki-dmtcs393-lyndon-2gray/verify.py` (exit `0`, exact copy of `notes/verify-audit-1.py`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] fconsts=0 step_loops=0 step_cycles=0 step_dag_depth=3 step_binops=['Add', 'Sub']
TABLE2_AND_P148_BUG_WITNESS=PASS
EXHAUSTIVE_DEF1_N1_TO_14=PASS max_ops={'pre': 58, 'neck': 75, 'lyn': 71} (all_flips<=3, all_circular_hd<=1, zero_stack_invariant=100%)
LARGE_N_15_TO_20_COUNTS_AND_CONST_OPS=PASS max_ops={'pre': 58, 'neck': 79, 'lyn': 73}
ALL_CHECKS_PASSED
```

*(Original screening baseline verifier preserved at [`notes/screening-verify-scout-4.py`](notes/screening-verify-scout-4.py); stdout below.)*

## Verification Baseline

Command: `.venv/bin/python -B -W error -u targets/vajnovszki-dmtcs393-lyndon-2gray/notes/screening-verify-scout-4.py` (exit `0`, imports `['ast', 'sys']`, pure exact integer arithmetic `+`, `-`, `*`, zero floats/divisions/mods/powers/shifts/bitwise ops, zero unary ops, zero augmented assignments):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=[] fconsts=0 open_calls=1 nodes=1101
VAJNOVSZKI07_GRAY_OK tab2_exact=True stats=((3, 4, 2, 2, 1), (4, 6, 2, 3, 2), (5, 8, 2, 6, 1), (6, 14, 3, 9, 2), (7, 20, 3, 18, 3), (8, 36, 3, 30, 3))
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Status is `reported` (`2026-12-29T19:40:00Z` as `#388`, **Part 2 only**, `outcome: proved`, `written proof, internally audited`).
- Part 1 (binary 2-Gray existence) is attributed to `IPL 2008` / `JDA 2017` / `TCS 2022` (`10.1016/j.tcs.2022.08.024`) and **NOT** claimed here.
- Minor non-blocking nits `N1–N3` are recorded in `AUDIT.md` (`PROOF.md` and `verify.py` kept verbatim).
- Original screening baseline verifier preserved at `notes/screening-verify-scout-4.py`.
- Not external peer review and not formalized in Lean 4.
