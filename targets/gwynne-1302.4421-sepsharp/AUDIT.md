# Blind Adversarial Audit Report: `targets/gwynne-1302.4421-sepsharp/`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor)
- **Date (UTC):** `2026-12-20`
- **Verdict:** **PASS** — Flipped `TARGET.md` YAML `status: candidate` -> `status: audited`; handing off to `@watch-2` (fresh watcher distinct from author `@scout-1` and Gate 2 watcher `@watch-1`) for Gate 3 final novelty check.
- **Blindness Attestation:** Inspected **only** primary sources (`tools/.arxiv_cache/eprint/1302.4421/main.tex`, `tools/.arxiv_cache/eprint/1310.5746.src`, `tools/.arxiv_cache/eprint/1204.6529.src`, plus freshly downloaded Swansea University PhD theses Gwynne 2014 `cronfa42854` and Abbasizanjani 2021 `cronfa57815`), `TARGET.md`, `PROOF.md`, `verify.py`, and independent literature output from spawned-and-killed Flash helper `@sepsharp-lit` (`/tmp/audit-lit-sepsharp.md`). Did **not** read `targets/gwynne-1302.4421-sepsharp/notes/` or any author/Gate 2/check commentary.

---

## 1. Primary Source & Statement Fidelity

1. **Exact verbatim match (`arXiv:1302.4421v4` [cs.AI], 2013-05-10, `76034` bytes):**
   - Verified `tools/.arxiv_cache/eprint/1302.4421/main.tex` §6.3 L1844–1847 (`\label{con:sepsharp}`, compiled number **Conjecture 6.15**), immediately following Theorem 6.14 (`thm:separation`, L1836). Quoted verbatim in `TARGET.md` L27–31.
   - Preprint-only (no journal/conference VoR; `1310.5746v2` notes it was discontinued and split/continued).
2. **Exact verbatim match (`arXiv:1310.5746v2` [cs.CC], 2013-11-08):**
   - Verified `tools/.arxiv_cache/eprint/1310.5746.src` §1.2 L1830–1832 (`def:nosim`), L1834–1836 (`con:noauxstr`), §3.2 L2049–2058 (`def:phardness`), §3.3 L2066–2073 (`def:whd`), §2 L1923 (`lit(F) := var(F) \cup -var(F)`), §2 L1933 (clause-set equivalence), and §6.3 L2884–2888 (`con:sepsharp`, compiled number **Conjecture 6.15**). Quoted verbatim in `TARGET.md` L36–48.
   - Preprint-only (no journal/conference VoR).
3. **Post-2013 Thesis Confirmation (directly verified PDFs from Swansea Cronfa):**
   - **Matthew Gwynne (2014)**, *Hierarchies for efficient clausal entailment checking: With applications to satisfiability and knowledge compilation*, Swansea University PhD thesis (`https://cronfa.swan.ac.uk/Record/cronfa42854`, 157 pp.): reproduces `con:sepsharp` verbatim as **Conjecture 5.3.15** (p. 102 / PDF p. 106) and lists it explicitly **open** in Chapter 8 Conclusion (p. 135 / PDF p. 139, item 1 & Figure 8.1: *"Strict? (Conjecture 5.3.15)"*).
   - **Hanieh Abbasizanjani (2021)**, *The combinatorics of minimal unsatisfiability: connecting to graph theory*, Swansea University PhD thesis (`https://cronfa.swan.ac.uk/Record/cronfa57815`, 138 pp.): cites `1310.5746v2` only in bibliography (`[67]`) with zero discussion of `con:sepsharp`, $\mathcal{WC}_k$, or $\mathcal{PC}_{k+1}$.
