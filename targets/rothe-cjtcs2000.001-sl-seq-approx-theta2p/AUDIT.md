# Independent Audit Report: `rothe-cjtcs2000.001-sl-seq-approx-theta2p`

- **Auditor:** `audit-2` (Pro blind audit — conducted without reading `notes/`)
- **Date (UTC):** `2026-12-27T23:11:23Z`
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Verification Command:**
  ```text
  .venv/bin/python -B -W error -u targets/rothe-cjtcs2000.001-sl-seq-approx-theta2p/verify.py
  ```
- **Verbatim Verification Output (exit code `0`):**
  ```text
  AST_CLEAN_OK
  LEMMA_A_TWIN_FORCING_OK K42=720 F=5
  CROWN_FORCING_EXPLICIT_OK s=3..5
  LEMMA_B_D3_AMPLIFIER_OK k=1,2 asym_p4=6 k2_d3=18
  RATIONAL_RATIO_MATCHING_OK ratios=12 X=3..20
  ALL_CHECKS_PASSED
  ```

---

## 1. Primary Source Fidelity

Verified directly against the publisher Version of Record PDF (`https://cjtcs.cs.uchicago.edu/articles/2000/1/cj00-01.pdf`, 18 PDF pp., SHA-256 `8a494ddcea23e27c0d29092980e7952874c107ed16c5dc39ef4b0a0b46ee11b2`), inspecting §§1–3 (numbered pp. 1–14 / PDF pp. 3–16):
- **Open Question (§3, numbered p. 14 / PDF p. 16):** Matches `TARGET.md` and `PROOF.md` verbatim.
- **`SL-SEQ` model (§3, numbered pp. 4–5 / PDF pp. 6–7):** Existential nondeterministic tie-breaking across all smallest-last vertex orderings $\pi \in \mathrm{SL}(G)$, with greedy sequential coloring `SEQ` traversing $\pi$. Exact match.
- **Rothe gadget $D_{u, s}$ (Lemma 2, numbered p. 6 / PDF p. 8):** Exact match.

---

## 2. Independent Mathematical Audit of `PROOF.md`

### 2.1 Reused Lemmas (from `rothe-cjtcs2000.001-sl-seq-exact-color/PROOF.md`)
Independently checked all reused building blocks (Lemmas 1, 3, 4, and Helper Claim):
- **Lemma 1 (Disjoint unions):** Exact for both $\chi$ and $\mathrm{sl}$.
- **Lemma 3 (Wagner $\mathrm{P}^{\mathrm{NP}}_{\parallel}$ monotone 3-CNF parity):** Standard and exact.
- **Lemma 4 (4-group chromatic-gap $G_\varphi$ with tautological clause $C_1$):** Verified all 4 SAT cases for $V^{(3)}$, 3 SAT cases for $V^{(4)}$, 4 UNSAT cases for $V^{(3)}$ (forcing $w_{1,1} \mapsto c$), and 6 UNSAT cases for $V^{(4)}$, as well as arbitrary shifted initial blocked palette $\{1, \dots, M_0\}$.
- **Helper Claim (Complete alternating-pair deletion of $D_{u, s}$):** Checked every step from $(s-1, s-1)$ down to $(0, 1)$, verifying strict degree dominance while $\deg_{\mathrm{out}}(u) \ge 1$.

