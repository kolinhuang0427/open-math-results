---
slug: "park-dmtcs575-gen-line-graph-comp1"
title: "Complete Characterization of Generalized Line Graphs with Competition Number One"
source: "Boram Park and Yoshio Sano, 'The competition number of a generalized line graph is at most two', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 14:2 (2012), pp. 1–10 (received Oct 13, 2011, accepted Jul 16, 2012; 0 errata), Section 3, Concluding Remark, p. 9"
doi: "10.46298/dmtcs.575"
identifiers: ["doi:10.46298/dmtcs.575", "hal:hal-00990584", "dmtcs:575", "zbl:1283.05240"]
vor_url: "https://dmtcs.episciences.org/575"
vor_pdf_url: "https://dmtcs.episciences.org/575/pdf"
vor_pdf_sha256: "d35608b5aed43aa0e07597aefc41a39da6cffa7f1d81fa42dbb8131b91adbaaa"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-30T16:28:00Z"
---

# Complete Characterization of Generalized Line Graphs with Competition Number One

> **Status & Disclaimer:** **Proved (candidate)** — complete self-contained exact `IFF` characterization of all generalized line graphs $L(H, f)$ with competition number $k(L(H, f)) = 1$ (connected and disconnected), plus a deterministic $O(|V(H)| + |E(H)|)$ decision algorithm from $(H, f)$, in `PROOF.md`, accompanied by exact pure-integer verification in `verify.py`. **Not externally peer reviewed and not formalized in Lean 4.**

## Primary Source & VoR Provenance

