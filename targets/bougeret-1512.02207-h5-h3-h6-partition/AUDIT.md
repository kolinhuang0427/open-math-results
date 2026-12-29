# Independent Audit Report — `bougeret-1512.02207-h5-h3-h6-partition` (Pro R1)

- **Auditor:** `@audit-2` (strictly blind Pro R1; read only primary source `tools/.arxiv_cache/eprint/1512.02207.src`, `TARGET.md`, `PROOF.md`, and `verify.py`; did not read `notes/`).
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Blocking defects:** `0`
- **Minor non-blocking nits:** `1` (`N1`, Remark 2 wording on $p_1$)
- **Verification command:** `.venv/bin/python -B -W error -u targets/bougeret-1512.02207-h5-h3-h6-partition/verify.py` (exit `0`, empty stderr, `PASS`; pure-stdlib zero-float AST verified).

---

## 1. Audited Artifact & Primary-Source Digests (SHA-256)

| File | SHA-256 | Short |
|---|---|---|
| `targets/bougeret-1512.02207-h5-h3-h6-partition/TARGET.md` | `547944c834bc11c3c6621e28b35b1af765efa6bf428c5205e7845e341788abcf` | `547944c8` |
| `targets/bougeret-1512.02207-h5-h3-h6-partition/PROOF.md` | `1c83ae495314b57cf4d02e5eb5a217f592b985b43a62b45e3e19961a8431eee6` | `1c83ae49` |
| `targets/bougeret-1512.02207-h5-h3-h6-partition/verify.py` | `eedb6bb3eda14e22dc1b12b15c26966ea6e4907c54ab81e0374a0f65ad0d6a33` | `eedb6bb3` |
| `tools/.arxiv_cache/eprint/1512.02207.src` | `b93838c8a699fb800a31f28c1cb467c49b7b41653fc3ebcff55eb202e0d2bd9c` | `b93838c8` |
| `1512.02207.src` -> `p3k3.tex` | `839a91fb07eb99ed5520f55a972e4336139e0f964b745fbbd74668bc4564f19c` | `839a91fb` |

---

## 2. Primary-Source Statement Fidelity

Verified verbatim against `arXiv:1512.02207v1` (`tools/.arxiv_cache/eprint/1512.02207.src` -> `p3k3.tex` & `smallGraphs.pdf`, published in *Discrete Applied Mathematics* **217**:438–445, 2017):
- **`p3k3.tex` L85–89 & `smallGraphs.pdf`:** Confirms *partitionable* means vertex-partitionable into a $P_3$-free part (disjoint union of cliques, blue) and a $K_3$-free part (triangle-free, red), and visually confirms *butterfly* in `smallGraphs.pdf` is two triangles sharing exactly one vertex (5 vertices, 6 edges); $K_4^-$ is the diamond (4 vertices, 5 edges).
- **`p3k3.tex` L156–169 (`Theorem \ref{main}`):** Confirms exact definitions of $h_3$ (`\label{g}`), $h_5$ (`\label{c}`), and $h_6$ (`\label{d}`).
- **`p3k3.tex` L730–766 (Section 4, `Table \ref{tab:intersection}`):** Matches `TARGET.md` and `PROOF.md` verbatim: the sole two open `?` cells are $h_5 \cap h_3$ (L753) and $h_5 \cap h_6$ (L755), both contained in $(K_4, K_4^-, C_4, \text{butterfly})$-free graphs with $\Delta \le 4$ (also matching the commented-out conjecture at L737–739, which the Theorem strictly strengthens by dropping $C_4$-freeness).

---

## 3. Line-by-Line Mathematical Audit

