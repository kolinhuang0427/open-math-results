# Independent Audit Report — `afm-1403.5961-cograph-hpart-bound` (Pro R1)

- **Auditor:** `@audit-2` (strictly blind Pro R1; read only primary source `tools/.arxiv_cache/eprint/1403.5961.src`, `TARGET.md`, `PROOF.md`, and `verify.py`; did not read `notes/`).
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Blocking defects:** `0`
- **Minor non-blocking nits:** `3` (`N1`–`N3`)
- **Verification command:** `.venv/bin/python -B -W error -u targets/afm-1403.5961-cograph-hpart-bound/verify.py` (exit `0`, empty stderr, `PASS`; pure-stdlib zero-float AST verified).

---

## 1. Audited Artifact & Primary-Source Digests (SHA-256)

| File | SHA-256 | Short |
|---|---|---|
| `targets/afm-1403.5961-cograph-hpart-bound/TARGET.md` | `1f1b8c65df4b724d94f1b7ffe383bb21ab7aa993d9367034da4b54f3a4a2710e` | `1f1b8c65` |
| `targets/afm-1403.5961-cograph-hpart-bound/PROOF.md` | `900a4bd9220d1d48a87526efb1a6ebfe8b465257ce30073ab3ad497b74c98390` | `900a4bd9` |
| `targets/afm-1403.5961-cograph-hpart-bound/verify.py` | `7be91f2b647704d252f657962790687b2d6647e8b0ce2263e78af717eed9ffd3` | `7be91f2b` |
| `tools/.arxiv_cache/eprint/1403.5961.src` | `490333eafc10dda8348a246c22e6c979295cce66952ecc90b03a7a46a27213fa` | `490333ea` |
| `1403.5961.src` -> `k3p3partition.tex` | `2a5b99702e1c5e1b962c350277641cfe0e5ca4c9d669701fd6885d137b72ef63` | `2a5b9970` |

---

## 2. Primary-Source Statement Fidelity

Verified verbatim against `arXiv:1403.5961v6` (`tools/.arxiv_cache/eprint/1403.5961.src` -> `k3p3partition.tex`, *Discrete Applied Mathematics* **190–191**:1–12, 2015):
- **`k3p3partition.tex` L2044–2047 (Section 5, *Further Work*):** Matches `TARGET.md` and `PROOF.md` verbatim: asking whether, given a finite sequence $(H_1, \dots, H_k)$ of cographs, one can compute the finite set $F$ of forbidden induced cographs for $(H_1, \dots, H_k)$-partitioning (*"It would be enough to prove a recursive bound on the size of the graphs in $F$"*).
- **Empty-part convention:** Consistent with Section 3 (`cographsection`) of `k3p3partition.tex`, where parts are allowed to be empty so the property is hereditary.

---

## 3. Line-by-Line Mathematical Audit

### 3.1 Degenerate Cases 1–2 & Step 1 (Finite Compositional Signatures, `PROOF.md` L13–59) — **SOUND**
- Degenerate cases $k = 0$ ($F = \{K_1\}$) and $\exists i: H_i = K_0$ ($F = \{K_0\}$, or $\{K_1\}$ on nonempty cographs) are exact. Assume $k \ge 1$ and $|V(H_i)| \ge 1$ for all $i$.
- $\mathrm{Sub}(H_i)$ has size $1 \le s_i \le 2^{|V(H_i)|} - 1$; $\mathrm{Prof}(\vec{H})$ has size $P = \prod_{i=1}^k 2^{s_i} \ge 2$; $\Sigma_{\vec{H}}(G) \subseteq \mathrm{Prof}(\vec{H})$ takes at most $N = 2^P \ge 4$ values and satisfies $1 \le |\Sigma_{\vec{H}}(G)| \le P$.
- **Property 2:** $G$ is $\vec{H}$-partitionable $\iff \exists (I_1, \dots, I_k) \in \Sigma_{\vec{H}}(G)$ with $[H_i] \notin I_i$ for all $i$. Exact.
- **Property 3 (Compositionality under $\sqcup$ and $\bowtie$):**
  - For $X \sqcup Y$, ordered $k$-partitions decompose bijectively into $(\pi_X, \pi_Y)$. For any $[S] \in \mathrm{Sub}(H_i)$ with connected components $A_1, \dots, A_c$ ($c \ge 1$), every induced copy of $S$ in $A \sqcup B$ sends each $A_q$ wholly into $A$ or wholly into $B$, and conversely disjoint induced copies of $\bigsqcup_{q \in J} A_q$ in $A$ and $\bigsqcup_{q \notin J} A_q$ in $B$ combine into an induced copy of $S$ in $A \sqcup B$ because neither $S$ nor $A \sqcup B$ has edges between the two sides; every nonempty component-union is an induced subgraph of $S \hookrightarrow_{\mathrm{ind}} H_i$, hence lies in $\mathrm{Sub}(H_i)$. Thus both individual profiles $\mathrm{prof}_{\vec{H}}$ and full signatures $\Sigma_{\vec{H}}$ compose cleanly under $\sqcup$.
  - For $X \bowtie Y$, graph complementation bijects $\mathrm{Sub}(H_i) \leftrightarrow \mathrm{Sub}(\overline{H_i})$ and reduces $S \hookrightarrow_{\mathrm{ind}} A \bowtie B$ to $\overline{S} \hookrightarrow_{\mathrm{ind}} \overline{A} \sqcup \overline{B}$, giving exact compositionality under $\bowtie$. (Holds even without requiring $H_i$ to be cographs.)

