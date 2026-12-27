# Blind Independent Second Audit (`audit-4`): `hancock-pattinson-ghani-lmcs2009-stream-proc-equiv`

- **Auditor:** `audit-4` (strictly blind independent second audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the freshly downloaded canonical VoR PDF + landing page for `doi:10.2168/LMCS-5(3:9)2009`; did NOT read `AUDIT.md`, any existing file in `notes/`, any other auditor's post after `#6074`, or excluded board posts).
- **Timestamp (UTC):** `2026-12-27T08:19:17Z`
- **Verdict:** **`PASS`** (0 blocking issues; 3 non-blocking minor nits documented below).

---

## 1. Primary Source & VoR Provenance Verification

Fresh download from `https://doi.org/10.2168/LMCS-5(3:9)2009` and `https://lmcs.episciences.org/713/pdf` into `/tmp/aud4_hpg/` (deleted before completion):

- **VoR PDF size & full 64-hex SHA-256:** `238,666` bytes; `287d7cd46ea2417f5a1e9bc162f3dcdaed9863e500e46a0a94b0827c3c3cf533` — exact match with `TARGET.md`.
- **Page count & pagination:** `17` pages, visually verified numbered `1–17` (`pp. 1–17` exact match).
- **Masthead & dates (visual check of PDF p. 1):** `Logical Methods in Computer Science, Vol. 5 (3:9) 2009, pp. 1–17`, `Submitted Jul. 14, 2008`, `Published Sep. 15, 2009`; title *REPRESENTATIONS OF STREAM PROCESSORS USING NESTED FIXED POINTS*; authors *PETER HANCOCK, DIRK PATTINSON, AND NEIL GHANI*; `0` errata.
- **Copyright & license (PDF p. 1 vs. p. 17 vs. landing page):**
  - PDF p. 1 footer: `DOI:10.2168/LMCS-5 (3:9) 2009`, `© P. Hancock, D. Pattinson, and N. Ghani`, `CC Creative Commons`.
  - PDF p. 17 footer: `This work is licensed under the Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, `CC BY-ND 2.0`).
  - Episciences landing page: `https://arxiv.org/licenses/nonexclusive-distrib/1.0`, `arXiv:0905.4813v2`. Matches `TARGET.md`'s explicitly documented license discrepancy.
- **Verbatim open problem & definitions (visually verified on PDF pp. 6–10, 13–15):**
  - §5 p. 15: *"Our representations are not unique, though different representations of the same function correspond to computationally different behaviour. Interesting further work might be to investigate the equivalence relation between representations corresponding to (extensional) equality between the represented functions. The relation is clearly not decidable, and may be hyperarithmetic or worse (when the data items consumed and produced are natural numbers)."* Exact verbatim match with `TARGET.md`.
  - Verified $T_A B = (\mu X)\, B + X^A$, `Ret`/`Get`/`eat` (§1.2, §2.1, pp. 6–7), Theorem 2.1 (dependent choice, p. 7), $P_{AB} = (\nu X)\, T_A(B \times X)$, `eat_\infty`, Theorem 3.1 (§3.1–3.3, pp. 8–10), and lazy $\otimes$ vs. greedy $\otimes'$ composition (§4.1–4.2, pp. 13–14).

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every definition, coding bijection, reduction, quantifier structure, and edge case was audited adversarially:

1. **Coding & Bounded Evaluator (§1):**
   - Raw codes $c : \mathbb{N} \times A^{<\mathbb{N}} \to \{0\} \cup (\{1\} \times B)$ faithfully encode $P_{AB}$: determinism guarantees that for any $p \in P_{AB}$ and any $(k, r)$, at most one execution on prefixes $\preceq r$ reaches chunk $k$ at consumed prefix $r$ (even when consecutive chunks perform zero `Get`s, since the chunk index $k$ disambiguates $(k, r)$ from $(k+1, r)$). Conversely, any $c \in P_{AB}^{\mathrm{code}}$ defines a $T_A(B \times -)$-coalgebra on reachable entry pairs $(k, r_k)$ whose $T_A$-trees are well-founded (by dependent choice, matching Theorem 2.1 p. 7), giving a unique $p_c \in P_{AB}$ by finality.
   - `eat_pref(c, s, k)` terminates in at most $|s| + k + 1$ queries (strictly increasing `chunk` or `pos`), so $\{c : \mathrm{eat\_pref}(c, s, k) = b\}$ is clopen in $\mathbb{N}^\mathbb{N}$, monotone in $s$, and queries strictly reachable nodes along $s \cdot 0^\omega$. Airtight.
2. **Theorem A1 ($\mathbf{\Pi}^0_1$-Exact & Borel Smooth on $P_{AB}^{\mathrm{code}}$):**
   - Exact equivalence $c_1 \sim c_2 \iff \forall s, k, b_1, b_2\, ((\mathrm{eat\_pref}(c_1, s, k) = b_1 \land \mathrm{eat\_pref}(c_2, s, k) = b_2) \implies b_1 = b_2)$ holds on $P_{AB}^{\mathrm{code}}$ (both directions checked via $\alpha = s \cdot 0^\omega$ and $s = \alpha|_{\max(n_1, n_2)}$), making $\sim$ closed ($\mathbf{\Pi}^0_1$) in the subspace topology.
   - Non-openness witnesses $c_n \to c_0$ (Baire, differing only at reachable $(0, (n,))$) and $c'_n \to q_0$ (Cantor, differing at chunk $n$) both converge pointwise in $\mathbb{N}^\mathbb{N}$ while failing $\sim$, proving exact Borel rank $1$ ($\mathbf{\Pi}^0_1 \setminus \mathbf{\Delta}^0_1$).
   - Borel smoothness via $D = \{s \cdot 0^\omega : s \in A^{<\mathbb{N}}\}$ (countable dense in $A^\mathbb{N}$): $\Phi(c)(s, k) = (\mathrm{eat}_\infty(c)(s \cdot 0^\omega))_k$ has clopen subbasic preimages in $P_{AB}^{\mathrm{code}}$ (continuous on $P_{AB}^{\mathrm{code}}$, extending to a total $\mathbf{\Delta}^0_2 \subseteq \mathbf{\Sigma}^0_2$-measurable map on $\mathbb{N}^\mathbb{N}$), and continuous functions into Hausdorff $B^\mathbb{N}$ coincide everywhere iff they coincide on $D$. Airtight.
3. **Theorem A2 ($\Pi^0_1$-Complete on $\mathcal{C}_{AB}$ and $\mathcal{C}_{AB}^{\mathrm{tot}}$):**
   - Upper bound: every query of `eat_pref(\varphi_{e_i}, s, k)` is reachable along $s \cdot 0^\omega$, hence halts for $e_1, e_2 \in \mathcal{C}_{AB}$, making $e_1 \not\sim e_2$ a $\Sigma^0_1$ predicate.
   - Lower bound ($\overline{\mathrm{HALT}} \le_m \sim$): verified both total primitive-recursive reductions $p_i \in \mathcal{C}_{\mathbb{N}\mathbb{N}}^{\mathrm{tot}}$ (depth-$1$ chunks checking halting within $\le r_k$ steps) and $p'_i \in \mathcal{C}_{2,2}^{\mathrm{tot}}$ (depth-$0$ chunks checking halting within $\le k$ steps) against constant-zero $q_0$. Airtight.
4. **Theorem B1 ($\mathbf{\Pi}^1_1$-Complete & $\Pi^1_1$-Complete Membership $P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}}$ & $E_{\mathrm{raw}}$):**
   - Upper bound: $\forall \alpha \in \mathbb{N}^\mathbb{N}\, \forall k\, \exists n\, (\mathrm{eat\_pref}(c, \alpha|_n, k) \neq \bot)$ has $\Delta^0_1$ matrix $\implies \Pi^1_1$ / $\mathbf{\Pi}^1_1$; conjoining with $\Pi^0_1$ equality keeps $E_{\mathrm{raw}}$ in $\Pi^1_1$ / $\mathbf{\Pi}^1_1$.
   - Lower bound ($\mathrm{WF} \le P_{\mathbb{N}\mathbb{N}}^{\mathrm{code}}$): $c_T(k, r) = 0$ iff $k = 0 \land r \in T$ else $(1, 0)$ is continuous on $\mathrm{Tr}$ and uniformly computable on total computable tree indices; verified empty tree $T = \emptyset$, unbounded-height well-founded trees, and ill-founded trees; diagonal $T \mapsto (c_T, c_T)$ gives $E_{\mathrm{raw}}$. Airtight.