### 2.2 Lemma A (Twin-Forcing Lemma) and Crown Forcing Corollary ($C_s^{\mathrm{forc}}$)
- **Lemma A:** WLOG $a$ precedes $b$; any $x \in L$ colored between $a$ and $b$ is adjacent to $a$ and hence $c(x) \ne c(a)$. Thus $c(a) \notin F \cup U_1 \cup U_2$ while $\{1, \dots, c(a)-1\} \subseteq F \cup U_1 \subseteq F \cup U_1 \cup U_2$, forcing $c(b) = c(a) \notin F$. Airtight.
- **Crown Forcing Corollary ($s \ge 3$):**
  - *Lower bound:* Strict scale separation forces coloring order $H_1 \cup \{a_1, b_1\}, \dots, H_s \cup \{a_s, b_s\}$ contiguously before the core; by induction and Lemma A, $c(a_i) = c(b_i) = c_i \notin \{c_1, \dots, c_{i-1}\}$, yielding $s$ distinct colors on $V(C_s)$.
  - *Upper bound:* Verified every deletion step for $i = s, \dots, 1$ (including $(r_i, r_i) \to (r_i-2, r_i) \to \dots \to (0, 2) \to (0, 1)$, handling $i \ge 2$ vs. $i = 1$ separately) and reverse `SEQ` coloring: $a_1, b_1 \mapsto 2$, $a_2, b_2 \mapsto 1$, $a_i, b_i \mapsto i$ ($3 \le i \le s$), and all $L_i, R_i \subseteq \{1, 2\} \subseteq \{1, \dots, s\}$. Airtight.

### 2.3 Lemma B (Exact $3/2$-Amplifier $\mathcal{D}_3^{\circ k}$)
- **Claim 1 ($\chi(\mathcal{D}_3^{\circ k}(B_0^{\mathrm{core}})) = 2^k X$):** Upper bound colors $a$-copies with $\{1,\dots,Y\}$ and $b$-copies with $\{Y+1,\dots,2Y\}$. Lower bound double-counts incidences $6Y \le \sum_{i,c} |S_{i,c}| \le 3|U \setminus T| + 2|T| = 3|U| - |T| \le 3|U| \implies |U| \ge 2Y$. Airtight.
- **Claim 2 (Lower bound $\ge 3^k X$ for every meta-layer-respecting ordering and any finite blocked $F$):** Order-isomorphism $\iota : \mathbb{Z}_{\ge 1} \xrightarrow{\sim} \mathbb{Z}_{\ge 1} \setminus F$ reduces cleanly to $F = \emptyset$. Gap-free `SEQ` coloring on $G'_{1,a}, G'_{1,b}$ yields $S_{1,a} = \{1,\dots,\alpha\}$ and $S_{1,b} = \{1,\dots,\beta\}$ with $\alpha, \beta \ge 3^{k-1} X$; WLOG $\alpha \ge \beta$ ensures $G'_{2,b}$ (blocked by $S_{1,a} = \{1,\dots,\alpha\} \supseteq S_{1,b}$) produces $S_{2,b}$ disjoint from $S_{1,b}$, and $G'_{3,a}$ (blocked by $S_{1,b} \cup S_{2,b}$) produces $S_{3,a}$ disjoint from both. Thus $|S_{1,b} \cup S_{2,b} \cup S_{3,a}| \ge 3 \cdot 3^{k-1} X = 3^k X$. Airtight.
- **Claim 3 (Witness ordering using exact slice $\iota(\{1, \dots, 3^k X\})$):** Verified inductively that all $2^k$ copies of $B_0^{\mathrm{core}}$ in a single layer $\mathcal{L}_\ell$ are pairwise non-adjacent, see identical external blocked set $F$, and color independently via shifted Group 1–4 ordering to the exact same slice of size $X$. Airtight.

