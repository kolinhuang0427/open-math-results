---
slug: "anselmo-dmtcs406-reg-subset-ald"
title: "Does the Associative Language Description (ALD) family include all regular languages?"
source: "Marcella Anselmo, Alessandra Cherubini, and Pierluigi San Pietro, 'Regular languages and associative language descriptions', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 9:2 (2007), pp. 153–174 (received 15 Jan 2005, revised 10 Jun 2005, accepted 1 Jul 2005, published 2007-01-01; 0 errata), Section 1 (pp. 153–154) and Section 4 (pp. 172–173)"
doi: "10.46298/dmtcs.406"
identifiers: ["doi:10.46298/dmtcs.406", "hal:hal-00966526", "dmtcs:406"]
vor_url: "https://dmtcs.episciences.org/406"
vor_pdf_url: "https://dmtcs.episciences.org/406/pdf"
vor_pdf_sha256: "5d8ee9ce677c051856de18c6c038d95959c327c0284fe60f64dc0c8017c0bbb0"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-27T01:59:03Z"
---

# Anselmo–Cherubini–San Pietro (2007), §1 & §4: $\mathrm{REG} \subseteq \mathrm{ALD}$

> **Disclaimer:** Written proof (`PROOF.md`) and exact finite integer verification (`verify.py`) only; **not externally peer reviewed and not formalized in Lean 4**.

## Primary Source & VoR Provenance

