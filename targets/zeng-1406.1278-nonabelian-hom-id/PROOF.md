# Exact Quantum Identification of Group Homomorphisms into Dihedral, Dicyclic, and Product Targets

Partial positive resolution of §3.3 (p. 279) and the classical lower bound note of §3.1 (p. 276) in Zeng & Vicary, *"Abstract structure of unitary oracles for quantum algorithms"*, *QPL 2014 / EPTCS 172*, pp. 270–284 (`doi:10.4204/EPTCS.172.19`, `arXiv:1406.1278v3`).

---

## 1. Setup and General Born-Rule Formula

Let $G$ and $H$ be finite groups, and let $f : G \to H$ be a promised group homomorphism accessed through the unitary oracle
$$
O_f |g, h\rangle = |g, h f(g)\rangle \qquad (g \in G,\ h \in H)
$$
acting on $\mathbb{C}[G] \otimes \mathbb{C}[H]$. (We do not assume $G$ is abelian; we assume the standard quantum Fourier transform over $G$ and $H$ as in §3.2 of the paper, returning an isomorphism class $[\sigma]$ of an irreducible unitary representation $\sigma$ of $G$ upon measuring the left register in the representation basis.)

Two homomorphisms $f_1, f_2 : G \to H$ are *conjugate* (equivalent up to natural isomorphism in §3.3) if there exists $\eta \in H$ such that $\eta f_1(g) \eta^{-1} = f_2(g)$ for all $g \in G$.

### Lemma 1 (Exact output distribution of diagram (20))
Let $\rho : H \to U(d)$ be an irreducible unitary representation of $H$, and define the normalized matrix-element states
$$
|\rho_{ij}\rangle := \sqrt{\frac{d}{|H|}} \sum_{h \in H} \rho(h)_{ij} \, |h\rangle \in \mathbb{C}[H] \qquad (1 \le i, j \le d),
$$
which are orthonormal by Schur orthogonality: $\langle \rho_{ij} | \rho_{i'j'} \rangle = \delta_{ii'} \delta_{jj'}$. Initialize the input state $|\psi_G\rangle \otimes |\rho_{11}\rangle$, where $|\psi_G\rangle = |G|^{-1/2} \sum_{g \in G} |g\rangle$, apply $O_f$, and measure the left register onto the $\sigma$-isotypic component of the left regular representation $(L_x |g\rangle = |xg\rangle)$, given by the orthogonal projector
$$
\Pi_\sigma := \frac{d_\sigma}{|G|} \sum_{x \in G} \overline{\chi_\sigma(x)} \, L_x \qquad (\sigma \in \widehat{G},\ d_\sigma = \dim \sigma,\ \chi_\sigma = \operatorname{Tr} \sigma).
$$
Then the probability of observing irrep label $\sigma \in \widehat{G}$ is
$$
\Pr(\sigma) = (P_\sigma)_{11}, \qquad \text{where } P_\sigma := \frac{d_\sigma}{|G|} \sum_{z \in G} \overline{\chi_\sigma(z)} \, (\rho \circ f)(z) \in \operatorname{End}(\mathbb{C}^d)
$$
is the orthogonal projector of $\mathbb{C}^d$ onto the $\sigma$-isotypic component of the pullback representation $\tau := \rho \circ f : G \to U(d)$.

**Proof.** Substitute $h' = h f(g)$ (so $h = h' f(g)^{-1}$):
$$
O_f \bigl(|\psi_G\rangle \otimes |\rho_{11}\rangle\bigr)
= \sqrt{\frac{d}{|G||H|}} \sum_{g \in G} \sum_{h' \in H} \rho(h' f(g)^{-1})_{11} \, |g, h'\rangle.
$$
Expanding $\rho(h' f(g)^{-1})_{11} = \sum_{l=1}^d \rho(h')_{1l} \rho(f(g)^{-1})_{l1}$ and using unitarity $\rho(f(g)^{-1})_{l1} = \overline{\rho(f(g))_{1l}} = \overline{\tau(g)_{1l}}$ gives
$$
O_f \bigl(|\psi_G\rangle \otimes |\rho_{11}\rangle\bigr)
= \frac{1}{\sqrt{d}} \sum_{l=1}^d |v_l\rangle \otimes |\rho_{1l}\rangle, \qquad
|v_l\rangle := \sqrt{\frac{d}{|G|}} \sum_{g \in G} \overline{\tau(g)_{1l}} \, |g\rangle.
$$
Applying $\Pi_\sigma$ to $|v_l\rangle$ and substituting $y = xg$ (so $g = x^{-1} y$) and then $z = x^{-1}$ yields
$$
\Pi_\sigma |v_l\rangle
= \frac{d_\sigma}{|G|} \sqrt{\frac{d}{|G|}} \sum_{y \in G} \sum_{x \in G} \overline{\chi_\sigma(x)} \bigl(\overline{\tau(x^{-1})} \overline{\tau(y)}\bigr)_{1l} |y\rangle
= \sqrt{\frac{d}{|G|}} \sum_{y \in G} \bigl(\overline{P_\sigma} \, \overline{\tau(y)}\bigr)_{1l} |y\rangle,
$$
because $\sum_{x \in G} \overline{\chi_\sigma(x)} \, \overline{\tau(x^{-1})} = \overline{\sum_{x \in G} \chi_\sigma(x) \tau(x^{-1})} = \overline{\sum_{z \in G} \overline{\chi_\sigma(z)} \tau(z)} = \overline{P_\sigma}$ (using $\chi_\sigma(z^{-1}) = \overline{\chi_\sigma(z)}$ for unitary $\sigma$).
Since $\{|\rho_{1l}\rangle\}_{l=1}^d$ are orthonormal, the Born probability of outcome $\sigma$ is
$$
\Pr(\sigma)
= \frac{1}{d} \sum_{l=1}^d \|\Pi_\sigma |v_l\rangle\|^2
= \frac{1}{|G|} \sum_{y \in G} \sum_{l=1}^d \bigl|\bigl(\overline{P_\sigma} \, \overline{\tau(y)}\bigr)_{1l}\bigr|^2
= \frac{1}{|G|} \sum_{y \in G} \bigl(\overline{P_\sigma} \, \overline{\tau(y)} \, \overline{\tau(y)}^\dagger \, \overline{P_\sigma}^\dagger\bigr)_{11}.
$$
Using unitarity $\overline{\tau(y)} \, \overline{\tau(y)}^\dagger = I_d$ and the Hermitian projector properties $P_\sigma^\dagger = P_\sigma = P_\sigma^2$ (hence also $\overline{P_\sigma}^\dagger = \overline{P_\sigma} = \overline{P_\sigma}^2$, and $(P_\sigma)_{11} \in \mathbb{R}$), every summand equals $(\overline{P_\sigma})_{11} = (P_\sigma)_{11}$, so $\Pr(\sigma) = (P_\sigma)_{11}$. Note $\sum_{\sigma \in \widehat{G}} \Pr(\sigma) = (\sum_{\sigma \in \widehat{G}} P_\sigma)_{11} = (I_d)_{11} = 1$. $\square$

