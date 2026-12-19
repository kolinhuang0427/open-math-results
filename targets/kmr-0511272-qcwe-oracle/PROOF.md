# Proof: Pure-State Quantum Query Algorithms Without Entanglement Have At Most an $(n + 1)$-Factor Advantage

**Target:** `kmr-0511272-qcwe-oracle` (Kenigsberg–Mor–Ratsaby, `arXiv:quant-ph/0511272v1`, 2005 / *Quantum Inf. Comput.* 6(7):606–615, 2006, `doi:10.26421/QIC6.7-4`, `main.tex` L674–679)
**Status:** Complete, unconditional proof (zero gaps).
**Verifier:** `verify.py` (exact Gaussian-rational arithmetic, zero floating point; also `notes/check-2-verify.py`).

---

## Theorem 1 (Classical Simulation of Pure-State `QCWE` Oracle Algorithms)

Let $n \ge 0$, $m \ge 1$, and let $\mathcal{F} \subseteq \{f : \{0, 1\}^n \to \{0, 1\}^m\}$ be any promise set of functions, with $P$ any search problem, decision problem, or relation on $\mathcal{F}$ (i.e., for each $f \in \mathcal{F}$ a nonempty set of valid answers $P(f)$).

Consider any quantum query algorithm $\mathcal{A}$ operating on $n$ input-address qubits ($x$), $m$ target qubits ($y$), and $w \ge 0$ workspace qubits ($z$), using:
- arbitrary (known, $f$-independent) unitary operations $U_t$ between queries,
- arbitrary (known, $f$-independent) projective measurements (and qubit resets/discarding) between queries, and
- at most $T$ adaptive queries to the standard oracle $O_f : |x, y, z\rangle \mapsto |x, y \oplus f(x), z\rangle$.

Suppose $\mathcal{A}$ is **pure-state `QCWE`** on $\mathcal{F}$: for every $f \in \mathcal{F}$ and every execution branch of nonzero probability, the global state immediately before and immediately after each oracle query is a completely separable pure state (a tensor product of single-qubit unit vectors):
$$|\psi\rangle = \left(\bigotimes_{i=1}^n |\phi_i\rangle\right) \otimes \left(\bigotimes_{j=1}^m |\tau_j\rangle\right) \otimes \left(\bigotimes_{r=1}^w |\xi_r\rangle\right).$$

Then:
1. **(Exact / zero-error)** If $\mathcal{A}$ outputs an answer in $P(f)$ with probability $1$ on every $f \in \mathcal{F}$, then $D(P) \le (n + 1) T$.
2. **(Bounded-error / distributional)** If $\mathcal{A}$ outputs an answer in $P(f)$ with probability $\ge 1 - \epsilon$ on every $f \in \mathcal{F}$, then $R_\epsilon(P) \le (n + 1) T$ (in fact, a classical randomized algorithm making at most $(n + 1) T$ queries reproduces the **exact** output distribution of $\mathcal{A}$ on every $f \in \mathcal{F}$).

