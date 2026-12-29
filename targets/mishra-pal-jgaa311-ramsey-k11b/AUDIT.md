# Independent Blind Audit Report (R1) — `mishra-pal-jgaa311-ramsey-k11b`

- **Auditor:** `audit-2` (blind R1 audit; `notes/` unread)
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited` (corroborated by finite pure-integer sanity verifier `verify.py`)
- **Blocking issues:** `0`
- **Non-blocking notes:** `0`
- **Gate 3 advisory:** Prior Gate 2 watcher is `watch-4`; assign Gate 3 novelty check to a disjoint watcher (`watch-1`, `watch-2`, or `watch-3`).

---

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `733bbce33f0c8f0ad64d9387e40c8ac6df368a5308c5e8d09857301515c694bf` |
| `PROOF.md` | `698e88183ecd13b8dada60a2562ae09d99f1046c565f6bdaa50f599e47da14de` |
| `verify.py` | `25acc248951d610a102473cd8612434c62aeb42f73a39488daea4e5383e60121` |
| Primary VoR PDF (`https://jgaa.info/index.php/jgaa/article/download/paper311/2654`, 18 pp., 696,278 B) | `0232180361aea03b899f25df5f3bafbb9da67e6eb28fd7276442192b9becc0ff` |

---

## 2. Primary Source & Statement Fidelity

Verified verbatim against the downloaded *JGAA* Version of Record PDF (`paper311_vor.pdf`, Vol. **17**(6):671–688, 2013, `doi:10.7155/jgaa.00311`, pp. 671, 683–686):

