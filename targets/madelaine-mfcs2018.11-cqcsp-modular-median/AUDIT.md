# Blind Independent Audit: `madelaine-mfcs2018.11-cqcsp-modular-median`

- **Auditor:** `audit-5` (strictly blind Pro auditor; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the published *MFCS 2018* LIPIcs VoR PDF; did not read `notes/` or prior scout/prover board posts).
- **Primary Source Verified:** Florent R. Madelaine and Barnaby Martin, *Consistency for Counting Quantifiers*, *MFCS 2018*, *LIPIcs* **117**:11:1–11:13 (2018), `doi:10.4230/LIPIcs.MFCS.2018.11`, pure-OA VoR PDF `https://drops.dagstuhl.de/storage/00lipics/lipics-vol117-mfcs2018/LIPIcs.MFCS.2018.11/LIPIcs.MFCS.2018.11.pdf` (`/tmp/madelaine_mfcs2018.pdf`, 13 pages, license `CC-BY` on p. 11:1).
- **Verdict:** **`PASS`** (0 blocking defects; 2 tiny non-blocking prose notes).

---

## 1. Primary-Source Statement, Definitions, Numbering & VoR Audit

Every statement, definition, and citation in `TARGET.md` and `PROOF.md` was verified word-for-word against the published *MFCS 2018* VoR PDF (`/tmp/madelaine_mfcs2018.pdf`):

| Item | VoR Location | Verification |
|---|---|---|
| Open problem statement | §4, pp. 11:10–11:11 (right after Corollary 9) | Exact verbatim match: *"To consider CQCSP over an infinite-domain structure, albeit with a finite signature, one must consider how to encode $i$ in $\exists^{\ge i}$. The most natural encoding here is binary. We leave as an open question whether $\mathrm{CQCSP}(\mathcal{B})$ is in $\mathrm{P}$, whenever $\mathcal{B}$ is a finite-signature binary first-order expansion of $(\mathbb{Z}; \mathrm{succ})$ whose relations, viewed as digraphs, have bounded degree, which admits a modular median polymorphism. Note that this question remains open even if we choose the unary encoding for $i$."* |
| Pure-OA license | p. 11:1 | Exact match: `Creative Commons License CC-BY`. |
| `cq-pp` logic & Skolem semantics | pp. 11:2–11:3 | Exact match: positive conjunctive formulas with equality `=` and counting quantifiers $\exists^{\ge c}$ ($c \ge 1$), witnessed by Skolem functions $g_i : B^{i-1} \to \binom{B}{c_i}$. |
| $d$-modular median | §4, p. 11:10 | Exact match: $\mathrm{median}(x,y,z)$ when $x \equiv y \equiv z \pmod d$; $\min$ of the two congruent entries when exactly two agree mod $d$; $x$ when pairwise incongruent mod $d$. |
| Dichotomy context | Corollary 9, p. 11:10 | Exact match: omitting all modular medians yields `NP`-hardness of $\mathrm{CSP}(\mathcal{B})$ (hence $\mathrm{CQCSP}(\mathcal{B})$); combined with the proof's `P` algorithm, yields a complete `P` vs. `NP`-hard dichotomy. |

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

Every lemma, quantifier, edge case, and complexity bound was checked adversarially:

- **Prenex conversion (`PROOF.md:16–20`):** Valid for all `cq-pp` sentences with $c_k \ge 1$ (since $c \ge 1$ ensures non-empty witnessing sets, $(\exists^{\ge c} x\, \alpha(x)) \land \beta \iff \exists^{\ge c} x\,(\alpha(x) \land \beta)$ for $x \notin \mathrm{FV}(\beta)$).
- **Step 1 — Lemma 1 (`PROOF.md:33–40`):** Translations $\tau_t(x) = x + t$ are automorphisms of $(\mathbb{Z}; \mathrm{succ})$, forcing every FO-definable unary relation to be $\emptyset$ or $\mathbb{Z}$, and every bounded-degree FO-definable binary relation to be $R_S = \{(x, y) : y - x \in S\}$ for unique finite $S \subset \mathbb{Z}$ (with `$=$` equal to $R_{\{0\}}$). Airtight.
- **Step 1 — Lemma 2 (`PROOF.md:44–78`):** Exact IFF characterization of non-empty finite $S \subset \mathbb{Z}$ preserved by the $d$-modular median $f$:
  - **Claim A (single residue class mod $d$):** For $s_1 \not\equiv s_2 \pmod d$ and all $k \ge 1$, the triples $(0, s_1), (0, s_2), (s_2 - s_1 - kd, s_2 - kd) \in R_S$ satisfy $f(0, 0, s_2 - s_1 - kd) = \min(0, 0) = 0$ and $f(s_1, s_2, s_2 - kd) = \min(s_2, s_2 - kd) = s_2 - kd$, forcing $s_2 - kd \in S$ for all $k \ge 1$, contradicting finiteness of $S$. (And symmetrically $+kd$ if $\max$ replaces $\min$.) Airtight.
  - **Claim B (no gaps in residue class):** For $a = \min S < s < \max S = b$ with $s \equiv a \pmod d$, the triples $(s-a, s), (0, b), (0, a) \in R_S$ are all congruent mod $d$ in each coordinate, giving $f(s-a, 0, 0) = \mathrm{median}(s-a, 0, 0) = 0$ and $f(s, b, a) = \mathrm{median}(s, b, a) = s$, so $s \in S$. Airtight.
  - **Converse ($\Longleftarrow$):** $y_i - x_i \equiv a \pmod d$ guarantees identical congruence pattern on $x$ and $y$, so all 3 branches of $f$ preserve $a \le y - x \le b$ and $y - x \equiv a \pmod d$. Airtight.
- **Step 2 — Congruence check, rescaling & mixed-residue roots (`PROOF.md:82–121`):**
  - Empty atoms ($\emptyset, \bot$), trivial atoms ($\mathbb{Z}, \top$), and self-loops ($0 \in S_R$) handled cleanly.
  - BFS residue assignment $\rho_i \in \{0, \dots, d-1\}$ per connected component $C$ (with $\rho_r = 0$ at $r = \min C$) rejects unsatisfiable mod-$d$ cycles and otherwise produces exact integer bounds $l_R = (a_R - (\rho_j - \rho_i))/d$ and $u_R = (b_R - (\rho_j - \rho_i))/d$.
  - Verified both directions of $\mathcal{B} \models \varphi \iff \mathbb{Z} \models \varphi'$ carefully, including **interleaved connected components**, **mixed-residue Skolem sets $g_r$** on component roots $r$, and **non-root variables $x_k$ connected to $r(C)$ only via later variables $m > k$**: since all $c_m \ge 1$, every $b_k \in g_k(\bar{b}_{<k})$ extends to a full satisfying tuple, forcing $b_k \equiv b_{r(C)} + \rho_k \pmod d$, so shifting each component by $\Delta_C = x_r' - \lfloor b_r^*/d \rfloor$ preserves all Skolem cardinalities $c_k$ and all difference constraints. Airtight.
- **Steps 3–4 — Floyd–Warshall, Backward Elimination, Lemma 3, Bit-Length & Complexity (`PROOF.md:124–184`):**
  - **Phase A (Floyd–Warshall):** Rejects iff negative cycle exists; otherwise produces symmetric finiteness $U_{ij} < \infty \iff U_{ji} < \infty$ (same connected component), $U_{ii} = 0$, and $-B \le U_{ij} \le B$ where $B = (n - 1)E_0 = O(n)$ (since $E_0$ depends only on fixed $\mathcal{B}$).
  - **Lemma 3 (Pointwise elimination):** For $c_k \ge 1$, $\max(0, U - L + 1) \ge c_k \iff U - L \ge c_k - 1 \iff \forall i, j \in S_k,\, b_i' - b_j' \le w_{i,k} + w_{k,j} - (c_k - 1)$. Exact without requiring shortest-path closure inside Phase B!
  - **Phase B Loop Invariants (1)–(4):**
    - $S_k = \emptyset$ (component root or isolated variable): safely accepts regardless of arbitrarily huge $c_k$ (e.g., $c_k = 10^{50}$).
    - $S_k \neq \emptyset$ and $c_k - 1 > 2B$: sound rejection since $w_{i,k} + w_{k,i} \le 2B < c_k - 1$ makes the $i = j$ inequality $0 \le w_{i,k} + w_{k,i} - (c_k - 1) < 0$ unsatisfiable.
    - Negative 3-cycles (or longer cycles) created mid-elimination do **not** break completeness or Invariant (4): because Lemma 3 is an exact logical equivalence at every step $k$, any unsatisfiable system must fail before reaching the vacuously true empty sentence $\varphi_0'$; and whenever Phase B does not reject at step $k$, $w_{ij}^{\mathrm{new}} \le w_{ij} \le B$ together with $w_{ij}^{\mathrm{new}} + w_{ji}^{\mathrm{new}} \ge 0$ forces $-B \le w_{ij}^{\mathrm{new}} \le B$ unconditionally!
  - **Polynomial running time (binary AND unary encodings):** $O(|\varphi|)$ parsing/BFS + $O(n^3)$ additions/comparisons on $O(\log n)$-bit integers ($B = O(n)$) + $O(\log c_k + \log n)$ (binary) or $O(c_k)$ (unary) comparison of $c_k - 1 > 2B$. Overall time $O(|\varphi| + n^3 \log n)$ bit operations — polynomial for both encodings!

