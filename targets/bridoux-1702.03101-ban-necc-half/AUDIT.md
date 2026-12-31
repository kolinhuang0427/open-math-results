# Blind Adversarial Audit: `bridoux-1702.03101-ban-necc-half`

- **Audit Date (UTC):** 2026-12-31T09:37:39Z
- **Verdict:** **PASS**
- **Target:** `targets/bridoux-1702.03101-ban-necc-half/` (Bridoux, Guillon, Perrot, Sené, Theyssier, `arXiv:1702.03101v1`, *TAMC 2017*, LNCS 10185, pp. 112–128, `doi:10.1007/978-3-319-55911-7_9`, §`section_necc` Conjecture 1)
- **Blindness Attestation:** Strictly blind audit. Read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and primary arXiv sources `tools/.arxiv_cache/eprint/1702.03101/main.tex` and `tools/.arxiv_cache/eprint/1803.00438.src` (`article.tex`). Never listed, opened, or read anything inside `targets/bridoux-1702.03101-ban-necc-half/notes/`. Did not edit `COUNTEREXAMPLE.md`, `verify.py`, `TARGET.md`, or `RESULTS.md`.

---

## 1. Primary-Source and Definition Conformance

- **Verbatim conjecture (`1702.03101v1/main.tex` L325–329):**
  `\begin{conjecture}\label{conjecture1} $\forall n \in \mathbb{N},\ \kappa_n \leq \lfloor n/2 \rfloor $. \end{conjecture}`
  Matches `TARGET.md` L17–21 and `COUNTEREXAMPLE.md` L22 verbatim.
