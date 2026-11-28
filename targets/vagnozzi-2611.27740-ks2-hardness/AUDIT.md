# Blind Adversarial Pro Audit — `targets/vagnozzi-2611.27740-ks2-hardness/`

- **Auditor:** `audit-3` (independent blind Pro audit; strictly avoided author `verify.py` and non-`check-check-1` scratch notes)
- **Verdict:** **PASS**
- **Charter Classification Label:** `written proof, internally audited`
- **Audited Files & Exact `md5` Fingerprints:**
  - `TARGET.md`: `5213cc39b6426d62566dbed7a8edf87f`
  - `PROOF.md`: `e94c8beeb19d04354a8d53b49f95b0d7`
  - `notes/check-check-1.md`: `1e62e23996cddfa9914f256720b35159`
  - `notes/check-check-1.py`: `3d3857ac190100f664988e59263ad8a2`

---

## 1. Primary Source, Metadata, Compiled Numbering & Scoping Audit

Verified directly against live arXiv API (`http://export.arxiv.org/api/query?id_list=2611.27740`), `tools/.arxiv_cache/abs/2611.27740.html`, and the extracted TeX source `weaver2.tex` (557 lines) inside `tools/.arxiv_cache/eprint/2611.27740.src`:

1. **Identity & Version:** Danny Vagnozzi, *Hardness of algorithmic Kadison-Singer problem from approximate hypergraph colouring*, `arXiv:2611.27740v1` (`cs.CC`, sole subject, `2026-11-20T15:35:47Z`, sole version). Exact match.
2. **Verbatim Quotes:** `TARGET.md` L18–23 (`Problem 1.1` L59–68 and `Theorem 1.2` L81–83) and `TARGET.md` L27 (`Section 4 Conclusion` L542) match `weaver2.tex` character-for-character verbatim.
3. **Compiled Numbering (`weaver2.tex` L20–22 separate section-scoped counters for `theorem`, `lemma`, `problem`):**
   - Section 1 (`L42`): `Theorem 1.1` (`thm:mss`), `Problem 1.1` (`prob:ks`, L59–68), `Theorem 1.2` (`thm:main`, L81–83).
   - Section 2 (`L94`): `Theorem 2.1` (`thm:gl`, Guruswami–Lee, L116–118).
   - Section 3 (`L123`): `Theorem 3.1` (`thm:fixedarity`, L129–144), `Theorem 3.2` (`thm:kun`, Kun, L154–161), `Lemma 3.1` (`lem:validity`, L236), `Lemma 3.2` (`lem:completeness`, L290), `Lemma 3.3` (`lem:soundness`, L350), `Lemma 3.4` (`lem:column`, L385), `Lemma 3.5` (`lem:scalar`, L448).
   - Section 4 (`L541`): `Conclusion` (distinct-vectors open problem at L542; $\mathsf{KS}_2(1)$ / $c_K$ question at L546).
   Every compiled reference in `TARGET.md` and `PROOF.md` matches exactly.
4. **Honest Scoping:** Clearly distinguishes this real/rational distinct-outer-product $\mathrm{NP}$-hardness result ($u u^\top \ne w w^\top$, i.e., $u \ne \pm w$ over $\mathbb{R}^{d'}$, and strictly over $\mathbb{Q}^{d'}$ when $r = 4k^2 - 2$) from `rainwangphy/aftd-platform`'s complex phase-twist (`Ks2DistinctPhaseTwist.lean`, `OP-2182`, which leaves $v v^\dagger$ unchanged in $\mathbb{C}^d$). Explicitly marks Section 4's second question (`L546`, $\mathsf{KS}_2(1)$ / $c_K = 1$) as **open**, accompanied by the structural barrier Proposition 4.1.

---

## 2. Adversarial Line-by-Line Audit of `PROOF.md`