### Corollary 1.1 (Two exact cases)
1. If $\tau = \rho \circ f$ is **irreducible** with isomorphism class $[\tau] = \sigma_0$, then $P_{\sigma_0} = I_d$ and $P_\sigma = 0$ for $\sigma \ne \sigma_0$, so $\Pr(\sigma_0) = 1$.
2. If $\tau = \psi_1 \oplus \psi_2$ is a direct sum of two **1D representations** (equal or distinct), then $P_\sigma = 0$ for every $\sigma \notin \{\psi_1, \psi_2\}$, so $\sum_{\sigma \in \{\psi_1, \psi_2\}} \Pr(\sigma) = 1$: every outcome observed with positive probability lies in $\{\psi_1, \psi_2\}$. (If $\psi_1 = \psi_2$, then $\Pr(\psi_1) = 1$.)

*(Remark on Theorem 18/19 composition: If $q : H \to A$ is a surjective homomorphism onto an abelian group $A$ and $\rho : A \to U(1)$ is a 1D irrep, then $\rho \circ q$ is a 1D irrep of $H$, and Lemma 1 recovers the exact 1D character $\rho \circ (q \circ f)$ with probability $1$ in a single oracle call to $O_f$, with no separate oracle for $q \circ f$ needed. Thus Theorem 19 recovers $q \circ f : G \to A$ in $n$ queries to $O_f$, where $n$ is the number of cyclic prime-power factors of $A$.)*

---

## 2. Helper Lemma: Recovering a Homomorphism to $\mathbb{Z}_M$ from Unordered Pairs $\{\pm \alpha(g)\}$

### Lemma 2 (Global-sign reconstruction)
Let $N$ be a finite group, $M \ge 3$ an integer, and $\alpha : N \to \mathbb{Z}_M$ a group homomorphism. Suppose there exists $g_0 \in N$ with $2\alpha(g_0) \not\equiv 0 \pmod{M}$. Given the function
$$
c(g) := 2\cos\!\left(\frac{2\pi \alpha(g)}{M}\right) = \omega_M^{\alpha(g)} + \omega_M^{-\alpha(g)} \qquad (g \in N,\ \omega_M := e^{2\pi i / M}),
$$
the homomorphism $\alpha$ is uniquely determined up to global sign $\alpha \mapsto -\alpha$, and any homomorphism $\alpha_0 : N \to \mathbb{Z}_M$ satisfying $2\cos(2\pi \alpha_0(g)/M) = c(g)$ for all $g \in N$ obeys $\alpha_0 \in \{\alpha, -\alpha\}$.

**Proof.** Because $\cos$ is strictly decreasing on $[0, \pi]$, for any $u, v \in \mathbb{Z}_M$ we have $2\cos(2\pi u / M) = 2\cos(2\pi v / M)$ if and only if $u \equiv \pm v \pmod{M}$. Thus $c(g)$ determines the unordered pair $\{\alpha(g), -\alpha(g)\} \subset \mathbb{Z}_M$ for every $g \in N$.

Pick $g_0 \in N$ with $2\alpha(g_0) \not\equiv 0 \pmod{M}$, and let $\alpha_0 : N \to \mathbb{Z}_M$ be any homomorphism matching $c$ everywhere. Since $\alpha_0(g_0) \equiv \pm \alpha(g_0) \pmod{M}$, replacing $\alpha_0$ by $-\alpha_0$ if necessary we may assume $\alpha_0(g_0) = \alpha(g_0)$. Now take any $g \in N$:
- If $2\alpha(g) \equiv 0 \pmod{M}$, then $\alpha(g) = -\alpha(g)$, so $\alpha_0(g) \in \{\alpha(g), -\alpha(g)\}$ immediately forces $\alpha_0(g) = \alpha(g)$.
- If $2\alpha(g) \not\equiv 0 \pmod{M}$, suppose for contradiction that $\alpha_0(g) = -\alpha(g) \ne \alpha(g)$. Then $\alpha_0(g_0 g) = \alpha(g_0) - \alpha(g)$ must lie in $\{\alpha(g_0) + \alpha(g), -\alpha(g_0) - \alpha(g)\}$:
  - $\alpha(g_0) - \alpha(g) \equiv \alpha(g_0) + \alpha(g) \pmod{M} \implies 2\alpha(g) \equiv 0 \pmod{M}$, contradiction;
  - $\alpha(g_0) - \alpha(g) \equiv -\alpha(g_0) - \alpha(g) \pmod{M} \implies 2\alpha(g_0) \equiv 0 \pmod{M}$, contradiction.