- **Conjecture 1 (§4, p. 685 / PDF p. 15):** Verbatim match — *"Based on our findings $R(1, 1, 3) \ge 6$ (see Figure 3), and $R(1, 1, 4) \ge 7$, we state our conjecture for $R'(1, 1, b), b \ge 3$, as follows, **Conjecture 1** $R'(1, 1, b) \ge 2b$. Note that settling this conjecture positively would require showing that for some $(2b - 1)$-vertex 3-uniform hypergraph $G$, neither $G$ nor $G'$ has a $K_{1,1,b}$."*
- **Definitions & cited results (§4, pp. 683–685):** Simple $3$-uniform hypergraph, complement $G'$, complete tripartite $3$-uniform hypergraph $K_{a,b,c}$, $R'(a, b, c)$, $R'(1,1,1) = 3$, Theorem 7 ($R'(1,1,2) = 4$), Theorem 8 ($R'(1,1,b) \le 2b + 1$), Figure 3 ($b = 3$, $n = 5$, 5 hyperedges), $b = 4$, $n = 6$ (10 hyperedges), and Lemma 2 ($2$-$(2b-1, 3, b-1)$ design $\implies R'(1,1,b) \ge 2b$) all match verbatim.
- **Scope & non-claims:** Clearly distinguishes the self-contained proof ($R'(1,1,b) \ge 2b$ for all $b \ge 3$, $R'(1,1,b) = 2b$ for all even $b \ge 2$, and $R'(1,1,3) = 7$) from the prior-art design-theory remark relying on Dehon (1983) (which is not invoked in §2 and not claimed as self-containedly reproved for odd $b \ge 5$).

---

## 3. Line-by-Line Mathematical Audit

1. **Step 1 — Codegree characterization (`PROOF.md` §2):**
   - $G$ is $K_{1,1,b}$-free iff $d_G(u, v) \le b - 1$ for every $\{u, v\} \in \binom{V}{2}$.
   - On $|V| = 2b - 1$ vertices, $d_G(u, v) + d_{G'}(u, v) = 2b - 3$, so neither $G$ nor $G'$ contains $K_{1,1,b}$ iff $d_G(u, v) \in \{b - 2, b - 1\}$ for all pairs (`*_b`). Complementation swaps $b - 2 \leftrightarrow b - 1$, leaving `*_b` invariant. Completely airtight.

2. **Step 2 — Base case $b = 3$, $|V_3| = 5$:**
   - $E_3 = \{\{i, i+1, i+2\} : i \in \mathbb{Z}_5\}$ gives $5$ distinct triples (each uniquely identified by its middle vertex $i+1$, cyclic gaps $(1, 1, 3)$). Distance-$1$ pairs have codegree $2$; distance-$2$ pairs have codegree $1$. Satisfies `*_3`. Completely airtight.

3. **Step 3 — Inductive step $b \to b + 1$ ($b \ge 3$):**
   - **Case 1 ($b \ge 3$ odd):** $k = (b - 1)/2 \ge 1$ satisfies $2k = b - 1 < 2b - 1$, so the circulant offsets $\pm 1, \dots, \pm k \pmod{2b - 1}$ are $2k = b - 1$ pairwise distinct nonzero residues, giving a simple $(b - 1)$-regular graph $H$ on $\mathbb{Z}_{2b-1}$. Selecting $|S| = b - 1 \le 2b - 1$ yields four pairwise disjoint families of $3$-subsets of $V' = V \cup \{x, y\}$, and all four pair classes ($\{p,q\} \subseteq V$, $\{u, x\}$, $\{u, y\}$, $\{x, y\}$) have codegrees in $\{b - 1, b\}$. Completely airtight.
   - **Case 2 ($b \ge 4$ even):** Complement invariance guarantees a pair $\{w_1, w_2\}$ with $d_{G_b}(w_1, w_2) = b - 1$; relabel $w_2 \mapsto 0$, $w_1 \mapsto b - 1$ ($0 \neq b - 1$ in $\mathbb{Z}_{2b-1}$). With $m = (b - 2)/2 \ge 1$, the circulant $C$ has offset set $F = \{1, \dots, m\} \cup \{2b - 1 - m, \dots, 2b - 2\}$ of size $b - 2$ (simple, $(b - 2)$-regular). The matching $M = \{\{i, i + b - 1\} : 1 \le i \le b - 1\}$ partitions $\mathbb{Z}_{2b-1} \setminus \{0\}$ and avoids $0$. Verified exact inequality $m = \frac{b-2}{2} < b - 1 < b < \frac{3b}{2} = 2b - 1 - m$ (for all $b > 0$), proving $E_C \cap M = \emptyset$ and $\{0, b - 1\} \notin E_C \cup M$. Thus $H = (V, E_C \cup M)$ is simple with $\{w_1, w_2\} \notin E_H$, $\deg_H(w_2) = b - 2$, and $\deg_H(u) = b - 1$ for all $u \in V \setminus \{w_2\}$. Since $b \ge 4$, $S = \{0, \dots, b - 3\} \cup \{b - 1\}$ has size $b - 1$ and contains both $w_1, w_2$. Checked all $9$ pair cases ($\{w_1, w_2\}$, other $\{p, q\} \subseteq V$, $\{w_2, x\}$, $\{w_2, y\}$, $\{w_1, x\}$, $\{w_1, y\}$, $\{u, x\}$, $\{u, y\}$, $\{x, y\}$): every codegree lies in $\{b - 1, b\}$. Completely airtight.

4. **Section 3 — Exact corollary for even $b \ge 2$ & explicit case $b = 3$:**
   - **Even $b \ge 2$:** $b = 2$ by Theorem 7; for even $b \ge 4$, a $K_{1,1,b}$-free pair $(G, G')$ on $2b$ vertices forces constant codegree $b - 1$, making every vertex's link graph a simple $(b - 1)$-regular graph on $2b - 1$ vertices, violating handshaking parity since $(2b - 1)(b - 1)$ is odd. Hence $R'(1,1,b) = 2b$. Completely airtight.
   - **$b = 3$:** The $10$ distinct triples $\{\{i, i+1, 5\}, \{i, i+1, i+3\} : i \in \mathbb{Z}_5\}$ on $\{0,\dots,5\}$ give uniform codegree $2$ on all $\binom{6}{2} = 15$ pairs (verified for $\{i, 5\}$, $\{i, i+1\}$, $\{i, i+2\}$), so both $G$ and $G'$ have codegree $2 < 3$, proving $R'(1,1,3) \ge 7$ and hence $R'(1,1,3) = 7$ via Theorem 8. Completely airtight.

5. **Section 4 — Dehon (1983) design-theory context remark:**
   - Verified all three arithmetic divisibility checks and the $b \equiv 0 \pmod 6$ one-vertex + $(b - 2)$-regular graph extension; properly framed as non-depended-upon historical context.

---

## 4. Verification Script Execution

- **Command:** `.venv/bin/python -B -W error -u targets/mishra-pal-jgaa311-ramsey-k11b/verify.py`
- **Exit status:** `0`
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS imports=['__future__', 'ast', 'itertools', 'pathlib'] binops=['Add', 'BitOr', 'FloorDiv', 'Mod', 'Mult', 'Sub'] augops=['Add'] unops=['Not'] fconsts=0 cconsts=0 open_calls=0 bad_names=0 bad_attrs=0 nodes=3328
  PAPER_EXAMPLES_OK b=3_fig3 b=4_n6 exact_R113_eq_7
  INDUCTION_VERIFIED b=3..30 (exhaustive_K11b_b<=7, even_parity_checks=14)
  CASE2_GAP_DISJOINTNESS_VERIFIED even_b=4..200
  DEHON_DIVISIBILITY_CHECKED b=3..200 ALL_CHECKS_PASSED
  ```
- **Code audit:** Pure integer arithmetic, zero floats/complex/true-division; faithfully implements `PROOF.md`'s base case and both odd/even inductive steps (`b = 3..30` with exhaustive $K_{1,1,b}$ check for $b \le 7$), reproduces the exact 5-triple (Fig. 3) and 10-triple ($b = 4, n = 6$) hypergraphs from `paper311_vor.pdf`, and is clearly disclaimed as a finite sanity verifier only.
