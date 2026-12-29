# Blind Adversarial Audit — `atkey-lmcs2011-sep-logic-linear-resource`

- **Target:** `targets/atkey-lmcs2011-sep-logic-linear-resource/`
- **Primary Source:** Robert Atkey, *Amortised Resource Analysis with Separation Logic*, *Logical Methods in Computer Science* **7**(2:17), 2011, pp. 1–33 (`doi:10.2168/LMCS-7(2:17)2011`, `lmcs:685`, `arXiv:1104.1998v2`; submitted 2010-06-15, published 2011-06-21; VoR PDF `389,878` B, `33` pp., `CC BY-ND 2.0`), §7 p. 31.
- **Auditor:** `n2-audit-9` (blind adversarial pass, `gemini-4-neon-2-high`)
- **Audit Date (UTC):** `2026-12-29`
- **Verdict:** **`PASS`** *(0 blocking defects; 9 minor non-blocking nits)*
- **Result Label:** `written proof, internally audited` *(not yet externally peer-reviewed and not formalized in Lean 4)*

> **Blindness & Integrity Statement:** `notes/` was **not** read. `TARGET.md`, `PROOF.md`, and `verify.py` were **not** modified. No repository index, status, or result files (`RESULTS.md`, `INDEX.md`, `STATUS.md`) were edited, and nothing was committed or pushed.

---

## Executive Summary

The proofs of **Lemma 1**, **Lemma 2**, **Theorem 1** (disproof via exponential and arbitrary iterated-exponential tower formulas $\Psi_k$), and **Theorem 2** (exact linear bound for the $\mathbin{-\!\!*}$-free fragment) are **mathematically sound and self-contained**, and match the exact semantics of Atkey's deep assertion logic (§3.1, §4.1 Figure 7, §4.2 of `lmcs685.pdf`).

- Every connective used in $\Psi_k$ ($\top, =, \neq, \land, \lor, \to, \mathsf{emp}, *, \mathbin{-\!\!*}, \forall, \exists, [t_1 \stackrel{f}{\mapsto} t_2]$, constant `null`, and constant-credit $\mathsf{lseg}(c, x, y)$ with $c \in \{0, 1\}$) is explicitly present in Atkey's §4.1 grammar and Figure 7 semantics (p. 21).
- $\Psi_k$ uses the magic wand $\mathbin{-\!\!*}$ to universally quantify over fresh disjoint heaps encoding $k$ iterated powersets of the input list $H$, billing $1$ credit per node of the top list via $\mathsf{lseg}(1, u_k, \mathit{null})$. For every pure $n$-node list $H_n$ ending at `null` ($|\mathrm{dom}(H_n)| = 2n$), $(H_n, r) \models \Psi_k \iff r \ge \mathrm{tower}_k(n)$. In particular, $\Psi_1$ forces $r \ge 2^{|\mathrm{dom}(H)|/2}$, refuting Atkey's §7 linear-expressiveness conjecture on the upper-bound / implicit-computational-complexity reading.
- Theorem 2 proves the matching positive dichotomy: omitting $\mathbin{-\!\!*}$ restores strict linearity across all four linear inductive predicates of §4.2 ($\mathsf{lseg}, \mathsf{lseg}^{\neq 0}, \mathsf{dlseg}, \mathsf{tree}$), with computable $C(\phi), D(\phi)$ such that truth stabilizes for all $r \ge C(\phi)|\mathrm{dom}(H)| + D(\phi)$.
- Zero blocking defects were found. Nine minor non-blocking editorial/citation nits are recorded below (most notably `PROOF.md` L32 writing `§4.1 Fig. 1` instead of `§4.1 Fig. 7`, and L17 omitting `\exists p.` in an inline entailment).

---

## SHA-256 Hashes

