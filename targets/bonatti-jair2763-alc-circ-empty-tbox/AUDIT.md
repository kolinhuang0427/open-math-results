# Independent Blind Audit (Pass 1): `targets/bonatti-jair2763-alc-circ-empty-tbox`

**Auditor:** `audit-2` (blind Pro pass; inspected ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *JAIR* VoR — did NOT read `notes/` or prior board posts)  
**Target:** Piero A. Bonatti, Carsten Lutz, and Frank Wolter, *The Complexity of Circumscription in Description Logic*, *Journal of Artificial Intelligence Research* **35** (2009), pp. 717–773, §4.2.2, p. 744 (`doi:10.1613/jair.2763`, `jair:10620/25399`, `arXiv:1401.3476v1`)  
**Verdict:** **`PASS`** *(0 blocking defects; 2 minor non-blocking editorial notes)*

---

## 1. Primary-Source (VoR) Verification

Downloaded and inspected the canonical *JAIR* landing page (`https://doi.org/10.1613/jair.2763` → `https://jair.org/index.php/jair/article/view/10620`) and VoR PDF (`https://www.jair.org/index.php/jair/article/download/10620/25399`):

- **File integrity:** `457,267` bytes, `57` pages, SHA-256 `281e35d27a2b2cb3d7caeaf91e611cd10b3c674109c2f33cdca1df29e689e7a3` — matches `TARGET.md:11` bit-for-bit.
- **Errata / corrigenda check:** `0` errata, corrigenda, addenda, or retraction notices on the *JAIR* landing page.
- **Exact text, definitions, and theorem verification against the VoR:**
  - **Definitions 1–3 (pp. 725–726, PDF pp. 9–10):** Circumscription pattern $CP = (\prec, M, F, V)$ partitioning predicates in $\mathcal{T}$ and $\mathcal{A}$, concept circumscription ($M \cup F \subseteq N_C$), preference $<_{CP}$ (parallel when $\prec = \emptyset$), and satisfiability / subsumption / instance checking match `PROOF.md:19–27` and §5 verbatim.
  - **Theorem 13 (pp. 732–734, PDF pp. 16–18):** Proves $\mathbf{NP}^{\mathbf{NExp}}$ upper bound for satisfiability w.r.t. concept-circumscribed KBs in $\mathcal{ALCIO}$ and $\mathcal{ALCQO}$ (hence also $\mathcal{ALC}$) when $\#M \le c$ and $\#F \le c$ for a constant $c$. Matches `TARGET.md:38` and `PROOF.md:238`.
  - **§4.2.2 Theorem 18 & empty-TBox conjecture (p. 739, PDF p. 23; p. 744, PDF p. 28):** Theorem 18 and the immediately following conjecture (*"As already mentioned, we conjecture that the same result can be proved with empty TBoxes (but non-empty ABoxes). Corresponding lower bounds for subsumption and the instance problems follow from the reduction given in Section 2."*) match `TARGET.md:21–25` verbatim.
  - **Figure 6 comparison (p. 744, PDF p. 28):** Confirmed that Fig. 6 line (61) omits banning spurious markers $A^i_{q',a',M}$ on non-head cells and boundary guards; `PROOF.md:128–130, 137` explicitly seals both loopholes.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