Hence $\alpha_0(g) = \alpha(g)$ for all $g \in N$. (Explicitly, one constructs $\alpha_0$ directly by picking $g_0$ with $c(g_0) \notin \{2, -2\}$, choosing either root $a_0$ of $2\cos(2\pi a_0/M) = c(g_0)$, and for each $g \in N$ choosing the unique $a \in \mathbb{Z}_M$ matching $c(g)$ such that $a_0 + a$ matches $c(g_0 g)$.) $\square$

---

## 3. Exact Algorithm for Dihedral Groups $D_m$ ($m \ge 3$)

Write the dihedral group of order $2m$ as
$$
D_m = \langle r, s \mid r^m = s^2 = e,\ srs^{-1} = r^{-1} \rangle.
$$
Note the conjugation identities for all $a, b, j \in \mathbb{Z}_m$:
$$
r^j r^a r^{-j} = r^a, \qquad r^j (s r^b) r^{-j} = s r^{b - 2j},
$$
$$
(s r^j) r^a (s r^j)^{-1} = r^{-a}, \qquad (s r^j) (s r^b) (s r^j)^{-1} = s r^{2j - b},
$$
using $(s r^j)^{-1} = s r^j$.

Consider the faithful 2D unitary irreducible representation $\rho_1 : D_m \to U(2)$ defined by
$$
\rho_1(r) = \begin{pmatrix} \omega_m & 0 \\ 0 & \omega_m^{-1} \end{pmatrix}, \qquad
\rho_1(s) = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \qquad \omega_m = e^{2\pi i / m}.
$$
(Check: $\rho_1(r)^m = I_2$, $\rho_1(s)^2 = I_2$, $\rho_1(s)\rho_1(r)\rho_1(s)^{-1} = \rho_1(r)^{-1}$, both matrices are unitary, and $\ker(\rho_1) = \{e\}$.)

### Theorem 2 (Exact identification up to conjugacy in $D_m$)
Let $G$ be any finite group and $m \ge 3$. Given oracle access to $O_f$ for a promised homomorphism $f : G \to D_m$, there is a deterministic (probability-$1$) quantum algorithm that outputs a homomorphism $f_0 : G \to D_m$ conjugate to $f$ using:
- **2 quantum queries** if $m$ is odd (including $S_3 \cong D_3$),
- **3 quantum queries** if $m$ is even (including $D_4$).

**Proof.**

#### Case A: $m \ge 3$ odd.
1. **Query 1:** Run Lemma 1 with the 1D character $\chi_s : D_m \to \{\pm 1\}$ defined by $\chi_s(r) = 1$, $\chi_s(s) = -1$. With probability $1$ this recovers $\chi_s \circ f$, and hence the normal subgroup $N := \ker(\chi_s \circ f) = f^{-1}(\langle r \rangle)$ of index $1$ or $2$ in $G$.
2. **Query 2:** Run Lemma 1 with the faithful 2D irrep $\rho_1$, obtaining an irrep label $\sigma \in \widehat{G}$.

Let $H_0 := \operatorname{im}(f) \cap \langle r \rangle = \langle r^d \rangle$ of order $h := m/d$ (where $d \mid m$). Since $m$ is odd, $h \ne 2$.

- **Branch A1 ($N = G$, i.e., $\operatorname{im}(f) \subseteq \langle r \rangle$):** Write $f(g) = r^{\alpha(g)}$ for a homomorphism $\alpha : G \to \mathbb{Z}_m$. Then $(\rho_1 \circ f)(g) = \operatorname{diag}(\omega_m^{\alpha(g)}, \omega_m^{-\alpha(g)}) = \psi \oplus \psi^{-1}$, where $\psi(g) = \omega_m^{\alpha(g)}$. By Corollary 1.1(2), with probability $1$ the measured label $\sigma$ is a 1D character in $\{\psi, \psi^{-1}\}$. Defining $\alpha_0(g) \in \mathbb{Z}_m$ by $\sigma(g) = \omega_m^{\alpha_0(g)}$ and setting $f_0(g) := r^{\alpha_0(g)}$, we have $\alpha_0 = \alpha$ (so $f_0 = f$, $\eta = e$) or $\alpha_0 = -\alpha$ (so $s f_0(g) s^{-1} = r^{-\alpha_0(g)} = r^{\alpha(g)} = f(g)$, $\eta = s$).

- **Branch A2 ($N \subsetneq G$ and $\dim \sigma = 1$):** We claim this occurs iff $h = 1$ (i.e., $\operatorname{im}(f) = \{e, s r^{b_0}\} \cong C_2$ for some $b_0 \in \mathbb{Z}_m$). Indeed:
  - If $h = 1$, then $f(g) = e$ for $g \in N$ and $f(g) = s r^{b_0}$ for $g \in G \setminus N$. Since $\rho_1(s r^{b_0}) = \begin{pmatrix} 0 & \omega_m^{-b_0} \\ \omega_m^{b_0} & 0 \end{pmatrix}$ has eigenvalues $+1, -1$, we have $\rho_1 \circ f \cong \mathbf{1} \oplus (\chi_s \circ f)$, so $\sigma \in \{\mathbf{1}, \chi_s \circ f\}$ has dimension $1$ with probability $1$.
  - If $h \ge 3$, then $\rho_1(r^d) = \operatorname{diag}(\omega_h, \omega_h^{-1})$ with $\omega_h \ne \omega_h^{-1}$ has only the two coordinate lines $\mathbb{C} e_1, \mathbb{C} e_2$ as 1D invariant subspaces; neither is preserved by $\rho_1(s r^{b_0})$ (which swaps them). Thus $\rho_1 \circ f$ is irreducible of dimension $2$, so $\dim \sigma = 2$ with probability $1$.

  Set $f_0(g) := e$ for $g \in N$ and $f_0(g) := s$ for $g \in G \setminus N$. Since $m$ is odd, let $j \equiv -b_0 \cdot \frac{m+1}{2} \pmod{m}$; then $2j \equiv -b_0 \pmod{m}$, so $r^j f_0(g) r^{-j} = f(g)$ for all $g \in G$ (with $\eta = r^j$).