- **Step 1 (Triangles are pairwise vertex-disjoint, `PROOF.md` L27–35) — SOUND:** Two distinct triangles $T_i, T_j$ sharing $2$ vertices induce $K_4^-$ or $K_4$; sharing $1$ vertex with a cross-edge creates two triangles sharing $2$ vertices (Case 1a), and with no cross-edges induces a butterfly. Thus $\mathcal{T} = \{T_1, \dots, T_m\}$ are pairwise vertex-disjoint.
- **Step 2 (Inter-triangle graph $H'$ has $\Delta(H') \le 2$, `PROOF.md` L37–46) — SOUND:** $m = 0$ is immediate ($B = \emptyset, R = V$, or $B = \{v\}, R = V \setminus \{v\}$ if nonempty $B$ is desired). For $m \ge 1$, removing all intra-triangle edges from $G[U]$ ($U = \bigcup_{i=1}^m T_i$, $|U| = 3m$) reduces every $u \in U$'s degree by exactly $2$, so $\Delta(H') \le \Delta(G) - 2 \le 2$, decomposing $H'$ into paths $P_\ell$ ($\ell \ge 1$) and cycles $C_\ell$ ($\ell \ge 3$).
- **Step 3 (Connected partition $\mathcal{Q}$ of $U$ into parts of size $\in \{1, 2, 3\}$, `PROOF.md` L48–58) — SOUND:** Splitting each component of length $\ell = 1$ into $\{v_0\}$, $\ell = 2k$ into $k$ consecutive pairs, and $\ell = 2k+1$ ($k \ge 1$) into $\{v_0, v_1, v_2\}$ plus $k - 1$ consecutive pairs yields a partition $\mathcal{Q} = \{Q_1, \dots, Q_s\}$ of $U$ where $1 \le |Q_j| \le 3$, every vertex in a part of size $\ge 2$ has an $H'$-neighbor in the same part, and every vertex in a part of size $1$ has $\deg_{H'}(u) = 0$.
- **Step 4 (Hall's Marriage Theorem on $F = (\mathcal{T}, \mathcal{Q})$, `PROOF.md` L60–68) — SOUND:** For any $\mathcal{S} \subseteq \mathcal{T}$, $W = \bigcup_{T \in \mathcal{S}} T$ has $|W| = 3|\mathcal{S}|$ and is covered by $\bigcup_{Q \in N_F(\mathcal{S})} Q$, whose union has size $\le 3|N_F(\mathcal{S})|$. Dividing by $3$ gives $|N_F(\mathcal{S})| \ge |\mathcal{S}|$, so Hall's theorem yields an injective $\varphi : \{1, \dots, m\} \to \{1, \dots, s\}$ with $T_i \cap Q_{\varphi(i)} \neq \emptyset$ for all $i$.
- **Step 5 (Partition $(B, R)$ and verification, `PROOF.md` L70–85) — SOUND:** Choosing $b_i \in T_i \cap Q_{\varphi(i)}$ and setting $B = \{b_1, \dots, b_m\}$, $R = V \setminus B$ gives $|B \cap T_i| = 1$ and $|B \cap Q_j| \le 1$.
  - Every neighbor of $b_i$ in $G[B]$ lies in a distinct triangle $T_{i'}$ ($i' \neq i$), so $\deg_{G[B]}(b_i) = \deg_{H'[B]}(b_i)$. If $|Q_{\varphi(i)}| = 1$, $\deg_{H'}(b_i) = 0$; if $|Q_{\varphi(i)}| \ge 2$, $b_i$ has an $H'$-neighbor $w \in Q_{\varphi(i)} \setminus \{b_i\}$, and $|B \cap Q_{\varphi(i)}| \le 1$ forces $w \notin B$, so $\deg_{G[B]}(b_i) \le \deg_{H'}(b_i) - 1 \le 1$. Hence $\Delta(G[B]) \le 1$ (disjoint union of $K_1, K_2$, hence $P_3$-free).
  - Since $\mathcal{T}$ comprises all triangles of $G$ and every $T_i$ meets $B$, $G[R]$ is $K_3$-free.
- **Corollary & algorithmic remark (`L11–20, L93`):** Both $h_5 \cap h_3$ and $h_5 \cap h_6$ are contained in $(K_4, K_4^-, \text{butterfly})$-free graphs with $\Delta \le 4$, and the construction runs in $O(n + m\sqrt{m})$ polynomial time.

---

## 4. Computational Verification & Clean-Room Checks

1. **Author's `verify.py`:**
   - AST inspection: `4116` nodes, pure stdlib (`ast`, `random`, `sys`), `0` floats, `0` `/`, `0` `//`, `0` `**`, `0` `%`, `12` assertions, trailing newlines confirmed on `TARGET.md`, `PROOF.md`, and `verify.py`.
   - Execution: `.venv/bin/python -B -W error -u targets/bougeret-1512.02207-h5-h3-h6-partition/verify.py` -> exit `0`, empty stderr, `AST_BAD: []`, Tests 1–3 PASS (`325` random graphs, `200` exhaustive Hall checks, `9` 4-regular graphs, `4tri_C4C8` non-3-colorable), `PASS`.
2. **Independent clean-room check:**
   - Verified `4tri_C4C8` independently: 4-regular on 12 vertices, exact 4 pairwise vertex-disjoint triangles (hence $(K_4, K_4^-, \text{butterfly})$-free), non-3-colorable by exhaustive $6^3$ search, with valid partition $B = \{0, 3, 7, 9\}$ ($\Delta(G[B]) = 0 \le 1$) and triangle-free $R$.

---

## 5. Minor Non-Blocking Nits

- **`N1` (`PROOF.md` L94, Remark 2 wording on $p_1$):** Remark 2 says *"Unlike $p_1$ and $p_2$ in `arXiv:1512.02207v1`, this class contains non-$3$-colorable graphs"*. In `p3k3.tex` L774–785, $p_2$ is $3$-colorable (`(0,0,0)`-colorable), whereas $p_1$ is **`(1, 0, 0)`-colorable**, which already contains non-$3$-colorable graphs (such as $K_4$). Completely non-blocking (trailing remark only).

---

## 6. Gate 3 Novelty Verification Caveats (For Watcher)

1. **Check published *DAM* **217**:438–445 (2017, `doi:10.1016/j.dam.2016.10.004`) VoR Table 1:** `arXiv:1512.02207v1` was submitted Dec 2015 while *DAM* accepted the paper Oct 2016; verify (if accessible) whether the published *DAM* 217 Table 1 still retained both `?` entries ($h_5 \cap h_3$ and $h_5 \cap h_6$).
2. **Check Gate 1 residuals & defective-transversal / coloring literature (`2015–2026`):** Check Carl Feghali's 2016 Durham PhD thesis, `arXiv:1407.1706` (*DM* 2018), OpenAlex's 6th citer of `W2291488300`, and literature on $(1, \text{triangle-free})$-partitioning or defective transversals of $\Delta \le 2$ graphs with blocks of size $3$ (Bougeret, Ochem, Feghali, Abu-Khzam, Müller, Santra, Mishra, Haxell, Aharoni, Berger, Borodin, Kostochka, Bernshteyn, Stiebitz) to confirm no prior proof closed these two Table 1 cells.