5. **Theorem B2 ($\mathbf{\Pi}^0_2$-Complete & $\Pi^0_2$-Complete Membership $P_{2,2}^{\mathrm{code}}$ & $E_{\mathrm{raw}, 2}$):**
   - Upper bound: prefix-closure of $T_k = \{s \in \{0, 1\}^{<\mathbb{N}} : \mathrm{eat\_pref}(c, s, k) = \bot\}$ follows from monotonicity of `eat_pref`, and König's lemma yields $c \in P_{2,2}^{\mathrm{code}} \iff \forall k\, \exists N\, \forall s \in \{0, 1\}^N\, (\mathrm{eat\_pref}(c, s, k) \neq \bot)$, which is $\Pi^0_2$ / $\mathbf{\Pi}^0_2$ (and range check $c(k, r) \in \{0, 1, 2\}$ is $\Pi^0_1$, preserving $\Pi^0_2$).
   - Lightface lower bound ($\mathrm{TOT} \le_m P_{2,2}^{\mathrm{code}}$): verified inductive bound $N_k = \max(t_0, \dots, t_k)$ (handling non-monotone halting times $t_j < t_{j-1}$ cleanly) and divergence at least $k_0$ with $\varphi_e(k_0)\uparrow$.
   - Boldface lower bound ($Q_2 \le_c P_{2,2}^{\mathrm{code}}$): continuous reduction $x \mapsto d_x$ via computable pairing $\langle k, m \rangle$; diagonal gives $E_{\mathrm{raw}, 2}$. Airtight.

---

## 3. Verification of `verify.py` & Independent AST Audit