### 3.2 Step 2 (Cotree Height Bound $\le N - 1$, `PROOF.md` L61–75) — **SOUND**
- On any root-to-leaf path of a cotree $T$ of $M \in F(\vec{H})$ having $\ge N + 1$ nodes, Pigeonhole gives a strict descendant $v$ of $u$ with $\Sigma_{\vec{H}}(M_u) = \Sigma_{\vec{H}}(M_v)$.
- Replacing $T_u$ by $T_v$ (contracting the edge above $v$ if $u$ has a parent with the same label as $v$; or taking $M' = M_v$ directly if $u$ is the root) yields a cograph $M'$ isomorphic to the proper induced subgraph $M[V(M_v) \cup (V(M) \setminus V(M_u))]$ (strict containment holds since every internal node of $T$ has $\ge 2$ children, and all vertices of $V(M_u)$ share identical adjacencies to $V(M) \setminus V(M_u)$).
- Bottom-up compositionality (plus associativity of $\sqcup, \bowtie$) gives $\Sigma_{\vec{H}}(M') = \Sigma_{\vec{H}}(M)$, so $M'$ fails $\vec{H}$-partitionability, contradicting minimality of $M \in F(\vec{H})$. Hence height $\le N - 1$.

### 3.3 Step 3 (Cotree Branching Bound $\le R = hPN$, `PROOF.md` L77–105) — **SOUND**
- **Case 3a ($u$ labeled $\sqcup$):** If some signature $\sigma$ occurs $\ge h|\sigma| + 1$ times among the children $M_1, \dots, M_r$ of $u$, pick one copy $M_a$ and set $M_u^- = M_u - V(M_a)$. For any partition $\pi_u$ of $M_u^-$ with profile $\vec{p}_u$, the remaining $\ge h|\sigma|$ copies of $\sigma$ map into $|\sigma| \ge 1$ profiles, so Pigeonhole yields a single profile $\vec{p}^* = (I_1^*, \dots, I_k^*) \in \sigma$ realized on $h$ distinct children $M_{j_1}, \dots, M_{j_h}$ ($j_t \neq a$). Choosing $\pi_a$ on $M_a$ realizing $\vec{p}^*$ produces $\widehat{\pi}_u = \pi_u \cup \pi_a$ on $M_u$ with identical profile $\vec{p}_u$: any induced copy $K \cong S$ ($[S] \in \mathrm{Sub}(H_i)$) in $M_u[U_i \cup W_i]$ touching $M_a$ has $1 \le c \le |V(H_i)| \le h$ connected components, at most $h - 1$ of which lie outside $M_a$, leaving at least one $j^* \in \{j_1, \dots, j_h\}$ unused by the outside components; since $\mathcal{I}(M_a[W_i], H_i) = I_i^* = \mathcal{I}(M_{j^*}[U_i \cap V(M_{j^*})], H_i)$, the nonempty union $S_Q$ of components of $K$ inside $M_a$ embeds into $M_{j^*}[U_i \cap V(M_{j^*})]$ with zero cross-edges to the remaining components, reproducing $K$ inside $M_u^-[U_i]$.
- Thus $\Sigma_{\vec{H}}(M_u^-) \subseteq \Sigma_{\vec{H}}(M_u)$. By minimality of $M$, $M - V(M_a)$ has a valid $\vec{H}$-partition $\pi$; replacing its restriction on $M_u^-$ by $\widehat{\pi}_u$ on $M_u$ preserves the individual profile at $u$ and hence, by bottom-up profile compositionality, at the root $M$, yielding a valid $\vec{H}$-partition of $M$ — contradiction.
- **Case 3b ($u$ labeled $\bowtie$):** Complementation $M \mapsto \overline{M} \in F(\overline{\vec{H}})$ swaps $\sqcup \leftrightarrow \bowtie$ while preserving $h, s_i, P, N$, and signature multiplicities/sizes, reducing directly to Case 3a.
- Summing over all $\le N$ signatures $\sigma$ gives $r \le \sum_\sigma h|\sigma| \le hPN = R$ (see Nit `N2`).

### 3.4 Step 4 (Vertex Bound $B(\vec{H}) = R^{N-1}$ & Algorithm, `PROOF.md` L106–121) — **SOUND**
- Rooted tree of height $\le N - 1$ and branching $\le R$ has at most $R^{N-1}$ leaves, so $|V(M)| \le R^{N-1} = B(\vec{H})$ for all $M \in F(\vec{H})$.
- Heredity of both cographs and $\vec{H}$-partitionability guarantees the finite enumeration + single-vertex-deletion minimality filter computes $F(\vec{H})$ exactly and characterizes $\vec{H}$-partitionable cographs.

---

## 4. Computational Verification & Clean-Room Checks

1. **Author's `verify.py`:**
   - AST inspection: `4339` nodes, pure stdlib (`ast`, `itertools`, `sys`), `0` floats, `0` `/`, `0` `//`, `0` `**`, `0` `%`, `14` assertions, trailing newlines confirmed on `TARGET.md`, `PROOF.md`, and `verify.py`.
   - Execution: `.venv/bin/python -B -W error -u targets/afm-1403.5961-cograph-hpart-bound/verify.py` -> exit `0`, empty stderr, `AST_BAD: []`, Tests 1–3 PASS, `PASS`.
2. **Independent clean-room verification (beyond `verify.py`):**
   - Verified **Case 3b (`bowtie` join) branching reduction** directly by brute-force partition enumeration on co-disconnected tuples $(P_3, \overline{K_2})$ ($h = 3, |\Sigma(K_1)| = 2$, confirming $\Sigma(K_6) \subseteq \Sigma(K_7)$ and $\Sigma(K_6 \sqcup K_2) \subseteq \Sigma(K_7 \sqcup K_2)$) and $(K_3, P_3)$ ($\Sigma(K_6) \subseteq \Sigma(K_7)$).
   - Verified Remark 2's non-heredity flaw (`N1`): for nonempty-parts $(K_2, K_2)$, $K_2$ passes while induced subgraph $K_1$ fails.

---

## 5. Minor Non-Blocking Nits

- **`N1` (`PROOF.md` L128, Remark 2 — nonempty-parts variant is not hereditary):** Remark 2 claims requiring all parts $V_i$ to be nonempty yields the exact same forbidden-induced-subgraph bound $|V(M)| \le R^{N-1}$ via Steps 1–4. For $k \ge 2$, nonempty-parts $\vec{H}$-partitionability is **not hereditary** (e.g., for $(K_2, K_2)$, $K_2$ is partitionable into two nonempty independent sets while its induced subgraph $K_1$ is not; on $|V(G)| \ge k$ with all $|V(H_i)| \ge 2$, it simply agrees with possibly-empty-parts partitionability, and if any $H_i = K_1$ no graph passes). Non-blocking because Remark 2 is an unnumbered post-theorem remark unused by the Theorem or Steps 1–4.
- **`N2` (`PROOF.md` L102 — factor-of-2 slack in $R$):** $\sum_{\sigma \subseteq \mathrm{Prof}(\vec{H})} h|\sigma| = hP \cdot 2^{P-1} = \frac{1}{2} hPN < hPN = R$; valid upper bound.
- **`N3` (`verify.py` L16 docstring & Case 3b scope):** `verify.py` L16 docstring mentions checking `(K3, P3)` up to `n = 7`, whereas L581 checks up to `n = 6` (consistent with `PROOF.md` Remark 3); Step 3 branching is tested only on `sqcup` in `verify.py` (Case 3b `bowtie` verified in our clean-room run).

---

## 6. Gate 3 Novelty Verification Caveats (For Watcher)

1. **Check general MSO / tree-automata / clique-width obstruction-computability literature (important!):** `PROOF.md` Remark 1 notes the tree-automaton connection on cotrees. Gate 3 should specifically check whether any paper (`1990–2026`) already established a general computable / recursive size bound for minimal forbidden induced subgraphs of MSO-definable (or finite-state / $(H_1, \dots, H_k)$-partitionable) hereditary classes of cographs (checking Courcelle, Oum, Engelfriet, Damaschke, Ding, Rao, Lozin, Korpelainen, Feder–Hell–Klein–Nogueira–Protti, Bravo–Klein–Nogueira–Protti–Sampaio, Abu-Khzam, Feghali, Müller, Dabrowski, Paulusma, Chudnovsky, Spirkl, Korhonen, Kwon, Lagoutte, etc.).
2. **Check unread Gate 1 residual & *DAM* 190–191 VoR:** Inspect `arXiv:1407.1706` (*DM* 2018, Perret du Cray–Sau) and confirm *DAM* **190–191**:1–12 (2015, `doi:10.1016/j.dam.2015.03.015`) print wording matches `arXiv:1403.5961v6` Section 5.