| File | Lines / Bytes | SHA-256 |
|---|---:|---|
| `targets/atkey-lmcs2011-sep-logic-linear-resource/TARGET.md` | 76 L / 7,798 B | `f2b6c6c84f2049ec6eec8698685d51ac84e1467d331d73335a45e24854b1ad83` |
| `targets/atkey-lmcs2011-sep-logic-linear-resource/PROOF.md` | 150 L / 21,673 B | `52ace92b29d61235954672afd04a41325e3b0b39a436cc088fb80399d4609bc4` |
| `targets/atkey-lmcs2011-sep-logic-linear-resource/verify.py` | 511 L / 16,764 B | `0c9f80661daa07e4bfc76e4c3a95535cd505fdac1c83f53d2ae504809606c099` |
| `lmcs685.pdf` (`https://lmcs.episciences.org/685/pdf`) | 33 pp. / 389,878 B | `52041ab9c781f8356429b2298508dc4d8ea1832660ab5024c5da38377bceda65` |
| `clean_check_atkey11.py` (scratch dir, outside repo) | — | `0a69dabe08a494475e06f9f5cf38429550352b54cb1bb7976e750529f73495e4` |

- `lmcs685.pdf` matches the SHA-256, byte count (`389,878` B), and page count (`33` pp.) in `TARGET.md` L12/L23 exactly.
- `lmcs685.pdf` p. 1 confirms `Vol. 7 (2:17) 2011, pp. 1–33`, submitted `Jun. 15, 2010`, published `Jun. 21, 2011`; p. 33 confirms `CC BY-ND 2.0`. Episciences landing page (`https://lmcs.episciences.org/685`) confirms `1104.1998`, `arxiv.org/licenses/nonexclusive-distrib/1.0`, and `0` errata.

---

## Verbatim Source Fidelity & Novelty Check

- **§7, p. 31 conjecture (`TARGET.md` L29, `PROOF.md` L7):** Verified **word-for-word** against `lmcs685.pdf` p. 31.
- **Definitions verified against `lmcs685.pdf`:**
  - **§3.1 (pp. 9–10):** Infinite $\mathbb{A}$, heaps $H : (\mathbb{A} \times \mathbb{F}) \rightharpoonup_{\mathrm{fin}} \mathbb{V}$ with $\mathbb{V} = \mathbb{A}_\bot + \mathbb{Z}$, ordered monoid $(\mathcal{R}, \sqsubseteq, \cdot, e)$ (examples $(\mathbb{N}, \le, +, 0)$ and $(\mathbb{Q}^{\ge 0}, \le, +, 0)$), ternary relation $R((H_1, r_1), (H_2, r_2), (H_3, r_3)) \iff H_1 \# H_2 \land H_1 \uplus H_2 = H_3 \land r_1 \cdot r_2 \sqsubseteq r_3$, and $(H_1, r_1) \sqsubseteq (H_2, r_2) \iff H_1 = H_2 \land r_1 \sqsubseteq r_2$. Matches `PROOF.md` L28–31 verbatim.
  - **§4.1 & Figure 7 (pp. 20–21):** Terms include at least logical variables and `null`; constructors $\top, t_1 \bowtie t_2$ ($\bowtie \in \{=, \neq\}$), $\land, \lor, \to, \mathsf{emp}, *, \mathbin{-\!\!*}, \forall x, \exists x, [t_1 \stackrel{f}{\mapsto} t_2], R^r$; exact Kripke/BI semantics matching `PROOF.md`.
  - **§4.2 (pp. 21–22):** `lseg(r, x, y)`, `lseg^{\neq 0}(r, x, y)` (using `d \neq 0 \to R^r`), `dlseg(r, p, x, y)`, `tree(r, x)`, plus polynomial `lseg(\vec{p}, x, z)` (not used in Theorem 1). Matches.
  - **§5.1 (pp. 23–24):** Confirms the separate *restricted assertion logic* for automated proof search (basic assertions $S ::= \bigvee_i \exists \vec{x}.\, \Pi_i \mid \Sigma_i \mid \Theta_i$ without $\mathbin{-\!\!*}, \to, \forall$, plus positive-only goal formulae $G$), and confirms resource variables cannot be quantified inside formulae. Atkey's §7 conjecture explicitly names the §4.1 *deep assertion logic* extended with `lseg`.
- **Novelty spot check:** Targeted web searches for `"Amortised Resource Analysis with Separation Logic"` combined with `"expressiveness"`, `"magic wand"`, `"exponential"`, `"tower"`, and `"linear in the size of the heap"` found no prior resolution of Atkey's §7 conjecture. *(Full citation-graph API sweep was not re-executed; see Scope & Non-Claims.)*

---

## Blocking Defects

**None (`0`).**

---

## Minor Non-Blocking Nits