- **Exact BAN / SBAN / $\mathsf{NECC}$ / $\kappa_n$ definitions (`main.tex` L141–309):**
  - No hidden restriction on $F$: a BAN of size $n$ is any global update map $F : \mathbb{B}^n \to \mathbb{B}^n$ (`main.tex` L141–145; bijective BANs are treated separately in §6).
  - $\kappa_n = \max\{\kappa(F, W) : F : \mathbb{B}^n \to \mathbb{B}^n,\; W \in \overrightarrow{\mathscr{P}}(V)\}$ (`main.tex` L227), so a single pair $(F, W)$ with $\kappa(F, W) > \lfloor n/2 \rfloor$ disproves Conjecture 1.
  - $F_{W_{<i}}$ applies parallel $F$ to the first $i$ blocks of $W$ and leaves remaining coordinates unchanged (`main.tex` L147, L169); $\mathsf{NECC}_{F, W} = \{(x, x') : F(x) \neq F(x') \land \exists i \in \{0, \dots, p\},\; F_{W_{<i}}(x) = F_{W_{<i}}(x')\}$ (`main.tex` L239–254); Theorem 1 (`theorem_chro`, L306–309) establishes $\kappa(F, W) = \lceil \log_2 \chi(\mathsf{NECC}_{F, W}) \rceil$.
- **Follow-up & VoR citations (`COUNTEREXAMPLE.md` L24, L181):**
  - Verified `arXiv:1803.00438v1` (`article.tex` §8 `\section{Conclusion and future research}`, L690–697): reiterates Conjecture 1 for general alphabet size $q \ge 2$ as $\kappa_{n, q} = \lfloor n/2 \rfloor$ and states it remains open; Theorem 1 (`article.tex` L744) gives $\kappa(h, u) = \lceil \log_q \chi(G_{h, u}) \rceil$.
  - Verified publication details (*TAMC 2017*, LNCS 10185, pp. 112–128; *Theoretical Computer Science* **898**:92–109, 2022) and verified the paywalled-VoR-unread disclosure in `COUNTEREXAMPLE.md` L24.

---

## 2. Line-by-Line Mathematical Verification

1. **Self-contained Lemma 1 (`COUNTEREXAMPLE.md` L36–47):**
   - Verified completely: the weak-order-preserving map $\tilde{h} : \{0, \dots, p-1\} \to \{0, \dots, p'-1\}$ (with $\tilde{h}(p) := p'$) satisfies $W'(h(j)) < \tilde{h}(i) \iff j \in W_{<i}$; coloring $x \mapsto (F'^{W'}(z(x))_a)_{a \in V' \setminus h(V)}$ (with extra automata initialized to $0$) forces $Z = Z'$ on any monochromatic edge $\{x, x'\}$ at cut $\tilde{h}(i)$, contradicting $F(x) \neq F(x')$. Hence $\kappa(F, W) \ge \lceil \log_2 \chi(\mathsf{NECC}_{F, W}) \rceil$ directly from `main.tex`'s SBAN simulation definition.

2. **Explicit counterexample family $F^{(k)}$ for all $k \ge 3$, $n = 2k + 1$ (`COUNTEREXAMPLE.md` §2):**
   - $B_0, B_1, B_2, B_3 \subset \mathbb{B}^{2k+1}$ have pairwise distinct $(b_0, b_1) \in \mathbb{B}^2$ (and $c = 0^{k-1}$), so all $3 \cdot 2^k + 1$ active configurations are pairwise distinct and $3 \cdot 2^k + 1 < 16 \cdot 2^k \le 2^{2k+1}$ for all $k \ge 3$.
   - Since $k \ge 3 \implies H = 2^{k-1} \ge 4$, the four bitstrings $\mathrm{bin}_{k-1}(0), \mathrm{bin}_{k-1}(1), \mathrm{bin}_{k-1}(2), \mathrm{bin}_{k-1}(3) \in \mathbb{B}^{k-1}$ are pairwise distinct; within each of $B_0, B_2, B_3$, the $2^k$ assigned triples $(p, q, r)$ are pairwise distinct.
   - All $25$ rows of the explicit $n = 7$ table (`COUNTEREXAMPLE.md` L92–118) match the general formula $F^{(3)}$ and Step 3 explicit $9$-coloring bit-for-bit.

3. **Theorem proof (`COUNTEREXAMPLE.md` §3, Steps 1–3):**
   - **Step 1 (Edge characterization & `seq == 4blk`):** Active configurations have $f_0 = 0$ and inactive configurations all map to $(1, 0^{2k})$ with $f_0 = 1$, so all inactive vertices are isolated (for every $i \in \{1, \dots, 2k\}$, $0 \in W_{<i}$). Checking all intermediate prefixes $1 \le i < k$ (implies $(b_0, b_1) = (b'_0, b'_1)$) and $k + 2 < i \le 2k$ (implies $(p, q) = (p', q')$, exact index $i - k - 3$ and $2k + 1 - i$ trailing zeros verified with no off-by-one) confirms $\mathsf{NECC}_{F^{(k)}, W} = \mathsf{NECC}_{F^{(k)}, W^{(4)}}$ and the exact adjacency criterion $(p, q, r) \neq (p', q', r') \land (\text{E1} \lor \text{E2} \lor \text{E3})$.
   - **Step 2 ($\chi \ge 2^k + 1$):** Every step of the contradiction against a proper $2^k$-coloring holds for all $k \ge 3$: $B_0, B_2, B_3$ are $2^k$-cliques by (E1); $v_0$ is adjacent to $B_0 \setminus \{u_0\}$ by (E2), forcing $\phi(v_0) = \phi(u_0) = \alpha$; (E3) forbids $\alpha$ on the first $2^k - 2$ vertices of $B_2$ and $B_3$, forcing $\alpha$ into $\{w_{2^k - 2}, w_{2^k - 1}\}$ and $\{z_{2^k - 2}, z_{2^k - 1}\}$, which form a complete bipartite $K_{2, 2}$ by (E3)/(E2) since $\{\mathrm{bin}_{k-1}(0), \mathrm{bin}_{k-1}(1)\} \cap \{\mathrm{bin}_{k-1}(2), \mathrm{bin}_{k-1}(3)\} = \emptyset$ for $k \ge 3$.
   - **Step 3 ($\chi = 2^k + 1$):** Verified that the six groups of color classes partition all $3 + 3(H - 1) + 3 + 2 + 3(H - 2) + 2 = 6H + 1 = 3 \cdot 2^k + 1$ active vertices into independent sets for every $k \ge 3$, yielding $\kappa(F^{(k)}, W) = \lceil \log_2(2^k + 1) \rceil = k + 1 > k = \lfloor (2k+1)/2 \rfloor$.

4. **Structural remarks (`COUNTEREXAMPLE.md` §4):**
   - Verified Remark 1 ($\omega = 2^k < 2^k + 1 = \chi$ vs. `th_clique`), Remark 2 ($9$-vertex-criticality at $n = 7$), Remark 3 ($\kappa_4 = 2$ via $f_3$-slicing and triangle-freeness of 4-vertex slices, plus $\kappa_5 = 2 \implies \kappa_6 = 3$), and Remark 4 (both the explicit $q = 3, n = 3$ $7$-vertex Moser spindle and the general $(2q^k + 1)$-vertex Moser-spindle construction in $\{0, \dots, q-1\}^{2k+1}$ for all $q \ge 3, k \ge 1$).

---

## 3. Independent Machine Verification Receipts

1. **Repository verifier (`verify.py`):**
   - Ran `.venv/bin/python -B -W error -u targets/bridoux-1702.03101-ban-necc-half/verify.py` across `PYTHONHASHSEED=1..5`: **`RC=0`** on all 5 seeds (`< 1s` each, `ALL CHECKS PASSED`).
   - Independent AST scan of `verify.py`: `{'imports': [], 'floats': [], 'divs': [], 'banned': []}` (0 imports, 0 floats, 0 `/`, 0 banned calls).

2. **Independent from-scratch audit script (parsing the 25-row table directly from `COUNTEREXAMPLE.md` and solving with `pysat` `Glucose4`):**
   - `PARSED_TABLE_ROWS: 25`, `TABLE_VS_FORMULA_128: EXACT MATCH`, `FULL_128_EDGES: 143 SEQ==4BLK: True`, `TABLE_EXPLICIT_9COL: VALID` — all 128 configurations match the general formula $F^{(3)}$ bit-for-bit, all 103 inactive vertices have degree 0, and the explicit table coloring is proper on all 143 edges.
   - `GLUCOSE4_FULL_128: 8COL=UNSAT, 9COL=SAT (PASS)` — independent SAT proof on all 128 vertices confirming $\chi(\mathsf{NECC}_{F^{(3)}, W}) = 9$.
   - `GLUCOSE4_9_CRITICAL: ALL 25 SUBGRAPHS 8-COLORABLE (PASS)` and `GLUCOSE4_OMEGA=8: NO 9-CLIQUE (PASS)` — exact $\omega = 8$ and $9$-vertex-criticality confirmed via SAT.
   - `STEP3_k=3..7_AND_GLUCOSE4_n9_16COL=UNSAT: PASS` — general Step 3 $(2^k + 1)$-coloring verified for $k = 3, 4, 5, 6, 7$ ($n = 7, 9, 11, 13, 15$) and $16$-colorability at $n = 9$ confirmed `UNSAT` via `Glucose4`.
   - `Q3_N3_GLUCOSE4_FULL27: |E|=11, 3COL=UNSAT, 4COL=SAT (PASS)` — unhinted `Glucose4` check on all $3^3 = 27$ configurations of the $q = 3, n = 3$ Moser-spindle remark.
   - `DIRECT_11BIT_SBAN_SIMULATION_VERIFIED_ON_ALL_128_INPUTS: PASS` — explicitly built the $11$-automaton ($n + 4$) sequential SBAN from `main.tex` Lemma 2 using the table's $9$-coloring and verified $\varphi_{\mathrm{id}}(F'^{W'}(x \Vert y)) = F^{(3)}(x)$ on all $128$ inputs $x \in \mathbb{B}^7$ (and multiple initial extra states $y$), directly confirming $\kappa(F^{(3)}, W) = 4$.

3. **Hygiene check:**
   - Verified 0 local-URI strings and 0 internal swarm/worker labels in `COUNTEREXAMPLE.md` and `verify.py` (`grep` `RC=1`).
   - Verified 0 local-URI strings in `TARGET.md` (`grep` `RC=1`).

---

## 4. Blocking Issues / Non-Blocking Observations

- **Blocking issues:** None.
- **Non-blocking observations:** None — the proof, table, remarks, citations, disclosures, and verifier are clean and airtight.
