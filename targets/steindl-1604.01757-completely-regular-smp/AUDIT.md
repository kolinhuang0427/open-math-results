# Adversarial Audit Report — `targets/steindl-1604.01757-completely-regular-smp/`

- **Auditor:** `audit-1`
- **Verdict:** **PASS**
- **Target:** Markus Steindl, *"On semigroups with PSPACE-complete subpower membership problem"*, `arXiv:1604.01757v1` (Apr 5, 2016; `tools/.arxiv_cache/eprint/1604.01757/main.tex` §6 *Conclusion*, lines 1565–1578; shortened journal version *J. Aust. Math. Soc.* **106**(1):127–142, 2019, `DOI:10.1017/S1446788718000010`), and Steindl's 2015 JKU Linz PhD thesis (*Computational Complexity of the Subpower Membership Problem for Semigroups*, cited at `main.tex` L1642–1647).
- **Audited Artifacts:**
  - `targets/steindl-1604.01757-completely-regular-smp/TARGET.md`
  - `targets/steindl-1604.01757-completely-regular-smp/PROOF.md`
  - `targets/steindl-1604.01757-completely-regular-smp/verify.py`
  - `targets/steindl-1604.01757-completely-regular-smp/notes/check-check-2.md`
  - `targets/steindl-1604.01757-completely-regular-smp/notes/novelty-gate2-watch-6.md`
  - Primary source: `tools/.arxiv_cache/eprint/1604.01757/main.tex`.

---

## 1. Primary-Source & Definition Fidelity