- **M1 (Figure number typo, `PROOF.md` L32):** Cites `§4.1 Fig. 1` for the assertion syntax and semantics; in `lmcs685.pdf`, Figure 1 (p. 6) is the merge-sort Java code `mergeInner`, while the assertion semantics is **Figure 7** (p. 21). The section citation `§4.1` and all semantic clauses are exact.
- **M2 (Unbound `p` in inline entailment, `PROOF.md` L17):** Writes $\Psi_1 \models \mathsf{lseg}(0, p, \mathit{null}) * R^{2^{|\mathrm{dom}(H)|/2}}$ instead of $\Psi_1 \models \exists p.\, \mathsf{lseg}(0, p, \mathit{null}) * R^{2^{|\mathrm{dom}(H)|/2}}$ (since $\Psi_1$ is closed). Theorem 1 (L14–16) and the Claim (L78) are stated without free `p`.
- **M3 (Opaque `.tex` source line references, `PROOF.md` L11, L148):** Cites `amortised.tex L1685–1740` and `§5.1, L1892–1949` instead of VoR PDF page numbers (`pp. 20–21` and `pp. 23–24`).
- **M4 (`lseg^{\neq 0}` heap consumption, `PROOF.md` L121):** States *"each unfolding step consumes $2$ distinct heap entries"*. In `lmcs685.pdf` p. 21, `lseg^{\neq 0}` uses `(d \neq 0 \to R^r)` without `emp`, so when `d = 0` that conjunct holds on *any* subheap with `0` resource; hence each unfolding step consumes **at least** $2$ distinct heap entries (leaving $m \le |H|/2 \le |H|$ and total resource $\le c |H|$ completely valid).
- **M5 (Monoid codomain for $C, D$, `PROOF.md` L106, L147; `TARGET.md` L74):** When instantiated over $(\mathbb{Q}^{\ge 0}, \le, +, 0)$ or $(\mathbb{R}^{\ge 0}, \le, +, 0)$ with credits $c$ in that monoid, $C(\phi), D(\phi)$ lie in $\mathbb{Q}^{\ge 0}$ or $\mathbb{R}^{\ge 0}$ rather than $\mathbb{N}$; the proof works identically.
- **M6 (Minor notation/phrasing nits in `PROOF.md`):**
  - L11 / `TARGET.md` L40: *"zero $R_c$ atoms"* means zero *explicit* $R^c$ atoms outside $\mathsf{lseg}(1, u_k, \mathit{null})$ (which unfolds via $R^1$). Also `lmcs685.pdf` writes superscript $R^r$, while `PROOF.md` uses subscript $R_c$ (except L17).
  - L15: inline backtick `` `|\mathrm{dom}(H)| = 2n` `` instead of `$|\mathrm{dom}(H)| = 2n$`.
  - L55 (Lemma 2): should note $v \notin \mathbb{A}$ (not only $\mathit{null} \notin \mathbb{A}$) rules out integer values $v \in \mathbb{Z}$ from satisfying $[v.\mathsf{data} \mapsto d]$.
  - L91: `U_0 \cup \{\mathit{null}\}` is slightly redundant since $\mathit{null} \notin \mathbb{A}$.
  - L92: setting `data = 0` on $H_{u_i}$ mixes `int` and `ref` values in `data` (valid in Atkey's untyped §3.1 heap); setting `data = null` makes $\Psi_k$'s witness heap even homogeneously `ref`-typed (`<data: ref, next: ref>`).
  - L96: *"addresses in $\mathrm{dom}(K) \setminus \bigcup_{j=0}^k U_j$"* is shorthand for $\{a \in \mathbb{A} : (a, \mathsf{data}) \in \mathrm{dom}(K)\} \setminus \bigcup_{j=0}^k U_j$.
  - L100: typed `data : Z` remark for $\Psi_1$ is valid (on arbitrary lists it forces $r \ge 2^{|\{\text{distinct data}\}|}$, equal to $2^n$ on distinct-data lists).
- **M7 (`verify.py` minor details):**
  - L84–101 `lseg_exact_match` returns an empty match when `start == end`, which would miss non-empty cycles `a -> ... -> a` for `start == end != NULL`; harmless here because `eval_wf` only passes `end = "null"` and `eval_in_list` (L140) separates `a.data` from `sub1`.
  - L380–385 (`imp`) truncates $\forall r' \ge r$ at `r_max = b + 4` and quantifies `forall`/`exists` over finite `dom` (consistent with L359 comment, and exact for $r'$ once `r_max >= B_phi(|H|)` by Theorem 2).
  - L412–413 (`sep`) checks `r1 + r2 == r` rather than `r1 + r2 <= r` (equivalent by upward monotonicity).