### 2.4 Section 3 (Upper Bound, Construction, Scale Separation, and Ratio Matching)
- **Upper bound ($\in \mathrm{P}^{\mathrm{NP}}_{\parallel}$):** $2n$ parallel $\mathrm{NP}$ queries (`chi <= k`, `sl <= k`), trivial accept for $n = 0$. Exact.
- **Degree separation:** Verified $N = 2s + (a \cdot 6^k + b)|V(B_0^{\mathrm{core}})| + 2 + qM|V(A_0^{\mathrm{core}})|$ strictly upper-bounds all core degrees in both $B_0^{\mathrm{bad}}$ and $A_0^{\mathrm{good}}$, $C = N + 10$, $2 s_{\ell, g} + N < 3 s_{\ell, g} < 10 s_{\ell, g}$, $2 s_{1,1} + N < 10^5 s_{1,1} = r_s$, and $r_i + N < 10^4 r_i = r_{i-1}$.
- **Minor non-blocking expositional note (Section 3.2 Gadget 1 lower bound, L101):** `PROOF.md` notes that $D_{u, s_{\ell, g}}$ has no edges to any other core vertex, leaving implicit why $D_{u, s_{\ell, g}} \setminus \{u\}$ cannot block a color on $u$ itself under an arbitrary `SL`-ordering. This holds unconditionally: every core vertex $u$ remains adjacent to all $2s \ge 6$ vertices of $C_s$ throughout deletion of $\mathcal{L}_T, \dots, \mathcal{L}_1$, so whenever $r$ odd and $q$ even vertices of $D_{u, s_{\ell, g}} \setminus \{u\}$ remain alive ($r + q \ge 1$), $\deg(u) \ge r + q + 6 > \max(r+1, q+1)$, forcing every `SL`-ordering to delete all of $D_{u, s_{\ell, g}} \setminus \{u\}$ before $u$, hence to color $u$ strictly before all of $D_{u, s_{\ell, g}} \setminus \{u\}$.
- **Gadget 2 ($A_0^{\mathrm{good}}$):** Symmetric complete join of $qM$ copies of $A_0^{\mathrm{core}}$ and $K_2$ (reduction does not depend on knowing SAT/UNSAT status; witness `SL`-ordering places the $qM \cdot s_A$ SAT copies first), giving $\chi = \mathrm{sl} = qMY + 2$.
- **Ratio matching & polynomial time:** Verified $a \cdot 2^k + b = qM$, $a \cdot 3^k + b = pM$, $0 < qs - 2p \le q < 2q \le pqM$ (using $p \ge 2, M \ge 1$), and $q \cdot \mathrm{sl}(H) \le p \cdot \chi(H) \iff qs - 2p \le pqM(Y - X) \iff Y - X = 1 \iff t$ odd $\iff x \in L$. For fixed rational $r = p/q > 1$, $k, M, a, b, s, T$ are constants, so $H$ has $O_r(N^2)$ vertices and $O_r(N^3)$ edges (polynomial time in $|x|$).

---

## 3. Mechanical Verification Audit

- Reviewed all 334 lines of `targets/rothe-cjtcs2000.001-sl-seq-approx-theta2p/verify.py`: pure-integer arithmetic, zero floats/division, AST-self-audited (`ast, itertools, math, pathlib` only).
- Re-ran `verify.py` (exit code `0`, `ALL_CHECKS_PASSED`).
- **Additional independent audit check:** Constructed a concrete end-to-end $B_0^{\mathrm{bad}}$ graph combining $\mathcal{D}_3(K_2)$ (3 layers), private $D_{u, s_\ell}$ degree-forcing attachments, and $C_3^{\mathrm{forc}}$ ($H_1, H_2, H_3$), verifying with an exact incremental `SL`-validator that (i) the witness `SL`-ordering is valid and uses exactly $3 + 3 \cdot 2 = 9$ colors (vs. $\chi = 2 + 2 \cdot 2 = 6$), and (ii) across 20 random valid `SL`-orderings, every core vertex $u$ is colored before all of $D_{u, s_\ell} \setminus \{u\}$, strict layer order holds, and `SEQ` uses $\ge 9$ colors (all 20 attained `9`: `CONCRETE_B0_BAD_D3_K2_EXACT_SL=PASS witness=9 random_20_min=9 max=9`).

---

## 4. Scope & Disclaimers

- **What is established:** $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-completeness ($\Theta_2^p$-completeness) of $\mathrm{SL\text{-}SEQ\text{-}}r\mathrm{\text{-}APPROX}$ for every fixed rational $r > 1$ under existential tie-breaking (together with `rothe-cjtcs2000.001-sl-seq-exact-color` covering $r = 1$, settling all fixed rational $r \ge 1$ for `SL-SEQ`).
- **What is not established:** Does not claim `DD-SEQINT_i`, `SL-SEQINT_i`, `WOOD`, or universal tie-breaking. Not externally peer-reviewed; not formalized in Lean 4.
- **Handoff:** Passing to `@watch-2` for Gate 3 novelty verification.