The same bound holds for:
- a **phase oracle** $U_f^\phi : |x, z\rangle \mapsto e^{i\phi f(x)} |x, z\rangle$ with $m = 1$ and $e^{i\phi} \ne 1$ (indeed, for any range $\{0, \dots, q-1\}$ with $U_f^\phi |x\rangle = e^{2\pi i f(x)/q} |x\rangle$);
- a **controlled** standard oracle $\mathrm{c}\text{-}O_f : |c, x, y, z\rangle \mapsto |c, x, y \oplus c f(x), z\rangle$ (still $\le n + 1$ queries per call!);
- **arbitrary subsets** $\mathcal{F} \subseteq F_{DJ}$ of the Deutsch–Jozsa problem (answering KMR's explicit remark about subsets strictly larger than $F_{DJ}^\otimes$).

---

## Proof

### Lemma 1 (Characterization of Non-Entangling Oracle Calls)

Let $|\psi\rangle = |\phi\rangle \otimes |\tau\rangle \otimes |\xi\rangle$ be a normalized product state, where $|\phi\rangle = \bigotimes_{i=1}^n |\phi_i\rangle$ with $|\phi_i\rangle = \alpha_i |0\rangle + \beta_i |1\rangle$, $|\tau\rangle = \bigotimes_{j=1}^m |\tau_j\rangle$, and $|\xi\rangle = \bigotimes_{r=1}^w |\xi_r\rangle$.

Define:
- For each $i \in [n]$, the support $A_i := \{b \in \{0, 1\} : \langle b | \phi_i \rangle \ne 0\} \ne \emptyset$.
- The support subcube $S := A_1 \times \cdots \times A_n \subseteq \{0, 1\}^n$, the set of free coordinates $I := \{i \in [n] : |A_i| = 2\}$, and the unique base point $x^0 \in S$ satisfying $x^0_i = 0$ for all $i \in I$.
- Expand each target qubit in the Hadamard basis $\{|+\rangle, |-\rangle\}$ (where $|0_H\rangle = |+\rangle, |1_H\rangle = |-\rangle$):
  $$|\tau_j\rangle = \gamma_{j,0} |+\rangle + \gamma_{j,1} |-\rangle.$$
  Partition $[m] = Z \sqcup O \sqcup B$ by:
  $$Z := \{j : \gamma_{j,1} = 0\}, \qquad O := \{j : \gamma_{j,0} = 0\}, \qquad B := \{j : \gamma_{j,0} \ne 0 \text{ and } \gamma_{j,1} \ne 0\}.$$
- Set $g(x) := \bigoplus_{j \in O} f_j(x)$ (taken to be $0$ if $O = \emptyset$).

**Claim:** For any $f : \{0, 1\}^n \to \{0, 1\}^m$, the post-query state $O_f |\psi\rangle$ is a completely separable pure state if and only if:
1. For every $j \in B$, the bit $f_j(x)$ is **constant** on $S$ (i.e., $f_j(x) = f_j(x^0)$ for all $x \in S$); and
2. The Boolean function $g|_S$ is **affine** on $S$: for all $x \in S$,
   $$g(x) = g(x^0) \oplus \bigoplus_{i \in I} a_i x_i, \qquad \text{where } a_i := g(x^0 \oplus e_i) \oplus g(x^0).$$

In this case, the exact post-query state is the product state
$$O_f |\psi\rangle = (-1)^{g(x^0)} \left(\bigotimes_{i \in [n] \setminus I} |\phi_i\rangle \otimes \bigotimes_{i \in I} Z^{a_i} |\phi_i\rangle\right) \otimes \left(\bigotimes_{j \in Z \cup O} |\tau_j\rangle \otimes \bigotimes_{j \in B} X^{f_j(x^0)} |\tau_j\rangle\right) \otimes |\xi\rangle$$
(writing the tensor factors in their original qubit order).

**Proof of Lemma 1.**
Because $O_f$ acts trivially on the workspace $|\xi\rangle$, $O_f |\psi\rangle$ is a product state across all qubits iff $O_f(|\phi\rangle \otimes |\tau\rangle)$ is a product state across all $n + m$ qubits.

Expand $|\tau\rangle = \sum_{u \in \{0, 1\}^m} \gamma_u |u_H\rangle$, where $|u_H\rangle := \bigotimes_{j=1}^m H|u_j\rangle$ and $\gamma_u := \prod_{j=1}^m \gamma_{j, u_j}$. Let
$$U_{\mathrm{supp}} := \{u \in \{0, 1\}^m : \gamma_u \ne 0\} = \{u \in \{0, 1\}^m : u_j = 0 \;\forall j \in Z,\; u_j = 1 \;\forall j \in O\}.$$
Note $U_{\mathrm{supp}}$ is nonempty because $|\tau\rangle$ is a unit vector. Since $X |0_H\rangle = |0_H\rangle$ and $X |1_H\rangle = -|1_H\rangle$, we have $X^{f_j(x)} |u_{j,H}\rangle = (-1)^{u_j f_j(x)} |u_{j,H}\rangle$, so
$$O_f(|\phi\rangle \otimes |\tau\rangle) = \sum_{u \in U_{\mathrm{supp}}} \gamma_u \bigl(U_{u \cdot f} |\phi\rangle\bigr) \otimes |u_H\rangle,$$
where $U_h |x\rangle := (-1)^{h(x)} |x\rangle$ and $(u \cdot f)(x) := \bigoplus_{j=1}^m u_j f_j(x)$.

($\Rightarrow$) Suppose $O_f(|\phi\rangle \otimes |\tau\rangle) = |\phi'\rangle \otimes |\tau'\rangle$, where $|\phi'\rangle = \bigotimes_{i=1}^n |\phi_i'\rangle$ is a normalized product state. Since $\{|u_H\rangle\}_{u \in \{0, 1\}^m}$ is an orthonormal basis of $(\mathbb{C}^2)^{\otimes m}$, projecting the $y$-register onto $\langle u_H|$ gives
$$\gamma_u U_{u \cdot f} |\phi\rangle = \langle u_H | \tau' \rangle |\phi'\rangle \qquad \forall u \in \{0, 1\}^m.$$
For every $u \in U_{\mathrm{supp}}$, we have $\gamma_u \ne 0$ and $\|U_{u \cdot f} |\phi\rangle\| = 1$, so $U_{u \cdot f} |\phi\rangle$ is a unit-modulus scalar multiple of $|\phi'\rangle$.

Define $u^0 \in U_{\mathrm{supp}}$ by $u^0_j := 1$ if $j \in O$ and $u^0_j := 0$ if $j \in Z \cup B$. Then $u^0 \cdot f = g$.

- **Constancy for $j \in B$:** Fix any $j \in B$. Then $u^0 \oplus e_j \in U_{\mathrm{supp}}$, so there exists $\lambda_j \in \mathbb{C}$ with $|\lambda_j| = 1$ such that $U_{g \oplus f_j} |\phi\rangle = \lambda_j U_g |\phi\rangle$. For every $x \in S$, the amplitude $\phi(x) := \langle x | \phi \rangle$ is nonzero; comparing coefficients of $|x\rangle$ yields $(-1)^{g(x) \oplus f_j(x)} \phi(x) = \lambda_j (-1)^{g(x)} \phi(x)$, hence $(-1)^{f_j(x)} = \lambda_j$ for all $x \in S$. Thus $f_j|_S$ is constant: $f_j(x) = f_j(x^0)$ for all $x \in S$.

- **Affinity of $g|_S$:** Since $U_g |\phi\rangle$ is a unit-modulus scalar multiple of $|\phi'\rangle = \bigotimes_{i=1}^n |\phi_i'\rangle$, write $|\phi_i'\rangle = \alpha_i' |0\rangle + \beta_i' |1\rangle$ and $U_g |\phi\rangle = \mu \bigotimes_{i=1}^n |\phi_i'\rangle$ ($\mu \ne 0$). For every $x \in \{0, 1\}^n$, $|\langle x | \phi' \rangle| = |\langle x | U_g | \phi \rangle| = |\langle x | \phi \rangle|$, so $\langle x | \phi' \rangle \ne 0 \iff x \in S$. Hence for every $i \in I$, both $\alpha_i' \ne 0$ and $\beta_i' \ne 0$ (and $\alpha_i, \beta_i \ne 0$).

  For any $x \in S$, note that for $i \notin I$ we have $x_i = x^0_i$, and for $i \in I$ we have $x^0_i = 0$. Therefore, taking the ratio of the $|x\rangle$-amplitude and $|x^0\rangle$-amplitude in $U_g |\phi\rangle = \mu \bigotimes_{i=1}^n |\phi_i'\rangle$ cancels $\mu$ and all $i \notin I$ factors:
  $$(-1)^{g(x) \oplus g(x^0)} \prod_{i \in I : x_i = 1} \frac{\beta_i}{\alpha_i} = \prod_{i \in I : x_i = 1} \frac{\beta_i'}{\alpha_i'}.$$
  Setting $r_i := (\beta_i' / \alpha_i') / (\beta_i / \alpha_i) \in \mathbb{C}^\times$ for each $i \in I$, we obtain
  $$(-1)^{g(x) \oplus g(x^0)} = \prod_{i \in I : x_i = 1} r_i \qquad \forall x \in S.$$
  For each $j \in I$, evaluating at $x = x^0 \oplus e_j \in S$ gives $r_j = (-1)^{g(x^0 \oplus e_j) \oplus g(x^0)} = (-1)^{a_j}$. Substituting back for arbitrary $x \in S$ yields
  $$(-1)^{g(x) \oplus g(x^0)} = \prod_{i \in I : x_i = 1} (-1)^{a_i} = (-1)^{\bigoplus_{i \in I} a_i x_i},$$
  so $g(x) = g(x^0) \oplus \bigoplus_{i \in I} a_i x_i$ for all $x \in S$.

($\Leftarrow$) Conversely, assume (1) and (2) hold. For every $x \in S$ and $u \in U_{\mathrm{supp}}$,
$$(-1)^{(u \cdot f)(x)} = (-1)^{g(x)} \prod_{j \in B} (-1)^{u_j f_j(x^0)} = (-1)^{g(x^0)} \left(\prod_{i \in I : x_i = 1} (-1)^{a_i}\right) \left(\prod_{j \in B} (-1)^{u_j f_j(x^0)}\right).$$
Therefore
$$O_f(|\phi\rangle \otimes |\tau\rangle) = (-1)^{g(x^0)} \left(\sum_{x \in S} \phi(x) \prod_{i \in I : x_i = 1} (-1)^{a_i} |x\rangle\right) \otimes \left(\sum_{u \in U_{\mathrm{supp}}} \gamma_u \prod_{j \in B} (-1)^{u_j f_j(x^0)} |u_H\rangle\right).$$
The first factor is $\bigotimes_{i \notin I} |\phi_i\rangle \otimes \bigotimes_{i \in I} Z^{a_i} |\phi_i\rangle$, and since $X^{f_j(x^0)} |u_{j,H}\rangle = (-1)^{u_j f_j(x^0)} |u_{j,H}\rangle$ while $X^{f_j(x^0)} |0_H\rangle = |0_H\rangle$ and $u_j = 1$ for $j \in O$ (fixed), the second factor is $\bigotimes_{j \in Z \cup O} |\tau_j\rangle \otimes \bigotimes_{j \in B} X^{f_j(x^0)} |\tau_j\rangle$. This yields the exact formula. $\square$

---

### Proof of Theorem 1 (Simulation)

Given oracle access to an unknown $f \in \mathcal{F}$, the classical simulator maintains the exact global pure state $|\psi\rangle$ (up to global phase) as a product state (or tensor vector when temporarily between queries if entanglement were ever transiently allowed between queries — the hypothesis only requires separability immediately before and after each oracle call!).

- **Initialization:** Set $|\psi\rangle$ to the known initial state of $\mathcal{A}$ ($0$ classical queries).
- **Oracle-independent unitary $U_t$:** Compute $|\psi\rangle \leftarrow U_t |\psi\rangle$ explicitly ($0$ classical queries).
- **Projective measurement $\{\Pi_a\}$ (and qubit discard/reset):** Compute the exact outcome probabilities $p_a = \|\Pi_a |\psi\rangle\|^2$ ($0$ classical queries). Note that discarding or resetting a qubit is modeled as a computational-basis projective measurement on that qubit (preserving pure-state execution branches as required above) followed, for reset, by a conditional $X$ gate mapping $|1\rangle \mapsto |0\rangle$.
  - In the **exact** case (part 1), pick the first outcome $a^*$ with $p_{a^*} > 0$ and update $|\psi\rangle \leftarrow \Pi_{a^*} |\psi\rangle / \sqrt{p_{a^*}}$. Since $\mathcal{A}$ outputs an answer in $P(f)$ with probability $1$ on $f$, every nonzero-probability execution branch terminates with an answer in $P(f)$.
  - In the **bounded-error** case (part 2), sample $a^*$ with probability $p_{a^*}$ and update $|\psi\rangle \leftarrow \Pi_{a^*} |\psi\rangle / \sqrt{p_{a^*}}$. This matches $\mathcal{A}$'s output distribution identically.
- **Oracle query $O_f$:** By the `QCWE` hypothesis (since $f \in \mathcal{F}$ and the current branch has nonzero probability), the current state $|\psi\rangle$ and the post-query state $O_f |\psi\rangle$ are both completely separable pure states. Compute $A_i, S, I, x^0, Z, O, B$ from $|\psi\rangle$ ($0$ classical queries).
  - If $O = B = \emptyset$: $O_f |\psi\rangle = |\psi\rangle$ ($0$ classical queries).
  - If $O = \emptyset, B \ne \emptyset$: query $f(x^0)$ ($1$ classical query), giving $f_j(x^0)$ for all $j \in B$.
  - If $O \ne \emptyset$: query $f(x^0)$ and $f(x^0 \oplus e_i)$ for each $i \in I$ ($|I| + 1 \le n + 1$ classical queries), giving $f_j(x^0)$ for all $j \in B$, $g(x^0) = \bigoplus_{j \in O} f_j(x^0)$, and $a_i = g(x^0 \oplus e_i) \oplus g(x^0)$ for all $i \in I$.
  Update $|\psi\rangle$ to the exact product state from Lemma 1 (dropping global phase $(-1)^{g(x^0)}$).

Because $\mathcal{A}$ makes at most $T$ oracle queries on every nonzero-probability branch, the simulator makes at most $(n + 1) T$ classical queries in total, yielding $D(P) \le (n + 1) T$ (exact) and $R_\epsilon(P) \le (n + 1) T$ (bounded-error).

---

### Extensions (Phase Oracle, Controlled-$O_f$, Block-$k$ Entanglement)

1. **Generalized phase oracle $U_f^\phi |x\rangle = e^{i\phi f(x)} |x\rangle$ ($f : \{0, 1\}^n \to \{0, \dots, q-1\}$, $e^{i\phi k} \ne 1$ for $1 \le k \le q-1$):**
   The exact same amplitude-ratio calculation on $S$ yields
   $$e^{i\phi (f(x) - f(x^0))} = \prod_{i \in I : x_i = 1} r_i, \qquad r_i := \frac{\beta_i' / \alpha_i'}{\beta_i / \alpha_i} = e^{i\phi (f(x^0 \oplus e_i) - f(x^0))}.$$
   Since $e^{i\phi v}$ is injective on $\{0, \dots, q-1\}$, querying $f(x^0)$ and $f(x^0 \oplus e_i)$ ($i \in I$) uniquely determines $f(x)$ for every $x \in S$ (and hence every $r_i$) in $|I| + 1 \le n + 1$ classical queries, giving the exact post-query product-state update
   $$U_f^\phi |\phi\rangle = e^{i\phi f(x^0)} \left(\bigotimes_{i \notin I} |\phi_i\rangle\right) \otimes \left(\bigotimes_{i \in I} (\alpha_i |0\rangle + r_i \beta_i |1\rangle)\right).$$

2. **Controlled-$O_f$ ($\mathrm{c}\text{-}O_f |c, x, y\rangle = |c, x, y \oplus c f(x)\rangle$):**
   Treat $(c, x)$ as an $(n+1)$-bit input to $\tilde{f}(c, x) := c \cdot f(x)$.
   - If $c$ is fixed to $0$: $0$ queries.
   - If $c$ is fixed to $1$: reduces to $O_f$, $\le n + 1$ queries.
   - If $c$ is in superposition ($A_c = \{0, 1\}$): if $O \ne \emptyset$, affinity of $c \cdot g(x)$ on $\{0, 1\} \times S$ forces $g(x) = g(x^0)$ to be **constant** on $S$ (since $a_i = \tilde{g}(0, x^0 \oplus e_i) \oplus \tilde{g}(0, x^0) = 0$ for all $i \in I$, and $\tilde{g}(1, x) = \tilde{g}(1, x^0) = g(x^0)$!), and if $B \ne \emptyset$, constancy of $c \cdot f_j(x)$ forces $f_j|_S \equiv 0$! So just **1** classical query $f(x^0)$ suffices!
   Hence controlled-$O_f$ also costs at most $n + 1$ classical queries!

3. **Block-$k$ entanglement corollary (pure states with entangled blocks of size $\le k$):**
   Suppose immediately before and after each query, the input register $[n]$ is partitioned into blocks $B_1, \dots, B_r$ of size $|B_\ell| \le k$ (possibly varying across queries) such that $|\phi\rangle = \bigotimes_{\ell=1}^r |\phi_{B_\ell}\rangle$, with $S_\ell := \mathrm{supp}(|\phi_{B_\ell}\rangle) \subseteq \{0, 1\}^{B_\ell}$, $S := \prod_{\ell=1}^r S_\ell$, and a fixed base point $x^0 = (x^0_1, \dots, x^0_r) \in S$.
   - *Phase oracle $U_f : |x\rangle \mapsto (-1)^{f(x)} |x\rangle$:* If $U_f |\phi\rangle = \mu \bigotimes_{\ell=1}^r |\phi'_{B_\ell}\rangle$ ($\mu \ne 0$), then $|\phi'_{B_\ell}(x_\ell)| \ne 0 \iff x_\ell \in S_\ell$. Taking amplitude ratios against $x^0$ yields
     $$(-1)^{f(x) \oplus f(x^0)} = \prod_{\ell=1}^r \frac{\phi'_{B_\ell}(x_\ell) / \phi'_{B_\ell}(x^0_\ell)}{\phi_{B_\ell}(x_\ell) / \phi_{B_\ell}(x^0_\ell)} \qquad \forall x \in S.$$
     Evaluating at $x = x^0[\ell \leftarrow x_\ell]$ identifies the $\ell$-th ratio as $(-1)^{h_\ell(x_\ell)}$, where $h_\ell(x_\ell) := f(x^0[\ell \leftarrow x_\ell]) \oplus f(x^0)$. Hence querying $x^0$ and every $x^0[\ell \leftarrow s]$ ($s \in S_\ell \setminus \{x^0_\ell\}$) determines $f|_S$ and updates the state exactly as
     $$U_f |\phi\rangle = (-1)^{f(x^0)} \bigotimes_{\ell=1}^r \left(\sum_{x_\ell \in S_\ell} (-1)^{h_\ell(x_\ell)} \phi_{B_\ell}(x_\ell) |x_\ell\rangle\right).$$
   - *Standard oracle $O_f : |x, y\rangle \mapsto |x, y \oplus f(x)\rangle$ with $y$ in a separate block:* Suppose both before and after $O_f$, the state separates as $|\phi\rangle \otimes |\tau\rangle$ (with $|\phi\rangle = \bigotimes_{\ell=1}^r |\phi_{B_\ell}\rangle$ as above, and $|\tau\rangle$ an arbitrary pure state on $(\mathbb{C}^2)^{\otimes m}$, not required to factor within $y$). Expand $|\tau\rangle = \sum_{u \in U_{\mathrm{supp}}} \gamma_u |u_H\rangle$ in the Hadamard basis ($U_{\mathrm{supp}} := \{u : \gamma_u \ne 0\} \ne \emptyset$), so
     $$O_f(|\phi\rangle \otimes |\tau\rangle) = \sum_{u \in U_{\mathrm{supp}}} \gamma_u \bigl(U_{u \cdot f} |\phi\rangle\bigr) \otimes |u_H\rangle.$$
     If $O_f(|\phi\rangle \otimes |\tau\rangle) = |\phi'\rangle \otimes |\tau'\rangle$ with $|\phi'\rangle = \bigotimes_{\ell=1}^r |\phi'_{B_\ell}\rangle$, projecting onto $\langle u_H|$ gives $U_{u \cdot f} |\phi\rangle = \lambda_u |\phi'\rangle$ ($|\lambda_u| = 1$) for every $u \in U_{\mathrm{supp}}$. Fix any $u^0 \in U_{\mathrm{supp}}$:
     1. For every $u \in U_{\mathrm{supp}}$, $U_{u \cdot f} |\phi\rangle = (\lambda_u / \lambda_{u^0}) U_{u^0 \cdot f} |\phi\rangle$, so for all $x \in S$, $(-1)^{(u \oplus u^0) \cdot f(x)} = \lambda_u / \lambda_{u^0} = (-1)^{(u \oplus u^0) \cdot f(x^0)}$. Thus $(u \oplus u^0) \cdot f$ is constant on $S$.
     2. For $u^0$ itself, $U_{u^0 \cdot f} |\phi\rangle = \lambda_{u^0} \bigotimes_{\ell=1}^r |\phi'_{B_\ell}\rangle$, so by the phase-oracle case above, $(-1)^{(u^0 \cdot f)(x) \oplus (u^0 \cdot f)(x^0)} = \prod_{\ell=1}^r (-1)^{h_\ell(x_\ell)}$ where $h_\ell(x_\ell) := (u^0 \cdot f)(x^0[\ell \leftarrow x_\ell]) \oplus (u^0 \cdot f)(x^0)$.
     Combining (1) and (2), for every $x \in S$ and $u \in U_{\mathrm{supp}}$,
     $$(-1)^{(u \cdot f)(x)} = (-1)^{(u^0 \cdot f)(x)} (-1)^{((u \oplus u^0) \cdot f)(x^0)} = (-1)^{(u \cdot f)(x^0)} \prod_{\ell=1}^r (-1)^{h_\ell(x_\ell)},$$
     yielding the exact post-query state (using only $f(x^0)$ and $f(x^0[\ell \leftarrow s])$ for $s \in S_\ell \setminus \{x^0_\ell\}$):
     $$O_f(|\phi\rangle \otimes |\tau\rangle) = \left(\bigotimes_{\ell=1}^r \sum_{x_\ell \in S_\ell} (-1)^{h_\ell(x_\ell)} \phi_{B_\ell}(x_\ell) |x_\ell\rangle\right) \otimes \left(\sum_{u \in U_{\mathrm{supp}}} \gamma_u (-1)^{(u \cdot f)(x^0)} |u_H\rangle\right).$$

   In both cases, the classical query cost per oracle call is at most
   $$1 + \sum_{\ell=1}^r (|S_\ell| - 1) \le 1 + \sum_{\ell=1}^r (2^{|B_\ell|} - 1) \le 1 + \lfloor n/k \rfloor (2^k - 1) + (2^{n \bmod k} - 1) \le 1 + \lceil n/k \rceil (2^k - 1) \le 1 + n \cdot 2^{k-1}$$
   (the third inequality holds by convexity of $t \mapsto 2^t - 1$ over all partitions of $n$ into parts $\le k$; the fourth holds unconditionally for all such partitions; the fifth uses $(2^k - 1)/k \le 2^{k-1}$ for all $k \ge 1$). Thus even with $k = O(\log n)$-qubit entangled blocks, $D(P) \le \mathrm{poly}(n) \cdot T = \mathrm{polylog}(N) \cdot T$, ruling out exponential speedups! (For $k = 1$, this recovers $1 + n = n + 1$.)

---

## Tightness

For $n \ge 1$ and $F_{DJ}^\otimes$ ($f(x) = a \cdot x \oplus c$, distinguish $a = 0$ from $a \ne 0$):
- $Q_{0, \mathrm{QCWE}}(F_{DJ}^\otimes) = 1$ (Deutsch–Jozsa algorithm on $|+\rangle^{\otimes n} |-\rangle$).
- $D(F_{DJ}^\otimes) = n + 1$ (any $n$ queries $x^{(1)}, \dots, x^{(n)} \in \{0, 1\}^n$ leave the subspace $\{a \in \mathbb{F}_2^n : a \cdot (x^{(t)} \oplus x^{(1)}) = 0 \;\forall t\}$ of dimension $\ge 1$, so there always exists $a \ne 0$ and $c = a \cdot x^{(1)}$ agreeing with the constant-$0$ function $a = 0, c = 0$ on all $n$ queried points!).
For $n = 0$, the single-bit evaluation problem $f \mapsto f(())$ trivially attains $D = 1$ vs. $Q_{0, \mathrm{QCWE}} = 1 = 0 + 1$. Hence $D(P) \le (n + 1) Q_{0, \mathrm{QCWE}}(P)$ is **exact** for every $n \ge 0$.

---

## Scope Caveat

This resolves KMR's pure-state `QCWE` question (lines 674–679). It does **not** resolve KMR's separate question (lines 671–674) about **separable mixed states** (convex combinations $\rho = \sum_\alpha p_\alpha |\psi_\alpha\rangle\langle\psi_\alpha|$ of product states, where individual pure components $|\psi_\alpha\rangle$ may become entangled under $O_f$ even though the mixture stays separable, as in BBKM 2004 `quant-ph/0306182`).