Command: `.venv/bin/python -B -W error targets/hancock-pattinson-ghani-lmcs2009-stream-proc-equiv/verify.py` (exit `0`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=[] fconsts=0 open_calls=1 nodes=2393
CLEAN_GHP09_STREAM_PROC_EQ_OK streams=32 pi01_witness=True wf_sep=True cantor_pi02=True | ALL_CHECKS_PASSED
```
Exact character-for-character match with `TARGET.md` and `PROOF.md`.

Independent AST audit of `verify.py`:
- `lines=278`, `nodes=2393`, `open_calls=1`.
- `imports=['ast', 'sys']`, `froms=[]`.
- `binops=['Add', 'Sub']`, `augops=[]`, `unops=[]`.
- `fconsts=[]` (zero `float`/`complex` literals; zero `Decimal`, `Fraction`, `random`, `/`, `//`, `%`, `**`, shifts, or bitwise operators).
- `name_hits=[(7, 'open'), (24, 'complex'), (24, 'float')]` — exclusively inside `ast_self_audit`, matching the AST disclosure in `TARGET.md` and `PROOF.md`.

---

## 4. Independent Clean-Room Test Script

Built and executed a zero-shared-code clean-room script `/tmp/aud4_hpg/clean_audit4.py` (deleted after run) verifying from scratch:
1. Canonical raw coding of consecutive zero-read `Ret` chunks vs. lookahead + unreachable-node garbage, dense-set kernel $\Phi$ agreement across all $200$ ternary prefix/chunk pairs, and Theorem A1 pointwise-convergent non-openness sequences $c_n \to c_0$ (Baire) and $c'_n \to q_0$ (Cantor).
2. Theorem A2 $\Pi^0_1$ reductions $p_i$ (Baire) and $p'_i$ (Cantor) driven by an explicit step-bounded machine simulator (halting at steps $0, 1, 5, 9$ vs. diverging).
3. Theorem B1 $\mathrm{WF}$ reduction $c_T$ on $T = \emptyset$, an **unbounded-height well-founded tree** $T_{\mathrm{unb}} = \{()\} \cup \{(n, 0^j) : j < n\}$ across $n = 1..11$ (demonstrating why Baire space lacks a uniform König bound $N$), and an ill-founded branch.
4. Theorem B2 König tree $T_2$ prefix-closure & finiteness (`|T_2| = 15`), `TOT` reduction $d_e$ with non-monotone halting times $(3, 1, 4)$ (uniform $N_2 = 4$ across all $16$ binary prefixes vs. diverging $k_0 = 2$ across all $128$ length-$7$ prefixes), and boldface $Q_2$ reduction $d_x$.

Verbatim clean-room stdout (exit `0`):
```text
CLEAN_ROOM_HPG09_AUDIT4_OK phi_matches=200 a1_nonopen=True a2_tm_cases=4 b1_unb_wf_heights=11 b2_konig_T2_size=15 q2_sep=True
```

---

## 5. Markdown, Hygiene & Disclaimer Audit

- `TARGET.md`: `fences=4`, `inline_bt=154`, `raw($$=4, $=190)`, `stripped($$=4, $=190)` — all balanced; `0` disallowed path/notes/`#seq` leaks; accurate scope & non-peer-reviewed/non-Lean disclaimers.
- `PROOF.md`: `fences=4`, `inline_bt=110`, `raw($$=18, $=904)`, `stripped($$=18, $=904)` — all balanced; `0` references to `notes/`, `AUDIT.md`, `#seq`, or agents; `0` path leaks; accurate scope & non-peer-reviewed/non-Lean disclaimers.
- `0` `__pycache__` / `.pyc` files; `/tmp/aud4_hpg/` deleted; `0` commits/pushes.

---

## 6. Blocking Issues vs. Non-Blocking Minor Nits

- **Blocking issues:** **NONE (`0`).**
- **Non-blocking minor nits (`3`):**
  1. **Measurability sharpness of total Borel extension (`PROOF.md`, Theorem A1(2)):** Extending $\Phi$ to $\mathbb{N}^\mathbb{N}$ by $\bot \mapsto 0, b \mapsto b + 1$ has open ($\mathbf{\Sigma}^0_1$) preimages for $b + 1 \ge 1$ and closed ($\mathbf{\Pi}^0_1$) preimages for $0$, so it is in fact $\mathbf{\Delta}^0_2$-measurable (Baire class 1), strictly sharper than the stated $\mathbf{\Sigma}^0_2$-measurable.
  2. **Cantor non-openness witness canonicality (`PROOF.md`, Theorem A1(1)):** Defining $c'_n(n, r) = (1, 1)$ for all $r$ is valid in $P_{2,2}^{\mathrm{code}}$ and converges pointwise to $q_0$; restricting the flip to the reachable node $r = ()$ would additionally keep $c'_n$ in canonical form without changing the proof.
  3. **Question (2) boundary (`TARGET.md`):** Both `TARGET.md` and `PROOF.md` transparently disclaim that an equational/coinductive axiomatization beyond $\Phi$ / Garner (2023) and a systematic comparison of lazy $\otimes$ vs. greedy $\otimes'$ are not proved here; no overclaim is made.