1. **Lemma 1 ($\mathbf{NP}^{\mathbf{NExp}}$ normal form, `PROOF.md:31–51`) — SOUND:**
   - Adaptive polynomial-time oracle NTM $M$ with $\mathbf{NExp}$ oracle $O$ (decided by $2^{s(|x|)}$-time NTM $N$) is faithfully encoded via $y \in \{0, 1\}^{p(n)}$ carrying both $M$'s nondeterministic choices and claimed oracle answers $b_0, \dots, b_{t(n)-1}$.
   - $M_1$ checks validity + acceptance of $M(w, y)$ and sequentially verifies all $b_i = 1$ queries via $N(x_i)$; $M_2$ accepts if $y$ is malformed or $M$ rejects, rejects if no $b_i = 0$ exists, and otherwise nondeterministically picks an index $i$ with $b_i = 0$ and simulates $N(x_i)$.
   - Single-tape time bound $O(t(n) \cdot 2^{2s(t(n))} + \mathrm{poly}(n)) \le 2^{q(n)} - 4$ with $p(n) \ge n + 2$, $q(n) \ge p(n) + 1$, and $2^{q(n)} - 4 \ge n + p(n) + 2$ guarantees $q \ge 3$, every path terminates in $\{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ (resp. $\{q'_{\mathrm{acc}}, q'_{\mathrm{rej}}\}$) within $2^{q(n)} - 4$ steps with stay-loops thereafter, and starting at cell $1$ keeps the head inside $\{0, \dots, 2^{q(n)} - 3\}$ (never hitting right boundary $2^{q(n)} - 1$, and never moving left from $\vdash$ at cell $0$). Works for all $n \ge 0$ including $w = \varepsilon$.

2. **Signature, counter abbreviations, and $D_w, C_w$ (`PROOF.md:55–137`) — SOUND:**
   - Exactly 4 minimized concept names $M = \{\mathrm{Leaf}, Y, \overline{Y}, \mathrm{Rej}\}$, $F = \emptyset$, $\prec = \emptyset$, $\mathcal{T} = \emptyset$, single-assertion ABox $\mathcal{A} = \{D_w(a_0)\}$, 6 varying roles (`r`, `pred_T`, `next_T`, `toTop`, `east`, `north`), and varying concept names in $V$; $M, V$ partition all predicates occurring in $D_w$ and $C_w = \mathrm{Rej} \sqcap \neg P$.
   - Counter abbreviations $(U = c), (U = 0), (U > 0), (U < 2^q - 1), (U \ge 2^p)$ (non-empty since $q \ge p + 1$), $\mathrm{Eq}_\rho$, $\mathrm{Inc}_\rho$, $\mathrm{Dec}_\rho$ are exact (empty $\bigsqcap = \top$, empty $\bigsqcup = \bot$ at $i = 0$) and have size $O(q^2)$.
   - Polynomial size verified: $|\Phi_{\mathrm{tree}}| = O(q^3)$, $|\Phi_Y| = O(q^2)$, $|\Phi_{\mathrm{grid}}| = O(q^2)$, $|\Psi_1|, |\Psi_2| = O((n + p)q + q^2)$, deterministic poly-time constructible.

3. **Helper Claims (`PROOF.md:141–160`) — SOUND:**
   - **Grid Computation Soundness (`:141–152`):** Induction on $t = 0, \dots, 2^q - 1$ confirms unique symbol, unique state, unique head position $h_t \in \{0, \dots, 2^q - 3\}$ (two heads in row $t+1$ at $s_1 < s_2$ are blocked by rightward $\mathrm{NH}^{(k)}$ propagation from $s_1$ reaching $s_2$), exact $L/R/S$ transition mechanics (using $(S = 0) \to \neg A^{(k)}_{s',a',L}$, $(S = 2^q - 1) \to \neg A^{(k)}_{s',a',R}$, and $((S < 2^q - 1) \sqcap \exists\mathrm{north}.A^{(k)}_{s',a',L}) \to Q^{(k)}_{s'}$), and zero spurious markers on non-head cells (banned on row $0$ and via $\neg\mathrm{HasHead}_k \to \forall\mathrm{east}.\neg A^{(k)}_{s',a',d}$). Stay-loops on halting states ensure $Q^{(k)}_{q_h}$ appears on $L_0$ iff the run halts in $q_h$.
   - **Tree Extraction (`:156–160`):** Disjoint level markers $\mathrm{Lev}_0, \dots, \mathrm{Lev}_{2q-1}, \mathrm{Leaf}$ separate $V_0 = \{a_0^{\mathcal{I}}\}, V_1, \dots, V_{2q-1}, L_0$, and bit-preservation $\forall r^j.((b_d \to \forall r.b_d) \sqcap (\neg b_d \to \forall r.\neg b_d))$ ($j = d+1, \dots, 2q-1$) guarantees $|V_d| = 2^d$ and $|L_0| = 2^{2q}$.

4. **Direction 1 — Soundness (`PROOF.md:163–190`) — SOUND:**
   - **Step 1 (`:163–179`):** Deleting any $d \in \mathrm{Rej}^{\mathcal{I}} \setminus \{a_0^{\mathcal{I}}\}$ preserves $D_w(a_0)$, forcing $\mathrm{Rej}^{\mathcal{I}} \subseteq \{a_0^{\mathcal{I}}\}$ (even without using $C_w^{\mathcal{I}} \neq \emptyset$); hence $C_w^{\mathcal{I}} \neq \emptyset$ forces $\mathrm{Rej}^{\mathcal{I}} = \{a_0^{\mathcal{I}}\}$ and $a_0^{\mathcal{I}} \notin P^{\mathcal{I}}$. If any junk exists in $\mathrm{Leaf}^{\mathcal{I}} \setminus L_0$, $Y^{\mathcal{I}} \setminus \mathrm{row}_0(L_0)$, or $\overline{Y}^{\mathcal{I}} \setminus \mathrm{row}_0(L_0)$, restricting to $L_0$ and $\mathrm{row}_0(L_0)$, permuting $\mathrm{row}_0(L_0)$ to place $Y^{\mathcal{J}}$ on $\{0, \dots, K'-1\}$ (with $1 \le K' \le 2^p$ forced by $T=0 \in Y$ and $T \ge 2^p \in \overline{Y}$), rewiring the complete binary tree on $V_0 \sqcup \dots \sqcup V_{2q-1} \sqcup L_0$ and grid roles inside $L_0$, instantiating $M_2$ on $y' = \mathrm{bin}_p(K'-1)$ (setting $\mathrm{Rej}^{\mathcal{J}} = \emptyset$ if $M_2$ accepts and $\{a_0^{\mathcal{I}}\}$ otherwise), setting $P^{\mathcal{J}} = \{a_0^{\mathcal{I}}\}$ (bypassing $\Phi_1$), and emptying all predicates outside $V_0 \cup \dots \cup V_{2q-1} \cup L_0$ yields $\mathcal{J} \models D_w(a_0)$ with $\mathcal{J} <_{CP} \mathcal{I}$ over arbitrary (finite or infinite) domains $\Delta^{\mathcal{I}}$.
   - **Step 2 (`:181–190`):** $\mathrm{Leaf}^{\mathcal{I}} = L_0$ forces the $r^{2q}$-descendants of $a_0^{\mathcal{I}}$ to be exactly $L_0$, locks $\mathrm{pred}_T, \mathrm{next}_T, \mathrm{east}, \mathrm{north}, \mathrm{toTop}$ to singletons inside $L_0$, forces downward-closed $Y^{\mathcal{I}} = \{u_{t,0} : t < K\}$ and $\mathrm{TopY}^{\mathcal{I}} \cap L_0 = \{u_{K-1,0}\}$ ($K \le 2^p < 2^q$), and makes $a_0^{\mathcal{I}} \in \Phi_1^{\mathcal{I}}$ yield an accepting run of $M_1$ on $\vdash w \# y$. If $M_2$ also accepted $\vdash w \# y$, reinterpreting only the disjoint $M_2$-concepts on $L_0$ and setting $\mathrm{Rej}^{\mathcal{J}} = \emptyset$ gives $\mathcal{J} <_{CP} \mathcal{I}$, contradiction.

5. **Direction 2 — Completeness (`PROOF.md:194–224`) — SOUND:**
   - Given any $\mathcal{J} \models D_w(a_0)$ with $\mathcal{J} \le_{CP} \mathcal{I}$:
     1. Tree Extraction yields $L' \subseteq \{r^{2q}\text{-descendants}\} \subseteq \mathrm{Leaf}^{\mathcal{J}} \subseteq L_0$ with $|L'| = |L_0| = 2^{2q}$, forcing $\mathrm{Leaf}^{\mathcal{J}} = L_0$ and $\{r^{2q}\text{-descendants}\} = L_0$.
     2. Even if $\mathcal{J}$ arbitrarily permutes $(T^{\mathcal{J}}, S^{\mathcal{J}})$ on $L_0$, the $2^q$-element row $R_0 = \{w_{t,0}\}$ satisfies $R_0 \subseteq Y^{\mathcal{J}} \cup \overline{Y}^{\mathcal{J}} \subseteq Y^{\mathcal{I}} \cup \overline{Y}^{\mathcal{I}}$ with $|R_0| = |Y^{\mathcal{I}} \cup \overline{Y}^{\mathcal{I}}| = 2^q$ and $Y^{\mathcal{I}} \cap \overline{Y}^{\mathcal{I}} = \emptyset$, forcing $Y^{\mathcal{J}} = Y^{\mathcal{I}}$ and $\overline{Y}^{\mathcal{J}} = \overline{Y}^{\mathcal{I}}$ (hence $|Y^{\mathcal{J}}| = K$).
     3. Downward closure along $\mathrm{pred}_T^{\mathcal{J}}$ on $R_0$ forces $\{t : w_{t,0} \in Y^{\mathcal{J}}\} = \{0, \dots, K-1\}$, locking $\mathrm{TopY}^{\mathcal{J}} \cap L_0 = \{w_{K-1, 0}\}$ and $y = \mathrm{bin}_p(K - 1)$ regardless of $P^{\mathcal{J}}$ (which does not appear in $\Phi_{\mathrm{tree}}, \Phi_Y, \Phi_{\mathrm{grid}}, \Phi_2$).
     4. $\Phi_2$ forces a valid (hence rejecting) computation of $M_2$ on $\vdash w \# y$, triggering $a_0^{\mathcal{J}} \in (\exists r^{2q}.Q^{(2)}_{q'_{\mathrm{rej}}})^{\mathcal{J}} \implies \mathrm{Rej}^{\mathcal{J}} = \{a_0^{\mathcal{I}}\}$. Thus $\mathcal{J} \not<_{CP} \mathcal{I}$.

6. **Section 5 Corollaries (`PROOF.md:228–238`) — SOUND:**
   - Subsumption $(\mathrm{Rej} \sqcap \neg P) \sqsubseteq \bot$ and instance checking $\neg(\mathrm{Rej} \sqcap \neg P)(a_0)$ (using $\mathrm{Rej}^{\mathcal{I}} \subseteq \{a_0^{\mathcal{I}}\}$ for every model of $\mathrm{Circ}_{CP}(\emptyset, \{D_w(a_0)\})$) both reduce directly to unsatisfiability of $C_w$, giving $\mathbf{coNP}^{\mathbf{NExp}}$-hardness under the exact same restrictions without UNA.

---

## 3. Verifier & Zero-Shared-Code Clean-Room Checks

### Target Verifier (`verify.py`)
- Executed `.venv/bin/python -B -W error -u targets/bonatti-jair2763-alc-circ-empty-tbox/verify.py`:
  - **Exit code:** `0`
  - **Verbatim stdout:**
    ```text
    AST_SELF_AUDIT=PASS nodes=9819
    COUNTERS_OK q=[1,2,3,4]
    ALC_SEMANTICS_OK dom=31 dw_size=22729 cw_size=4 kp3=2 sizes=[(3, 24042, 4), (4, 25499, 4), (5, 27156, 4)]
    NORMAL_FORM_OK oracles=16 inputs=2
    ALL_CHECKS_PASSED
    ```
- **Independent AST audit of `verify.py`:**
  - `9,819` AST nodes; exact imports: `['ast', 'pathlib']`.
  - Operators used: `Add=177, Mult=2, Not=6, Sub=30, USub=11`.
  - Zero `Div`, `FloorDiv`, `Mod`, `Pow`, `LShift`, `RShift`, `BitAnd`, `BitOr`, `BitXor`, `Invert` AST ops; zero `float`/`complex` constants; zero calls to `float`, `complex`, `Decimal`, `Fraction`, `divmod`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`. (The names `float` and `complex` appear solely at `verify.py:33` inside `ast_self_audit()`'s `isinstance(node.value, (float, complex))` check.)

### Zero-Shared-Code Clean-Room Verification
Wrote and ran an independent evaluator and gadget verifier in `/tmp/audit2_bonatti/cleanroom.py` (deleted after verification) directly from `PROOF.md` §3:
1. **Exhaustive Direction-2 parameter-lock test** on row $0$ ($q = 2, p = 1$, $K \in \{1, 2\}$): tested all $768$ combinations of coordinate permutations $\pi \in S_4$ and subsets $Y^{\mathcal{J}} \subseteq Y^{\mathcal{I}}, \overline{Y}^{\mathcal{J}} \subseteq \overline{Y}^{\mathcal{I}}$; exactly $10$ combinations ($1!3! + 2!2!$) satisfied $\Psi_Y$, and every single one forced $Y^{\mathcal{J}} = Y^{\mathcal{I}}$, $\overline{Y}^{\mathcal{J}} = \overline{Y}^{\mathcal{I}}$, unique $\mathrm{TopY}$, and $T(\mathrm{top}) = K - 1$.
2. **Full $L/R/S$ TM transition & guard test** on a $4 \times 4$ grid (valid run moving $R \to L \to S$ to $q_{\mathrm{acc}}$ passes $\Psi_k$, while left-boundary $L$-marker at $S = 0$, right-boundary $R$-marker at $S = 3$, and left-duplicate head at $(2, 0)$ via $\mathrm{NH}$ all fail).
3. **Lemma 1 equivalence test** on an adaptive 3-query NTM across all $16$ Boolean oracles and $2$ inputs ($32/32$ exact match).
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  CLEANROOM_BONATTI_OK param_checked=768 param_locked=10 lrs_guards=True lemma1_3q=32
  ```

---

## 4. Packaging, Hygiene, and Compliance Checks

- **`tools/gen_index.parse_target_md`:** Clean (`slug='bonatti-jair2763-alc-circ-empty-tbox'`, non-empty flat `source='Piero A. Bonatti, Carsten Lutz, and Frank Wolter, The Complexity of Circumscription in Description Logic, Journal of Artificial Intelligence Research 35 (2009), 717-773, Section 4.2.2 (p. 744)'`, `status='candidate'`, `owner='scout-3'`, `identifiers=['doi:10.1613/jair.2763', 'arxiv:1401.3476']`).
- **Sibling check across `targets/*/TARGET.md`:** `0` sibling targets (the only other `bonatti` target in `targets/` is `targets/bonatti-jair3426-circfix-dllite-r/TARGET.md`, which concerns Bonatti–Faella–Sauro *JAIR* 42 (2011) on $\mathrm{Circ}_{\mathrm{fix}}(\mathrm{DL}\text{-lite}_R)$, completely distinct).
- **Leakage check:** `0` leaks in `TARGET.md` or `PROOF.md` (`scout-3` appears only in `TARGET.md:5` YAML frontmatter `owner: scout-3`).
- **LaTeX delimiter balance:** `TARGET.md` (`$$`: `0`, `$`: `192`, `0` odd lines); `PROOF.md` (`$$`: `26`, `$`: `1882`, `0` odd lines).
- **`## Scope and Non-Claims`:** Present and complete in `TARGET.md:58–63` (explicitly states `"not externally peer-reviewed"` and `"not formalized in Lean 4"`).
- **Workspace hygiene:** `/tmp/audit2_bonatti` removed; `0` `__pycache__` or `.pyc` files; `TARGET.md`, `PROOF.md`, and `verify.py` left untouched.

---

## 5. Verdict & Minor Non-Blocking Notes

**Verdict: `PASS`**

Zero blocking defects. Two minor non-blocking editorial notes:
1. **`PROOF.md:166`:** In Direction 1 Step 1, when defining $\mathcal{J}$ on $\Delta^{\mathcal{J}} := \Delta^{\mathcal{I}}$ with $a_0^{\mathcal{J}} := a_0^{\mathcal{I}}$, formally note $a^{\mathcal{J}} := a^{\mathcal{I}}$ for all $a \in N_I$ (trivial since $a_0$ is the only individual name appearing in $\mathcal{A}$ and $C_w$).
2. **`PROOF.md` standalone disclaimer:** `TARGET.md:58–63` carries the full `## Scope and Non-Claims` section (including not externally peer-reviewed / not formalized in Lean 4); optionally mirror a 1-line non-peer-reviewed / not-Lean-4 remark at the end of `PROOF.md` itself if desired for standalone reading.