Directly verified against `tools/.arxiv_cache/eprint/1604.01757/main.tex` and web/publisher records:
- **Open-problem quotes (`TARGET.md` L14–18, `PROOF.md` L13–17):** Match `main.tex` §6 *Conclusion* lines 1565–1578 verbatim (including Steindl's 9-element monoid $S^1$ for $S = \mathcal{M}(\mathbb{Z}_2; [2], [2]; \left(\begin{smallmatrix} 1 & 1 \\ 1 & c \end{smallmatrix}\right))$).
- **Subsemigroup semantics (`PROOF.md` L26):** Matches `main.tex` L281–283, L425, and L1469 ($\langle A \rangle = A^+$, with $(\mathbf{1}, \dots, \mathbf{1}) \in \langle A \rangle \iff (\mathbf{1}, \dots, \mathbf{1}) \in A$).
- **Rees matrix multiplication (`PROOF.md` L21–24):** $(i_1, g_1, \lambda_1)(i_2, g_2, \lambda_2) = (i_1, g_1 P(\lambda_1, i_2) g_2, \lambda_2)$ matches `main.tex` L331–335 and Howie (1995, Theorem 3.3.1).
- **Bibliographic verification:** `main.tex` L10–12 confirms arXiv upload date `2016-04-05`; Cambridge University Press records confirm *J. Aust. Math. Soc.* **106**(1):127–142 (2019), `DOI:10.1017/S1446788718000010`; `main.tex` L1642–1647 confirms Steindl's 2015 JKU Linz PhD thesis title. *(Audit note: the external JKU PhD thesis PDF and paywalled JAMS PDF were not opened directly; Problem 8.0.2 / p. 77 and the omission of §6 in the JAMS print version rely on `notes/lit-check.md`, while all primary definitions and problem statements are directly verified in `arXiv:1604.01757v1`.)*
- **Honest scope boundary (`TARGET.md` L42, `PROOF.md` L35):** Explicitly limits the proved claim to zero-free completely simple semigroups $\mathcal{M}(G; I, \Lambda; P)^1$ (including Steindl's 9-element $S^1$), leaving zero-containing $\mathcal{M}^0(G; I, \Lambda; P)^1$ ($|G| > 1$) and multi-$\mathcal{J}$-class completely regular semigroups open.

---

## 2. Step-by-Step Mathematical Audit

1. **Lemma 1 (Support Reduction, `L50–56`):** **SOUND.** Handles $A = \emptyset$, $\mathrm{supp}(b) = \emptyset$ ($b \in A$), and $\mathrm{supp}(b) \neq \emptyset$ cleanly using $\mathrm{supp}(xy) = \mathrm{supp}(x) \cup \mathrm{supp}(y)$ and deletion of $(\mathbf{1}, \dots, \mathbf{1})$.
2. **Lemma 2 (Single-Pass Left/Right Boundary Closure, `L59–73`):** **SOUND.** Strong induction on word position $t$ (forward for $L$, backward for $R$) proves $\mathrm{supp}(w) \subseteq L$ (resp. $R$) for every left-compatible (resp. right-compatible) word $w \in \mathcal{G}^+$. When $L = R = [n]$, $w_{\mathrm{left}}$ and $w_{\mathrm{right}}$ have lengths $\in [1, n]$, full support $[n]$, and exact boundary indices $i_b, \lambda_b$. Interior generators are correctly retained in $\mathcal{G}$.
3. **Lemma 3 (Idempotent Sandwich & Group Isomorphism $\Phi$, `L84–106`):** **SOUND (non-abelian safe).**
   - $\Phi(x)_p = g_p(x) P_0(p)$ is verified to be a group isomorphism $H_{e_L} \xrightarrow{\sim} G^n$ with no commutativity assumptions, mapping $e_L(p) = (i_b(p), P_0(p)^{-1}, \lambda_b(p))$ to $1_{G^n}$.
   - $w_{e_L} = (w_{\mathrm{left}} w_{\mathrm{right}})^E \in \mathcal{G}^+$ evaluates to $e_L$ (length $\le 2 E n$).
   - $H = \{\Phi(e_L w e_L) : w \in \mathcal{G}^*\}$ is closed under multiplication via $\Phi(w_1)\Phi(w_2) = \Phi(w_1 w_{e_L} w_2)$ and contains $1_{G^n} = \Phi(\varepsilon)$, hence is a subgroup of the finite group $G^n$; injectivity of $\Phi$ on $H_{e_L}$ and $|w_{e_L}| \ge 1$ yield $b \in \langle \mathcal{G} \rangle \iff \Phi(b) \in H$.
4. **Lemma 4 (Non-Abelian Cocycle Identity, `L112–137`):** **SOUND.** Exact left-to-right cancellation in $\Phi(u)_p \cdot \Delta(\lambda(u), i(v))_p \cdot \Phi(v)_p = \Phi(uv)_p$ checked across all four support-membership cases without commutativity.
5. **Lemma 5 (Subgroup Generator Decomposition, `L139–148`):** **SOUND (non-abelian safe).** Induction on $|w|$ gives $H \subseteq K$; solving Lemma 4 in the group $G^n$ yields $\Delta(\lambda(u), i(a)) = \Phi(u)^{-1} \Phi(u a) \Phi(a)^{-1} \in H$, giving $W_a \subseteq H$ and hence $K \subseteq H$ with no normal-closure gap.
6. **Lemma 6 (Disjoint-Support Transition & Endomorphism Closure, `L149–169`):** **SOUND (non-abelian safe).** Each $\pi_c$ is a group endomorphism of $G^n$. Coordinatewise check confirms $\Delta(\lambda(uc), i(a)) = \pi_c(\Delta(\lambda(u), i(a))) \cdot d_{c,a}$ (whose two factors have disjoint supports!). Induction gives $W_a \subseteq K_a$, and $\pi_c(\Delta(\lambda(u), i(a))) = \Delta(\lambda(uc), i(a)) d_{c,a}^{-1} \in W_a$ with endomorphism preimage closure $\pi_c^{-1}(W_a) \supseteq W_a$ gives $K_a \subseteq W_a$.
7. **Lemma 7 & Proof of Theorem 1 (Coordinate-Wise FHL Endomorphism Closure, `L173–220`):** **SOUND.**
   - Left-sifting `r <- T_p[r_p]^{-1} * r` matches unique transversal factorization $x = T_1[g_1] \cdots T_n[g_n] \in S(T)$ in $O(n^2)$ group ops.
   - Downward induction ($q = n+1, \dots, 1$) in Lemma 7(1) cleanly proves $u \cdot S(T) \subseteq S(T)$ for all $u \in U(T)$ whenever all $u \cdot v$ ($u, v \in U(T)$) sift to $\mathsf{true}$, yielding $S(T) = \langle U(T) \rangle$.
   - Queue loop in Lemma 7(2) inserts $r$ into $U$ before pushing $r \cdot u$ and $u \cdot r$ (covering $r \cdot r$ and both orders), preserves monotonicity of `Sift`, terminates in $\le n(|G|-1)$ insertions and $O(|X| + n|G|(n|G| + |\mathcal{E}|))$ sifts, and outputs $S(T_{\mathrm{final}}) = K$.
   - Total complexity $O(m n^3 |G|(n|G| + m))$ group operations (since $m = |\mathcal{G}| \ge 1$ after Step 1) verified step-by-step across Steps 1–6.
8. **Section 6 & Proof of Theorem 2 (Steindl's 9-Element $S^1$ with $O(n^2)$ Witnesses, `L224–259`):** **SOUND.**
   - Over $\mathbb{F}_2$ with $P(\lambda, i) = \lambda i$, $\Delta(\lambda(u), i(a)) = R(u) \odot L(a)$ holds identically on every coordinate.
   - Incremental RREF closure of $R(u c) = \pi_c(R(u)) \oplus R(c)$ produces a word-backed basis $B$ of $W$ with $|B| = r \le n$ and $|u_k| \le k \le n$ in $O(n^3 m)$ time.
   - Generating list $\{\Phi(a)\} \cup \{\Phi(u_j)\} \cup \{\Phi(u_j a)\}$ of size $\le (n+1)m + n$ spans $H$ exactly via $R(u_j) \odot L(a) = \Phi(u_j) \oplus \Phi(u_j a) \oplus \Phi(a)$, with every word of length $\le n + 1$.
   - Assembled witness $w^*$ ($w_{e_L}$ if $q = 0$, else $w_{e_L} w_{j_1} w_{e_L} \cdots w_{j_q} w_{e_L}$) evaluates directly to $b$ via Lemma 3(3) and has length $(q+1)|w_{e_L}| + \sum_{t=1}^q |w_{j_t}| \le 5 n_b (n_b + 1)$ (or $1$ if $n_b = 0$). Total deterministic time is $O(n^3 m)$.

---

## 3. Independent Computational Verification

- Directly ran `.venv/bin/python -u targets/steindl-1604.01757-completely-regular-smp/verify.py`: exited `0`, printed `PASS` across Tests 1–6 (`800` identity checks, `3,000` Steindl $S^1$ BFS checks with `2,665` verified `YES` witnesses, `2,040` BFS checks on $S_3, Q_8, \mathbb{Z}_4$, $n \in \{15, 25, 35\}$ witness compression, adversarial $\pi_c$/$S_3$-commutator/hard-`NO` regressions, AST check).
- Independent AST purity check on `verify.py`: `floats: []`, `float_calls: []`, `divs: []`.
- Directly ran `.venv/bin/python -u targets/steindl-1604.01757-completely-regular-smp/notes/indep_check_check-2.py`: exited `0`, printed `PASS`.
- Wrote and executed a fresh from-scratch adversarial Python verification script (independent of `verify.py`) testing additional corner cases not covered in `verify.py`:
  - Trivial group $|G| = 1$ ($3 \times 2$ rectangular band with adjoined $\mathbf{1}$, $80$ instances vs BFS);
  - $|I| = |\Lambda| = 1$ with **non-identity** sandwich $P$ on non-abelian $S_3$ and $A_4$ ($120$ instances vs BFS);
  - Order-12 non-abelian $A_4$ with non-normalized $2 \times 2$ matrix $P$ ($300$ BFS checks);
  - Depth-3 $\pi_c$ projection chain + subgroup-order hard-`NO` test in $\mathcal{M}(S_3; [2], [2]; P)^1$ ($n = 4$);
  - Steindl $S^1$ partial-support + irrelevant generator + all-$\mathbf{1}$ generator + $b = e_L \notin A$ ($q = 0$ witness case):
  **ALL PASSED (0 mismatches).**

---

## 4. Non-Blocking Precision Notes

1. **`PROOF.md` L21 (`completely regular Rees matrix semigroups`):** In Howie (1995), *Rees matrix semigroup* (without "$0$-") indeed means zero-free $\mathcal{M}(G; I, \Lambda; P)$ (matching Steindl's 9-element $S^1$ in `L1575`). Note for completeness that a Rees $0$-matrix semigroup $\mathcal{M}^0(G; I, \Lambda; P)$ whose sandwich matrix $P$ has **no zero entries** (i.e., $S^0 = \mathcal{M}(G; I, \Lambda; P) \sqcup \{0\}$) is also completely regular (with two $\mathcal{J}$-classes); `PROOF.md` L35 and `TARGET.md` L42 already accurately exclude all zero-containing $\mathcal{M}^0(G; I, \Lambda; P)^1$ ($|G| > 1$) from the claimed scope.
2. **`PROOF.md` L194 & L199 (Lemma 7):** In Lemma 7(1) (`L199`), the trivial case $U(T) = \emptyset$ uses $U(T)^* = \{1_{G^n}\} = \langle U(T) \rangle = S(T)$ (whereas $U(T)^+ = \langle U(T) \rangle$ applies when $U(T) \neq \emptyset$). In Lemma 7(2) (`L194`), the group-operation count implicitly takes each endomorphism evaluation $\pi(r)$ to cost at most $O(n^2)$ (it is $O(n)$ with $0$ group ops for the coordinate projections $\pi_c$ in Theorem 1).
