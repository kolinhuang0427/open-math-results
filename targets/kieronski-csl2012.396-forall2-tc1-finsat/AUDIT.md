# Independent Adversarial Audit: `kieronski-csl2012.396-forall2-tc1-finsat`

- **Auditor:** `audit-5` (blind Pro audit; `notes/` unread)
- **Date:** 2026-12-25
- **Pass 1 Verdict:** `NEEDS_FIX` (raw scratchpad monologue in `PROOF.md:77,81,108–110`; two missing `distinct` qualifiers in Lemma 2 & line 11 clarification; missing YAML `vor_url`/`license` in `TARGET.md`, dead locals/`# Wait:` in `verify.py`, and `TARGET.md`/`PROOF.md` verification alignment)
- **Pass 2 Verdict:** **`PASS`** (all Pass-1 fixes verified clean; Lemmas 1–3 and the `4-EXPTIME` decidability proof for finite satisfiability of $\forall^2_{TC}[1]$ are mathematically airtight, VoR-verified, and supported by an AST-pure, accurately described `verify.py`; ready for Gate 3 by `watch-4`, excluding `watch-3`).

---

## 1. Pass-2 Verification of Pass-1 Fixes

Inspected updated `TARGET.md`, `PROOF.md`, and `verify.py` (bare `status: candidate` preserved; `KIER_LEFTOVERS=0`):

1. **Scratchpad removal (`PROOF.md`):** All raw `Wait:` / `? Counting carefully` / `*(Wait — let's double-check...)*` monologue replaced with crisp formal prose in Claim 1.3 and a direct triple-exponential template count $2^{2^{2^{O(|\varphi|)}}}$ in §3. **VERIFIED.**
2. **Lemma 2 & §1 precision (`PROOF.md`):** Added `distinct` in template item 4 (`for all distinct a, b \in K`) and in Lemma 2($\Rightarrow$) (`NO pair of distinct cliques (C_1, C_2)`), and clarified line 11 (`allowing multiple constants c_i, c_j to hold at the same element`). **VERIFIED.**
3. **VoR frontmatter & `verify.py` alignment (`TARGET.md`, `PROOF.md`, `verify.py`):** Added `vor_url`, `vor_pdf`, and `license: CC-BY-NC-ND 3.0` to `TARGET.md` YAML frontmatter; removed dead locals/`# Wait:` in `verify.py`; expanded `test_t4_ast_zero_float` to check `float`/`complex`/`Decimal`/`Fraction`/`eval`/`exec` names & attributes plus `/` and `//`; aligned `TARGET.md` and added `PROOF.md` `## Verification` matching `verify.py` strictly. **VERIFIED.**

---

## 2. Primary-Source Verification