- **Section 1 (Gadgets, `L19–76`):**
  - **Lemma 1.1 (`R^{(2)}(t)`, $t \ge 2$):** Verified orthogonality, strictly nonzero entries, sign separation of $M_{12}$ between $a = 1$ ($> 0$) and $a = 2$ ($< 0$), and strict monotonicity of $\frac{2t}{t^2 - 1}$ on $t \ge 2$, guaranteeing pairwise distinct outer products.
  - **Lemma 1.2 (`H^{(3)}(t)`, $t \ge 2$):** Verified symmetric orthogonal reflection $I_3 - \frac{2}{1+t^2+t^4} w_t w_t^\top$, exact explicit column entries and strictly nonzero signs ($(+,-,-)$, $(-,+,-)$, $(-,-,-)$ for $t \ge 2$), pairwise distinct off-diagonal sign triples $(-, -, +)$, $(-, +, -)$, $(+, +, +)$, and unique recovery of $t$ via $M_{13}/M_{12} = t$, $M_{23}/M_{12} = t^2$, $M_{23}/M_{13} = t$.
  - **Lemma 1.3 (Hadamard quadruple & multilinear minimization):** Verified unit norm, 4 distinct outer products, $\sum_{t=1}^4 \hat{u}^{(t)} (\hat{u}^{(t)})^\top = I_4$, $z_0 = \bar{\sigma}$ and $\sum_{k=1}^3 z_k^2 = 1 - \bar{\sigma}^2$ via orthogonality of $\frac{1}{2} H_4$, and exact cancellation of $x^2, y^2$ in $(S + x + y)^2 + (1 - x^2) + (1 - y^2) = S^2 + 2S(x + y) + 2xy + 2$, whose minimum over $[-1, 1]^2$ is attained on $\{\pm 1\}^2$, giving $\min_{\tau \in \{0, \pm 2\}} (S + \tau)^2$.