- **Paper:** Marcella Anselmo, Alessandra Cherubini, and Pierluigi San Pietro, *"Regular languages and associative language descriptions"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **9:2** (2007), pp. 153–174 (`received 15 Jan 2005, revised 10 Jun 2005, accepted 1 Jul 2005, published 2007-01-01`, **19.5 years** since publication; **21.5 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/406`](https://dmtcs.episciences.org/406) (license `https://about.hal.science/hal-authorisation-v1`, `0` errata), PDF [`https://dmtcs.episciences.org/406/pdf`](https://dmtcs.episciences.org/406/pdf) (`309,957` bytes, `22` pages matching published `pp. 153–174`, SHA-256 `5d8ee9ce677c051856de18c6c038d95959c327c0284fe60f64dc0c8017c0bbb0`).
- **HAL record:** `hal-00966526`, `version_i=1` (`status_i=11`, no `v2+`, `https://inria.hal.science/hal-00966526v1`; note HAL metadata lists `page_s: "153--173"` while the served VoR PDF ends on printed p. `174`).

## Definitions (Section 2, pp. 154–155)

Let $\Sigma$ be a finite alphabet, and let $\Delta, \perp \notin \Sigma$ be the placeholder and left/right terminator. A *stencil tree* $T$ has internal nodes labelled $\Delta$ and leaves labelled in $\Sigma \cup \{\epsilon\}$; its *constituents* $K_i$ are height-$1$ subtrees with leaves in $\Sigma \cup \{\epsilon, \Delta\}$, and $\tau(T), \tau(K_i)$ denote frontiers. Excising the maximal subtree $T_i$ rooted at $i$ (leaving $\Delta$) gives $\tau(T') = s \Delta t$, with $\mathrm{left}(K_i, T) = s$ and $\mathrm{right}(K_i, T) = t$.

An **Associative Language Description (ALD)** is a finite set $A$ of rules $(x, z, y)$ with $x \in (\epsilon \cup \perp)\Sigma^*$, $y \in \Sigma^*(\perp \cup \epsilon)$, and $z \in (\Sigma \cup \{\Delta\})^* \setminus \{\Delta\}$. A constituent $K_i$ of $T$ is *matched* by $(x, z, y) \in A$ iff (1) $z = \tau(K_i)$, (2) $x$ is a suffix of $\perp \mathrm{left}(K_i, T)$, and (3) $y$ is a prefix of $\mathrm{right}(K_i, T)\perp$. A stencil tree $T$ is *valid* for $A$ iff every constituent is matched by some rule of $A$; the language is $L(A) = \{\tau(T) : T \text{ valid for } A\}$.

## Verbatim Open Problem (Abstract, p. 153; §1, p. 154; §4, pp. 172–173)

> *"Various properties of ALD have been investigated, but many theoretical questions are still open. For instance, it is unknown, at the present, whether the ALD family includes the regular languages."*

> *"The main open problem about the ALD family is the inclusion of regular languages in the ALD family. ... These considerations, together with many efforts towards finding a negative answer to the question, seem to support the conjecture that every regular language is ALD. Unfortunately, the proof techniques applied to show that each of these families are ALD do not seem to be generalizable to every regular language."*

## Resolution Summary

**PROVED (`YES`): $\mathrm{REG} \subseteq \mathrm{ALD}$ (`PROOF.md`).** For every finite alphabet $\Sigma$ and every regular language $L \subseteq \Sigma^*$, there exists a finite Associative Language Description $A(L)$ with $L(A(L)) = L$:

- Stratify the finite transition semigroup $S = \varphi(\Sigma^+)$ of a complete DFA $\mathcal{D} = (Q, \Sigma, \delta, q_0, F)$ ($m = |Q| \ge 2$) by Green's $\mathcal{J}$-class height ($H = \max \mathrm{ht}(J)$).
- **Family 1 (`LOOP`, right context $c \in \Sigma$):** Left-context stabilizer rules $(x, \Lambda^+(u), c)$ with $\varphi(xu) = \varphi(x)$ collapse any single-$\mathcal{J}$-class stretch via greedy last-visit extraction and Green's stability (Lemmas 1–2).
- **Families 2–3 (`SPINE_TERM` / `SPINE_STEP`, right context $\perp$):** Recursive $h$-clean factor matching and multi-level override-rank decoding ($\mathrm{decode} : \mathcal{X} \setminus \{\perp\} \rightharpoonup Q$) encode DFA states in a prefix-localized window of length $K_{\max}$, backed by $\ge m$ $h$-free slots (Lemma 3, via Green's Location Lemma), exact prefix locality (Lemma 4), and at most one overlapping skip per spine step (Lemma 5), preserving $K_{\max}$-letter $\Delta$-free literal buffers before every cut.
- **Corollaries:** Resolves §3.5 (p. 170) for all regular commutative languages over arbitrary finite alphabets, and establishes $\mathbf{CS} \subseteq \mathrm{ALD}_1$ (completely simple semigroups, $H = 1$ with left-context length $1$), $\mathcal{R}$-/$\mathcal{L}$-trivial regular languages, and all height-bounded Dyck languages $D_{m, \le h}$ as ALD.

## Verification

Command: `.venv/bin/python -B -W error -u targets/anselmo-dmtcs406-reg-subset-ald/verify.py` (exit `0`; exact integer arithmetic, zero floats, zero float division `/`, zero `math`/`random`/`numpy`, AST self-audited):

```text
[PASS] AST self-audit: zero floats, zero float division, zero random/math imports.
[PASS] H1_Group_S3       : |Q|=3, |S|= 6, H=1, K_max=  0, W_spine= 14, tested=11, obs_max_spine=  6, obs_max_loop= 6
[PASS] H1_CS_S3xR2       : |Q|=4, |S|=12, H=1, K_max=  0, W_spine= 26, tested= 7, obs_max_spine=  8, obs_max_loop=12
[PASS] H2_L_bb_even      : |Q|=4, |S|=12, H=2, K_max=  6, W_spine= 40, tested=18, obs_max_spine= 19, obs_max_loop= 4
[PASS] H1_Unary_mod3     : |Q|=3, |S|= 3, H=1, K_max=  0, W_spine=  8, tested= 4, obs_max_spine=  3, obs_max_loop= 3
[PASS] H2_Unary_idx2_p2  : |Q|=4, |S|= 3, H=2, K_max=  6, W_spine= 22, tested= 4, obs_max_spine=  8, obs_max_loop= 2
[PASS] H2_T2             : |Q|=2, |S|= 4, H=2, K_max=  4, W_spine= 18, tested=16, obs_max_spine= 12, obs_max_loop= 2
[PASS] H2_U2_wr_Z2       : |Q|=4, |S|= 6, H=2, K_max=  6, W_spine= 28, tested=12, obs_max_spine= 15, obs_max_loop= 4
[PASS] H3_4st_Band       : |Q|=4, |S|= 5, H=3, K_max= 28, W_spine= 86, tested=19, obs_max_spine= 53, obs_max_loop= 1
[PASS] H3_B2_with_c      : |Q|=3, |S|= 6, H=3, K_max= 18, W_spine= 60, tested= 4, obs_max_spine= 14, obs_max_loop= 2
[PASS] H3_T3             : |Q|=3, |S|=27, H=3, K_max= 18, W_spine=102, tested= 9, obs_max_spine= 31, obs_max_loop= 4
[PASS] H3_Dyck2          : |Q|=4, |S|=14, H=3, K_max= 28, W_spine=104, tested= 6, obs_max_spine= 10, obs_max_loop= 2
[PASS] H3_Shuffle_abcd   : |Q|=5, |S|=25, H=3, K_max= 40, W_spine=160, tested= 3, obs_max_spine= 27, obs_max_loop= 4
[PASS] H3_T3_no_eps      : |Q|=3, |S|=27, H=3, K_max= 18, W_spine=102, tested= 8, obs_max_spine= 41, obs_max_loop= 4
[PASS] H4_4st_chain      : |Q|=4, |S|= 8, H=4, K_max=155, W_spine=437, tested=17, obs_max_spine=160, obs_max_loop= 2
[PASS] CYK_T2_H2         : exhaustive len 0..11 (4095 words): FP=0, FN=0!
[PASS] CYK_T2_H2_no_eps  : exhaustive len 0..11 (4095 words): FP=0, FN=0!
[PASS] CYK_3st_H3_nongrp : exhaustive len 0..10 (2047 words): FP=0, FN=0!
[PASS] CYK_4st_Band_H3   : exhaustive len 0..6 (1093 words): FP=0, FN=0!
[PASS] CYK_H1_CS_S3xR2   : exhaustive len 0..10 (2047 words): FP=0, FN=0!
[PASS] CYK_H2_L_bb_even  : exhaustive len 0..10 (2047 words): FP=0, FN=0!
[PASS] CYK_Empty_Lang    : exhaustive len 0..8 (511 words): FP=0, FN=0!

ALL VERIFICATION CHECKS PASSED 100%.
```

## Scope and Non-Claims

- **Claimed result:** $\mathrm{REG} \subseteq \mathrm{ALD}$ (every regular language over any finite alphabet is an ALD language, including arbitrary-alphabet regular commutative languages from §3.5 p. 170).
- **Out of scope:** Optimality of rule counts, pattern width $W_{\mathrm{spine}}$, or left-context length $K_{\max}$; non-regular inclusions (e.g., $\mathrm{CFL}$ vs. $\mathrm{ALD}$).
- **Finite verification scope:** `verify.py` verifies Lemma 1 exhaustively on $14$ finite semigroups ($H = 1 \dots 4$), tests constructive parsing and independent Definition-2.3 validity across all $14$ DFAs (words up to length $220$), and performs exhaustive exact CYK soundness/completeness checks (`FP=0, FN=0`) on $7$ suites totaling $15{,}935$ words. The general result follows from the analytic proof in `PROOF.md`.
- **Review status:** Written proof and exact finite integer verification only; **not externally peer reviewed and not formalized in Lean 4**.