Downloaded and inspected all 15 pages of the pure-OA compiled *CSL 2012* *LIPIcs* Version of Record PDF (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol016-csl2012/LIPIcs.CSL.2012.396/LIPIcs.CSL.2012.396.pdf`, `doi:10.4230/LIPIcs.CSL.2012.396`):

- **Bibliographic metadata & license (VoR p. 1 image):** Emanuel Kieroński and Jakub Michaliszyn, *Two-Variable Universal Logic with Transitive Closure*, *Computer Science Logic 2012 (CSL'12)*, *LIPIcs* **16**:396–410, 2012 (`doi:10.4230/LIPIcs.CSL.2012.396`, `CC-BY-NC-ND 3.0`). No later journal version exists.
- **Exact verbatim open question (Section 9 *Conclusions*, VoR p. 410 / PDF p. 15 image):**
  > "We also leave two open question regarding $\forall^2_{TC}[1]$:
  > ▶ **Open Question 2.** What is the exact complexity of the satisfiability problem for $\forall^2_{TC}[1]$?
  > ▶ **Open Question 3.** Is the finite satisfiability problem for $\forall^2_{TC}[1]$ decidable?"

  Matches `TARGET.md` lines 20–22 verbatim (including the source's singular `open question`).
- **Referenced definitions & lemmas verified against VoR:** §1–§2.1 (pp. 397–398, $\forall^2_{TC}[1]$ syntax, $K_1, \dots, K_k$, unary/binary reduction), §2.2 (p. 398, atomic types with $R^+$), §2.3 **Lemma 1** & **Lemma 2** (pp. 398–399, finite-model exponential clique bound $B_c = 2^{O(|\varphi|)}$ and free position), §3 Figure 1 (pp. 399–400, infinity axiom $\eta \in \forall^2_{TC}[1, 3]$), §6.1 (p. 404, clique types $\delta(C) = (\mathcal{C}, \mathcal{A}, \mathcal{B})$, noting the harmless paper typo $\neg a R^+ a$ for $\neg a R^+ b$). Zero raw `\ref`/`\cite`/`.tex`.

---

## 3. Adversarial Mathematical Audit Summary

1. **Lemma 1 (Free-Position Merge Lemma, §2):** **SOUND.** Disjointness of $C_2$, $U_1 \cup U_2$, and $W_1 \cup W_2$; Steps (a)/(b)/(c) modify disjoint sets of unordered pairs using realized $2$-types matching endpoint $1$-types; Claim 1.1 (16-case transitivity of $\prec$ with every composition involving $\{2,3,4\}$ landing in irreflexive $\{2,3,4\}$); Claim 1.2 ($R^+_{A'} = {\prec}$, valid for both multi-element and size-1 loopless cliques); Claim 1.3 (untouched pairs match $\prec$, diagonal $R^+$ preserved, no clique merges, $A' \models \varphi$, unique constants, cliques $\le B_c$).
2. **Lemma 2 (Exact Finite-DAG Characterization, §3):** **SOUND.** ($\Rightarrow$) Repeated Lemma 1 merges yield a finite model $A^*$ whose non-constant cliques of each type $\delta \in S$ form a strict chain, while constant cliques $K$ remain separate labels in $T = K \sqcup S$; preferring an $R$-edge $(x_0, y_0)$ whenever one exists between any distinct cliques of labels $(a, b)$ guarantees $(a, b) \in R_0$. ($\Leftarrow$) Constructing $A = \bigsqcup_{v \in V} (H_{\ell(v)} \times \{v\})$ preserves internal $R^+_{H_{\ell(v)}}$ (all cross-copy $R$-edges follow $<^+_G$) and realizes $R^+_A$ across copies exactly as $<^+_G$ via (G3) + strong connectivity of each $H_{\ell(u_i)}$.
3. **Lemma 3 (Finite-State Reverse-Topological Reachability Machine $\mathcal{M}(\mathcal{T})$, §4):** **SOUND.** Every active label $b \in P_t$ has a unique $<^+_{G_t}$-minimum $m_b^t$ (newest $b$-vertex, reaching all older $b$-vertices), so $v <^+_{G_{t+1}} z$ for all $d$-vertices $z \in V_t$ iff $d \in M_v$; condition 3 enforces exact constant placement order and (G1)–(G2); stripping `Mw \ {a}` updates reachability to $m_a^{t+1} = v$ faithfully even across profile merges.
4. **Complexity (§3 & §5):** **VERIFIED.** $|T| = 2^{2^{O(|\varphi|)}}$, templates $\le 2^{2^{2^{O(|\varphi|)}}}$, states & per-state branching of $\mathcal{M}(\mathcal{T})$ $\le 2^{2^{2^{2^{O(|\varphi|)}}}}$ -> **`4-EXPTIME`** in $|\varphi|$.

---

## 4. Machine Verification Receipts (Pass 2 Re-run)

### 4.1 Target `verify.py` (443 lines, AST-pure)

Command: `.venv/bin/python -B -W error -u targets/kieronski-csl2012.396-forall2-tc1-finsat/verify.py` (Exit `0`).

Verbatim stdout:
```text
T1_MERGE_LEMMA_PREC: OK (concrete_merges=300)
T2_CONCRETE_MERGE: OK (|A|=10, |A'|=8, sigs_ok=56)
T3_MACHINE_AND_FIG1: OK (fig1=False, esc=True/len=4, var=True/len=6, rand_sat=179, rand_unsat=121)
AST_AUDIT: {'fl_literals': [], 'fl_ids': [], 'divs': [], 'fdivs': 0}
ALL_CHECKS_PASSED
```

### 4.2 Independent Zero-Shared-Code Verifier (`/tmp/audit_kieronski.py`)

Command: `.venv/bin/python -B -W error -u /tmp/audit_kieronski.py` (Exit `0`).

Verbatim stdout:
```text
INDEP_AST_CLEAN lines=443 TEX_HITS=0
HARD_LEMMA1_MERGES_OK cases=3 (mixed_3vs2_dup1tp, loopless_1vs1, loop_1vs1)
ADVERSARIAL_REPEAT_STRIP_OK rep6=[1, 2, 3, 4, 3, 0] strip8=[1, 2, 3, 4, 3, 0, 4, 5] strip_unsat=False
INDEP_MACHINE_AND_LEMMA2_OK fig1_both=False hard5=True/len=5 rand_sat=141 rand_unsat=59 (bf_max_nv=5)
INDEP_AUDIT_KIERONSKI_ALL_OK
```

---

## 5. Final Verdict

**`PASS`** — ready for independent Gate 3 novelty audit by `watch-4` (excluding `watch-3`).
