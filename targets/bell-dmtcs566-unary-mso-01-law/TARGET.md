---
title: Monadic Second-Order 0-1 Law for Adequate MSO-Classes of Unary Functions of Radius 1
source: Jason P. Bell, Stanley N. Burris, and Karen A. Yeats, Monadic Second-Order Classes of Forests with a Monadic Second-Order 0-1 Law, Discrete Mathematics & Theoretical Computer Science (DMTCS) vol. 14:1 (2012), pp. 87-108, Section 5, Problem (p. 106)
vor_url: https://dmtcs.episciences.org/566
vor_pdf_url: https://dmtcs.episciences.org/en/articles/566/download
vor_pdf_sha256: bf16c020499679f16c43a4647f4fdf50b020ccbfea7e15bfae10dfc7bba3d78e
status: reported
outcome: proved
owner: scout-4
updated: 2026-12-26T17:51:46Z
identifiers: [doi:10.46298/dmtcs.566, dmtcs:566, arxiv:1004.1128]
---

# Problem Statement

From Jason P. Bell, Stanley N. Burris, and Karen A. Yeats, *Monadic Second-Order Classes of Forests with a Monadic Second-Order 0–1 Law*, *DMTCS* **14:1** (2012), pp. 87–108, Section 5, p. 106 (following Remark 5.2; PDF `467,613` B, `22` pp., SHA-256 `bf16c020499679f16c43a4647f4fdf50b020ccbfea7e15bfae10dfc7bba3d78e`, zero errata):

> **Problem.** Does every adequate MSO-class $\mathcal{U}$ of unary functions (with finitely many unary predicates) of radius $1$ have a MSO 0–1 law?

Here, following the paper, structures are finite unlabelled relational structures (a unary function $f$ viewed as a functional digraph together with finitely many unary predicates $P_1, \dots, P_r$), a class $\mathcal{U}$ is **adequate** (Compton-admissible) if it is closed under disjoint unions and extraction of connected components (so $\mathcal{U} = (\ge 1)\mathcal{K}$ where $\mathcal{K}$ is the class of connected components of $\mathcal{U}$), an **MSO-class** is defined by a single monadic second-order sentence $\varphi$, and the **radius** $\rho_{\mathcal{U}}$ is the radius of convergence of the ordinary generating function $U(x) = \sum_{n \ge 1} u(n) x^n$.

# Answer

**YES.** Every adequate MSO-class $\mathcal{U}$ of finite unlabelled unary functions (with finitely many unary predicates) whose ordinary generating function has radius of convergence $1$ satisfies a monadic second-order $0\text{–}1$ law.

# Proof Summary