- **Branch A3 ($N \subsetneq G$ and $\dim \sigma = 2$):** By the argument in Branch A2, $h \ge 3$, $\rho_1 \circ f$ is irreducible, and by Corollary 1.1(1) we have $\sigma = [\rho_1 \circ f]$ with probability $1$. Thus $\chi_\sigma(g) = \operatorname{Tr}(\rho_1(f(g)))$ is known for every $g \in G$. On $N$, write $f(u) = r^{\alpha(u)}$ for a homomorphism $\alpha : N \to \mathbb{Z}_m$; then $\chi_\sigma(u) = 2\cos(2\pi \alpha(u)/m)$. Because $h \ge 3$ and $m$ is odd, there exists $u_0 \in N$ with $2\alpha(u_0) \not\equiv 0 \pmod{m}$. By Lemma 2, we recover a homomorphism $\alpha_0 : N \to \mathbb{Z}_m$ with $\alpha_0 = \varepsilon \alpha$ for some unknown $\varepsilon \in \{+1, -1\}$.

  Pick any $t_0 \in G \setminus N$, and write $f(t_0) = s r^{b_0}$ ($b_0 \in \mathbb{Z}_m$). Define $f_0 : G \to D_m$ by
  $$
  f_0(u) := r^{\alpha_0(u)} \quad (u \in N), \qquad f_0(g) := s \, r^{\alpha_0(t_0^{-1} g)} \quad (g \in G \setminus N).
  $$
  (Note $t_0^{-1} g \in N$ since $[G : N] = 2$.) Because $m$ is odd, put $2^{-1} \equiv \frac{m+1}{2} \pmod{m}$:
  - If $\varepsilon = +1$, set $j \equiv -b_0 \cdot 2^{-1} \pmod{m}$ and $\eta := r^j$. Then for $u \in N$, $\eta f_0(u) \eta^{-1} = r^{\alpha_0(u)} = r^{\alpha(u)} = f(u)$, and $\eta f_0(t_0) \eta^{-1} = r^j s r^{-j} = s r^{-2j} = s r^{b_0} = f(t_0)$.
  - If $\varepsilon = -1$, set $j \equiv b_0 \cdot 2^{-1} \pmod{m}$ and $\eta := s r^j$. Then for $u \in N$, $\eta f_0(u) \eta^{-1} = r^{-\alpha_0(u)} = r^{\alpha(u)} = f(u)$, and $\eta f_0(t_0) \eta^{-1} = (s r^j) s (s r^j)^{-1} = s r^{2j} = s r^{b_0} = f(t_0)$.

  In both cases, for every $g \in G \setminus N$ we have $g = t_0 (t_0^{-1} g)$, so $\eta f_0(g) \eta^{-1} = (\eta f_0(t_0) \eta^{-1})(\eta f_0(t_0^{-1} g) \eta^{-1}) = f(t_0) f(t_0^{-1} g) = f(g)$. Since $f_0 = \eta^{-1} f \eta$, $f_0$ is automatically a homomorphism conjugate to $f$.

#### Case B: $m = 2k \ge 4$ even.
1. **Queries 1–2:** Run Lemma 1 with the two 1D characters $\chi_s, \chi_r : D_m \to \{\pm 1\}$ defined by $\chi_s(r) = 1, \chi_s(s) = -1$ and $\chi_r(r) = -1, \chi_r(s) = 1$. Together they realize the abelian quotient $D_m / \langle r^2 \rangle \cong \mathbb{Z}_2 \times \mathbb{Z}_2$ (Theorem 19) and recover $\chi_s \circ f$ and $\chi_r \circ f$ with probability $1$. Let $N := \ker(\chi_s \circ f) = f^{-1}(\langle r \rangle)$. Notice that for every $t \in G \setminus N$, writing $f(t) = s r^b$, we have $\chi_r(f(t)) = (-1)^b$, so $\chi_r \circ f$ determines the exact parity $b \bmod 2$.
2. **Query 3:** Run Lemma 1 with the faithful 2D irrep $\rho_1$, obtaining $\sigma \in \widehat{G}$.

Let $H_0 := \operatorname{im}(f) \cap \langle r \rangle = \langle r^d \rangle$ of order $h := m/d$ ($d \mid m$).

- **Branch B1 ($N = G$):** Identical to Branch A1; $\sigma \in \{\psi, \psi^{-1}\}$ recovers $f_0(g) = r^{\alpha_0(g)}$ conjugate to $f$ via $\eta \in \{e, s\}$.

For Branches B2–B4, $N \subsetneq G$. Fix any $t_0 \in G \setminus N$, write $f(t_0) = s r^{b_0}$, and set $b_0' \in \{0, 1\}$ by $b_0' := 0$ if $\chi_r(f(t_0)) = 1$ and $b_0' := 1$ if $\chi_r(f(t_0)) = -1$. Then $b_0' \equiv b_0 \pmod{2}$, so both $b_0' - b_0$ and $b_0' + b_0$ are **even** integers!