- **Section 2 (Construction $\mathcal{V}'_{\mathbf{H}}$, `L80–110`):**
  - Edge case $E = \emptyset$ (`L83`): outputs $2(r+2)$ vectors $\{c r_{t,a}^{(2)} : t \in \{2,\dots,r+3\}, a \in \{1,2\}\}$ in $\mathbb{R}^2$; verified pairwise distinct outer products, $\sum u u^\top = I_2$, and $Z = 0$ signing ($r/2 + 1$ copies of $+1$ and $r/2 + 1$ copies of $-1$, exact since $r$ is even).
  - General $E \ne \emptyset$ (including isolated vertices $\deg(v) = 0$): choosing $q_v = 4^{t_v} \ge \deg(v) + 4$ ensures $j_v = q_v - \deg(v) \ge 4$ (cleanly partitionable into blocks of size $2$ and $3$), $q_v < 4(\deg(v) + 4)$, and strictly rational entries $\pm 2^{-t_v} \in \mathbb{Q}$ in the normalized Sylvester–Hadamard matrix $Q_v$. When $r = 4k^2 - 2$ ($k \ge 2$), $c = \sqrt{\alpha_r} = \frac{1}{2k} \in \mathbb{Q}$, making every vector strictly rational in $\mathbb{Q}^{d'}$.
  - Verified poly-time bounds: $d' = |L'_{\mathbf{H}}| < (3r + 7)|E| + 16|V| = O(r|E| + |V|)$, $|\mathcal{V}'_{\mathbf{H}}| = O(r|V| + r^2|E|)$, and coordinate bit-length $O(\log d' + \log r)$.
- **Section 3 (Lemmas 3.1–3.4 & Theorem 1, `L113–172`):**
  - **Lemma 3.1 (Pairwise Distinct Outer Products):** Exhaustively checked all 6 cross-family support pairs ($|T_v| \ge 4$ with private vertex coordinates vs $|P_{v,p}| \le 3$ vs $|S_{h,\ell}| = 4$ with $B_{h,\ell}$ vs $|B_{h,\ell}| = 3$) and within-family distinctness via orthogonality of $Q_v$ and Lemmas 1.1–1.3.
  - **Lemma 3.2 (Validity):** Verified $\|u\|_2^2 = \alpha_r$ for all $u \in \mathcal{V}'_{\mathbf{H}}$ and exact coordinate weights $(r + 2)\alpha_r = 1$ on $E$, $T_v \setminus E$, and $B_{h, \ell}$ with zero off-diagonals.
  - **Lemma 3.3 (Completeness):** For even $r \ge 4$, $b_h \in \{0, \pm 2\}$, $\tau_{h,1} + \tau_{h,2} = -b_h$, and $(r/2 + 1)(-1) + (r/2)(+1) = -1$ cancels every coordinate block identically to $Z_\sigma = 0$.
  - **Lemma 3.4 (Soundness) & Theorem 1:** For any signing $\sigma$ and hyperedge $h \in E$, all $A'_v, C_{h',\ell}, U_{h',\ell}$ ($h' \ne h$) are orthogonal to $e_h$, and $\{h\}, \{T_v \setminus \{h\} : v \in h\}, B_{h,1}, B_{h,2}$ are pairwise disjoint by linearity of $\mathbf{H}$. Combining `Lemma 3.4` (`lem:column`), Lemma 1.3(3)–(4), and `Lemma 3.5` (`lem:scalar`, verified verbatim in `weaver2.tex` L448–496) gives $\|Z\|_2^2 \ge \|Z e_h\|_2^2 \ge \alpha_r^2 C_r = \beta_r^2$ with zero loss in $\beta_r$. Choosing $r = 4k^2 - 2$ large enough gives $\epsilon < 1 - \delta < \frac{\beta_r}{\sqrt{\alpha_r}} < 1$ over $\mathbb{Q}^{d'}$.
- **Section 4 (Proposition 4.1 Single-Column Barrier, `L175–191`):**
  - Verified over $\mathbb{C}^d$ under standard first-slot-linear inner product $\langle a, b \rangle = b^\dagger a$: $\mathbb{E}_\sigma[\|Z_\sigma u\|_2^2] \le \alpha$ together with $\|Z_\sigma u\|_2^2 \ge \alpha$ for all $\sigma \in \{\pm 1\}^m$ forces constant multilinear polynomial $\alpha$, hence $\|v_i\|_2^2 = \alpha$ on $S = \{i : \langle v_i, u \rangle \ne 0\}$ and $\operatorname{Re}\langle w_i, w_j \rangle = 0$ ($i \ne j$ in $S$) for $w_i = \langle u, v_i \rangle v_i$. Real-inner-product Pythagoras gives $1 = \|u\|_2^2 = \|\sum_{i \in S} w_i\|_2^2 = \sum_{i \in S} \|w_i\|_2^2 = \alpha < 1$, contradiction.

---

## 3. Independent Computational Verification

1. **Gate 1 Verifier (`notes/check-check-1.py`):**
   - Command: `.venv/bin/python -u targets/vagnozzi-2611.27740-ks2-hardness/notes/check-check-1.py`
   - Output: exit `0`, `ALL CHECKS PASSED.` (Suites 0–4).
   - AST inspection: `AST_FLOATS=[]`, `FLOAT_CALLS=[]`; `/` occurs only in `Path` joins (L9–11) and exact `Fraction / int` divisions (L426, L506). Non-circular.
2. **Independent Auditor Adversarial Stress Tests (zero-float Python):**
   - **TEST 1 (Simultaneous $b_h \in \{-2, 0, +2\}$ on $r = 14$ rational linear hypergraph, $d' = 619, m = 9904$):** Independently built $\mathcal{V}'_{\mathbf{H}}$ over $\mathbb{Q}^{619}$ (including both even and odd $j_v$), verified all $9,904$ outer products pairwise distinct, $\|v\|_2^2 = 1/16$, $\sum v v^\top = I_{619}$, and $Z_\sigma = 0$ identically (`PASS`).
   - **TEST 2 (Proposition 4.1 over complex tight frame in $\mathbb{Q}[i]^2$, $\alpha = 1/4$):** Independently verified complex unitary-rotation frame ($8$ vectors in $\mathbb{Q}[i]^2$, $\sum v v^\dagger = I_2$) against complex unit vector $u = (3/5, 4i/5)$ over all $256$ signings: exact mean $1/4$ and $\min_\sigma \|Z_\sigma u\|_2^2 = 0 < 1/4$ (`PASS`).

---

## 4. Final Verdict

**PASS (`written proof, internally audited`).** Ready for fresh `<1h` Gate 3 novelty clearance (`watch-1`, `watch-5`, `watch-6`, including `airr.science`, arXiv, GitHub, `rainwangphy/aftd-platform`, ECCC, complexity venues).