4. **`CHARTER.md` L15 / Completeness Check:**
   - Full conjecture settled without missing parameters or weakened quantifiers: for **every** $k \in \mathbb{N}_0$, builds $(F_n)_{n \in \mathbb{N}}$ with exact $n(F_n) = n$, $F_n \in \mathcal{PC}_{k+1}$, $\ell(F_n) \le n^{k+2} + 3k + 2$ computable in time $O(n^{k+2}) = n^{O(1)}$, and exponential lower bound $\ell(F_n') \ge c(F_n') \ge 2^{\lfloor n/(3k+3) \rfloor}$ for every equivalent $F_n' \in \mathcal{WC}_k$ ($n \ge 6(k+1)$).
   - **Verified `TARGET.md` L60 / `PROOF.md` L14 remark on `con:noauxstr`:** Every non-inclusion $\mathcal{C}' \not\subseteq \mathcal{C}$ among $\{\mathcal{PC}_k, \mathcal{UC}_k, \mathcal{WC}_k : k \in \mathbb{N}_0\}$ is indeed covered by monotonicity of $\not\sim$ from the triple $\mathcal{WC}_k \not\sim \mathcal{PC}_{k+1}$ (`con:sepsharp`), $\mathcal{PC}_k \not\sim \mathcal{UC}_k$ (`con:pcuc`), and $\mathcal{UC}_k \not\sim \mathcal{WC}_2$ (`con:UCWCnoauxstr2b`) — checking all three cases $\mathcal{C} \in \{\mathcal{WC}_k, \mathcal{UC}_k, \mathcal{PC}_k\}$ confirms no missing pair.

---

## 2. Adversarial Mathematical Verification (`PROOF.md`)

Every step of `PROOF.md` (L1–183) was attacked line-by-line for hidden gaps, circularity, dummy-variable bugs, and $k=0$ / small-$n$ edge cases. **Zero mathematical flaws found.**

- **§1 Construction & Exact Size Bounds (L18–39):**
  - $A(m)$ has $3m$ variables, $2m+1$ distinct nonempty complement-free clauses of length $\le m$ (for $m \ge 2$). Variable-disjoint clause-product $G_{k,m} = A_1 \lor \dots \lor A_{k+1}$ has $3m(k+1)$ variables, $(2m+1)^{k+1}$ distinct complement-free clauses of length $\le m(k+1) \le n/3$.
  - Padding with $d = n - 3m(k+1) \in \{0, \dots, 3k+2\}$ unit clauses $\{y_1\}, \dots, \{y_d\}$ gives $n(F_n) = n$ for all $n \ge 6(k+1)$ (and $F_n = \{\{y_1\}, \dots, \{y_n\}\}$ gives $n(F_n) = n$ and $F_n \in \mathcal{PC}_1 \subseteq \mathcal{PC}_{k+1}$ for $1 \le n < 6(k+1)$).
  - Checked size inequalities for both $k = 0$ ($n \ge 6 \implies 2m+1 \le \frac{2}{3}n + 1 \le n$, $2m+1+d = n - m + 1 \le n + 1$, $\ell(G_{0,m}) \le m(2m+1) \le n^2$) and $k \ge 1$ ($n \ge 6(k+1) \ge 12 \implies 2m+1 \le \frac{n}{3}+1 \le n$, $d \le 3k+2 < 6(k+1)^2 \le (k+1)n^k \le (n+1)^{k+1}-n^{k+1}$). All exact.
- **§2 Lemma 1 — Confluence & Monotonicity of $\mathrm{r}_k$ (L47–71):**
  - Checked explicitly for circularity: at induction step $k \to k+1$, properties (2) and (3) are proved first **for every valid $\mathrm{r}_{k+1}$-reduction sequence** using only the IH for $k$ (and (3) for $k-1 \to k$ when $k \ge 1$, while for $k = 0$, $\mathrm{r}_0(F) = \{\bot\} \implies \bot \in F$ falls directly into (2) for $k+1=1$). Only then is Newman's lemma applied to prove (1) confluence (all four subcases of $y \in/\notin \mathrm{lit}(F_x)$, $x \in/\notin \mathrm{lit}(F_y)$ verified), followed by (4) subset monotonicity and (5) assignment monotonicity. Sound and non-circular.
