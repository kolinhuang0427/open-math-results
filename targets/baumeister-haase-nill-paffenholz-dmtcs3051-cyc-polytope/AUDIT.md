# Independent Blind Audit: Baumeister–Haase–Nill–Paffenholz Conjecture 2.6

- **Target:** [TARGET.md](TARGET.md)
- **Proof:** [PROOF.md](PROOF.md)
- **Verifier:** [verify.py](verify.py)
- **Pass-1 Verdict:** `NEEDS_REVISION` (core 5-step proof sound; two false mathematical remarks in Section 3, wrong arXiv TeX filename, verbatim/link nits, and target-card factual/hygiene fixes)
- **Pass-2 Verdict:** **`PASS`** (all Pass-1 items `M1`, `M2`, `P1–P3`, and `T1–T3` cleanly resolved; zero blocking or mathematical defects remaining)

## Executive Summary

The theorem and 5-step elementary proof of Conjecture 2.6 ([PROOF.md](PROOF.md) L27–L65) are **mathematically sound, complete, and unconditional**, and every Pass-1 revision item has been verified in Pass 2:

1. **Core proof ([PROOF.md](PROOF.md) L27–L65):** Frobenius vertex extremality (Step 1), trivial cases $S = \emptyset$ and $g = e$ (Step 2), $0/1$ coordinate-support functional $\varphi_S$ and convexity face characterization (Step 3), pigeonhole exact zero-set proof (Step 4), and linear/affine independence via $\varphi_{S \setminus \{s_0\}}$ (Step 5) are airtight across all parameter edge cases ($1$-cycles included or excluded, $g = e$, $t = 0$, $l + 1 > t$, $l + 1 \ge d$, repeated/non-squarefree cycles, partial prime powers).
2. **Pass-2 resolution of all Pass-1 findings:** Both Section 3 remarks (`M1` at [PROOF.md](PROOF.md) L71 and `M2` at [PROOF.md](PROOF.md) L72 + [verify.py](verify.py) L465–L499), the arXiv source filename (`P1` at [PROOF.md](PROOF.md) L4, L9), the verbatim VoR quotation (`P2` at [PROOF.md](PROOF.md) L11), the marginal-polytope context note and relative verifier link (`P3` at [PROOF.md](PROOF.md) L74), and the target-card factual/hygiene updates (`T1–T3` at [TARGET.md](TARGET.md) L27, L36–L40, L47–L49) are cleanly resolved with zero introduced defects.
3. **Independent pure-integer verification ([verify.py](verify.py)):** Passes with `RC=0` and zero warnings under `-W error`, identical deterministic stdout across `PYTHONHASHSEED=1, 2, 3`, verified SHA-256 `81c026ecad938f9e4c2b841bb8f111d6727bf33b42f88d79d49fcbd22968f68d` (prefix `81c026ec`), `4067` AST nodes, `ast`/`signal`-only imports, `signal.alarm(30)`, and zero `__pycache__`/`.pyc` artifacts.

---

## 1. Primary-Source Verification (*DMTCS* VoR & `arXiv:1109.0191v1`)

Verified directly against the compiled published *DMTCS* Version of Record PDF (`https://dmtcs.episciences.org/3051/pdf`, 12 pp., SHA-256 `d876e27272de31ba1a0cf63883ddb35bf3fbb9abc9aa3e409b1f0b77136d198e`) and `arXiv:1109.0191v1` (15 pp., gzipped source `arxiv-110902.tex`, 1141 lines):

- **Bibliographic metadata (PASS):** Authors (Barbara Baumeister, Christian Haase, Benjamin Nill, Andreas Paffenholz), title (*Permutation Polytopes of Cyclic Groups*), venue (*DMTCS proc. AR (FPSAC 2012)*, pp. 421–432, 2012), DOI (`10.46298/dmtcs.3051`), page count (12 pp.), license note, and VoR PDF SHA-256 match the compiled VoR PDF.
- **Section & reference accuracy (PASS after `T1`, `T2`, `P1`):**
  - Conjecture 2.6 appears in Section 2.3 (*The vertex-edge graph*) on VoR PDF p. 5 (proc. p. 425), immediately after Proposition 2.5 ("the previous corollary" in VoR, matching Corollary 2.8 in `arXiv:1109.0191v1` PDF p. 8).
  - `T1` resolved: [TARGET.md](TARGET.md) L27 now accurately describes $d_I$ as the lcm parameter defined in Section 2.3 (matching VoR PDF p. 4 / proc. p. 424 and `arXiv:1109.0191v1` p. 7).
  - `T2` resolved: [TARGET.md](TARGET.md) L40 now accurately cites the `arXiv:1109.0191` preprint (VoR ref. `[3]` on p. 11).
  - `P1` resolved: [PROOF.md](PROOF.md) L4 and L9 now cite `arxiv-110902.tex` (`L576–580`, `\label{neighb}`), matching the embedded TeX filename in `arXiv:1109.0191v1`.
