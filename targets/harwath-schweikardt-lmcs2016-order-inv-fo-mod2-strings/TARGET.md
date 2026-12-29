---
slug: "harwath-schweikardt-lmcs2016-order-inv-fo-mod2-strings"
title: "Decidable Algebraic Characterization and Effective Syntax for Order-Invariant FO+MOD2 on Strings"
source: "Frederik Harwath and Nicole Schweikardt, 'On the Locality of arb-Invariant First-Order Formulas with Modulo Counting Quantifiers', Logical Methods in Computer Science 12(4:8), 2016, pp. 1–34 (submitted Apr 1, 2016, published Dec 28, 2016; 0 errata), Section 5 p. 33"
doi: "10.2168/LMCS-12(4:8)2016"
identifiers: ["doi:10.2168/LMCS-12(4:8)2016", "arXiv:1611.07716", "lmcs:2620"]
vor_url: "https://lmcs.episciences.org/2620"
vor_pdf_url: "https://lmcs.episciences.org/2620/pdf"
vor_pdf_sha256: "94ec18510edafc0108ad35970b5feb5c15c7d76a1f4b614c3d644200903d7e91"
license: "CC BY-ND 2.0"
status: reported
reported_utc: 2026-12-29T22:15:30Z
outcome: proved
owner: attack-4
updated: "2026-12-29T22:15:30Z"
---

# Decidable Algebraic Characterization and Effective Syntax for $\mathord{<}\text{-inv-FO+MOD}_2$ on Strings