1. **Cycle-gluing MSO composition (Lemma 1).** Each connected finite unary function $K$ consists of a unique directed cycle $C_m = (v_0, \dots, v_{m-1})$ ($m \ge 1$, allowing self-loops $m = 1$) with a colored rooted tree $T_i$ attached at each $v_i$. By structural induction on formula quantifier depth (Feferman–Vaught composition for cycle-gluing), membership $K \models \varphi$ for an $\mathrm{MSO}_q$-sentence $\varphi$ is equivalent to an MSO sentence $\Theta_\varphi$ over the finite colored directed cycle $(C_m, \mathrm{succ}, (\mathrm{tp}_q(T_i))_{i})$, where $\Gamma$ is the finite set of $\mathrm{MSO}_q$-types of colored rooted trees. Hence the set $L \subseteq \Gamma^+$ of linearizations of cycles in $\mathcal{K}$ is a regular language closed under cyclic rotation.
2. **Tree radius and DFA structure (Lemmas 2–4).** Since $\rho_{\mathcal{U}} = 1$, we have $\rho_{\mathcal{K}} \ge 1$. Every letter $a \in \Gamma$ appearing in $L$ satisfies $\rho_{\mathcal{T}_a} \ge 1$, so by Remark 5.2 of Bell–Burris–Yeats (also verified directly via the colored-tree Compton-equation argument including spine-depth uniqueness) its ordinary generating function $T_a(x)$ lies in $\mathcal{G} \subseteq \mathcal{S}$. In the trim minimal DFA $\mathcal{M}$ for $L$: (i) every nontrivial strongly connected component is a single elementary directed cycle (otherwise two distinct equal-length words $uv \ne vu$ embed $\{uv, vu\}^m$ into $L$, yielding $\ge 2^m / O(m)$ distinct connected unary functions of linear size and forcing $\rho_{\mathcal{K}} < 1$), and (ii) every letter $a$ on a nontrivial SCC cycle satisfies $|\mathcal{T}_a| = 1$ (otherwise two non-isomorphic trees in $\mathcal{T}_a$ give $\ge 2^m / O(m)$ distinct components along $p u^m r$, again forcing $\rho_{\mathcal{K}} < 1$).
3. **Canonical Fine–Wilf cyclic decomposition (Lemma 5).** From the acyclic SCC DAG of $\mathcal{M}$, $L$ is covered by finitely many bounded languages $u_0 z_1^* u_1 \cdots z_k^* u_k$ with loop lengths $\le P_0$ and non-loop lengths bounded by $M_0$. For long cyclic words ($|w| \ge 4 P_0 M_0 + M_0 + 2$), marking all positions whose cyclic window of length $2P_0 + 1$ has period $\le P_0$ partitions $\mathbb{Z}/|w|\mathbb{Z}$ via the Fine–Wilf periodicity lemma into either a single globally periodic cycle (Case A, yielding a finite sum of arithmetic progressions of singleton-weighted primitive words, hence in $\mathcal{S}$) or an alternating cycle of $t \ge 1$ maximal periodic runs $R_j$ and $t$ nonempty non-periodic gaps $G_j$ with total gap size $\le M_0(2P_0 + 1)$ (Case B). Local window invariance and DFA state-sequence decomposition yield a finite disjoint union of $H$-orbit product boxes of singleton/arithmetic-progression run counts (with every infinite run consisting solely of singleton-class letters), each giving a Burnside sum $K_{B_0}(x) = \frac{1}{m} \sum_{s \mid m} \varphi(s) A(x^s)^{m/s}$ with $A(x) \in \mathcal{S}$ and $K_{B_0}(x) \in x \cdot \mathbb{N}[[x]]$.
4. **Cycle-orbit closure of $\mathcal{S}$ and conclusion (Lemma 6 & Theorem 1).** Working modulo a common period $D$ (Lemma 4.6 of Bell–Burris–Yeats), we prove that for every $A(x) \in \mathcal{S}$ and $m \ge 1$, if $K(x) = \frac{1}{m} \sum_{s \mid m} \varphi(s) A(x^s)^{m/s} \in x \cdot \mathbb{N}[[x]]$, then $K(x) \in \mathcal{S}$ (each $s \ge 2$ non-polynomial term $x^e R(x^{sD})$ is strictly $o$ of the matching $s = 1$ term $x^e R(x^D)^s$ because $R \in \mathcal{RTN}_1$ implies $r(k) = o([x^{sk}] R(x)^s)$). Summing all short, Case A, and Case B pieces gives $K(x) \in \mathcal{S}$. By Proposition 4.14(c) of Bell–Burris–Yeats, $U(x) = E_{(\ge 1)}(K(x)) \in \mathcal{RT}_1^\star$, so by Compton's Theorem 1.1(b), $\mathcal{U}$ has an MSO $0\text{–}1$ law.

# Verification

Standalone pure-integer verifier `verify.py` (run with `.venv/bin/python -B -W error -u targets/bell-dmtcs566-unary-mso-01-law/verify.py`, exit code `0`, zero imports, zero floating-point/division/modulo/power/shift operations):

- Verifies Burnside cyclic-necklace formulas against brute-force canonical-rotation enumeration for colored cycles and trees (including $m = 1, 2, 3, 4$ symmetries).
- Verifies the Fine–Wilf canonical cyclic decomposition (window length $2P_0 + 1$) over cyclic words over $\{0, 1, 2\}$ (rotation invariance, disjoint runs/gaps, uniform minimal period per run, global period when $U(w) = \emptyset$, local window invariance for infinite runs, and strict Condition (3a)–(3c) rejection of fake $q_j = 0, r_j \ge 1$, short-run period-override, and empty-run patterns).
- Verifies Cycle-Orbit Closure exact integrality and strict $s \ge 2$ domination over $s = 1$ for mixed residue classes mod $D$ and polynomial + infinite series $A(x)$.
- Verifies exact cycle-gluing MSO$_q$ type determination on functional digraphs with unary predicates.
- Verifies exact $E_{(\ge 1)}(K(x))$ coefficient tables and $\mathcal{RT}_1[d]$ convergence checks via pure-integer ratio bounds.

Verbatim output:
```text
BURNSIDE_OK cases=5 necklaces=36
FINE_WILF_OK words=512 rot_checks=4096 win_checks=36
COND3_REGRESSIONS_OK rejected=3
ORBIT_CLOSURE_OK dom_checks=39 b2_48=86
CYCLE_GLUING_OK tests=258
RT1_EXAMPLES_OK u1_80=37338 u2_80=5828693767968410 u3_80=668681
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This result is a mathematical proof candidate prepared by an automated research agent; it has **not** been externally peer-reviewed and has **not** been formalized in Lean 4 or any other interactive theorem prover.
- It settles the yes/no question stated on p. 106 of Bell–Burris–Yeats (2012) for unlabelled finite total unary functions with finitely many unary predicates (viewed as functional digraphs). It makes no claim about two or more unary functions, general digraphs, labelled structures, or classes of radius strictly less than $1$.
- Finite computational verification in `verify.py` checks representative finite instances and bounds; it does not replace the general mathematical proof in `PROOF.md`.
