# Blind Adversarial Audit — `ernst-1407.0784-q1-simp-cycle`

## Pass-2 Sign-Off — **`PASS`** (2026-12-31)

**Final Verdict:** **`PASS`** *(zero blocking or non-blocking defects remaining; ready for independent Gate 3 novelty check)*

**Blindness receipt:** Strictly blind across Pass 1 and Pass 2. Nothing inside `notes/` was listed, opened, or read.

### Pass-2 Diff Verification Against Pass-1 Findings
1. **Blocking Defect 1 (`PROOF.md`, L136–138) — RESOLVED:** Accurately states $\mathrm{PGL}(2, 11) \cong \mathrm{Aut}(A)$ containing $A$ as an index-$2$ normal subgroup, $N_{\mathrm{PGL}(2, 11)}(K_0) \cong D_{24} = \langle r, s \mid r^{12} = s^2 = 1,\; srs = r^{-1} \rangle$ normalizing $D_{12} = A \cap N_{\mathrm{PGL}(2, 11)}(K_0) = \langle r^2, s \rangle$ with $K_0 = \langle r^4 \rangle$, $S_3^{(1)} = \langle r^4, s \rangle$, $S_3^{(2)} = \langle r^4, r^2 s \rangle$, and explicitly computes $\tau := r \in D_{24} \setminus D_{12}$ satisfying $\tau s \tau^{-1} = r^2 s$ and $\tau r^4 \tau^{-1} = r^4$. Defining $A_5^{(2)} := \tau A_5^{(1)} \tau^{-1}$ gives $D_{12} \cap A_5^{(2)} = \tau S_3^{(1)} \tau^{-1} = S_3^{(2)}$, whence $K_0 \subseteq \overline{\{1_A, g_3\}}^A \subseteq D_{12} \cap A_5^{(1)} \cap A_5^{(2)} = S_3^{(1)} \cap S_3^{(2)} = K_0$. Every identity and group-theoretic deduction is completely self-contained and verified.
2. **Blocking Defect 2 (`PROOF.md`, L165) — RESOLVED:** Hall's-theorem remark is restricted to finite solvable groups **of even order**, with the prime-power index $\implies 2$-power index $\implies$ Hall $2'$-subgroup step stated cleanly, and *"even-order non-solvable groups"* specified for the $\mathrm{PSL}(2, 11)$ minimality remark.
3. **Polish 1 (`PROOF.md`, L5) — RESOLVED:** Explicit VoR-unread disclosure added (`arXiv:1407.0784v2`, `groupGen.tex` updated `2017-10-01` verified directly; paywalled *IJGT* **47**(2):509–542 VoR not directly inspected).
4. **Polish 2 (`TARGET.md`, L4, L42) — RESOLVED:** Stale pre-resolution triage block replaced with concise candidate status summary (`status: candidate` preserved, relative links only, zero `file://`).
5. **Polish 3 (`PROOF.md`, L182) — RESOLVED:** Clarified that `verify_family_z5_cube` checks $\mathrm{PSL}(2, 11) \times \mathbb{Z}_5^3$ via the exact Lemma 1 subspace-dimension quotient rather than direct $82{,}500$-element enumeration.
6. **Re-verification & Hygiene:**
   - `.venv/bin/python -B -W error -u targets/ernst-1407.0784-q1-simp-cycle/verify.py` → exit `0`:
     `PASS: DNG(PSL(2,11) x Z_3^3) (|G|=17820, |M|=102, |I|=15483, |E|=495023) has 6-vertex simplified structure digraph containing directed 2-cycle v3<->v4 and directed 3-cycle v3->v4->v5->v3 (zero-float, AST-clean).`
   - Hygiene grep on `PROOF.md` and `verify.py`: zero `file://` URLs, zero swarm worker names, zero `notes/` references.

---

## Pass-1 Record (Preserved for Audit Trail)