- **Verbatim quotation (PASS after `P2`):** [PROOF.md](PROOF.md) L11 and [TARGET.md](TARGET.md) L31 match the compiled VoR PDF p. 5 verbatim (`Conjecture 2.6 Let $l \ge 1$. ... i.e, every subset of at most $l+1$ vertices of $P(G)$ forms the vertex set of a face.`).
- **Matrix representation convention (PASS):** [PROOF.md](PROOF.md) L20 specifies left-action permutation matrices $M(h)_{b,a} = \mathbf{1}[h(a)=b]$ and explicitly documents equivalence with the right-action/transpose convention via $M(h)^T = M(h^{-1})$.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### Core Proof (L27–L65): **PASS**

- **Theorem statement (L27):** Quantifiers ($n \ge 1$, cyclic $G = \langle g \rangle \le S_n$, $l \ge 1$, $S \subseteq \{0, \dots, d-1\}$ with $|S| \le l + 1$) match Conjecture 2.6, including improper faces ($\emptyset$ and $P(G)$ itself when $|S| = d \le l+1$).
- **Step 1 (L31):** Injectivity of $h \mapsto M(h)$ and $\langle M(g^r), M(g^k) \rangle_F = |\{a \in [n] : g^r(a) = g^k(a)\}|$ rigorously establish $\operatorname{vert}(P(G)) = \{M(g^0), \dots, M(g^{d-1})\}$, including $d = 1$.
- **Step 2 (L33–L35):** Handles $S = \emptyset$ and $g = e$ ($d = 1$, $t = 0$ if $1$-cycles are excluded or $t = n$ if included) before assuming $g \neq e$ ($t \ge 1$, $d \ge 2$) and $1 \le |S| \le l + 1$.
- **Step 3 (L37–L47):** Pairwise disjoint orbits yield pairwise distinct representatives $a_1, \dots, a_t$ and $0/1$ coefficients for $\varphi_S$. Both $\varphi_S(M(g^k)) = |\{i \in [t] : g^k(a_i) \notin \{g^s(a_i) : s \in S\}\}| \ge 0$ and $F_S = \operatorname{conv}\{M(g^k) : \varphi_S(M(g^k)) = 0\}$ are exact whether $1$-cycles are included in or excluded from $[t]$.
- **Step 4 (L49–L58):** Forward implication and reverse pigeonhole bound ($|I_{s^*}| \ge t/|S| \ge t/(l+1) \implies |I_{s^*}| \ge \lceil t/(l+1) \rceil \ge 1$ since $|I_{s^*}| \in \mathbb{Z}$ and $t \ge 1$) are airtight, including $l + 1 > t$ and $\ell_i = 1$. Together with Step 1, this yields $\operatorname{vert}(F_S) = V_S$.
- **Step 5 (L60–L65):** Handles $|S| = 1$ ($M(g^{s_0}) \neq 0$ for $n \ge 1$) and $|S| \ge 2$ via $S' = S \setminus \{s_0\}$ ($1 \le |S'| \le l$), giving $\varphi_{S'}(M(g^s)) = 0$ on $S'$ and $\varphi_{S'}(M(g^{s_0})) \ge 1$, hence linear and affine independence and $(|S|-1)$-simplex faces.

### Section 3 Remarks (L69–L75): **PASS after `M1`, `M2`, `P3`**

- **`M1` resolved ([PROOF.md](PROOF.md) L71):** Accurately states that for $d \le l + 1$, Step 5 applied to $S = \{0, \dots, d-1\}$ implies all $d$ vertices are linearly independent, so $P(G)$ is a $(d-1)$-simplex; only when additionally $t \le l + 1$ does $\lceil t/(l+1) \rceil = 1$ force every $\ell_i = d$, illustrated by $(2, 4, 4, 4, 4)$ ($d = 4, l = 3, t = 5, \lceil 5/4 \rceil = 2, \ell_1 = 2 < 4$).
- **`M2` resolved ([PROOF.md](PROOF.md) L72):** Accurately states that for all $t \ge 1$, Conjecture 2.6's $l = 1$ condition implies Proposition 2.5 / Corollary 2.8's condition ($d_I = d$ or $d_{I^c} = d$ for all $I \subseteq [t]$), and is strictly stronger for every $t \ge 2$ — verified for $t = 2$ (e.g., $(2, 4)$ has $d = 4$, satisfies Prop. 2.5, yet $I = \{1\}$ has $|I| = 1 = \lceil 2/2 \rceil$ and $d_I = 2 < 4$), even $t \ge 4$ (e.g., $(6, 10, 15, 6)$), and odd $t \ge 3$ (e.g., $(2, 2, 4)$ with $I = \{1, 2\}, d_I = 2 < 4$, and $(6, 10, 15, 2, 2)$ with $I = \{1, 4, 5\}, d_I = 6 < 30$).
- **Sharpness (L73):** Accurately notes Conjecture 2.6 is a sufficient condition only and exhibits $(6, 10, 15)$ with $S = \{6, 10, 15\}$ where $\varphi_S(M(g^0)) = 0$ while $V_S$ remains a face via a different supporting hyperplane.
- **`P3` resolved (L74):** Neutrally notes BHNP §4.2's citation of Kahle (2010) on marginal polytopes for $P(a, b, c)$, highlights the elementary nature and explicit $0/1$ supporting functional $\varphi_S$ of the proof, and links [verify.py](verify.py).
- **External verification & literature access (L75):** Accurately discloses absence of proof-assistant formalization/external peer review and incomplete full-text access to Chen–Yang–Zhu (2025, `doi:10.1515/spma-2025-0034`) and unpublished ref. `[4]`.

### Literature & Novelty Summary

- Checked all 6 OpenAlex citing works of `doi:10.46298/dmtcs.3051` / `arXiv:1109.0191` (BHNP 2013; Baumeister–Grüninger 2014; Haase 2015; Paffenholz 2015; Baumeister–Ladisch 2018; Chen–Yang–Zhu 2025, whose Crossref abstract concerns smallest faces containing two vertices, diameter, and Gröbner bases/compressedness) and OpenCitations v2 (3 citing DOIs). No published resolution of Conjecture 2.6 was found.
- As noted in Pass 1, encoding $\mathbb{Z}/d\mathbb{Z}$ via CRT and base-$p_j$ digits also reduces $\pi(P(G))$ to a hierarchical-model marginal polytope $Q_\Delta$ with minimal non-face size $g \ge l + 2$ (when no single $\ell_i = d$), via which Kahle (2010, Theorem 13) yields $(2^{l+1}-1)$-neighborliness; neither Kahle (2010), BHNP (2012), nor citing papers noted this reduction for Conjecture 2.6, and [PROOF.md](PROOF.md) provides an independent, completely elementary proof with explicit $0/1$ supporting hyperplanes.

---

## 3. Verifier Audit (`verify.py` — Pass 2)

Executed `.venv/bin/python -u -B -W error targets/baumeister-haase-nill-paffenholz-dmtcs3051-cyc-polytope/verify.py` across `PYTHONHASHSEED=1, 2, 3`:

- **SHA-256:** `81c026ecad938f9e4c2b841bb8f111d6727bf33b42f88d79d49fcbd22968f68d` (matches [TARGET.md](TARGET.md) L49 prefix `81c026ec`).
- **Execution & determinism (PASS):** `RC=0` with zero warnings and identical stdout on all 3 seeds:
  ```text
  AST_AUDIT=PASS nodes=4067
  SUITE1_VERTICES=PASS full_pairs=456 res_pairs=97614
  SUITE2_PHI_S_EXACT=PASS exh_subsets=5082 samp_subsets=330 mat_xchecks=14156 one_cycle=OK
  SUITE3_LIN_INDEP=PASS sep=2257 rank=1256 full_mat_rank=71
  SUITE4_NEG_AND_REMARKS=PASS neg_cases=7 odd_even_cmp=OK p235_psi_face=OK
  ALL_CHECKS_PASSED
  ```
- **Purity & contract compliance (PASS):** Imports strictly `ast` and `signal`; zero `float`/`complex`/`/`/`**`/`pow`; `signal.alarm(30)`; self-AST audit `nodes=4067` (matches [TARGET.md](TARGET.md) L49); zero CLI flags / `sys.argv`; zero `__pycache__` or `.pyc` files.
- **Pass-2 test updates (`M1`/`M2`, PASS):** `verify.py` L465–L499 now checks the one-way implication `Conj 2.6 (l=1) => Prop 2.5` via `satisfies_prop25`, verifies the strict odd-$t$ separation witnesses `(2, 2, 4)` (`wit=(0, 1)`) and `(6, 10, 15, 2, 2)` (`wit=(0, 3, 4)`), verifies `(2, 4, 4, 4, 4)` for `l = 3` (`d = 4, need = 2, 2 < 4`), and verifies the even-$t$ witness `(6, 10, 15, 6)` (`wit=(0, 3)`).

---

## 4. Formatting, Links, and Hygiene Audit (Pass 2)

- **[PROOF.md](PROOF.md) (75 lines, PASS):** Balanced math delimiters (`12` `$$`, `494` single-`$`); valid relative links `[TARGET.md](TARGET.md)` and `[verify.py](verify.py)`; zero local-filesystem URI links; zero internal pipeline leaks.
- **[TARGET.md](TARGET.md) (52 lines, PASS):** Balanced math delimiters (`0` `$$`, `52` single-`$`); zero local-filesystem URI links; body completely clean of internal pipeline leaks (only mandatory YAML frontmatter metadata on L3–L4 retained for index generation).