We distinguish $h = 1$, $h = 2$, and $h \ge 3$ with probability $1$ from $\sigma$:
- If $h = 1$, then $f(N) = \{e\}$ and $f(G \setminus N) = \{s r^{b_0}\}$, so $\rho_1 \circ f \cong \mathbf{1} \oplus (\chi_s \circ f)$ and $\sigma \in \{\mathbf{1}, \chi_s \circ f\}$ (1D).
- If $h = 2$, then $H_0 = \{e, r^k\}$ and $\operatorname{im}(f) = \{e, r^k, s r^{b_0}, s r^{b_0 + k}\} \cong V_4$. Here $\rho_1(r^k) = -I_2$ and $\rho_1(s r^{b_0}) = \begin{pmatrix} 0 & \omega_m^{-b_0} \\ \omega_m^{b_0} & 0 \end{pmatrix}$ has eigenvalues $\pm 1$, so $\rho_1 \circ f \cong \psi_1 \oplus \psi_2$ splits into two distinct 1D characters $\psi_1, \psi_2$ satisfying $\psi_i(u) = -1$ whenever $f(u) = r^k$ (while $\psi_1(t_0) = +1$, $\psi_2(t_0) = -1$). Because $\chi_s(f(u)) = 1$ for $u \in N$ and $\psi_i(u) = -1$ for some $u \in N$, we have $\{\psi_1, \psi_2\} \cap \{\mathbf{1}, \chi_s \circ f\} = \emptyset$. Thus $\dim \sigma = 1$ and $\sigma \notin \{\mathbf{1}, \chi_s \circ f\}$ with probability $1$.
- If $h \ge 3$, then $\omega_h \ne \omega_h^{-1}$, so just as in Branch A2, $\rho_1 \circ f$ is irreducible of dimension $2$, giving $\dim \sigma = 2$ and $\sigma = [\rho_1 \circ f]$ with probability $1$.

