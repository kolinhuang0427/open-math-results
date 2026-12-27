---
slug: "joyner-dmtcs429-qqr-code-duality"
title: "Duality and Complementary-Dual Structure of Quasi-Quadratic Residue (QQR) Codes"
source: "David Joyner, 'On quadratic residue codes and hyperelliptic curves', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 10:1 (2008), pp. 129–146 (received Oct 20, 2006, revised Feb 21, 2008, accepted Mar 21, 2008; 0 errata), Section 2, Conjecture 3 (p. 133) and Section 3, Conjecture 4 (p. 139)"
doi: "10.46298/dmtcs.429"
identifiers: ["doi:10.46298/dmtcs.429", "hal:hal-00972302", "dmtcs:429"]
vor_url: "https://dmtcs.episciences.org/429"
vor_pdf_url: "https://dmtcs.episciences.org/429/pdf"
vor_pdf_sha256: "14efa789ae399af03e9a6ad18962e1b8760e74f7e19387d42b1e87f99bb72592"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-27T09:39:06Z"
---

# Duality and Complementary-Dual Structure of Quasi-Quadratic Residue (QQR) Codes

> **Status & Disclaimer:** **Proved (candidate)** — complete self-contained elementary proof of **both Conjecture 3 (p. 133) and Conjecture 4 (p. 139)** for all odd primes $p \ge 3$ in `PROOF.md`, accompanied by exact pure-integer verification in `verify.py`. **Not externally peer reviewed and not formalized in Lean 4.**

## Primary Source & VoR Provenance