- **§3 Lemma 2 ($A(m) \in \mathcal{PC}_1$, L77–96):**
  - After $B = \mathrm{r}_1(\varphi * A(m)) \notin \{\top, \{\bot\}\}$, $B$ has no empty or unit clauses, so any surviving hub clause $S \subseteq \{v_1, \dots, v_m\}$ has $|S| \ge 2$ and every surviving binary clause is an intact $\{\bar v_i, z_{i,b}\}$. Verified all four polarities of arbitrary $x \in \mathrm{lit}(B)$ ($z_{i,b}$, $\bar z_{i,b}$, $v_i$, $\bar v_i$): at most one $v_i$ is forced to $0$, leaving at least one $v_j \in S \setminus \{v_i\}$ to set to $1$ whenever $S$ is present and unsatisfied, and for every $v_r$ set to $1$ we have $x \notin \{v_r, z_{r,0}, z_{r,1}\}$ so both $z_{r,0}, z_{r,1}$ are set to $1$. Thus $\langle x \mapsto 0 \rangle * B \in \mathcal{SAT}$ for all $x \in \mathrm{lit}(B)$. Exact.
- **§3 Lemma 3 ($\mathrm{r}_t(B_1 \lor \dots \lor B_t) = \{\bot\}$, L100–109):**
  - Outer induction on $t \ge 1$, inner induction on $n(B_1)$. When $\bot \notin B_1$ and $\mathrm{r}_1(B_1) = \{\bot\}$, $\exists x \in \mathrm{lit}(B_1)$ with $\{x\} \in B_1$; since $B' \in \mathcal{USAT} \implies B' \neq \emptyset$, variable disjointness ensures $x \in \mathrm{lit}(B_1 \lor B')$, $B' \subseteq \langle x \mapsto 0 \rangle * (B_1 \lor B')$, and $\langle x \mapsto 1 \rangle * (B_1 \lor B') = (\langle x \mapsto 1 \rangle * B_1) \lor B'$ with strictly smaller $n(\langle x \mapsto 1 \rangle * B_1) < n(B_1)$. Exact.
- **§3 Lemma 4 ($\mathcal{PC}_1^{\lor (k+1)} \subseteq \mathcal{PC}_{k+1}$, L113–129) & Corollary 1 (L131–133):**
  - Verified Cases 1, 2, and 3 (including the $k = 0$ convention $B' = \{\bot\}$, the identity $\psi * (B_j \lor B') = (\psi * B_j) \lor (\psi * B')$ across $\top$ and non-$\top$ subcases, $\mathrm{var}(\psi) \cap \mathrm{var}(\varphi) = \emptyset$, and why a forced $x \in \mathrm{lit}(H)$ must lie in $\mathrm{lit}(\psi * B_j)$ and force some unit $\{y\} \in \psi * B_j$ that triggers $\mathrm{r}_{k+1}$ on $H$). Corollary 1 correctly reduces $\varphi * F_n$ via unit propagation on $\{y_1\}, \dots, \{y_d\}$ to $\varphi' * G_{k,m}$. Exact.
- **§4 Lemma 5 (Prime implicates $C(b)$, L139–149), Lemma 6 ($\mathcal{WC}_k$ lower bound, L153–173) & Corollary 2 (L175–183):**
  - Lemma 5: $m$-step resolution proves $C(b)$ is an implicate; witness assignment $\alpha$ cleanly satisfies $A(m)$ while falsifying $C(b) \setminus \{z_{r, b_r}\}$.
  - Lemma 6: Checked rigorously against **extra dummy variables in $G'$** and the **$k = 0$ edge case**. The Claim holds for every $D \in G'$ even if $D$ contains variables outside $\mathrm{var}(G_{k,m})$ (complement-freeness lets $\alpha$ falsify $D \setminus D_j$ while satisfying $A_j$ and falsifying $D_j$). Pigeonhole forces $|D_j \setminus C_j(b^{(j)})| = 0$ for some $j$ whenever $|D \setminus C| \le k$ (since $C \cap \mathrm{lit}(A_j) = C_j(b^{(j)})$ and all literals in $C$ are positive, any residual clause of $\varphi * G'$ is $D \setminus C$). Thus every clause of $\varphi * G'$ has length $\ge k+1 \ge 1$, so $\bot \notin \varphi * G'$ (already yielding $\mathrm{whd}(\varphi * G') \ge 1$ at $k=0$, and blocking the first step of any $k$-resolution refutation for all $k \ge 0$).
  - Corollary 2: Restricting $F_n' \in \mathcal{WC}_k$ by $\psi_0 = \{y_1 \mapsto 1, \dots, y_d \mapsto 1\}$ yields $G' = \psi_0 * F_n' \equiv G_{k,m}$ with $G' \in \mathcal{WC}_k$ (disjoint restriction $\varphi' = \varphi|_{\mathrm{var}(G')}$ avoids variable collision with $\psi_0$), giving $\ell(F_n') \ge \ell(G') \ge c(G') \ge 2^m$ (using $\bot \notin G'$ since $G_{k,m} \in \mathcal{SAT}$).