> **Disclaimer (updated `2026-12-29T22:15:30Z`):** **BOTH §5 p. 33 QUESTIONS RESOLVED (#403, `written proof, internally audited`)** — see [`PROOF.md`](PROOF.md) and [`AUDIT.md`](AUDIT.md). Not externally peer reviewed, and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Frederik Harwath and Nicole Schweikardt, *"On the Locality of $\mathrm{arb}$-Invariant First-Order Formulas with Modulo Counting Quantifiers"*, *Logical Methods in Computer Science* **12**(4:8), 2016, pp. 1–34 (`submitted Apr. 1, 2016, published Dec. 28, 2016`, **10.0 years** since publication).
- **Canonical landing page & VoR PDF:** [`https://lmcs.episciences.org/2620`](https://lmcs.episciences.org/2620) (`0` errata; PDF p. 34 states `CC BY-ND 2.0`), PDF [`https://lmcs.episciences.org/2620/pdf`](https://lmcs.episciences.org/2620/pdf) (`630,376` bytes, `34` pages matching published `pp. 1–34`, SHA-256 `94ec18510edafc0108ad35970b5feb5c15c7d76a1f4b614c3d644200903d7e91`).
- **Preprint record:** `arXiv:1611.07716`.

## Open Question (Verbatim)

Over finite string structures $S_w$ over a finite alphabet $\Sigma$, the paper proves that for every odd prime power $p$, $\mathrm{arb}\text{-inv-FO+MOD}_p(\sigma_\Sigma)$ is Hanf $(\log n)^c$-local (Theorem 4.6, p. 28) and closed under disjoint $(\log n)^d$-swaps (Lemma 4.9, p. 29), whereas for every even $p \ge 2$, $\mathord{<}\text{-inv-FO+MOD}_p(\sigma_\Sigma)$ defines the explicit string language $L = L_{\mathrm{even}} \cup L_{\mathrm{odd}}$ over $\Sigma = \{0, 1, 2\}$ (where $L_{\mathrm{left}} := 1^+ 2 0^+ 1^+ 0^+$, $L_{\mathrm{right}} := 1^+ 0^+ 1^+ 2 0^+$, $L_{\mathrm{even}} := \{w \in L_{\mathrm{right}} : |w|_1 \bmod 2 \equiv 0\}$, $L_{\mathrm{odd}} := \{w \in L_{\mathrm{left}} : |w|_1 \bmod 2 \equiv 1\}$) that is not Hanf $\frac{n - 1}{8}$-local (Proposition 4.3, p. 25; duplicated as Proposition 4.4, p. 27 in the VoR PDF).

From Section 5 (*Conclusion*), p. 33:

> *"We have shown that there is an $\mathord{<}\text{-inv-FO+MOD}_2$-definable language which is not Hanf local and hence not $\mathrm{FO+MOD}_q$-definable for any modulus $q$. It would be interesting to understand the expressive power of $\mathord{<}\text{-inv-FO+MOD}_2$ on strings in more detail. Is there a decidable algebraic characterisation of the $\mathord{<}\text{-inv-FO+MOD}_2$-definable languages? Is there a logic with the same expressive power as $\mathord{<}\text{-inv-FO+MOD}_2$ but with an effective syntax?"*

## Why This Matters & Exact Obstruction

- Unlike plain $\mathrm{FO}$ (where order-invariant $\mathrm{FO}$ collapses to $\mathrm{FO}$ on strings, Benedikt–Segoufin) and odd prime powers $p$ (where $\mathrm{arb}\text{-inv-FO+MOD}_p$ stays Hanf polylog-local via disjoint swaps), order-invariant $\mathrm{FO+MOD}_2$ breaks Hanf locality outright on strings even at radius $(n - 1)/8$, escaping every $\mathrm{FO+MOD}_q$.
- Because checking whether a given $\mathrm{FO+MOD}_2$ sentence with an order predicate is order-invariant is semantic (not syntactically decidable), neither an algebraic characterization (analogous to Schützenberger / Barrington–Straubing–Thérien) nor an effective syntax capturing the exact class of $\mathord{<}\text{-inv-FO+MOD}_2$-definable string languages follows from existing disjoint-swap characterizations.

## Result Summary (`reported` `2026-12-29T22:15:30Z` as `#403`, `written proof, internally audited`)

Complete affirmative resolution of **both** *LMCS* **12**(4:8) 2016 §5 p. 33 questions on all non-empty strings $\Sigma^+$ in [`PROOF.md`](PROOF.md) (exact copy of `notes/attack-4-proof.md`, kept verbatim after R1 PASS; promoted [`verify.py`](verify.py) exit `0`; original screening baseline archived at `notes/screening-verify-scout-5.py` `40c81cf0…`; independent blind `audit-1` **R1 PASS** with `0` blocking / `2` trivial editorial nits `N1`–`N2` in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-1` `CLEAR`; disjoint G3 `watch-2` `CLEAR`):
- **Theorem 1.1 (four-way equivalence on $\Sigma^+$):** (1) $\mathord{<}\text{-inv-FO+MOD}_2(\sigma_\Sigma)$ (order-invariant on all finite $\sigma_\Sigma$-structures) $\iff$ (2) $\mathord{<}\text{-inv-FO+MOD}_2^{\mathfrak{C}_\Sigma}(\sigma_\Sigma)$ (order-invariant on $\Sigma$-strings) $\iff$ (3) regular with syntactic semigroup $S(L) \in \mathbf{L(Com \cap \overline{G_2})}$ (decidable in $O(|E(S)|\cdot|S|^2)$ time from the multiplication table of $S(L)$) $\iff$ (4) effective-syntax logic $\mathrm{FO}(\mathrm{MOD}_{2^*}, \mathrm{EC})(\sigma_\Sigma)$.

## Verification

Command: `.venv/bin/python -B -W error -u targets/harwath-schweikardt-lmcs2016-order-inv-fo-mod2-strings/verify.py` (exit `0`, imports `['ast', 'sys']`, `1,360` lines, `12,189` AST nodes, `0` floats, `0` `/` division ops; output ends `SUITE7_PROP32_SHIFT_LOCALITY_OK instances_checked=4` / `ALL_CHECKS_PASSED`). Original baseline separating-pair verifier preserved at `notes/screening-verify-scout-5.py`.

## Scope and Non-Claims

- Both §5 p. 33 questions are resolved affirmatively for all non-empty strings $\Sigma^+$; `PROOF.md` is kept verbatim with `audit-1` trivial editorial nits `N1`–`N2` logged in [`AUDIT.md`](AUDIT.md).
- Novelty residuals (`OA filter=cites:W2594066696` & `S2 ARXIV:1611.07716` / `S2_Q` `429`, unread `ICALP 2018.133` / `CSL 2020.23` / Niemistö 2007 / `TOCL 2017` bodies, `GH lluis_oi` tail `8/18`, `GH code 401`, `DBLP`/`zbMATH` not bypassed) are disclosed in [`AUDIT.md`](AUDIT.md).
- This is an internally audited proof, not external peer review, and not formalized in Lean 4.
