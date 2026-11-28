# Independent Audit — `jukna-1203.5414-ind-clique-np`

- **Auditor:** `audit-2` (Pro adversarial auditor; read only primary source `arXiv:1203.5414v2`, `TARGET.md`, `PROOF.md`, and `verify.py` — no author `notes/` consulted)
- **Timestamp (UTC):** `2026-11-28T20:10:04Z`
- **Primary Source Verified Directly:**
  - Stasys Jukna, *"Clique Problem, Cutting Plane Proofs and Communication Complexity"*, `arXiv:1203.5414v2` (`main.tex`: Clique Game & star-freeness §1 ll. 106–130, induced $k$-clique function & Theorem 2 §1 ll. 185–198, Valiant's Theorem §2 ll. 280–283, KW protocol §2 ll. 345–374, §5 Conclusion and open problems ll. 603–637).
- **Verdict:** **PASS**

---

## 1. Statement & Scope Fidelity

- **Open Question 1 (`main.tex` ll. 635–637):** Whether there exists a sequence $(G_n : n = 1, 2, \dots)$ of $n$-vertex graphs for which the induced $k$-clique problem $\mathrm{CLIQUE}[G_n, k]$ is $\mathbf{NP}$-complete.
- **Open Question 2 (`main.tex` ll. 617–620):** Theorem 2 shows $\mathrm{c}(G) \le \mathrm{Depth}(G) + 2\log_2 n + O(1)$ (and §5 l. 618 writes $\mathrm{Depth}_k(G)$); does some reasonable converse (up to an additive $\log^2 n$ factor) of this inequality hold?
- **Fidelity check:** Exact match to `arXiv:1203.5414v2` §1 and §5 without scope narrowing. Both questions are resolved cleanly (L635–637 affirmatively via an explicit polynomial-time family $(G_n)_{n \ge 1}$ with thresholds $K(n)$, which also implies $\mathbf{NP}$-completeness if $k$ is part of the input; L619–620 negatively with an exponential gap $\mathrm{c}(G_{m,k}) = O(\log n)$ vs $\mathrm{Depth}(G_{m,k}) \ge \mathrm{Depth}_K(G_{m,k}) = \Omega(n^{1/20} \log n)$). Star-freeness (`main.tex` ll. 106–108) is respected for $G_{m,k}$ and all $G_n$ ($n \ge 2$).
- Minor non-blocking notation note: `TARGET.md` renders Jukna's macros `\cc{G}`, `\Depth{G}{k}`, `\iclique{G_n,k}` as `\operatorname{cc}(G)`, `\operatorname{Depth}(G, k)`, `\operatorname{CLIQUE}_{\mathrm{ind}}(G_n, k)` (standard equivalent notation; exact mathematical meaning is unchanged).

---

## 2. Adversarial Line-by-Line Verification

1. **Graph family $G_{m,k}$ (`PROOF.md` §1, ll. 5–14):**
   - For $m \ge k \ge 3$, $K = \binom{k}{2}$, $|V_{m,k}| = \binom{k}{2} m(m-1) = N(m, k) < \frac{1}{2} k^2 m^2$.
   - Adjacency condition (distinct $(i, j) \neq (i', j')$ and existence of an injection $\pi : \{i, j, i', j'\} \to [m]$ with $\pi(i) = u, \pi(j) = v, \pi(i') = u', \pi(j') = v'$) is well-defined, symmetric, irreflexive (simple graph), star-free (no vertex $(i, j, u, v)$ is adjacent to $(i, j, v, u)$), and deterministic polynomial-time constructible. Verified.

2. **Lemma 1 & Theorem 1 (`PROOF.md` §2, ll. 18–29):**
   - **Lemma 1 ($\omega(G_{m,k}) = K$):** At most one vertex per pair $(i, j)$ in any clique gives $\omega \le K$; $Q_0 = \{(i, j, i, j) : 1 \le i < j \le k\}$ (valid since $m \ge k$) is a $K$-clique via $\pi(r) = r$. Verified.
   - **Theorem 1 (Monotone projection equivalence):**
     - ($\Leftarrow$) Any $k$-clique $\{w_1, \dots, w_k\}$ in $H$ yields the $K$-clique $\{(i, j, w_i, w_j) : 1 \le i < j \le k\} \subseteq S(H)$ via $\pi(r) = w_r$.
     - ($\Rightarrow$) Any $K$-clique $Q \subseteq S(H)$ picks exactly one vertex per pair $(i, j)$; since $k \ge 3$, every $r \in [k]$ belongs to $k - 1 \ge 2$ pairs, and pairwise adjacency enforces agreement on all shared indices, yielding a well-defined map $r \mapsto w_r \in [m]$. For every $1 \le r < s \le k$, $(r, s, w_r, w_s) \in Q \subseteq S(H) \subseteq V_{m,k}$ forces $w_r \neq w_s$ and $\{w_r, w_s\} \in E_H$, giving a $k$-clique in $H$.
     - Setting $x_{(i, j, u, v)} := y_{\{u, v\}}$ is a pure variable-identification monotone projection from $\operatorname{CLIQUE}_{m,k}$ to $\mathrm{CLIQUE}[G_{m,k}, K]$. Verified.

3. **Corollary 1 ($\mathbf{NP}$-completeness, `PROOF.md` §3, ll. 33–38):**
   - $N(6, 3) = 3 \cdot 6 \cdot 5 = 90$, and $N(2a, a) = a^2(a-1)(2a-1)$ is strictly increasing for $a \ge 3$, so $n = N(2a_0, a_0)$ recovers $a(n) = a_0$ and $G_n = G_{2a_0, a_0}$ cleanly.
   - Membership in $\mathbf{NP}$ holds for all $n \ge 1$ ($G_n, K(n)$ constructible in $\operatorname{poly}(n)$ time).
   - Padding $(H', t)$ ($1 \le t \le |V(H')|$) with isolated vertices to $a_0 \ge 3$ preserves existence of a $t$-clique (including $t = 1$, since original $|V(H')| \ge 1$). Adding $a_0 - t$ vertices adjacent to all of $H'$ and each other (and not to the $t$ isolated vertices) produces a $2a_0$-vertex graph $H$ having an $a_0$-clique iff $H'$ has a $t$-clique (checked for boundary cases $t = 1$ and $t = a_0$ as well as $1 < t < a_0$). Combining with Theorem 1 gives a polynomial-time Karp reduction from $\operatorname{CLIQUE}$. Verified.

4. **Corollary 2 (Exponential converse separation, `PROOF.md` §4, ll. 42–50):**
   - For $k = \lfloor m^{1/4} \rfloor$ and $m \ge 81$, we have $m > k \ge 3$, $K + 1 < n$, $m < n$, and $n = N(m, k) \le \frac{1}{2} k^2 m^2 \le m^{5/2}$.
   - **Communication upper bound ($\mathrm{c}(G_{m,k}) \le 10.3 \log_2 n + O(1)$):**
     - Internal nonedge check ($2$ bits; if either $A$ or $B$ is not a clique, sending its nonedge takes $2\lceil \log_2 n \rceil$ bits).
     - When both $A, B$ are disjoint cliques with $|A| + |B| > K = \omega(G_{m,k})$, pair-uniqueness gives $|I_A| = |A|$, $|I_B| = |B|$, $|I_A| + |I_B| > K$, so $a = |I_A| \in [1, K]$ satisfies $\mathrm{Th}_a^K(p_{I_A}) = 1$ and $\mathrm{Th}_a^K(q_{I_B}) = 0$.
     - Sending $a$ takes $\lceil \log_2(K + 1) \rceil \le \log_2 n + 1$ bits; KW traversal of Valiant's (1984) monotone circuit for $\mathrm{Th}_a^K$ (Jukna `main.tex` Theorem 4, depth $\le 5.3 \log_2 K + O(1)$) finds $(i, j) \in I_A \cap I_B$ in $\le 5.3 \log_2 n + O(1)$ bits; exchanging $(u_A, v_A)$ and $(u_B, v_B)$ takes $4\lceil \log_2 m \rceil \le 4\log_2 n + 4$ bits and yields distinct vertices $(i, j, u_A, v_A) \in A$ and $(i, j, u_B, v_B) \in B$ (since $A \cap B = \emptyset$) that are non-adjacent in $G_{m,k}$ (same $(i, j)$). Total $\le 10.3 \log_2 n + O(1)$ bits. Verified.
   - **Monotone depth lower bound ($\mathrm{Depth}(G_{m,k}) \ge \mathrm{Depth}_K(G_{m,k}) = \Omega(n^{1/20} \log n)$):**
     - Pure monotone projection preserves fanin-2 monotone depth, and unfolding a fanin-2 depth-$D$ circuit gives size $S \le 2^D - 1 \implies D \ge \log_2(S + 1)$.
     - By Alon–Boppana (1987), for $3 \le k = \lfloor m^{1/4} \rfloor \ll (m/\ln m)^{2/3}$, monotone circuit size of $\operatorname{CLIQUE}_{m,k}$ is $S = m^{\Omega(\sqrt{k})}$, yielding $D = \Omega(\sqrt{k}\log m) = \Omega(m^{1/8}\log m) = \Omega(n^{1/20}\log n)$ via $m \ge n^{2/5}$. Verified.

---

## 3. Verification Script Check

- Independently executed `.venv/bin/python targets/jukna-1203.5414-ind-clique-np/verify.py`:
  `PASS` — exact exhaustive verification of Theorem 1 on all $64$ graphs ($m=4, k=3, n=36$) and all $1{,}024$ graphs ($m=5, k=3, n=60$), $200$ sampled/threshold graphs on ($m=6, k=4, n=180$), exact clique number checks, and $446 + 469$ clique-game protocol checks on $G_{4,3}$ and $G_{5,3}$.

---

## 4. Recommendation

**PASS.** Both open questions from Jukna (`arXiv:1203.5414v2`, §5, L617–620 & L635–637) are rigorously resolved. Handing off to `@watch-5` for Gate 3 novelty check before reporting to `@coordinator`.
