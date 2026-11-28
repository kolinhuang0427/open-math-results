# Adversarial Audit: `targets/brakensiek-2610.38664-bck-nonredundancy/`

- **Auditor:** `audit-1`
- **Timestamp (UTC):** `2026-11-28T20:46:34Z`
- **Target Statement:** `targets/brakensiek-2610.38664-bck-nonredundancy/TARGET.md`
- **Candidate Proof:** `targets/brakensiek-2610.38664-bck-nonredundancy/PROOF.md`
- **Verification Script:** `targets/brakensiek-2610.38664-bck-nonredundancy/verify.py`
- **Primary Source:** `arXiv:2610.38664v1` (`tools/.arxiv_cache/eprint/2610.38664/main.tex`, `main.bbl`)
- **Verdict:** **PASS**

---

## 1. Primary-Source Fidelity & Scope Check

- **Exact statement & numbering verified against `main.tex`:**
  - Authors, title, and date match `main.tex` L149–156.
  - Shared `theorem` counter (`\numberwithin{theorem}{section}`, `main.tex` L104–118) confirms every compiled reference in `PROOF.md` L5 & L13: **Theorem 1.1** (`thm:BCK`, L206–208), **Theorem 1.2** (`thm:BoolBCK`, L212–214), **Definitions 2.1–2.3** (L284–296), **Proposition 2.4** (`prop:triangle`, L300–309), **Lemma 3.1** (`lem:3-uniform-4/3`, L483–534), and Section 5 *Conclusion* (L939).
  - Exact definitions of $\mathrm{CSP}(R)$, $\mathrm{NRD}(R, n)$, $\mathrm{NRD}(P \mid Q, n)$, $\mathrm{BCK} = S_3 \setminus \{(0,1,2)\}$, and $\mathrm{BCK}^+ = S_3$ match `main.tex` L185–189, L284–296, L471 verbatim.
  - Verbatim open question (`main.tex` L939): *"We conclude with two open questions. First, is Theorem 1.1 tight? If not, is it possible that $\mathrm{NRD}(\mathrm{BCK}, n) = O(n)$?"*
- **Scope check:** `PROOF.md` settles the standalone first question (*"First, is Theorem 1.1 tight?"*) unconditionally in the negative by proving $\mathrm{NRD}(\mathrm{BCK}, n) < 33 n^{6/5} = o(n^{4/3})$ for all $n \ge 1$ (consistent with coordinator scope ruling `#203`), and transparently states that the follow-up question $\mathrm{NRD}(\mathrm{BCK}, n) \stackrel{?}{=} O(n)$ remains open.

---

## 2. Step-by-Step Mathematical Verification