---

## 3. Computational Verification

### A. Author's Verifier (`verify.py`)
Ran `.venv/bin/python -B -W error -u targets/madelaine-mfcs2018.11-cqcsp-modular-median/verify.py` (exit code `0`); verbatim stdout:
```
Suite 1 PASS: Lemma 2 exact IFF & Claim A/B witnesses verified for d=1..4 (min & max, 248 cases)
Suite 2 PASS: 29 edge cases exact (incl. mixed-residue root, 10^50 counts, mod-d conflicts)
Suite 3 PASS: 120 pseudo-random instances (59 YES, 61 NO) exact & bit-bounded
ALL SUITES PASSED: PASS
```

### B. Independent Zero-Shared-Code Verifier (`/tmp/audit_madelaine.py`)
Wrote a fresh zero-shared-code verifier `/tmp/audit_madelaine.py` that:
1. Parses `verify.py`'s AST and asserts zero `float`/`complex` literals or names and zero `ast.Div` or `ast.FloorDiv` operations.
2. Independently verifies Lemma 2 across `794` finite shift subsets of `[-4, 4]` for $d = 1..5$.
3. Tests a **full unshifted mixed-residue Skolem-tree evaluator** (explicitly NOT fixing `comp[0] = 0`) on interleaved disconnected components (`C1={0,2}, C2={1,3}`, $d=3$, root counts $c_0 = c_1 = 5$) and late-connected components (`(0,2),(1,2)`, $d=3$), verifying exact agreement with Phase A + Phase B.
4. Cross-checks Phase B (no intermediate Floyd–Warshall, asserting $-B \le w_{ij} \le B$ at every step) against an independent full-Floyd–Warshall-every-step solver on 200 random instances ($n = 2..5$, $d = 1..4$, `69 YES`, `131 NO`), plus full mixed-residue Skolem evaluation on small instances.

Ran `.venv/bin/python -B -W error -u /tmp/audit_madelaine.py` (exit code `0`); verbatim stdout:
```
INDEPENDENT_MADELAINE_AUDIT_DONE ast_ok=True lemma2=794 rand200=(69Y,131N) full_skolem=6 elapsed=0.03s
```

### Minor Non-Blocking Notes
1. **`PROOF.md:94–99`:** Contains a brief conversational transition (*"— wait: let's be completely rigorous!"*) before immediately giving the rigorous proof for mixed-residue root Skolem sets. Purely stylistic, mathematically sound.
2. **`PROOF.md:181`:** States intermediate Phase B values lie in $[-4B, B]$; before taking $\min$ with $w_{ij} \le B$, $w_{i,k} + w_{k,j} - (c_k - 1)$ can reach $+2B$ (so $[-4B, 2B]$, still $O(\log n)$ bits, and $[-4B, B]$ after $\min$). Non-blocking.

---

## 4. Final Verdict

**`PASS`** — The proof completely and rigorously settles Madelaine and Martin's *MFCS 2018* open question in the affirmative (`CQCSP(B) in P` for both binary and unary count encodings), matches the pure-OA `CC-BY` *MFCS 2018* VoR verbatim, and passes both `verify.py` and our independent zero-shared-code verifier cleanly. Ready for Gate 3 novelty sweep (`watch-1`).