Notice the three outcome sets are pairwise disjoint! Reconstruction:
- **Branch B2 ($\sigma \in \{\mathbf{1}, \chi_s \circ f\}$, so $h = 1$):** Set $f_0(u) := e$ ($u \in N$) and $f_0(g) := s r^{b_0'}$ ($g \in G \setminus N$). With $j := (b_0' - b_0)/2 \in \mathbb{Z}$, $\eta := r^j$ satisfies $\eta f_0(g) \eta^{-1} = f(g)$ for all $g \in G$.
- **Branch B3 ($\dim \sigma = 1$ and $\sigma \notin \{\mathbf{1}, \chi_s \circ f\}$, so $h = 2$):** On $N$, $\sigma(u) = 1 \iff f(u) = e$ and $\sigma(u) = -1 \iff f(u) = r^k$ (for both choices $\sigma \in \{\psi_1, \psi_2\}$). Define $f_0(u) := e$ if $\sigma(u) = 1$ else $r^k$ ($u \in N$), and $f_0(g) := s r^{b_0'} f_0(t_0^{-1} g)$ ($g \in G \setminus N$). With $j := (b_0' - b_0)/2 \in \mathbb{Z}$ and $\eta := r^j$, we have $\eta r^k \eta^{-1} = r^k$ and $\eta (s r^{b_0'}) \eta^{-1} = s r^{b_0' - 2j} = s r^{b_0} = f(t_0)$, hence $\eta f_0(g) \eta^{-1} = f(g)$ for all $g \in G$.
- **Branch B4 ($\dim \sigma = 2$, so $h \ge 3$):** Because $h \ge 3$, there exists $u_0 \in N$ with $f(u_0) = r^d$ and $2d \not\equiv 0 \pmod{m}$. By Lemma 2 applied to $\chi_\sigma|_N$, we recover a homomorphism $\alpha_0 : N \to \mathbb{Z}_m$ satisfying $\alpha_0 = \varepsilon \alpha$ for some $\varepsilon \in \{+1, -1\}$. Define $f_0(u) := r^{\alpha_0(u)}$ ($u \in N$) and $f_0(g) := s r^{b_0'} f_0(t_0^{-1} g)$ ($g \in G \setminus N$).
  - If $\varepsilon = +1$, set $j := (b_0' - b_0)/2 \in \mathbb{Z}$ and $\eta := r^j$; then $\eta f_0(u) \eta^{-1} = r^{\alpha_0(u)} = f(u)$ and $\eta f_0(t_0) \eta^{-1} = s r^{b_0' - 2j} = s r^{b_0} = f(t_0)$.
  - If $\varepsilon = -1$, set $j := (b_0' + b_0)/2 \in \mathbb{Z}$ and $\eta := s r^j$; then $\eta f_0(u) \eta^{-1} = r^{-\alpha_0(u)} = f(u)$ and $\eta f_0(t_0) \eta^{-1} = s r^{2j - b_0'} = s r^{b_0} = f(t_0)$.
  In both cases, $\eta f_0(g) \eta^{-1} = f(g)$ for all $g \in G$ (so $f_0$ is a homomorphism conjugate to $f$). $\square$

---

## 4. Exact Algorithm for Dicyclic Groups $\mathrm{Dic}_n$ ($n \ge 2$, including $Q_8 = \mathrm{Dic}_2$)

Write the dicyclic group of order $4n$ ($n \ge 2$) as
$$
\mathrm{Dic}_n = \langle a, x \mid a^{2n} = e,\ x^2 = a^n,\ xax^{-1} = a^{-1} \rangle.
$$
For $n = 2$, $\mathrm{Dic}_2 \cong Q_8$ via $a \mapsto i, x \mapsto j, xa \mapsto -k, a^2 \mapsto -1$. Using $x^{-1} = x a^n$, the conjugation identities for all $t, b, j \in \mathbb{Z}_{2n}$ are:
$$
a^j a^t a^{-j} = a^t, \qquad a^j (x a^b) a^{-j} = x a^{b - 2j},
$$
$$
(x a^j) a^t (x a^j)^{-1} = a^{-t}, \qquad (x a^j)(x a^b)(x a^j)^{-1} = x a^{2j - b}.
$$
(Check the last identity: $(xa^j)(xa^b)(a^{-j}xa^n) = (x^2 a^{b-j})(xa^{j+n}) = a^{n+b-j} x a^{j+n} = x a^{j-b-n+j+n} = x a^{2j-b}$.)

Note that $\langle a^2 \rangle \trianglelefteq \mathrm{Dic}_n$ is normal of order $n$, and the quotient $\mathrm{Dic}_n / \langle a^2 \rangle$ is abelian of order $4$:
- If $n$ is **odd**, then $a \equiv a^n = x^2 \pmod{\langle a^2 \rangle}$, so $\mathrm{Dic}_n / \langle a^2 \rangle = \langle \bar{x} \rangle \cong C_4$, with $a^t \mapsto \bar{x}^{2(t \bmod 2)}$ and $x a^b \mapsto \bar{x}^{1 + 2(b \bmod 2)}$.
- If $n$ is **even**, then $x^2 = a^n \in \langle a^2 \rangle$, so $\mathrm{Dic}_n / \langle a^2 \rangle = \langle \bar{a}, \bar{x} \rangle \cong \mathbb{Z}_2 \times \mathbb{Z}_2$, with $a^t \mapsto \bar{a}^{t \bmod 2}$ and $x a^b \mapsto \bar{x} \bar{a}^{b \bmod 2}$.

In both parities: (i) $f(g) \in \langle a \rangle \iff \bar{f}(g) \in \{1, \bar{a}\}$ (where $\bar{a} = \bar{x}^2$ for odd $n$); and (ii) for $f(t) = x a^b \notin \langle a \rangle$, the quotient value $\bar{f}(t)$ uniquely determines $b \bmod 2$ (equal to $0$ iff $\bar{f}(t) = \bar{x}$, and $1$ iff $\bar{f}(t) \in \{\bar{x}\bar{a}, \bar{x}^3\}$).

Define the faithful 2D unitary irreducible representation $\rho_1 : \mathrm{Dic}_n \to U(2)$ by
$$
\rho_1(a) = \begin{pmatrix} \omega_{2n} & 0 \\ 0 & \omega_{2n}^{-1} \end{pmatrix}, \qquad
\rho_1(x) = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}, \qquad \omega_{2n} = e^{2\pi i / (2n)}.
$$
(Check: $\rho_1(a)^{2n} = I_2$, $\rho_1(x)^2 = -I_2 = \rho_1(a^n)$, $\rho_1(x)\rho_1(a)\rho_1(x)^{-1} = \rho_1(a)^{-1}$, unitary, and $\ker(\rho_1) = \{e\}$.)

### Theorem 3 (Exact identification up to conjugacy in $\mathrm{Dic}_n$)
Let $G$ be any finite group and $n \ge 2$. Given oracle access to $O_f$ for a promised homomorphism $f : G \to \mathrm{Dic}_n$, there is a deterministic (probability-$1$) quantum algorithm outputting a homomorphism $f_0 : G \to \mathrm{Dic}_n$ conjugate to $f$ using:
- **2 quantum queries** if $n$ is odd,
- **3 quantum queries** if $n$ is even (including $Q_8 = \mathrm{Dic}_2$).

**Proof.**
1. **Abelian-quotient query(ies):** Apply Theorem 19 (via Lemma 1) to the quotient $q : \mathrm{Dic}_n \to \mathrm{Dic}_n / \langle a^2 \rangle$. This uses **1 query** when $n$ is odd ($C_4$) and **2 queries** when $n$ is even ($\mathbb{Z}_2 \times \mathbb{Z}_2$), recovering $\bar{f} := q \circ f$ with probability $1$, and hence the subgroup $N := f^{-1}(\langle a \rangle)$ of index $1$ or $2$.
2. **Last query:** Apply Lemma 1 with the faithful 2D irrep $\rho_1$, obtaining $\sigma \in \widehat{G}$.

Let $H_0 := \operatorname{im}(f) \cap \langle a \rangle = \langle a^d \rangle$ of order $h := 2n/d$ ($d \mid 2n$).

- **Branch C1 ($N = G$, i.e., $\operatorname{im}(f) \subseteq \langle a \rangle$):** Write $f(g) = a^{\alpha(g)}$ ($\alpha : G \to \mathbb{Z}_{2n}$). Then $\rho_1 \circ f = \psi \oplus \psi^{-1}$ with $\psi(g) = \omega_{2n}^{\alpha(g)}$. By Corollary 1.1(2), $\sigma \in \{\psi, \psi^{-1}\}$ (1D) with probability $1$. Defining $\alpha_0(g) \in \mathbb{Z}_{2n}$ by $\sigma(g) = \omega_{2n}^{\alpha_0(g)}$ and $f_0(g) := a^{\alpha_0(g)}$, we have $f_0 = f$ ($\eta = e$) or $x f_0(g) x^{-1} = f(g)$ ($\eta = x$).

For Branches C2–C3, $N \subsetneq G$. Then for any $t_0 \in G \setminus N$, writing $f(t_0) = x a^{b_0}$, we have $a^n = x^2 = (x a^{b_0})^2 = f(t_0^2) \in H_0$. Since $a^n$ has order $2$, $h = |H_0|$ is **even**, so either $h = 2$ or $h \ge 4$. Set $b_0' := 0$ if $\bar{f}(t_0) = \bar{x}$ and $b_0' := 1$ otherwise; then $b_0' \equiv b_0 \pmod{2}$.

- **Branch C2 ($\dim \sigma = 1$, which occurs iff $h = 2$):**
  - If $h = 2$, then $H_0 = \{e, a^n\}$ and $\operatorname{im}(f) = \{e, a^n, x a^{b_0}, x a^{b_0+n}\} \cong C_4$. Since $\rho_1(a^n) = -I_2$ and $\rho_1(x a^{b_0}) = \begin{pmatrix} 0 & \omega_{2n}^{-b_0} \\ -\omega_{2n}^{b_0} & 0 \end{pmatrix}$ has eigenvalues $\pm i$, we have $\rho_1 \circ f \cong \psi \oplus \psi^{-1}$ with $\psi(u) = 1$ if $f(u) = e$ and $\psi(u) = -1$ if $f(u) = a^n$ (for $u \in N$). By Corollary 1.1(2), $\sigma \in \{\psi, \psi^{-1}\}$ has dimension $1$ with probability $1$.
  - If $h \ge 4$, then $\omega_{2n}^d \ne \omega_{2n}^{-d}$, so the only 1D invariant subspaces of $\rho_1(a^d)$ are $\mathbb{C} e_1, \mathbb{C} e_2$, which are swapped by $\rho_1(x a^{b_0})$; hence $\rho_1 \circ f$ is irreducible of dimension $2$, and $\dim \sigma = 2$ with probability $1$.

  In Branch C2, define $f_0(u) := e$ if $\sigma(u) = 1$ else $a^n$ ($u \in N$), and $f_0(g) := x a^{b_0'} f_0(t_0^{-1} g)$ ($g \in G \setminus N$). Since $b_0' \equiv b_0 \pmod{2}$, let $j := (b_0' - b_0)/2 \in \mathbb{Z}$ and $\eta := a^j$; then $\eta f_0(u) \eta^{-1} = f(u)$ ($u \in N$, since $a^n$ is central) and $\eta (x a^{b_0'}) \eta^{-1} = x a^{b_0' - 2j} = x a^{b_0} = f(t_0)$, hence $\eta f_0(g) \eta^{-1} = f(g)$ for all $g \in G$.

- **Branch C3 ($\dim \sigma = 2$, so $h \ge 4$):** By Corollary 1.1(1), $\sigma = [\rho_1 \circ f]$ with probability $1$. Write $f(u) = a^{\alpha(u)}$ for $u \in N$ ($\alpha : N \to \mathbb{Z}_{2n}$). Since $h \ge 4$, $u_0 \in N$ with $f(u_0) = a^d$ has order $\ge 4$, so $2\alpha(u_0) \not\equiv 0 \pmod{2n}$. By Lemma 2 applied to $\chi_\sigma|_N$ (with $M = 2n$), we recover $\alpha_0 : N \to \mathbb{Z}_{2n}$ with $\alpha_0 = \varepsilon \alpha$ for some $\varepsilon \in \{+1, -1\}$. Define $f_0(u) := a^{\alpha_0(u)}$ ($u \in N$) and $f_0(g) := x a^{b_0'} f_0(t_0^{-1} g)$ ($g \in G \setminus N$).
  - If $\varepsilon = +1$, put $j := (b_0' - b_0)/2 \in \mathbb{Z}$ and $\eta := a^j$: $\eta f_0(u) \eta^{-1} = f(u)$ and $\eta (x a^{b_0'}) \eta^{-1} = x a^{b_0' - 2j} = x a^{b_0} = f(t_0)$.
  - If $\varepsilon = -1$, put $j := (b_0' + b_0)/2 \in \mathbb{Z}$ and $\eta := x a^j$: $\eta f_0(u) \eta^{-1} = a^{-\alpha_0(u)} = f(u)$ and $\eta (x a^{b_0'}) \eta^{-1} = x a^{2j - b_0'} = x a^{b_0} = f(t_0)$.
  In both cases $\eta f_0(g) \eta^{-1} = f(g)$ for all $g \in G$, so $f_0$ is a homomorphism conjugate to $f$. $\square$

---

## 5. Exact Identification, Direct-Product Closure, and Classical Lower Bound

### Proposition 4 (Exact identification from conjugacy)
Suppose an algorithm produces $f_0 : G \to H$ promised to satisfy $f(g) = \eta f_0(g) \eta^{-1}$ for all $g \in G$ and some $\eta \in H$. Let $\{f_0(g_1), \dots, f_0(g_t)\}$ be any generating set of $\operatorname{im}(f_0)$. Querying $y_i := f(g_i)$ for $i = 1, \dots, t$ (each simulable by 1 quantum query to $O_f |g_i, e\rangle = |g_i, f(g_i)\rangle$ followed by computational-basis measurement) determines $f$ **exactly** (even if $Z(H) \ne \{e\}$).

**Proof.** By promise there exists at least one $\eta' \in H$ satisfying $\eta' f_0(g_i) (\eta')^{-1} = y_i$ for all $i = 1, \dots, t$. For any such $\eta'$, the homomorphisms $f$ and $g \mapsto \eta' f_0(g) (\eta')^{-1}$ agree on $g_1, \dots, g_t$. Since every $g \in G$ satisfies $f_0(g) = w(f_0(g_1), \dots, f_0(g_t))$ for some group word $w$, we have
$$
f(g) = \eta f_0(g) \eta^{-1} = w(\eta f_0(g_1) \eta^{-1}, \dots, \eta f_0(g_t) \eta^{-1}) = w(y_1, \dots, y_t) = \eta' f_0(g) (\eta')^{-1}
$$
for all $g \in G$, independent of the choice of valid $\eta'$. $\square$

Every subgroup of $D_m$ or $\mathrm{Dic}_n$ is generated by at most $2$ elements (at most one element of $\langle r \rangle$ or $\langle a \rangle$, plus at most one element outside it). Therefore, Theorems 2–3 combined with Proposition 4 give **exact** (not merely up-to-conjugacy) deterministic quantum identification of $f : G \to H$ in at most:
- **4 queries** for $D_m$ ($m \ge 3$ odd) and $\mathrm{Dic}_n$ ($n \ge 3$ odd),
- **5 queries** for $D_m$ ($m \ge 4$ even) and $\mathrm{Dic}_n$ ($n \ge 2$ even, incl. $Q_8$).

### Proposition 5 (Direct-product closure)
Let $H = H_1 \times \dots \times H_r$, where each factor $H_i$ is either a cyclic prime-power group $\mathbb{Z}_{p_i^{e_i}}$, a dihedral group $D_{m_i}$ ($m_i \ge 3$), or a dicyclic group $\mathrm{Dic}_{n_i}$ ($n_i \ge 2$). Let $q(H_i) \in \{1, 2, 3\}$ and $q_{\mathrm{ex}}(H_i) \in \{1, 4, 5\}$ be the corresponding up-to-conjugacy and exact query counts (with $q(\mathbb{Z}_{p^e}) = q_{\mathrm{ex}}(\mathbb{Z}_{p^e}) = 1$ by Theorem 18). Then for any finite group $G$, any promised homomorphism $f : G \to H$ is identified with probability $1$ in:
- $\sum_{i=1}^r q(H_i)$ quantum queries up to conjugacy in $H$, and
- $\sum_{i=1}^r q_{\mathrm{ex}}(H_i)$ total queries **exactly**.

**Proof.** Let $\pi_i : H \to H_i$ be the $i$-th projection and $f_i := \pi_i \circ f : G \to H_i$. Every irrep $\rho$ of $H_i$ pulls back to an irrep $\rho \circ \pi_i$ of $H$, so Lemma 1 simulates the subroutine for $f_i$ directly using queries to $O_f$. Running the factor-$i$ subroutine yields $f_{i,0}$ conjugate to $f_i$ via some $\eta_i \in H_i$ (in $q(H_i)$ queries). Since $\eta := (\eta_1, \dots, \eta_r) \in H$ satisfies $\eta (f_{1,0}(g), \dots, f_{r,0}(g)) \eta^{-1} = f(g)$ for all $g \in G$, the tuple $(f_{1,0}, \dots, f_{r,0})$ solves the up-to-conjugacy problem in $\sum_i q(H_i)$ queries. Applying Proposition 4 independently to each factor uses at most $\sum_i (q_{\mathrm{ex}}(H_i) - q(H_i))$ classical queries (at most $2$ per dihedral or dicyclic factor, $0$ per cyclic factor), recovering $f$ exactly in $\sum_i q_{\mathrm{ex}}(H_i)$ total queries. $\square$

### Proposition 6 (Classical lower bound and unbounded quantum-classical separation)
1. **Non-abelian targets:** Let $G = \mathbb{Z}_2^k$ ($k \ge 1$) and let $H$ be any finite group containing an element $z \in H$ of order $2$ (in particular, every $D_m$ with $m \ge 3$ via $z = s$, and every $\mathrm{Dic}_n$ with $n \ge 2$ via $z = a^n$). Then there exist $2^k$ pairwise non-conjugate homomorphisms $G \to H$. Consequently:
   - Any classical **deterministic** algorithm identifying $f$ (even up to conjugacy!) requires at least $k / \log_2 |H|$ queries.
   - Any classical **randomized** algorithm identifying $f$ (even up to conjugacy) with success probability $\ge 2/3$ requires at least $(k - \log_2(3/2)) / \log_2 |H| = \Omega(k / \log_2 |H|)$ queries.
   In contrast, Theorems 2–3 and Proposition 4 solve the problem deterministically in $\le 3$ quantum queries up to conjugacy and $\le 5$ exact queries, independent of $k$.
2. **Abelian case (§3.1 optimality note):** For $G = \mathbb{Z}_p^k$ and $A = \mathbb{Z}_p$ ($p$ prime), $|\operatorname{Hom}(G, A)| = p^k$ while each classical query gives at most $\log_2 p$ bits, so any deterministic classical algorithm requires at least $k$ queries — matching Lemma 13 of Zeng & Vicary exactly (versus $1$ quantum query by Theorem 18).

**Proof.** For each linear functional $\ell : \mathbb{Z}_2^k \to \mathbb{Z}_2$, define $f_\ell(g) := z^{\ell(g)}$. Since $z^2 = e$, $f_\ell$ is a group homomorphism. If $\ell_1 \ne \ell_2$, pick $g \in G$ with $\ell_1(g) \ne \ell_2(g)$; then $\{f_{\ell_1}(g), f_{\ell_2}(g)\} = \{e, z\}$. Since $\eta e \eta^{-1} = e \ne z$ for all $\eta \in H$, $f_{\ell_1}$ and $f_{\ell_2}$ are not conjugate. A deterministic (resp. randomized) classical decision tree of query depth $q$ has at most $|H|^q$ leaves, so exact (resp. $\ge 2/3$ success probability, by averaging/Yao over deterministic trees of depth $\le q$) identification over $2^k$ pairwise non-conjugate instances requires $|H|^q \ge 2^k$ (resp. $|H|^q \ge \frac{2}{3} \cdot 2^k$), yielding the stated bounds. (For $\mathbb{Z}_p^k \to \mathbb{Z}_p$, $|\operatorname{Hom}| = p^k \le p^q \implies q \ge k$; note that this abelian bound $k$ is standard Bernstein–Vazirani / Høyer context.) $\square$

---

## 6. Remarks on Remaining Open Scope

The exact quotient-plus-irrep strategy above succeeds whenever $H$ admits a normal abelian subgroup $K$ with abelian quotient $H/K$ and a faithful irreducible representation $\rho$ whose restriction to every subgroup containing a non-trivial element outside $K$ is either irreducible or a sum of two 1D irreps. Extending this to arbitrary finite non-abelian targets $H$ (such as $S_n, A_n$ for $n \ge 4$ and non-abelian simple groups) remains open and is the natural continuation of §3.3. (Note also that our proof uses exact quantum Fourier transforms over $G$ and $H$ in the query-complexity model of §3.2; we do not address gate complexity of synthesizing $|\rho_{11}\rangle$ or implementing $\mathrm{QFT}_G$ beyond citing Childs & van Dam (2010), *Rev. Mod. Phys.* 82:1–52, as cited in the paper.)