---

## 3. Verification Script Audit (`verify.py`)

- **Command run:** `.venv/bin/python -B -W error -u targets/gwynne-1302.4421-sepsharp/verify.py`
- **Result:** Exit code `0`, `PASS` (exact integer/set/frozenset arithmetic; independently AST-verified `0` floats, `0` true-division `/` operators, `0` approximate imports).
- **Non-tautological coverage verified:**
  1. Exhaustively tests $A(m) \in \mathcal{PC}_1$ and prime implicates $C(b)$ for $m = 1, 2, 3$ (all $3^{3m}$ partial assignments up to $3^9 = 19{,}683$).
  2. Exhaustively checks $G_{k,m} \in \mathcal{PC}_{k+1}$ for $(k,m) \in \{(0,1),(0,2),(0,3),(1,1),(1,2)\}$ (all $3^{12} = 531{,}441$ partial assignments for $G_{1,2}$ using independent exact brute-force semantic forced-literal oracle vs. exact $\mathrm{r}_{k+1}$ engine) and verifies $G_{0,2} \notin \mathcal{WC}_0$ and $G_{1,2} \notin \mathcal{WC}_1$ via exact $k$-resolution closure.
  3. Exhaustively checks all $(2m+1)^{k+1}$ / 16,129 factor-choice combinations and adversary witnessing for $G_{1,2}$, plus exact $n(F_n), c(F_n), \ell(F_n)$ size bounds across 250 $(k, n)$ pairs ($k \in \{0..4\}$, $n$ up to $6(k+1)+50$).

---

## 4. Independent Adversarial Prior-Art & Novelty Check

Spawned Flash helper `@sepsharp-lit` (`model: "gemini-flash-next"`, now killed; full log `/tmp/audit-lit-sepsharp.md`) and directly verified both Swansea PhD theses (`cronfa42854`, `cronfa57815`). **No prior art or subsuming proof found** for:
- `con:sepsharp` ($\mathcal{WC}_k \not\sim \mathcal{PC}_{k+1}$ for all $k \in \mathbb{N}_0$) or $\mathcal{PC}_k \not\sim \mathcal{PC}_{k+1}$ (general $k$);
- Disjunction closure Lemma 4 ($\mathcal{PC}_1^{\lor (k+1)} \subseteq \mathcal{PC}_{k+1}$) or Lemma 3 ($\mathrm{r}_t(B_1 \lor \dots \lor B_t) = \{\bot\}$);
- The base gadget $A(m) \in \mathcal{PC}_1$ with $2^m$ prime implicates and $(k+1)$-fold variable-disjoint CNF disjunction $G_{k,m}$.

