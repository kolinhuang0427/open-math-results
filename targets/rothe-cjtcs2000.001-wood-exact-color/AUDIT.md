# Audit Report — `rothe-cjtcs2000.001-wood-exact-color`

- **Auditor:** `audit-2` (independent blind R1 audit; `targets/rothe-cjtcs2000.001-wood-exact-color/notes/` was **not** read prior to forming this verdict)
- **Date:** 2026-12-28
- **Verdict:** **PASS** (`0` blocking issues, `2` minor non-blocking notes `N1–N2`)
- **Verification label:** `written proof, internally audited` *(full polynomial-time reduction and $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-completeness proof of `WOOD-EXACT-COLOR` under Rothe's existential tie-breaking convention; `verify.py` provides an exact finite simulator sanity check)*
- **Gate 3 advisory:** Prior Gate 2 watcher is `watch-1` (excluded from G3); route Gate 3 novelty verification to a disjoint watcher (`watch-2`, `watch-3`, or `watch-4`).

## Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
| :--- | :--- |
| `targets/rothe-cjtcs2000.001-wood-exact-color/TARGET.md` | `89a28afcea1ae0fe07eaeaebc586b3ca2e04a99aa6b26cf86c1374c76da8caa0` |
| `targets/rothe-cjtcs2000.001-wood-exact-color/PROOF.md` | `39715420292389d2426b7768a69292c057a1d1ea25a8483f3d5c2d6488c5a5e1` |
| `targets/rothe-cjtcs2000.001-wood-exact-color/verify.py` | `ac0e28248de88333f64cc79e9df47b6f898f407e923bed0142838df41c69dbf7` |
| Primary VoR PDF (`cj00-01.pdf`, *CJTCS* 2000 Art. 1, 18 PDF pp. = `i–ii` + pp. 1–16, 143,235 B, downloaded from `https://cjtcs.cs.uchicago.edu/articles/2000/1/cj00-01.pdf`) | `8a494ddcea23e27c0d29092980e7952874c107ed16c5dc39ef4b0a0b46ee11b2` |

---

## 1. Primary-Source Fidelity Check

Downloaded and visually inspected all 18 pages of the publisher Version of Record (`cj00-01.pdf`, SHA-256 `8a494ddcea23e27c0d29092980e7952874c107ed16c5dc39ef4b0a0b46ee11b2`):

1. **Open question verified (§3, numbered p. 14 / PDF p. 16):**
   - Rothe asks: *"What is the complexity of the related problem of recognizing those graphs $G$ for which a fixed heuristic can find the chromatic number $\chi(G)$ (instead of merely deciding whether $\chi(G) \le k$ as with $\mathrm{K\text{-}Colorability}$)?"* and explicitly remarks that $\mathrm{P}^{\mathrm{NP}}_{\parallel}$ is an upper bound.
   - Matches `PROOF.md:5` verbatim (`TARGET.md:20` paraphrases `K-Colorability` as `` `k-COLOR` ``; see `N1`).
2. **Exact definition of `WOOD` verified (§3, numbered pp. 12–13 / PDF pp. 14–15):**
   - Similarity $\mathrm{sim}(x, y) = 0$ if $\{x, y\} \in E(G)$ else $|N(x) \cap N(y)|$.
   - Stage 1 non-increasing similarity order with variable $c$ tracking the number of colors used so far (since rule (4b) always chooses the smallest available positive integer $j \ge 1$, the used colors always form $\{1, \dots, c\}$, so `len(used) == max(used) == c`), rules `(1), (2), (3a–c), (4a–b)`, halting at `sim(x, y) = 0`.
   - Stage 2 completion of remaining uncolored vertices by `DD-SEQ`.
   - Existential nondeterministic tie-breaking matches Rothe's exact framework (pp. 4–5, 13).
3. **Scope honesty:** Clearly scoped to `WOOD`, exact optimality (`r = 1`), under existential nondeterministic tie-breaking; explicitly disclaims `r > 1`, `SEQINT_i`, and universal tie-breaking.

---

## 2. Line-by-Line Mathematical Verification

### Section 2.1: Upper Bound ($\mathrm{WOOD\text{-}EXACT\text{-}COLOR} \in \mathrm{P}^{\mathrm{NP}}_{\parallel}$) (`PROOF.md:36–46`)
- $n = 0$ accepted immediately ($\chi(\emptyset) = \mathrm{wood}(\emptyset) = 0$).
- For $n \ge 1$, $2n$ non-adaptive parallel `NP` queries $Q_k$ ($\chi(G) \le k$) and $R_k$ ($\mathrm{wood}(G) \le k$) for $k = 1, \dots, n$:
  - Each $R_k \in \mathrm{NP}$ via witness $(\sigma, \tau)$ (non-increasing similarity permutation of all $\binom{n}{2}$ pairs + degree-ordered permutation of $V$), simulated in $O(n^3)$ deterministic time.
  - Minimizing over YES answers computes exact $\chi(G)$ and $\mathrm{wood}(G)$ and checks equality. Airtight.

### Section 2.2: Lower Bound ($\mathrm{P}^{\mathrm{NP}}_{\parallel}$-Hardness) (`PROOF.md:48–135`)
1. **Cross-referenced Lemmas 3 & 4 (`PROOF.md:50`):**
   - Verified against `targets/rothe-cjtcs2000.001-sl-seq-exact-color/PROOF.md` (Lemmas 3 & 4): Wagner's monotone 3-CNF tuple $(\varphi_1, \dots, \varphi_{2d})$ ($d \ge 1$, $\varphi_i \in \mathrm{SAT} \implies \varphi_{i-1} \in \mathrm{SAT}$, $t = |\{i : \varphi_i \in \mathrm{SAT}\}|$ odd $\iff x \in L$) and Stockmeyer's chromatic-gap 3-SAT graphs $G_1, \dots, G_{2d}$ with $\chi(G_i) = 3$ if $\varphi_i \in \mathrm{SAT}$ and $4$ otherwise.
   - Parity arithmetic verified: $A_0 = \bigoplus_{j=1}^d G_{2j}$, $B_0 = \bigoplus_{j=1}^d G_{2j-1}$, $A_1 = A_0 \oplus K_2$.
     - If $t = 2s$: both even and odd index sets contain $s$ SAT and $d - s$ UNSAT graphs, so $\chi(A_0) = \chi(B_0) = 4d - s$.
     - If $t = 2s + 1$: even indices have $s$ SAT, odd indices have $s + 1$ SAT, so $\chi(A_0) = 4d - s = (4d - s - 1) + 1 = \chi(B_0) + 1$.
     - Also $\chi(B_0) \ge 3d \ge 3$, $\chi(A_0) \ge 3d \ge 3$, $\chi(A_1) = \chi(A_0) + 2 \ge 5$.
2. **Parameters & polynomial size (`PROOF.md:60–62`):**
   - $s_A = s_B = |V(A_1)| + |V(B_0)| + 20$, $s_3 = s_B + 100$, $s_2 = s_3 + 100$, $s_1 = s_2 + 100$.
   - All inequalities $s_A = s_B > \max(\chi(A_1), \chi(B_0) + 3)$, $s_A > |V(A_1)|$, $s_B > |V(B_0)| + 6$ hold strictly.
   - Total vertices and edges are $O(N^2)$ where $N = |V(A_1)| + |V(B_0)| = \mathrm{poly}(|x|)$, so the reduction is polynomial-time computable.
3. **Chromatic numbers (`PROOF.md:64–83`):**
   - $A_0^{\mathrm{good}}$: $\chi(A_0^{\mathrm{good}}) \ge \chi(A_1) = \chi(A_0) + 2$; optimal $\psi$ of $A_1$ extends via $\psi(v') = \psi(v)$ and $\psi(x_{v,k}) \in \{1, 2\} \setminus \{\psi(v)\}$ (valid since $\chi(A_1) \ge 5 \ge 2$). Exact: $\chi(A_0^{\mathrm{good}}) = \chi(A_0) + 2$.
   - $B_0^{\mathrm{bad}}$: $C_6 = K_{3, 3} - M$ is the 6-cycle $a_1\text{--}b_2\text{--}a_3\text{--}b_1\text{--}a_2\text{--}b_3\text{--}a_1$ ($\chi = 2$), so $\chi(B_0^{\mathrm{bad}}) \ge \chi(B_0 \oplus C_6) = \chi(B_0) + 2$. Upper bound colors $a_i \mapsto 1$, $b_i \mapsto 2$, $z_{i,k} \mapsto 3$, $B_0$ optimally in $\{3, \dots, \chi(B_0) + 2\}$ (legal since $\chi(B_0) \ge 3$), $v' \mapsto \psi(v)$, and $x_{v,k} \mapsto 1$ (since $\psi(v) \ge 3$). Exact: $\chi(B_0^{\mathrm{bad}}) = \chi(B_0) + 2$.
   - Disjoint union $G = A_0^{\mathrm{good}} \sqcup B_0^{\mathrm{bad}}$: $\chi(G) = \max(\chi(A_0) + 2, \chi(B_0) + 2)$.
4. **Exhaustive similarity classification (`PROOF.md:85–104`):**
   - Checked all 21 pair types across the 8 vertex classes ($V(A_1)$, $A_1$-twins, $x_{v,k}$ in $A$, $V(B_0)$, $B_0$-twins, $x_{v,k}$ in $B$, $V(C_6)$, $z_{i,k}$), plus cross-component pairs ($\mathrm{sim} = 0$).
   - Exact top pairs: $\mathrm{sim}(a_i, b_i) = s_i + |V(B_0)|$ ($i = 1, 2, 3$); $\mathrm{sim}(v, v') = s_A = s_B$ for all $v \in V(A_1) \cup V(B_0)$.
   - Every other non-adjacent pair has similarity $\le \max(|V(A_1)| - 2, |V(B_0)| + 4, |V(B_0)| + 1, 2) < s_A = s_B$ (noting symmetric $\{b_i, b_j\}$ has $\mathrm{sim} = |V(B_0)| + 1 < s_A$; see `N2`).
   - Strict chain $s_1 + |V(B_0)| > s_2 + |V(B_0)| > s_3 + |V(B_0)| > s_A = s_B > \text{all other similarities}$ holds unconditionally.
5. **Lower bound $\mathrm{wood}(G) \ge \max(\chi(A_0) + 2, \chi(B_0) + 3)$ (`PROOF.md:106–114`):**
   - Every valid Stage 1 ordering must start with $\{a_1, b_1\}, \{a_2, b_2\}, \{a_3, b_3\}$ in exact order; since $\deg(a_i) = \deg(b_i) = s_i + |V(B_0)| + 2 > 2$, rule (4b) forces $c(a_i) = c(b_i) = i$ for $i = 1, 2, 3$ and $c = 3$.
   - Because $V(B_0)$ is joined completely to $V(C_6)$ and `WOOD` never recolors, colors $\{1, 2, 3\}$ are permanently forbidden on $V(B_0)$, forcing $\ge \chi(B_0) + 3$ colors total. Combined with $\mathrm{wood}(G) \ge \chi(G) \ge \chi(A_0) + 2$, exact.
6. **Upper bound $\mathrm{wood}(G) \le \max(\chi(A_0) + 2, \chi(B_0) + 3)$ (`PROOF.md:116–128`):**
   - Grundy canonicalization of optimal $\psi_A : V(A_1) \to \{1, \dots, \chi(A_1)\}$ and $\psi_B : V(B_0) \to \{4, \dots, \chi(B_0) + 3\}$ preserves properness, never raises max color, terminates by decreasing $\sum \psi(v)$, and guarantees every color-$j$ vertex has a neighbor of every smaller allowed color ($1, \dots, j-1$ in $A_1$; $4, \dots, j-1$ in $B_0$ plus $\{1, 2, 3\}$ from $V(C_6)$).
   - Processing $\{v, v'\}$ for $v \in V(A_1)$ in non-decreasing $\psi_A$-order, then $v \in V(B_0)$ in non-decreasing $\psi_B$-order: every pair has both endpoints uncolored, $\deg(v') = s_A > \max(\chi(A_1), \chi(B_0) + 3) \ge c$, $v'$ has no colored neighbors, and $v$'s already-colored neighbors realize exactly $\{1, \dots, \psi(v) - 1\}$ (none with color $\psi(v)$), so rule (4b) assigns exact color $\psi(v)$ to both $v$ and $v'$.
   - Afterward, $c = \max(\chi(A_0) + 2, \chi(B_0) + 3) \ge 6 > 2$, and the only remaining uncolored vertices are the independent set of degree-$2$ vertices $x_{v,k}, z_{i,k}$. Rules (3a) and (4a) skip all remaining Stage 1 pairs, and Stage 2 (`DD-SEQ`, invariant to full-graph vs. residual-subgraph degree) assigns each $x_{v,k}, z_{i,k}$ a color in $\{1, 2\} \subseteq \{1, \dots, c\}$.
7. **Parity equivalence (`PROOF.md:130–135`):**
   - $t$ odd $\iff \chi(A_0) = \chi(B_0) + 1 \iff \chi(G) = \chi(B_0) + 3 = \mathrm{wood}(G) \iff G \in \mathrm{WOOD\text{-}EXACT\text{-}COLOR}$.
   - $t$ even $\iff \chi(A_0) = \chi(B_0) \iff \chi(G) = \chi(B_0) + 2 < \chi(B_0) + 3 = \mathrm{wood}(G) \iff G \notin \mathrm{WOOD\text{-}EXACT\text{-}COLOR}$.
   - Completely airtight.

---

## 3. Computational & Clean-Room Verification

### Provided `verify.py` Execution
Command:
```text
.venv/bin/python -B -W error -u targets/rothe-cjtcs2000.001-wood-exact-color/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
AST_CLEAN_OK
LEMMA4_CANONICAL_OK sat=3 unsat=4
FULL_WOOD_SIM_D2_OK t=0..4
ALL_CHECKS_PASSED
```

### Independent Clean-Room Verification
Wrote and ran an independent clean-room script building the **actual** Stockmeyer/Lemma 4 graphs (with tautological clause $C_1$, not $K_3/K_4$ proxies) and `PROOF.md`'s **exact** parameters `(+20, +100)` for $d = 1, t \in \{0, 1, 2\}$ (producing graphs of $4670, 3060, 1842$ vertices), verifying:
1. Exact top similarities $\mathrm{sim}(a_i, b_i) = s_i + |V(B_0)|$, $\mathrm{sim}(v, v') = s_A$, and all remaining positive similarities strictly $< s_A$;
2. Witness `WOOD` execution attaining $\max(\chi(A_0) + 2, \chi(B_0) + 3)$ under both full-graph and residual-subgraph Stage 2 `DD-SEQ` orderings, with $\mathrm{wood}(G) = \chi(G) \iff t$ odd;
3. Random adversarial tie-breakings on all pairs of similarity $\le s_A$, always forcing $a_i, b_i \mapsto i$ ($i = 1, 2, 3$) and total colors $\ge \max(\chi(A_0) + 2, \chi(B_0) + 3)$.

Clean-room stdout (exit code `0`):
```text
CLEANROOM_WOOD_EXACT_OK d1_real_lemma4_exact_params_sizes=[4670, 3060, 1842]
```

---

## 4. Non-Blocking Notes

- **`N1` (`TARGET.md:20`, minor quote paraphrase):** The verbatim quote block in `TARGET.md:20` writes `` `k-COLOR` `` where Rothe's VoR (`cj00-01.pdf`, numbered p. 14 / PDF p. 16) prints **`K-Colorability`** (`PROOF.md:5` quotes `K-Colorability` verbatim).
- **`N2` (`PROOF.md:96`, minor symmetric-case omission):** Item 6 lists $\{a_i, a_j\}$ ($i \ne j$, $\mathrm{sim} = |V(B_0)| + 1 < s_A$) and leaves the symmetric pair $\{b_i, b_j\}$ ($i \ne j$, identical $\mathrm{sim} = |V(B_0)| + 1 < s_A$) implicit. Also note `PROOF.md:50` cross-references standard Lemmas 3 & 4 (Wagner 1987/1990 & Stockmeyer 1973) from sibling `rothe-cjtcs2000.001-sl-seq-exact-color/PROOF.md` (verified present and consistent).