- **Paper:** Boram Park and Yoshio Sano, *"The competition number of a generalized line graph is at most two"*, *DMTCS* Vol. **14:2** (2012), pp. 1–10 (`received 13th October 2011, accepted 16th July 2012`, **14.4 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/575`](https://dmtcs.episciences.org/575) (license `https://about.hal.science/hal-authorisation-v1`, PDF p. 1 copyright notice `1365–8050 © 2012 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`, `0` errata), PDF [`https://dmtcs.episciences.org/575/pdf`](https://dmtcs.episciences.org/575/pdf) (`109,251` bytes, `10` pages matching published `pp. 1–10`, SHA-256 `d35608b5aed43aa0e07597aefc41a39da6cffa7f1d81fa42dbb8131b91adbaaa`).
- **HAL / zbMATH / self-deposit:** `hal-00990584`, `version_i=1` (`status_i=11`, no `v2+`), `Zbl 1283.05240`. The author self-deposit `arXiv:1110.2911v2` (`13` pp., `180,861` B, SHA-256 `636196b3b20899bfcd5db2d1e084eb8f023f22d51152cca3373819e4a658a296`) matches the §3 open problem verbatim.

## Open Problem Settled (Verbatim, Section 3, p. 9 / PDF p. 9)

> *"In this note, we showed that the competition number of a generalized line graph is at most two, which is an extension of a result on the competition number of a line graph. In addition, we tried to characterize generalized line graphs whose competition numbers are one, and then found necessary conditions and sufficient conditions for the competition number of a generalized line graph being one. However, these conditions are not necessary-and-sufficient conditions, so it still remains open to give a complete characterization of generalized line graphs whose competition numbers are one."*

## Result Summary (`PROOF.md`)

For a connected finite simple vertex-weighted graph $(H, f)$ with $E(H) \neq \emptyset$ and $(H, f) \neq (K_2, \mathbf{0})$, let $S_0 = \{f = 0\}$, $S_1 = \{f = 1\}$, $S_{\ge 2} = \{f \ge 2\}$, $L_0 = \{v \in S_0 : \deg_H(v) = 1\}$, and $H' = H[S_0 \cup S_1]$. Then $k(L(H, f)) = 1$ **if and only if** at least one of **(C0)**–**(C3)** holds (otherwise $k = 2$):
- **(C0)** $S_{\ge 2} = \emptyset$, and either $S_1 \neq \emptyset$, $L_0 \neq \emptyset$, or $H$ has a triangle with two degree-$2$ vertices.
- **(C1)** $H[S_1]$ contains an edge.
- **(C2)** $H$ contains a triangle $\{u, v, w\} \subseteq S_0$ with $\deg_H(u) = \deg_H(v) = 2$.
- **(C3)** Some component $C$ of $H'$ meets $S_1 \cup L_0$ and satisfies $|E(C)| - |V(C) \setminus (L_0 \cup S_1)| \ge 1$.

For arbitrary (possibly disconnected) $(H, f)$, decomposing $L(H, f) = G_1 \sqcup \dots \sqcup G_t \sqcup I_r$ ($|V(G_i)| \ge 2$, $k(G_i) \in \{1, 2\}$) gives $k(G) = 0$ if $t = 0$, else $\max(0, \min_i k(G_i) - r)$. Given $(H, f)$ explicitly, $k(L(H, f)) \in \{0, 1, 2\}$ is decided in deterministic $O(|V(H)| + |E(H)|)$ time. Four VoR observations (visually confirmed on pp. 5–9: Example 2.9 $f(v_3)/f(v_4)$ swap, Theorem 2.10(ii) implicit $N^-_{D_0}(q_{2t})$ and ordering ellipsis, Fig. 4 $v_1 v_2 \leftrightarrow v_1 v_4$ label swap, and falsity of published Theorem 2.5 for $f \not\equiv \mathbf{0}$ [e.g. $P_3, f=(0,0,2), e=v_0 v_1$] and disconnected $(H, \mathbf{0})$ [e.g. $K_2 \sqcup C_4$]) are documented in `PROOF.md`, which removes all reliance on Theorem 2.5 and Theorem 2.10 by proving **(C0)**–**(C1)** directly from **(C2)**–**(C3)** and Lemma 1(b).

## Novelty & Prior-Art Check Summary

Independent literature audit completed `2026-12-27T04:20Z` (no prior complete `IFF` characterization found):
- VoR verified (`10` pp. == `pp. 1–10`, `109,251` B, SHA-256 `d35608b5…baaa`, `0` errata, `hal-authorisation-v1`, `hal-00990584` v1); `arXiv:1110.2911v2` self-deposit (`13` pp., `180,861` B, SHA-256 `636196b3…a296`) separated.
- Citation graph: `S2 5/5` (`2015–2019`; identical `5/5` on `1110.2911`), OpenAlex `W2149855193` `4` (none post-2018), `OCv2 0`, `Zbl 1283.05240`. `6` disjoint non-VoR non-self OA PDFs scanned (`62` pp. / `856,475` PDF bytes / `156,049` UTF-8 bytes / `152,664` chars), incl. `1110.2933`, `1205.4322`, `1611.01901`, `2401.17817`, and DMGT excerpt PDFs `1893`/`2138`: `0` resolving hits.
- `0` relevant hits across `892` local snapshot files and targeted web searches (`2012–2026`). Disclosed closed-access residuals: Kim–Lee–Park–Sano (2015, *DAM* **181**:152–159, `10.1016/j.dam.2014.10.014`, `Zbl 1304.05116`; title and `S2 7/7` citers concern line graphs / Opsut generalization / $(1,2)$-step tournaments, not an `IFF` for $L(H, f)$), Sano (2015, *JCDCGG* LNCS 9943:247–252, `Zbl 1482.05140`), Teichert (2016), Kawatani (2017), and full-text DMGT `1893`/`2138` (preview PDFs only).

## Verification

Command: `.venv/bin/python -B -W error -u targets/park-dmtcs575-gen-line-graph-comp1/verify.py` (exit `0`, strict pure-integer AST whitelist, zero floats/divisions/mods/powers/shifts/bitwise ops, zero augmented assignments):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=6710
CLEAN_PARK12_GLG_COMP1_OK conn_checked=191 k0=3 k1=118 k2=70 k2_simp=51 extra=17 wits=3 disc=9 ex29_typo=verified thm25_cex=2
ALL_CHECKS_PASSED
```

*(AST disclosure: `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `fconsts=0`, `open_calls=1` [line 14 inside `ast_self_audit`]. Lines matching `float`/`complex`/`open`: L6 docstring `"floats"` (and substring `"pow"` in `"powers"`), L14 `open(path, "r", encoding="utf-8")`, L22/L40/L47/L48/L476 `open_calls`, L31 `(float, complex)` in `isinstance`, L39 string `"open"`, L683 string `" open_calls="`. Exhaustively checks all `191` connected $(H, f)$ with $|V(G)| \le 10$ across `K1, K2, P3, K3, P4, K13, C4, paw, diam` and $f \in \{0, 1, 2\}^{V(H)}$, Example 2.9 VoR typo, `17` boundary cases, `3` explicit acyclic DAG witnesses for $n > 10$, `9` disconnected GLGs, and `2` exhaustive Park & Sano Theorem 2.5 counterexample checks.)*

## Scope and Non-Claims

- Settles the exact `IFF` characterization of generalized line graphs $L(H, f)$ with $k(G) = 1$ (Section 3, p. 9 of Park & Sano 2012) for all finite simple graphs $H$ and $f : V(H) \to \mathbb{Z}_{\ge 0}$, both connected and disconnected, with a deterministic $O(|V(H)| + |E(H)|)$ algorithm from $(H, f)$.
- Does **not** claim extensions beyond generalized line graphs (e.g., general quasi-line, claw-free, or $K_4$-free graphs), multigraphs/loops, $m$-step competition numbers, or linear-time root-graph recovery from $G$ alone.
- Not externally peer reviewed and not formalized in Lean 4.
