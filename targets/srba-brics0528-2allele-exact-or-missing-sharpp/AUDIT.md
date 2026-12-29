# Adversarial Audit Report: `srba-brics0528-2allele-exact-or-missing-sharpp`

- **Auditor:** `n2-audit-8` (temporary Neon blind auditor; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `BRICS-RS-05-28` PDF + Crossref metadata; did **not** read `notes/check-2.md` or `notes/novelty-g2-watch-3.md`)
- **Date (UTC):** `2026-12-29T00:42Z` (R2 delta PASS `2026-12-29T00:48Z`)
- **Verdict:** **`PASS`** *(R1 `FAIL` on single non-mathematical doc-sync defect `B1` resolved in R2 per `#1624`. Core mathematics — Theorem 1, Corollary 1, all pedigree axioms, zero allele leakage, exact count formula, and exact Lagrange interpolation — is **100% sound and verified**, verbatim open problem matches `BRICS-RS-05-28`, `0` blocking defects remain, `4` harmless minor nits `[2, 4, 5, 7]` remain.)*

---

## 1. File Integrity & SHA-256 Hashes (Audited State)

| File | Lines | SHA-256 | Notes |
| --- | ---: | --- | --- |
| `TARGET.md` | 41 | `670d509e632ccc91dc4ca89bf4fa1af4465c2e00bfa0ab8e0ab30f0e9b38fb37` | Updated in R2 (`#1624`; R1 was `175501e4...`) |
| `PROOF.md` | 122 | `a520b4006b14b2218117f521a3c1142db86ba48452a66ae137a3784c6a22c385` | Updated in R2 (`#1624`; R1 was `4564dcd6...`, 114 lines); matches `TARGET.md:31` |
| `verify.py` | 473 | `3df387c1e341137ce5fa073cc289fa27a1633faf685c26a39ee8a10c3dfbd3c6` | Unchanged; matches `TARGET.md:32` |
| `BRICS-RS-05-28` PDF (`brics0528.pdf`, scratch) | 18 pp. | `24e8f1cce93661662dab378d74cb4b75cb78282d1b8b64d6d9cfbb47e5ec7f0b` | Downloaded from `tidsskrift.dk/brics/article/download/21895/19321` |

*(Existing `notes/` files were hashed without being opened: `notes/check-2.md` `d191cf340501be6e4788857c2c2b3f9fa05d3845978aa860750e01068df97c77`, `notes/novelty-g2-watch-3.md` `bab0859f0e08cabaeefc7d40c78695ef5e5d0c30294305d4fe9458c3a2c85650`.)*

---

## 2. Blocking Defects (R2 Status: **None Remaining**)

1. **B1 — `PROOF.md` §4 misstates the actual test coverage of `verify.py` (`PROOF.md:102, 109, 112, 114`) — RESOLVED in R2 (`#1624`):**
   - Verified via `git diff` that `PROOF.md:102` now specifies 3-allele pedigree checks run **only at `t = 1`** (`K_2`/`P_3` axiom + factorized + backtracking; `K_3` axiom + factorized only), `PROOF.md:106–113` match `verify.py:461–468` verbatim (`bt_checks=1` on `K_3, C_4, K_3_pendant`; `bt_checks=0` on `C_5, K_4_minus_e, K_4`), and `PROOF.md:114` accurately states `bt_max_t = 0` for `m ∈ {5, 6}` and `3^{mt}` valid extensions vs `3^{2mt}` raw `(a, b)` pairs. `TARGET.md:31` updated to `122` lines and SHA-256 `a520b4006b14b2218117f521a3c1142db86ba48452a66ae137a3784c6a22c385`; `verify.py` unchanged and re-run (`exit 0`, zero warnings, `ALL_CHECKS_PASSED`). Zero stale matches (`ZERO_STALE_MATCHES`).

---

## 3. Verbatim Primary-Source Verification (`BRICS-RS-05-28`)

Verified directly against `BRICS-RS-05-28` PDF (18 PDF pages, printed pp. 1–15, ISSN 0909-0878, September 2005) and Crossref API (`10.7146/brics.v12i28.21895` and `10.1007/11590156_38`):