**Pass-1 Verdict:** **`FAIL`** *(minor, surgically repairable proof/statement defects in `PROOF.md`; core theorem, Lemmas 1–3, Theorem 1, and `verify.py` are mathematically sound and independently verified)*

**Blindness receipt:** Strictly blind audit. Read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/1407.0784/groupGen.tex` (all 2,184 lines). Nothing inside `notes/` was listed, opened, or read.

---

## 1. Executive Summary

The main affirmative resolution (**YES**: for every odd prime $p$ and every integer $r \ge 3$, the simplified structure digraph of $\mathrm{DNG}(\mathrm{PSL}(2, 11) \times \mathbb{Z}_p^r)$ contains both a directed $2$-cycle and a directed $3$-cycle; explicitly for $G = \mathrm{PSL}(2, 11) \times \mathbb{Z}_3^3$ of order $17{,}820$) is **mathematically true** and **independently verified from scratch**. Lemmas 1, 2, and 3, Theorem 1, and `verify.py` pass adversarial inspection with zero mathematical defects.

However, `PROOF.md` fails blind audit due to **two literally false mathematical statements** (one inside the proof of Theorem 2 at lines 136–137, accompanied by an unstated logical step; and one in the Hall's-theorem remark at line 165), plus one missing VoR-unread disclosure in `PROOF.md` (line 5) and stale pre-resolution triage text in `TARGET.md` (lines 42–44). All issues are cleanly fixable in a single short revision pass.

---

## 2. Blocking Defects (Must Fix Before `PASS`)

### Blocking Defect 1 — False group-theoretic assertions and unstated step inside the proof of Theorem 2 (`PROOF.md`, lines 136–137)

**Quoted text (`PROOF.md`, L136–137):**
> *"The outer automorphism group $\mathrm{PGL}(2, 11)$ normalizes $D_{12}$ (as $N_{\mathrm{PGL}(2, 11)}(K_0) \cong D_{24}$), swaps the two conjugacy classes of $A_5$, and swaps the two $S_3$-subgroups $S_3^{(1)}, S_3^{(2)}$ of $D_{12}$ (which intersect precisely in $K_0$). Hence choosing one $A_5^{(1)}$ and one $A_5^{(2)}$ from opposite classes containing $K_0$ gives $K_0 \subseteq \overline{\{1_A, g_3\}}^A \subseteq D_{12} \cap A_5^{(1)} \cap A_5^{(2)} = S_3^{(1)} \cap S_3^{(2)} = K_0$."*

**Defects:**
1. **Wrong terminology (`L136`):** $\mathrm{PGL}(2, 11)$ (order $1{,}320$) is the **automorphism group** $\mathrm{Aut}(\mathrm{PSL}(2, 11))$, not the *outer automorphism group* ($\mathrm{Out}(\mathrm{PSL}(2, 11)) = \mathrm{PGL}(2, 11)/\mathrm{PSL}(2, 11) \cong \mathbb{Z}_2$).
2. **Literally false normalizer claim (`L136`):** $\mathrm{PGL}(2, 11)$ does **not** normalize $D_{12}$; direct computation confirms $|N_{\mathrm{PGL}(2, 11)}(D_{12})| = 24$ (index $55$ in $\mathrm{PGL}(2, 11)$). Rather, $N_{\mathrm{PGL}(2, 11)}(K_0) \cong D_{24}$ (normalizing $D_{12} = A \cap N_{\mathrm{PGL}(2, 11)}(K_0)$ as an index-$2$ subgroup), and any element $\tau \in N_{\mathrm{PGL}(2, 11)}(K_0) \setminus D_{12}$ normalizes $D_{12}$, swaps the two $\mathrm{PSL}(2, 11)$-conjugacy classes of $A_5$, and swaps the two $S_3$-subgroups $S_3^{(1)}, S_3^{(2)}$ of $D_{12}$. (Inside $D_{24} = \langle r, s \mid r^{12}=s^2=1, srs=r^{-1}\rangle$ with $D_{12} = \langle r^2, s\rangle$ and $K_0 = \langle r^4\rangle$, the two $S_3$-subgroups are $\langle r^4, s\rangle$ and $\langle r^4, r^2 s\rangle$, and conjugation by $r \in D_{24} \setminus D_{12}$ sends $s \mapsto r^2 s$, swapping them.)
3. **Unstated step in the conclusion (`L137`):** Knowing that $\tau \in N_{\mathrm{PGL}(2, 11)}(K_0) \setminus D_{12}$ swaps the two $A_5$-classes and swaps $S_3^{(1)} \leftrightarrow S_3^{(2)}$ immediately implies that for any fixed $A_5^{(1)}$ containing $K_0$, its $\tau$-conjugate $A_5^{(2)} := \tau A_5^{(1)} \tau^{-1}$ lies in the opposite class, contains $K_0$, and intersects $D_{12}$ in the opposite $S_3$-subgroup. Claiming the equality for an *arbitrary* pair $(A_5^{(1)}, A_5^{(2)})$ from opposite classes (when each class contains $2$ copies of $A_5$ over $K_0$) omits the justification that both copies in the same class meet $D_{12}$ in the same $S_3$ (true because $N_{D_{12}}(A_5^{(1)}) = S_3^{(1)} \trianglelefteq D_{12}$, so the $D_{12}$-conjugate of $A_5^{(1)}$ preserves $S_3^{(1)}$).

**Required fix:** Replace L136–137 by stating accurately that $N_{\mathrm{PGL}(2, 11)}(K_0) \cong D_{24}$ (where $\mathrm{PGL}(2, 11) \cong \mathrm{Aut}(A)$) normalizes $D_{12} = N_A(K_0)$ as an index-$2$ subgroup, and any $\tau \in N_{\mathrm{PGL}(2, 11)}(K_0) \setminus D_{12}$ swaps the two $S_3$-subgroups $S_3^{(1)}, S_3^{(2)}$ of $D_{12}$ (which intersect in $K_0$); fixing any $A_5^{(1)}$ containing $K_0$ with $D_{12} \cap A_5^{(1)} = S_3^{(1)}$ and setting $A_5^{(2)} := \tau A_5^{(1)} \tau^{-1}$ (which is an $A_5$-maximal containing $K_0$ with $D_{12} \cap A_5^{(2)} = S_3^{(2)}$) immediately yields $K_0 \subseteq \overline{\{1_A, g_3\}}^A \subseteq D_{12} \cap A_5^{(1)} \cap A_5^{(2)} = S_3^{(1)} \cap S_3^{(2)} = K_0$. (Optionally also note that both $A_5$'s in each class share the same $S_3$ since $S_3^{(i)} \trianglelefteq D_{12}$.)

---

### Blocking Defect 2 — Literally false Hall's-theorem statement in Section 5 (`PROOF.md`, line 165)

**Quoted text (`PROOF.md`, L165):**
> *"By Hall's theorem, in any finite solvable group possessing an odd-order maximal subgroup (which is necessarily a Hall $2'$-subgroup), every odd-order subgroup lies in a conjugate of that odd maximal subgroup."*

**Defect:** This statement is **false as written** when $|G|$ is odd.
- **Explicit counterexample:** Let $G = \mathbb{Z}_3 \times \mathbb{Z}_3$ (a finite solvable group of order $9$). The subgroup $M = \langle (1, 0) \rangle \cong \mathbb{Z}_3$ is an odd-order maximal subgroup of $G$, yet:
  1. $M$ is **not** a Hall $2'$-subgroup of $G$ (its index $[G : M] = 3$ is not coprime to $|M| = 3$; the unique Hall $2'$-subgroup is $G$ itself), and
  2. The odd-order subgroup $\langle (0, 1) \rangle$ does **not** lie in any conjugate of $M$.

**Why it holds for even-order groups:** In a finite solvable group $G$ **of even order**, every maximal subgroup $M$ has prime-power index $[G : M] = q^a$; since $|M|$ is odd and $2 \mid |G|$, we must have $q = 2$, so $[G : M] = 2^a$ and $M$ is indeed a Hall $2'$-subgroup. Hall's theorem then places every odd-order ($2'$-) subgroup in a conjugate of $M$.

**Required fix:** Insert *"of even order"* (and briefly note the prime-power index step): *"in any finite solvable group **of even order** possessing an odd-order maximal subgroup (which has prime-power index, hence $2$-power index, and is therefore a Hall $2'$-subgroup), every odd-order subgroup lies in a conjugate of that odd maximal subgroup."* (Also note independently verified: among all even-order non-solvable groups, $\mathrm{PSL}(2, 11)$ of order $660$ truly is the smallest having both an odd-order maximal subgroup and an odd-order subgroup lying in no odd-order maximal subgroup, since every non-solvable group of order $< 660$ has composition factor in $\{A_5, \mathrm{PSL}(2, 7), A_6, \mathrm{PSL}(2, 8)\}$ and none satisfies both conditions.)

---

## 3. Non-Blocking / Hygiene Findings (Recommended to Fix Together)

1. **VoR unread disclosure in `PROOF.md` (`L5`):** `TARGET.md` (L35) discloses that the paywalled *Int. J. Game Theory* **47**(2):509–542 (2018) VoR (`doi:10.1007/s00182-017-0602-x`) was not directly read, but `PROOF.md` (L5) cites the published *IJGT* VoR alongside `arXiv:1407.0784v2` without repeating the VoR-unread disclosure. Add a concise parenthetical in `PROOF.md` L5 stating that all verbatim quotations and definitions were verified against `arXiv:1407.0784v2` (`groupGen.tex`, updated `2017-10-01`) and that the paywalled *IJGT* VoR was not directly inspected.
2. **Stale pre-resolution triage text in `TARGET.md` (`L42–44`):** `TARGET.md` still ends with pre-resolution triage notes (*"Recommended next angle: run GAP/C++ or Python subgroup-lattice search..."*) despite listing `PROOF.md` + `verify.py` as candidate deliverables on L40. Update or trim L42–44 to reflect the candidate resolution.
3. **Clarification on `verify_family_z5_cube` (`PROOF.md` L182, `verify.py` L524–590):** `PROOF.md` L182 lists *"(vii) the next infinite-family instance $\mathrm{PSL}(2, 11) \times \mathbb{Z}_5^3$"*. Note that `verify_family_z5_cube` checks the exact Lemma 1 subspace-dimension quotient (valid uniformly for $\mathrm{PSL}(2, 11) \times \mathbb{Z}_p^3$ for every odd prime $p$, including $p = 5$) rather than enumerating all $82{,}500$ elements directly. Clarifying *"via the exact Lemma 1 dimension quotient"* in `PROOF.md` L182 avoids any impression that $82{,}500$-bit masks were built.

---

## 4. Detailed Verification Receipts

### 4.1 Primary-Source Fidelity (`groupGen.tex`)
Checked all 2,184 lines of `tools/.arxiv_cache/eprint/1407.0784/groupGen.tex`:
- **Question 1 (`groupGen.tex`, `\section{Further questions}`, L2140–2142):** Matches `PROOF.md` L8–9 and `TARGET.md` L17–18 verbatim.
- **Definitions (`groupGen.tex`, Sections 2–3, L265–269, L436–460, L517–521, L686–796):** Proposition 2.2 (`prop:GeneratingSubset`), $\mathcal{I}$, $X_I$, $\mathrm{opt}(X_I)$, structure digraph edge orientation $(X_I, X_J)$ for $X_J \in \mathrm{opt}(X_I)$, $\mathrm{type}$, $\mathrm{otype}$, $\mathrm{Otype}$, bottom-up `mex` recurrence, type equivalence, simplified structure digraph (identify type-equivalent classes, remove resulting loops), and the 4-type set $T = \{t_1=(0,0,1), t_2=(1,0,1), t_3=(1,1,0), t_4=(1,3,2)\}$ with its 8-row odd/$t_1$ table all match `PROOF.md` Section 2 verbatim.
- **Section 5 (`groupGen.tex`, `\section{Algorithms}`, L1016–1095):** Confirms the $100{,}000$ smallest groups / order $\le 511$ computation and the edge criterion $I \subseteq J$ and $J \setminus \bigcup\{K \in \mathcal{I} \mid I \subseteq K \text{ and } J \not\subseteq K\} \neq \emptyset$ cross-checked by `verify.py` L512–516.
- **DOI/venue check:** Web search confirms `doi:10.1007/s00182-017-0602-x` (*International Journal of Game Theory* **47**(2):509–542, 2018, Ernst & Sieben).

### 4.2 Line-by-Line Audit of Mathematical Proofs (`PROOF.md`)
- **Lemma 1 (`L48–62`):** **PASS.** Commutator proof works for all finite perfect $A$ and finite abelian $B$ with no coprimality assumption (covers $p \in \{3, 5, 11\}$ dividing $|\mathrm{PSL}(2, 11)| = 660$). Characterization of $\mathcal{I}(A \times \mathbb{Z}_p^r)$ and closure formula $\overline{I \cup \{(a, b)\}}^G = \overline{I_A \cup \{a\}}^A \times \langle H, b \rangle$ are exact, including the generating case $(A, B)$.
- **Lemma 2 (`L66–79`):** **PASS.** All four parts verified for arbitrary even-order $G$ and odd-order $I \in \mathcal{I}(G)$, including terminal/maximal base cases in the reverse inductions.
- **Lemma 3 (`L82–95`):** **PASS.** All four parts verified for every odd prime $p$ and $r \ge 3$ (note $I_A \in \mathcal{I}(A)$ odd excludes $I_A = A$ since $|A|$ is even).
- **Theorem 1 (`L99–119`):** **PASS.** All five classes $U, V, W, Z, W'$ lie in $\mathcal{I}(G)$ for all $r \ge 3$ ($r - 3 \ge 0$), all four option edges follow from Lemma 1(2), all four $(\mathrm{type}_G, \mathrm{Otype}_G)$ evaluations are airtight, and $v_3, v_4, v_5$ are pairwise distinct so all four edges survive loop removal and form both $v_3 \to v_4 \to v_3$ and $v_3 \to v_4 \to v_5 \to v_3$.
- **Theorem 2 (`L122–141`):** **FAIL on L136–137** (see Blocking Defect 1 above); parts 1–3 and the conclusion of part 4 are verified correct.
- **Section 5 (`L144–166`):** **FAIL on L165** (see Blocking Defect 2 above); the 6-vertex table, counts, edge sets, $\mathrm{nim}(\mathrm{DNG}(G)) = 0$, and witness chains (`L144–163`) are verified exact.

### 4.3 Verifier Execution & Independent From-Scratch Confirmation
- **Exact command run on `verify.py`:**
  ```bash
  .venv/bin/python -B -W error -u targets/ernst-1407.0784-q1-simp-cycle/verify.py
  ```
  **Exit code:** `0`.
  **Verbatim stdout:**
  ```text
  PASS: DNG(PSL(2,11) x Z_3^3) (|G|=17820, |M|=102, |I|=15483, |E|=495023) has 6-vertex simplified structure digraph containing directed 2-cycle v3<->v4 and directed 3-cycle v3->v4->v5->v3 (zero-float, AST-clean).
  ```
- **Code audit of `verify.py`:** Strict AST zero-float / zero-`/` guard (`//` integer floor division used only for base-3 encoding of `0..26`), zero `eval`/`exec`, complete conjugacy-class BFS for all $620$ subgroups / $89$ maximals of $\mathrm{PSL}(2, 11)$, exhaustive $28$-subgroup / $13$-maximal check for $\mathbb{Z}_3^3$, exact $17{,}820$-bit literal intersection-subgroup and structure-digraph computation, exact cross-check of all 4 witness edges against both direct maximal intersection and Ernst–Sieben's Section 5 Proposition.
- **Independent from-scratch audit script** (written in scratch outside the repo):
  - Independently constructed $\mathrm{PGL}(2, 11) = \mathrm{GL}(2, 11)/\mathbb{F}_{11}^\times$ (order $1{,}320$) and $\mathrm{PSL}(2, 11)$ (order $660$) via $2 \times 2$ matrices over $\mathbb{F}_{11}$ (no Möbius permutations).
  - Verified simplicity of $\mathrm{PSL}(2, 11)$ from conjugacy-class sizes `[1, 55, 60, 60, 110, 110, 132, 132]`.
  - Verified the $89$ maximal subgroups fall into $4$ conjugacy classes `(order, size) = [(12, 55), (55, 12), (60, 11), (60, 11)]`, $|N_A(K_0)| = 12$ ($D_{12}$), $|N_{\mathrm{PGL}(2, 11)}(K_0)| = 24$ with exact $D_{24}$ order distribution `{1: 1, 2: 13, 3: 2, 4: 2, 6: 2, 12: 4}`, $|N_{\mathrm{PGL}(2, 11)}(D_{12})| = 24$ (index $55$), both Class-1 $A_5$'s meet $D_{12}$ in $S_3^{(1)}$, both Class-2 $A_5$'s meet $D_{12}$ in $S_3^{(2)}$, and every element of $N_{\mathrm{PGL}(2, 11)}(K_0) \setminus D_{12}$ normalizes $D_{12}$, swaps $S_3^{(1)} \leftrightarrow S_3^{(2)}$, and swaps the two $A_5$-classes.
  - Independently recomputed all $15{,}483$ intersection subgroups and $495{,}023$ edges of $\mathrm{DNG}(\mathrm{PSL}(2, 11) \times \mathbb{Z}_3^3)$ using **pure Sprague–Grundy `mex` induction** without invoking Ernst–Sieben's 4-type lookup table, reproducing identically:
    - $v_1 = (t_1, \{t_1\})$: count $11{,}731$, out $\emptyset$
    - $v_2 = (t_3, \{t_3\})$: count $12$, out $\emptyset$
    - $v_3 = (t_2, \{t_1, t_2\})$: count $1{,}619$, out $\{v_1, v_4\}$
    - $v_4 = (t_2, \{t_1, t_2, t_4\})$: count $1{,}027$, out $\{v_1, v_3, v_5, v_6\}$
    - $v_5 = (t_4, \{t_1, t_2, t_3, t_4\})$: count $14$, out $\{v_1, v_2, v_3, v_6\}$
    - $v_6 = (t_4, \{t_1, t_3, t_4\})$: count $1{,}080$, out $\{v_1, v_2\}$
    - $\mathrm{nim}(\mathrm{DNG}(G)) = 0$.
  - Independently checked rank threshold for $\mathrm{PSL}(2, 11) \times \mathbb{Z}_p^r$ (odd $p$): $r \in \{0, 1, 2\}$ are acyclic DAGs ($\mathrm{nim} = 3, 3, 0$), while $r \in \{3, 4, 5\}$ all yield the $6$-vertex cyclic simplified structure digraph with both $2$- and $3$-cycles ($\mathrm{nim} = 0$).

### 4.4 Hygiene Check
- `PROOF.md` and `verify.py`: zero `file://` links, zero swarm worker names, zero `notes/` references.
- `TARGET.md`: contains standard metadata (`owner`, `notes/` link) plus the stale triage block noted in Section 3.