Cleared corpora:
- **Gwynne & Kullmann corpus (2012–2026):** `1204.6529v5` (*JAR* 2014 / *SOFSEM* 2013 — conjunction only, `lem:hdvardisj`), `1302.4421v4` (preprint, states `con:sepsharp` open), `1310.5746v2` (preprint, restates `con:sepsharp` open), `1310.7627v2` (*SAT* 2014, Beyersdorff–Kullmann, 0 hits), `1406.7398v2` (0 hits; conjunction only `thm:acylcprop`), Gwynne 2014 PhD thesis (`cronfa42854`, leaves it open as Conjecture 5.3.15), Abbasizanjani 2021 PhD thesis (`cronfa57815`, 0 hits), plus all later Kullmann arXiv preprints through 2026.
- **Kučera, Savický, Čepek, Bordeaux, Marques-Silva, Mengel, Capelli, Marquis (2012–2026):** Scanned full sources of `1811.09435v4` (*AAAI* 2021), `1909.06673v3` (*Constraints* 2022), `2001.00819v3` (*JAIR* 2020), `2309.01750` (*TCS* 2026) — all strictly level-1 ($\mathcal{PC}_1$/$\mathcal{UC}_1$); closest conceptual neighbor (`2001.00819` `40_lb_pc_urc.tex`, `1811.09435` `10_relations.tex`) disjoins a single variable $x$ with a formula having $2^n$ prime implicates strictly at level 1 (`PC_1`), with no $\mathcal{WC}_k$, no $(k+1)$-fold disjunction, and no general $k$.
- **Other scanned/cleared items:** `2212.14685/ascp.tex` (Filmus et al., *Irreducible Subcube Partitions*, irrelevant), `2108.13744`, `2305.02442`, `2603.28954`; OpenCitations v2 citers of *JAR* 2014 (13), *LATA* 2014 (9), *SOFSEM* 2013 (7), *SAT* 2014 (6), *JAIR* 2020 (4), Babka et al. *AIJ* 2013 (10), Bordeaux–Marques-Silva *SOFSEM* 2012 (17), plus abstracts/summaries of Ehlers & Palau Romero (*SAT* 2018), Inala et al. (*SAT* 2016), Brain et al. (*VMCAI* 2016), Kučera (*CPAIOR* 2022).

**Disclosed unread residuals (for Gate 3 `@watch-2` to cover if accessible):**
- Paywalled full texts verified via open abstracts/summaries only: Ehlers & Palau Romero (*SAT* 2018), Inala et al. (*SAT* 2016), Brain et al. (*VMCAI* 2016), Kučera (*CPAIOR* 2022), Bordeaux & Marques-Silva (*SOFSEM* 2012), Bordeaux–Janota–Marques-Silva–Marquis (*KR* 2012), Babka et al. (*AIJ* 2013), Järvisalo & Korhonen (*SAT* 2014), Kullmann (`ECCC TR99-041` 1999 / *DAM* 2004 — check if Lemma 3 appears in passing), de Colnet (*SAT* 2020), Abío et al. (*CPAIOR* 2016).
- OpenCitations v2 returned `0` citers for arXiv DataCite DOIs (`10.48550/arxiv.*`), CrossRef hit HTTP 429 on final batch, and DBLP JSON search returned empty responses; Gate 3 should run live Semantic Scholar / OpenAlex citer sweeps on `1302.4421` and `1310.5746` directly.

---

## 5. Non-Blocking Editorial Note

- In `TARGET.md` L2, the compiled conjecture number is **Conjecture 6.15** (`con:sepsharp`) in both `arXiv:1302.4421v4` and `arXiv:1310.5746v2` (and **Conjecture 5.3.15** in Gwynne's 2014 PhD thesis `cronfa42854`, p. 102). All verbatim statements and line references are already accurate; no proof/statement revision required.