- **Paper:** David Joyner, *"On quadratic residue codes and hyperelliptic curves"*, *DMTCS* Vol. **10:1** (2008), pp. 129–146 (`received October 20, 2006, revised February 21, 2008, accepted March 21, 2008`, **18.8 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/429`](https://dmtcs.episciences.org/429) (license `https://about.hal.science/hal-authorisation-v1`, `0` visible errata), PDF [`https://dmtcs.episciences.org/429/pdf`](https://dmtcs.episciences.org/429/pdf) (`198,629` bytes, `18` pages matching published `pp. 129–146`, SHA-256 `14efa789ae399af03e9a6ad18962e1b8760e74f7e19387d42b1e87f99bb72592`).
- **HAL record:** `hal-00972302`, `version_i=1` (`status_i=11`, no `v2+`).

## Settled Conjectures (Verbatim)

**Conjecture 3 (Section 2, p. 133 / PDF p. 5):**

> *"Conjecture 3 For $p \equiv 1 \pmod 4$, the associated QQR code and its dual satisfy: $C_{NQ} \oplus C_{NQ}^\perp = \mathbb{F}_2^{2p}$, where $\oplus$ stands for the direct product (so, in particular, $C_{NQ} \cap C_{NQ}^\perp = \{0\}$). If $p \equiv 3 \pmod 4$ then the associated QQR code is self-dual: $C_{NQ}^\perp = C_{NQ}$."*

**Conjecture 4 (Section 3, p. 139 / PDF p. 11):**

> *"Conjecture 4 If $p \equiv 1 \pmod 4$ then the code $C'$ spanned by $C_{NQ}$ and the all ones codeword (i.e., the smallest code containing $C_{NQ}$ and all its complementary codewords) is a formally self-dual code of dimension $p$. Moreover, if $A = [A_0, A_1, \dots, A_n]$ denotes the weight distribution vector of $C_{NQ}$ then the weight distribution vector of $C'$ is $A + A^*$, where $A^* = [A_n, \dots, A_1, A_0]$."*

*(Definitions from pp. 131–132: let $p$ be an odd prime, $R = \mathbb{F}_2[x]/(x^p - 1)$, $Q \subset \mathbb{F}_p^\times$ the quadratic residues, $N \subset \mathbb{F}_p^\times$ the non-residues, and $r_S(x) = \sum_{a \in S} x^a \in R$. The QQR code is $C_{NQ} = \{(r_N r_S, r_Q r_S) : S \subseteq \mathbb{F}_p\} \subseteq \mathbb{F}_2^{2p}$, of dimension $p$ if $p \equiv 3 \pmod 4$ and $p - 1$ if $p \equiv 1 \pmod 4$. Note that p. 130 writes "odd prime $p > 5$" in prose, whereas Example 1 on p. 133 computes $p = 5$; `PROOF.md` covers every odd prime $p \ge 3$.)*

## Result Summary (`PROOF.md`)

Working in $R = \mathbb{F}_2[x]/(x^p - 1)$ with the reciprocal involution $f^*(x) = f(x^{-1})$ and $\mathbf{1} = r_{\mathbb{F}_p}$:
- $u = (u_1, u_2) \in C_{NQ}^\perp \iff u_1 r_N^* + u_2 r_Q^* = 0$, and $r_N + r_Q = 1 + \mathbf{1}$ with $(1 + \mathbf{1})^2 = 1 + \mathbf{1}$ and $\operatorname{ann}(1 + \mathbf{1}) = \{0, \mathbf{1}\}$.
- **$p \equiv 3 \pmod 4$:** $-1 \in N \implies r_N^* = r_Q, r_Q^* = r_N \implies C_{NQ} \subseteq C_{NQ}^\perp$, and $\dim C_{NQ} = p \implies C_{NQ}^\perp = C_{NQ}$.
- **$p \equiv 1 \pmod 4$:** $-1 \in Q \implies r_N^* = r_N, r_Q^* = r_Q \implies (r_N^2 + r_Q^2)f = (1 + \mathbf{1})f = 0 \implies f \in \{0, \mathbf{1}\} = \ker \phi$, giving $C_{NQ} \oplus C_{NQ}^\perp = \mathbb{F}_2^{2p}$ (and explicitly $C_{NQ}^\perp = \sigma(C_{NQ}) \oplus \operatorname{span}_{\mathbb{F}_2}\{(\mathbf{1}, 0), (0, \mathbf{1})\}$ for $\sigma(u_1, u_2) = (u_2, u_1)$).
- **Conjecture 4 ($p \equiv 1 \pmod 4$):** $(\mathbf{1}, \mathbf{1}) \notin C_{NQ}$, so $\dim C' = p$ and $C' = C_{NQ} \sqcup ((\mathbf{1}, \mathbf{1}) + C_{NQ})$ has weight distribution $A + A^*$; furthermore $\sigma(C') \subseteq (C')^\perp$ with matching dimension $p$, giving $(C')^\perp = \sigma(C')$ (isodual, hence formally self-dual).

## Novelty & Prior-Art Check Summary

Independent literature audit completed `2026-12-27T04:18Z` (no prior proofs or counterexamples found):
- VoR verified (`18` pp. == `pp. 129–146`, `198,629` B, SHA-256 `14efa789…2592`, `0` errata, `hal-authorisation-v1`, `hal-00972302` v1). The `19`-page HAL v1 self-deposit (`dcef61e3…7ecf`) was excluded from non-self totals.
- `S2 DOI` returned `7/7` citing records (`CR=0`, `OCv2=0`, OpenAlex `W1517204591` `7`); `2` disjoint non-self OA PDFs were scanned (`33` pp. / `434,943` PDF bytes / `75,281` UTF-8 bytes / `72,676` chars): Boston & Hao (`arXiv:1705.06413` / *AMC* **12**(2):363–385, 2018) treats $p \equiv 3 \pmod 4$ and merely asserts *"QQR codes are self-dual"* citing Joyner (2008) itself without proof (answering only Duursma's RH question, not Conj. 3 for $p \equiv 1 \pmod 4$ or Conj. 4); Javelle–Mhalla–Perdrix (`arXiv:1204.4564`) cites Prop. 1 only.
- `0` prior proofs or counterexamples of Conjecture 3 or Conjecture 4 were found across checked open registries and targeted web searches (`2008–2026`). Disclosed uninspected closed/secondary items remain: Bazzi (2003 thesis), Bazzi–Mitter (2006 *IEEE TIT* 52:3210–3219), Gaborit (2001 *ENDM* 6:423–432), Joyner–Kim (2011 book chapter), Boston–Hao (*Allerton* 2016), two closed book-chapter reference lists, one unlinked 2014 thesis, and zbMATH/DBLP/ECCC/MathSciNet/Google Scholar.

## Verification

Command: `.venv/bin/python -B -W error -u targets/joyner-dmtcs429-qqr-code-duality/verify.py` (exit `0`, strict pure-integer AST whitelist, zero floats/divisions/mods/powers/shifts/bitwise ops, zero augmented assignments):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['USub'] fconsts=0 open_calls=1 nodes=2879
CLEAN_JOYNER08_QQR_DUALITY_OK primes=15 p1mod4=7 p3mod4=8 p3=match ex1=match ex4_p13=match conj4_p5=match
ALL_CHECKS_PASSED
```

*(AST disclosure: `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['USub']`, `fconsts=0`, `open_calls=1` [line 24 inside `ast_self_audit`]. Lines matching `float`/`complex`/`open`: L17 docstring `"floats"`, L24 `open(path, "r")`, L32/L50/L56/L57/L319 `open_calls`, L41 `(float, complex)` in `isinstance`, L49 string `"open"`, L367 string `" open_calls="`. Checks all 15 odd primes $3 \le p \le 53$, the explicit dual decomposition for $p \equiv 1 \pmod 4$, $(C')^\perp = \sigma(C')$, Joyner's Example 1 weight distributions for $p = 5, 7, 11, 13$, $p = 3$, Example 4 for $C'$ at $p = 13$, and $A + A^*$ at $p = 5$.)*

## Scope and Non-Claims

- Settles Conjecture 3 (p. 133) and Conjecture 4 (p. 139) of Joyner (2008) for all odd primes $p \ge 3$ (and removes the conditional assumption of Conjecture 3 from Lemma 2, p. 133, and Corollary 2, p. 137, for $p \equiv 3 \pmod 4$).
- Does **not** claim non-binary alphabets, composite moduli, Goppa's conjecture (Conjecture 1), the Bazzi–Mitter conjecture (Conjecture 2), Duursma's Riemann hypothesis, or general minimum-distance/weight-distribution conjectures.
- Not externally peer reviewed and not formalized in Lean 4.