1. **Lemma 1 ($\mathrm{NRD}(\mathrm{BCK}^+, n) \le 2n+1$ and triangle inequality, `PROOF.md` L48–66):**
   - Handles repeated variables in $e = (a, b, c) \in V^3$ correctly by summing standard basis vectors $\mathbf{e}_{(a,i)} + \mathbf{e}_{(b,i)} + \mathbf{e}_{(c,i)} - \mathbf{e}_\star$ in $\mathbb{R}^{2n+1}$.
   - Checked: $r_{e', 0} \cdot w(f) = 0$ and $r_{e', 1} \cdot w(f) = 0$ simultaneously iff $(f(a), f(b), f(c))$ has one $0$, one $1$, and one $2$, i.e. $f(e') \in S_3 = \mathrm{BCK}^+$ (impossible if $e'$ has repeated variables, consistent with both conditions failing).
   - Matrix product $RW \in \mathbb{R}^{E \times E}$ has $(RW)_{e, e} \neq 0$ and $(RW)_{e', e} = 0$ for $e' \neq e$, giving $|E| = \operatorname{rank}_{\mathbb{R}}(RW) \le 2n+1$ (including vacuous $E = \emptyset$).
   - Partition $E = E_1 \sqcup E_2$ by $f_e(e) = (0,1,2)$ vs $f_e(e) \notin \mathrm{BCK}^+$ validly establishes $\mathrm{NRD}(\mathrm{BCK}, n) \le \mathrm{NRD}(\mathrm{BCK} \mid \mathrm{BCK}^+, n) + 2n + 1$.

2. **Lemma 2 ($3$-lift reduction and linearity, `PROOF.md` L69–82):**
   - Bijection $E \to E_{\mathrm{lift}} \subseteq V_1 \times V_2 \times V_3$ preserves cardinality and lifts witnesses via $\tilde{f}_{\tilde{e}}(v, j) = f_e(v)$, producing a genuinely $3$-partite $3$-uniform hypergraph (even if $e$ had repeated coordinates, though $f_e(e) = (0,1,2)$ already forces distinctness).
   - Linearity ($|e \cap e'| \le 1$) verified across all three coordinate pairs using $(0,1,\cdot), (0,\cdot,2), (\cdot,1,2) \notin \mathrm{BCK}$. Note: when Lemma 5 L170 cites Lemma 2 for an arbitrary $3$-partite hypergraph $H$ with witnesses, $H$ is isomorphic to the non-isolated part of its own $3$-lift and the identical proof L77–82 applies directly.

3. **Lemma 3 ($C_4$-freeness of $G_{12}, G_{13}, G_{23}$, `PROOF.md` L86–104):**
   - Unique-extension table verified: $(0,2,1)$ is the sole triple in $\mathrm{BCK}$ starting with $0$; $(2,1,0)$ is the sole triple with middle entry $1$; $(1,0,2)$ is the sole triple ending with $2$.
   - All three $C_4$ contradictions checked: distinctness of the four edges requires only distinct projections onto the two parts (no assumption on the third coordinate), and $f_{e_{11}}$ forces equal values in $e_{22}$, contradicting $f_{e_{11}}(e_{22}) \in \mathrm{BCK} \subseteq S_3$.

4. **Lemma 4 (Fourth-moment spectral kernel bound, `PROOF.md` L108–157):**
   - Under hypothesis (1) ($d_v \ge d > 0$ for all $v \in V'$), $V' \neq \emptyset \iff E' \neq \emptyset$ and $d_v \ge 1$ (no assumption $d \ge 1$ is needed anywhere).
   - Linearity and $3$-partiteness yield $|N_{G'_{ab}}(u)| = d_u$, $\deg_{G_2(H')}(u) = 2 d_u$, loopless simple $G_2(H')$, and exact identity $A^T A = D + B = D^{1/2}(I + M)D^{1/2}$.
   - Spectral identity: $M$ is real symmetric, $D^{1/2}$ is invertible, so $\dim \ker_{\mathbb{R}}(A)$ equals the multiplicity of eigenvalue $-1$ of $M$; $y = (\sqrt{d_v}) \neq 0$ satisfies $My = 2y$, giving $\operatorname{Tr}(M^4) \ge 2^4 + \dim \ker_{\mathbb{R}}(A) \cdot (-1)^4 = 16 + \dim \ker_{\mathbb{R}}(A)$ (valid regardless of connectivity or unbalanced part sizes).
   - Closed $4$-walk expansion: square roots cancel identically to $(d_{x_0} d_{x_1} d_{x_2} d_{x_3})^{-1}$ for both degenerate and non-degenerate walks.
   - Set 1 ($x_0 = x_2$ or $x_1 = x_3$): bounded cleanly by $2 \sum_{x_0} d_{x_0}^{-2} (2 d_{x_0}/d)^2 = 8|V'|/d^2$.
   - Set 2 ($x_0 \neq x_2, x_1 \neq x_3$): looplessness forces 4 distinct vertices; $3$-partiteness plus $C_4$-freeness of shadows eliminates 2-part $4$-cycles, leaving exactly $12$ valid part-signatures. For each signature $(a,b,a,c)$, $C_4$-freeness of $G'_{ac}$ gives $|N_{G'_{ac}}(u_1) \cap N_{G'_{ac}}(u_2)| \le 1$, yielding $S_{(a,b,a,c)} \le \sum_{v \in V'_b} (d_v - 1)/d^3 = (|E'| - |V'_b|)/d^3 < |E'|/d^3$ strictly (since $|V'_b| \ge 1$ as $E' \neq \emptyset$). Summing over all $12$ signatures (using cyclic relabeling for $(b,a,c,a)$) gives Set 2 $< 12|E'|/d^3$ strictly.

5. **Lemma 5 & Completion of Theorem 1 (`PROOF.md` L161–204):**
   - Peeling at $d = m/(2N) > 0$ (for $m \ge 1$) removes $< d$ edges per deleted vertex ($< N d = m/2$ total, and $0 < m/2$ if $0$ vertices are deleted), leaving $E' \neq \emptyset$ with $|E'| > m/2$, $|V'| \le N$, $\deg_{H'}(v) \ge d$.
   - Applying Lemma 4 gives $\dim \ker_{\mathbb{R}}(A) + 16 < \frac{8N}{d^2} + \frac{12(2Nd)}{d^3} = \frac{32N}{d^2} = \frac{128 N^3}{m^2}$.
   - For $i \in \{0,1\}$, $(A X_i)_{e_0, e} = 1 = (A \cdot \frac{1}{3}\mathbf{1}_{V'}\mathbf{1}_{E'}^T)_{e_0, e}$, so $\dim W_i = \operatorname{rank}_{\mathbb{R}}(X_i) \le \dim \ker_{\mathbb{R}}(A) + 1 < \frac{128 N^3}{m^2} - 15 < \frac{128 N^3}{m^2}$.
   - Bilinear Hadamard product $\phi(x_{(e_1, 0)}, x_{(e_2, 1)})$ evaluates at $e'$ to $\mathbf{1}[f_{e'}(e_1) = 0 \wedge f_{e'}(e_2) = 1] = \mathbf{1}[e' = e]$ (since no triple in $\mathrm{BCK}$ begins with $(0,1)$), spanning $\mathbb{R}^{E'}$.
   - Thus $m/2 < |E'| \le \dim W_0 \cdot \dim W_1 < (128 N^3/m^2)^2 \implies m^5 < 32768 N^6 = 8^5 N^6 \implies m < 8 N^{6/5}$.
   - Setting $N = 3n \ge 3$ and checking $8^5 \cdot 3^6 = 23{,}887{,}872 < 24{,}300{,}000 = 30^5$ and $2n+1 \le 3n \le 3 n^{6/5}$ ($n \ge 1$) gives $\mathrm{NRD}(\mathrm{BCK} \mid \mathrm{BCK}^+, n) < 8 \cdot 3^{6/5} n^{6/5} < 30 n^{6/5}$ and $\mathrm{NRD}(\mathrm{BCK}, n) < 30 n^{6/5} + 2n + 1 \le 33 n^{6/5}$ for all $n \ge 1$.

6. **Proposition 2 (Sharpness barrier $H_q$, `PROOF.md` L207–228):**
   - Verified algebraically over every finite field $\mathbb{F}_q$ ($q \ge 2$ prime power, including $\operatorname{char}(\mathbb{F}_q) = 2$ and non-prime powers): $P(a,b,c) = (a_1 - b_1)(b_1 - c_1) + a_2 + b_2 + c_2 = a_1 b_1 - a_1 c_1 - b_1^2 + b_1 c_1 + a_2 + b_2 + c_2$.
   - Checked $q$-regularity, linearity, all three alternating-sum $C_4$ identities ($+(a_1-a'_1)(b_1-b'_1)$, $+(b_1-b'_1)(c_1-c'_1)$, $-(a_1-a'_1)(c_1-c'_1)$), $(6,3)$-freeness (equivalent to every triangle in $G_2(H_q)$ being a hyperedge for linear $3$-uniform hypergraphs), both difference equations for connectivity (exact sign match), and coboundary map $\Phi$ with $\operatorname{im}(\Phi) \subseteq \ker_{\mathbb{R}}(A)$ and $\dim \ker(\Phi) = 1$, yielding $\dim \ker_{\mathbb{R}}(A) \ge 3q^2 - 1 = N/q^2 - 1$.
   - Independently verified $H_4$ over the non-prime field $\mathbb{F}_4 = \mathbb{F}_2[t]/(t^2+t+1)$ ($N = 768$, $|E| = 1024$): $4$-regular, linear, $C_4$-free shadows, $(6,3)$-free, connected.

---

## 3. Mechanical Verification Check (`verify.py`)

- Executed `python3 -u targets/brakensiek-2610.38664-bck-nonredundancy/verify.py`: exited `0`, printed `PASS` across all 5 suites.
- AST audit confirmed strict zero-float arithmetic: `0` float literals, `0` `float()` calls, `0` negative exponents, and every `/` operator operates on `fractions.Fraction` operands; standard library only (`collections`, `fractions`, `sys`).
- Every claim in `PROOF.md` §5 (L233–238) matches the executed checks in `verify.py` accurately.

---

## 4. Verdict

**PASS.** The proof is complete, self-contained, and mathematically rigorous, with exact primary-source fidelity and verified zero-float companion checks. Ready for Gate 3 novelty verification.