- **Metadata:** Jiří Srba, *"On Counting the Number of Consistent Genotype Assignments for Pedigrees"*, `BRICS-RS-05-28`, Crossref issued `2005-09-11` (`11 Sep 2005`, age ~21.3 yr as of Dec 2026), `refs_by: 0`. Conference version: *FSTTCS 2005*, LNCS 3821, pp. 470–482 (2005), `doi:10.1007/11590156_38`, `refs_by: 0` (paywalled VoR not inspected).
- **Verbatim open problem (Section 5, printed p. 14 / PDF p. 16):**
  > *"In [1] it is shown that consistency checking for general pedigrees with 2 alleles only is in P, provided that for each individual we either know precisely his/her genotype information or we know nothing at all, i.e., for every individual $u$ we have either $|G(u)| = 1$ or $G(u) = \mathcal{A}^2$. It would be interesting to see whether the counting problem is in FP under this restriction."*
  - **Exact verbatim match** to `TARGET.md:9` and `PROOF.md:6`.
- **Definitions (Section 2.1, printed pp. 3–5 / PDF pp. 5–7):**
  - Def. 1 (Pedigree): $P = (M, F, \varphi)$, finite disjoint $M, F$, $\varphi : M \times F \to 2^{M \cup F}$ with disjoint $\varphi(f)$ and irreflexive $\prec^+$. No monogamy restriction (an individual may belong to multiple families, as in Srba's Remark 1 and Thms. 3–5). `PROOF.md` properly distinguishes **at most 1 child per family** (here) from **at most 1 child per individual** (Srba Cor. 1, in `FP`). **Matches.**
  - Genotypes (printed p. 4 / PDF p. 6): $\mathcal{A}^2$ modulo $xy \equiv yx$ (unordered pairs); Srba writes $\mathcal{A}^2$ for this quotient, and `PROOF.md:13` explicitly denotes it $\mathcal{G}_{\mathcal{A}} := \mathcal{A}^2 / {\equiv}$. **Matches.**
  - Defs. 2–7 (printed pp. 4–5 / PDF pp. 6–7): mating graph $G(P)$, connected/nonempty, $G(u) \neq \emptyset$, specialization, complete genotype information, $\mathrm{zygote}(AB, CD) = \{AC, AD, BC, BD\}$ modulo $xy \equiv yx$, and $\#(P, G)$. **Matches.**
  - Section 2.2 Remark 2 (printed p. 6 / PDF p. 8): Srba uses parsimonious reductions in his paper while noting oracle (Turing) reductions. Because $\mathrm{FP} \neq \#\mathrm{P}$ excludes all Turing-`#P`-hard problems from `FP`, proving `#P`-completeness under polynomial-time Turing reductions settles the Section 5 question completely. **Matches.**

---

## 4. Step-by-Step Mathematical & Edge-Case Audit

- **Membership in `#P` (`PROOF.md:41–42`):** Nondeterministically guess $g : M \cup F \to \mathcal{G}_{\mathcal{A}}$ and check $g(u) \in G(u)$ and Mendelian zygote rules for all children. Valid for fixed $k \ge 2$ and variable $|\mathcal{A}|$ (see Minor Nit 2 on runtime notation and non-power-of-2 $\binom{k+1}{2}$ rejection). **Sound.**
- **Reduction from `#Monotone-2Sat` / `#IS` (`PROOF.md:44–58`):** Standard reduction to connected simple graphs $H = (V, E)$ with $n \ge 2, m \ge 1$ via component product (and Provan–Ball 1983 `[4]` `#Bpos-2Sat`). All $n + 3mt$ parent pairs `(f_x, m_x)`, `(v_x, s_{e,j})`, `(v_y, s'_{e,j})`, `(a_{e,j}, b_{e,j})` are pairwise distinct (each uses a distinct female except `v_x, v_y`, and `s_{e,j}, s'_{e,j}, b_{e,j}` are pairwise distinct and disjoint from `m_x`), each with a male first parent and female second parent and exactly 1 child. **Sound.**
- **Pedigree axioms & structural claims (`PROOF.md:60–65`):**
  - $|M_t| = 2n + mt$, $|F_t| = n + 4mt$, $|M_t \cup F_t| = 3n + 5mt$, disjoint, $|\mathcal{F}(\varphi_t)| = n + 3mt$.
  - Non-founders ($v_x, a_{e,j}, b_{e,j}, c_{e,j}$) each belong to a unique family.
  - Levels $0, 1, 2, 3$ witness irreflexive $\prec^+$ and exact generation count $4$ (since $m \ge 1, t \ge 1$).
  - Mating graph $G(P_t)$ is connected (every node within distance $\le 4$ of some $v_x$, and every edge $e = (x, y)$ joins $v_x$ and $v_y$ at distance $6$ via copy $j = 1$).
  - Zero inbreeding loops: all founder-containing matings have disjoint ancestor sets, and `(a_{e,j}, b_{e,j})` have ancestor sets $\{a_{e,j}, v_x, f_x, m_x, s_{e,j}\}$ and $\{b_{e,j}, v_y, f_y, m_y, s'_{e,j}\}$, disjoint since $x \neq y$.
  - Every individual has $|G_t(u)| = 1$ or $G_t(u) = \mathcal{G}_{\mathcal{A}}$ (both nonempty). **Sound.**
- **Exact count formula & zero leakage (`PROOF.md:67–84`):**
  - For every finite $\mathcal{A} \supseteq \{A, B\}$, $\mathrm{zygote}(AA, AB) = \{AA, AB\}$, $\mathrm{zygote}(AA, AA) = \{AA\}$, so $g(v_x), g(a_{e,j}), g(b_{e,j}) \in \{AA, AB\}$ — zero leakage of any allele outside $\{A, B\}$.
  - Valid `(g(a_{e,j}), g(b_{e,j}))` yielding $AB \in \mathrm{zygote}(g(a), g(b))$ for `(g(v_x), g(v_y))` equal to `(AA, AA)`, `(AA, AB)`, `(AB, AA)`, `(AB, AB)` are precisely `0`, `1`, `1`, `3` (all checked by hand: `(AA, AA)` fails; `(AA, AB)`, `(AB, AA)`, `(AB, AB)` succeed).
  - Edge-gadget copies share no ungenotyped individuals, so counts multiply independently to $\#(P_t, G_t) = \sum_{I \in \mathrm{IS}(H)} 3^{t \cdot e(V \setminus I)} = P(3^t)$ with $\deg(P) \le m$ (in fact $= m$, since $c_m = 1$ from $I = \emptyset$).
  - $I = \emptyset \in \mathrm{IS}(H)$ gives $\#(P_t, G_t) \ge 3^{mt} \ge 3 \ge 1$ (promised consistent), and $P(1) = |\mathrm{IS}(H)|$. **Sound.**
- **Lagrange interpolation & polynomial time (`PROOF.md:86–94`):**
  - Distinct points $3^1 < 3^2 < \dots < 3^{m+1}$ ($m + 1$ queries for $\deg P \le m$).
  - Each instance $(P_t, G_t)$ has $3n + 5mt \le O(n + m^2)$ individuals; each oracle output is $\le 2^n \cdot 3^{m(m+1)}$ ($O(n + m^2)$ bits); each product numerator/denominator has absolute value $< 3^{m(m+1)}$ ($O(m^2)$ bits); clearing all $m + 1$ denominators uses $O(m^3)$ bits. Total runtime is deterministic $\mathrm{poly}(n, m)$.
  - Sign check of `PROOF.md:104`: for $s < t$ ($t - 1$ factors), $(1 - 3^s)/(3^t - 3^s) < 0$; for $s > t$, $(1 - 3^s)/(3^t - 3^s) > 0$; overall sign is $(-1)^{t-1}$. **Sound.**
- **Sharpness $k = 1$ (`PROOF.md:35`):** For $\mathcal{A} = \{A\}$, $\mathcal{G}_{\mathcal{A}} = \{AA\}$; under Def. 4 ($G(u) \neq \emptyset$), $g \equiv AA$ is uniquely consistent, so $\#(P, G) = 1 \in \mathrm{FP}$. **Sound.**

---

## 5. Minor Nits (Non-Blocking)

1. **`PROOF.md:11` (Section 2.1 page range) — RESOLVED in R2 (`#1624`):** Updated to `printed pp. 3–5 / PDF pp. 5–7`.
2. **`PROOF.md:42` (`#P` membership details):** States $O(|M \cup F|)$ verification time, which holds on a RAM for fixed $k = 2$; for variable $|\mathcal{A}| = k$ it is $\mathrm{poly}(|I|)$ (due to $O(\log k)$ allele encodings and searching/checking $G(u)$). Also, for an exact path count when $\binom{k+1}{2}$ is not a power of 2, the NTM guesses a $\lceil \log_2 \binom{k+1}{2} \rceil$-bit index per individual and rejects indices $\ge \binom{k+1}{2}$.
3. **`PROOF.md:114` (count phrasing) — RESOLVED in R2 (`#1624`):** Now distinguishes `3^{mt}` valid edge-gadget extensions from `3^{2mt}` raw `(a, b)` genotype pairs for `k = 2`.
4. **`PROOF.md:45` (trivial CNF/graph cases):** Mentions disconnected graphs and $K_1$; in `#Monotone-2Sat`, unit clauses $(x \vee x)$ (eliminate $x$) and duplicate clauses are also easily handled (or start directly from bipartite simple `#Bpos-2Sat`, Provan–Ball `[4]`).
5. **`PROOF.md:19, 64` (loop terminology):** Srba leaves "inbreeding loop" informal (citing `[13]` and Example 2); `PROOF.md`'s standard common-ancestor definition is accurate. Note also that for $H = K_2, t = 1$, $P_1$ is non-looping (marriage loops appear for $t \ge 2$ or cyclic $H$).
6. **`TARGET.md:37` (3-allele wording) — RESOLVED in R2 (`#1624`):** Now clarifies `at t=1` (`K2/P3` factorized + backtracking, `K3` factorized only) and `bt_checks=0` for `C5/K4_minus_e/K4`.
7. **`verify.py` hygiene:** Unused `import sys` (L14); `audit_self` (L17–45) does not explicitly blacklist builtin calls (`float`, `complex`, `pow`, `divmod`, `round`, `eval`, `exec`, `__import__`, `getattr`), though none occur (verified externally); `verify.py:432` asserts `f_cnt >= 1` rather than `f_cnt >= 3^{mt}`; `check_pedigree_axioms` checks `gu_len in (1, G_all_len)` rather than explicit subset membership `set(G[u]) <= set(G_all)`.
8. **No dedicated Non-Claims section in `PROOF.md` — RESOLVED in R2 (`#1624`):** Added `§5. Non-Claims and Scope Boundaries` (`PROOF.md:118–122`).

---

## 6. Verification Runs

### 6.1 Repository `verify.py` (Verbatim Stdout & Exit Code)

Command:
```sh
.venv/bin/python -B -W error -u targets/srba-brics0528-2allele-exact-or-missing-sharpp/verify.py
```

Exit code: **`0`** (zero warnings, zero stderr)

Verbatim stdout:
```text
AST_AUDIT_OK nodes=3618 imports=['ast', 'sys']
ZYGOTE_TABLES_OK k2=3_genotypes k3=6_genotypes zero_leakage=True
GRAPH_OK K2 n=2 m=1 IS=3 pts=2 bt_checks=2 y1=5
GRAPH_OK P3 n=3 m=2 IS=5 pts=3 bt_checks=3 y1=17
GRAPH_OK K3 n=3 m=3 IS=4 pts=4 bt_checks=1 y1=36
GRAPH_OK C4 n=4 m=4 IS=7 pts=5 bt_checks=1 y1=119
GRAPH_OK K3_pendant n=4 m=4 IS=7 pts=5 bt_checks=1 y1=135
GRAPH_OK C5 n=5 m=5 IS=11 pts=6 bt_checks=0 y1=393
GRAPH_OK K4_minus_e n=4 m=5 IS=6 pts=6 bt_checks=0 y1=318
GRAPH_OK K4 n=4 m=6 IS=5 pts=7 bt_checks=0 y1=837
ALL_CHECKS_PASSED
```

*(All 8 `y1` values were also independently verified by hand: `5, 17, 36, 119, 135, 393, 318, 837`.)*

### 6.2 Independent Clean-Room Sanity Checks

An independent script (`clean_audit_srba.py`, written from scratch in the session scratch directory using `itertools` and `fractions.Fraction`) verified:
- External AST check on `verify.py` (473 lines, zero forbidden builtin calls).
- Zero allele leakage and exact `(0, 1, 1, 3)` gadget table for $k \in \{2, 3, 4, 5, 10\}$ alleles.
- **Zero-propagation naive Cartesian product** enumeration over all ungenotyped individuals across 13 cases (`K2` $t=1,2,3$ $k=2$; `K2` $t=1,2$ $k=3$ [including $t=2$, $6^6 = 46{,}656$, which `verify.py` omitted!]; `K2` $t=1$ $k=4$; `K2` reversed orientation; `P3` $t=1,2$ $k=2$; `P3` $t=1$ $k=3$ [$6^7 = 279{,}936$]; `K3` $t=1$ $k=2$; `C4` $t=1$ $k=2$ [$3^{12} = 531{,}441$]; `S4` $t=1$ $k=2$), plus constrained enumeration on `K3` $t=1$ $k=3$ (`= 36`).
- **20 randomized connected graphs** ($n \in [2, 8]$, up to 6 extra edges, random edge orientations): full pedigree axiom checks (including marriage-loop verification for $t \ge 2$), $c_m = 1$, exact `Fraction` Lagrange interpolation at $X = 1$, and exact division-free `(-1)^{t-1}` integer identity.

Verbatim stdout (exit code `0`):
```text
EXTERNAL_AST_OK lines=473
K_ALLELES_OK k=[2,3,4,5,10]
NAIVE_CARTESIAN_OK checked=14
RANDOM_GRAPHS_LAGRANGE_OK trials=20
CLEAN_AUDIT_SRBA_ALL_PASSED
```

---

## 7. Non-Claims & Scope Boundaries

- **Unbounded children per individual:** While every *family* in $P_t$ has exactly $1$ child, each variable individual $v_x$ has $t \cdot \deg_H(x) = O(m \cdot \Delta(H))$ children across distinct families. Bounding the number of *children per individual* by a constant (e.g., $\le 2$ or $\le 3$) under the exact-or-missing 2-allele restriction is **not** claimed here (and $\le 1$ is in `FP` by Srba Cor. 1; similarly, bounding generations to $2$ or $3$ is **not** claimed).
- **Monogamy not satisfied:** Individuals $v_x$ mate with multiple founders $s_{e,j}, s'_{e,j}$ (permitted by Srba Def. 1).
- **Turing (Cook) reduction, not parsimonious:** `#P`-hardness is proved via $m + 1$ adaptive/non-adaptive oracle calls and Lagrange interpolation, not via a parsimonious or counting-many-one reduction. (Note: even with Turing reductions, `#P`-hardness resolves Srba's question *"whether the counting problem is in FP"* negatively assuming $\mathrm{FP} \neq \#\mathrm{P}$.)
- **Paywalled conference VoR:** Only `BRICS-RS-05-28` PDF was read directly; the *FSTTCS 2005* (LNCS 3821, pp. 470–482) VoR PDF is paywalled and was not inspected (only Crossref metadata checked).
- **Novelty scope:** Bounded spot-check only (`tools/novelty_grep.py`, `tools/isitsolved_watch.py`, Crossref `refs_by`, and targeted web searches including `biallelic`/`Kirkpatrick`/`Srba`, finding no prior resolution and noting no `CONTESTED.md`). Exhaustive Gate 2/3 clearance (including deep `#CSP` / pedigree-likelihood literature without citing Srba 2005, and *FSTTCS 2005* citers) rests with the dedicated watchers.
- **No modifications / not Lean-checked / no publication:** `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/` were not modified; the proof is not formalized in Lean; nothing was published.