- **M8 (`TARGET.md` hygiene):** `TARGET.md` does not embed SHA-256 hashes of `PROOF.md`/`verify.py` (recorded in the table above), and L51/L73 retain pre-audit wording (`pending independent review and Gate 2 novelty check`).
- **M9 (`PROOF.md` L82):** Collapses `R (H, r) (H', r') (K, r_0)` and `(K, r_0) \sqsubseteq (K, r'')` into a single quantifier `r'' >= r + r'`, exact by transitivity of $\le$.

---

## Line-by-Line Mathematical Audit

- **Lemma 1 (Resource independence, L41–46):** Sound structural induction; `R_0` holds for all $r \ge 0$, `lseg(0, -, -)` requires $0$ resource by unfolding induction, `*` splits as $0 + 0 \le r$, and $\to$ ranges over $r' \ge r$ on all of which truth values agree.
- **Lemma 2 (Unique null-terminated list-segment decomposition, L48–55):** Sound. Since $\mathrm{dom}(H) \subseteq \mathbb{A} \times \mathbb{F}$ and $\mathit{null} \notin \mathbb{A}$, neither `null` nor integers in $\mathbb{Z}$ can unfold the inductive branch; disjointness rules out cycles before `null`, so $V_H(v) = (v_1, \dots, v_m)$ is unique and $r_0 \ge c \cdot m$.
- **`InL`, `AllDisj_k`, `Mem_k`, `Pow_k`, `Psi_k` (L59–74):**
  - `InL(v, a)`: separating conjunction with `a.data |-> d * a.next |-> w` prevents `lseg(0, v, a)` from taking a non-empty cycle when `v = a`, and prevents overlap with `lseg(0, w, null)`. Thus on `(K, r) |= lseg(0, v, null) * top`, `InL(v, a) <=> a in V_K(v)`.
  - `Mem_k(z, x)` excludes all $V_K(u_0), \dots, V_K(u_k)$ via $\bigwedge_{j=0}^k \neg \mathrm{InL}(u_j, e)$, and all subformulas of `Pow_k` are resource-independent by Lemma 1.
  - ($\Leftarrow$, L82–89): `Emp_{k,i}` + `Ins_{k,i}` + `Ext_{k,i}` force a bijection $V_K(u_i) \xrightarrow{\sim} \mathcal{P}(V_K(u_{i-1}))$ (including $n = 0$: $|\mathcal{P}(\emptyset)| = 1 = 2^0$), giving $|V_K(u_k)| = \mathrm{tower}_k(n) \le r''$. Since $k \ge 1$, $K_0 \# K_k$, so splitting $K = K_0 \uplus K_k \uplus (K \setminus (K_0 \uplus K_k))$ and $r'' = 0 + \mathrm{tower}_k(n) + (r'' - \mathrm{tower}_k(n))$ witnesses the consequent.
  - ($\Rightarrow$, L91–98): Infinitude of $\mathbb{A}$ supplies fresh pairwise disjoint $U_1, \dots, U_k$ (all non-empty since $\mathrm{tower}_i(n) \ge 1$) and edge nodes $e_{i, z, x}$. Disjointness of $U_1, \dots, U_k$ and exclusion of $\bigcup_{j=0}^k U_j$ prevent cross-level interference in `Mem_k(z, x)`, so $(K, 0) \models \mathrm{Mem}_k(z, x) \iff x \in T_i(z)$. Instantiating $\mathbin{-\!\!*}$ at $(H', 0)$ and $(K, r)$ and $\to$ at $(K, r)$ forces $r \ge \mathrm{tower}_k(n)$ by Lemma 2. **Sound.**
- **Theorem 2 ($\mathbin{-\!\!*}$-free linear bound, L104–130):**
  - Upward monotonicity (persistence) holds for all connectives and inductive predicates (for $\mathbin{-\!\!*}$, $r + r_1 \le r' + r_1 \le r_2$; for $\to$, transitivity of $\sqsubseteq$).
  - Constancy above $B_\phi(|H|) = C(\phi)|H| + D(\phi)$: checked all cases, including all 4 inductive predicates (`lseg`, `lseg^{\neq 0}` with M4, `dlseg`, `tree`), $\to$ (via persistence to $\max(r', r)$ then IH on $\phi_2$), $*$ (via $r_i' = \min(r_i, B_{\phi_i}(|H_i|))$ and subadditivity of $\max(C_1, C_2)$), and quantifiers ($B_\phi$ independent of $\eta$). **Sound.**

---

## Verbatim Verification Output

### 1. Target `verify.py`

Command:
```sh
.venv/bin/python -B -W error -u /Users/kolin/Documents/open-math/targets/atkey-lmcs2011-sep-logic-linear-resource/verify.py
```

Exit code: `0` (zero warnings)

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=4257
PSI1_EXP_OK thresholds=[(0, 0, 1), (1, 2, 2), (2, 4, 4), (3, 6, 8)] bad_and_junk_cases=6
PSI2_TOWER_OK thresholds=[(0, 0, 2), (1, 2, 4)]
WAND_FREE_LINEAR_OK eval_checks=201
ALL_CHECKS_PASSED
```

### 2. Independent Clean-Room Sanity Check (`clean_check_atkey11.py`)

Written from scratch without reusing code from `verify.py`, covering:
- Cycle-aware exact `lseg`, heap-absorbing `lseg^{\neq 0}` (confirming `d = 0` absorbs arbitrary junk at `0` resource), `dlseg`, and `tree`.
- Exhaustive enumeration of all bipartite graphs on $U_1 \times U_0$ for $n \in \{0, 1\}$ and $|U_1| \in \{0, 1, 2, 3\}$ confirming `Pow_1` accepts strictly the $1$ bijection (for $n = 0, m = 1$) and $2$ bijections (for $n = 1, m = 2$), and $0$ otherwise.
- Homogeneously `ref`-typed (`data = null`) witness constructions for $\Psi_1$ ($n = 0..4$) and $\Psi_2$ ($n = 0, 1$), plus rejection of integer roots and 4 non-list heap shapes (cycle, missing `next`, two lists, dangling pointer).
- Full $\mathbin{-\!\!*}$-free AST evaluator using $r_1 + r_2 \le r$ across all 4 inductive predicates (`lseg`, `lseg^{\neq 0}`, `dlseg`, `tree`) and nested `->`/`*` (`66` checks).
- Exhaustive direct magic-wand check of $\Psi_1$ at $n = 0$ over all 2-field heaps on $\mathbb{A} = \{a_0\}$, confirming $(H_0, 0) \not\models \Psi_1$ and $(H_0, 1), (H_0, 2) \models \Psi_1$.

Command:
```sh
.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/44a705d0-93c0-4a11-bdff-27f7779c0849/scratch/atkey11/clean_check_atkey11.py
```

Exit code: `0`

Verbatim stdout:
```text
LSEG_SEM_OK
POW_EXHAUSTIVE_OK
REF_TYPED_AND_BAD_OK
THM2_ALL_PREDS_OK checks=66
DIRECT_WAND_N0_OK
ATKEY_CLEAN_ROOM_ALL_OK
```

---

## Scope and Non-Claims

- This audit checks mathematical soundness, source fidelity, and verification accuracy; it is **not** external peer review and does **not** include a Lean 4 formalization.
- Theorems 1 and 2 apply to Atkey's §4.1 deep assertion logic under the §3.1 semantics over $(\mathbb{N}, \le, +, 0)$ (and, with $C, D$ in the corresponding monoid, $(\mathbb{Q}^{\ge 0}, \le, +, 0)$ and $(\mathbb{R}^{\ge 0}, \le, +, 0)$). They refute the §7 conjecture under the upper-bound / ICC reading; the separate §5.1 restricted assertion logic's basic assertions $S$ fall inside the $\mathbin{-\!\!*}$-free fragment of Theorem 2 and are therefore strictly linear.
- Neither Theorem 1 nor Theorem 2 claims anything about the positive-only goal-formula fragment $G$ of §5.1 (which admits restricted positive $\mathbin{-\!\!*}$), about arbitrary non-linearly-ordered resource monoids, or about the polynomial-potential `lseg(\vec{p}, x, z)` predicate.
- Novelty verification in this audit consisted of targeted web searches; it did not re-query Crossref/OpenCitations/Semantic Scholar APIs or inspect `notes/`.
