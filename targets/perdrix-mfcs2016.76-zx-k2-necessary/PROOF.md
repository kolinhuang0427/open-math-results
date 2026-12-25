# Proof: Necessity of `(K2)` in the ZX-Calculus Augmented with Supplementarity

## Theorem

Consider the scalar-exact ZX-calculus of Perdrix and Wang (*MFCS 2016*, `doi:10.4230/LIPIcs.MFCS.2016.76`, §2.1–2.2, Fig. 1, with strict matrix equality as specified on p. 76:3) augmented with the supplementarity axiom `(Sup)` (Eq. (1), p. 76:8; equivalently, merging antiphase twins, Theorem 7, p. 76:12). Let $\mathcal{R}$ denote this rule set **without** `(K2)`:
$$\mathcal{R} := \{(\mathrm{S1}), (\mathrm{S2}), (\mathrm{S3}), (\mathrm{B1}), (\mathrm{B2}), (\mathrm{K1}), (\mathrm{EU}), (\mathrm{H}), (\mathrm{IV}), (\mathrm{ZO}), (\mathrm{Sup})\},$$
closed under colour-swap, upside-down reflection, dagger, contextual composition/tensor, and "only topology matters" (including Eqs. (A)–(D) on p. 76:6). Let $(\mathrm{K2})_\alpha$ denote the instance of rule `(K2)` at angle $\alpha \in [0, 2\pi)$ (including its colour-swapped, upside-down, and daggered versions).

Then for every angle $\alpha \in [0, 2\pi)$:
$$\mathcal{R} \;\vdash\; (\mathrm{K2})_\alpha \quad\Longleftrightarrow\quad \alpha \equiv 0 \pmod{\tfrac{\pi}{2}}.$$

In particular, `(K2)` is strictly necessary (cannot be derived from $\mathcal{R}$) in the full ZX-calculus and in the $\frac{\pi}{4}$-fragment (Clifford+T quantum mechanics), answering affirmatively the open question in `LIPIcs.MFCS.2016.76` §6 (p. 76:12) and `arXiv:1602.04744` (`appendix_rules.tex`).

*(Note on `(\Leftarrow)`: For $\alpha \in \{0, \frac{\pi}{2}, \pi, \frac{3\pi}{2}\}$, derivability of $(\mathrm{K2})_\alpha$ from $\mathcal{R} \setminus \{(\mathrm{Sup})\}$ is already proved in Backens–Perdrix–Wang `[5]`, `arXiv:1602.04744`, the `(K2)` derivation lemma of `[5]`. Moreover, even adding all stabilizer instances $\{(\mathrm{K2})_\beta : \beta \in \frac{\pi}{2}\mathbb{Z}\}$ to $\mathcal{R}$ still does not allow deriving $(\mathrm{K2})_\alpha$ for any $\alpha \notin \frac{\pi}{2}\mathbb{Z}$.)*

---

## Step 1: The Character-Twisted Interpretation $\llbracket \cdot \rrbracket_c$

Let $c : (\mathbb{R}/2\pi\mathbb{Z}, +) \to (\mathbb{C}^\times, \cdot)$ be any group homomorphism satisfying $c(\pi/2) = 1$. For the main theorem, take the concrete homomorphism
$$c(\alpha) := e^{4i\alpha}.$$
Verify its properties:
- **Well-defined on $\mathbb{R}/2\pi\mathbb{Z}$:** $e^{4i(\alpha + 2\pi)} = e^{4i\alpha} e^{8\pi i} = e^{4i\alpha}$.
- **Multiplicative:** $c(\alpha + \beta) = e^{4i(\alpha+\beta)} = c(\alpha) c(\beta)$, so $c(0) = 1$ and $c(-\alpha) = c(\alpha)^{-1} = \overline{c(\alpha)}$.
- **Kernel:** $c(\alpha) = 1 \iff 4\alpha \in 2\pi\mathbb{Z} \iff \alpha \in \frac{\pi}{2}\mathbb{Z}$. In particular, $c(0) = c(\pm\frac{\pi}{2}) = c(\pi) = c(\frac{3\pi}{2}) = 1$, while $c(\alpha) \neq 1$ for every $\alpha \in [0, 2\pi) \setminus \{0, \frac{\pi}{2}, \pi, \frac{3\pi}{2}\}$ (e.g., $c(\frac{\pi}{4}) = e^{i\pi} = -1$).

Following the definition of the standard interpretation $\llbracket \cdot \rrbracket$ on the generators of the ZX-calculus (`MFCS 2016` §2.1, pp. 76:3–76:4), define $\llbracket \cdot \rrbracket_c$ inductively by:
- $\llbracket D_1 \otimes D_2 \rrbracket_c := \llbracket D_1 \rrbracket_c \otimes \llbracket D_2 \rrbracket_c$ and $\llbracket D_2 \circ D_1 \rrbracket_c := \llbracket D_2 \rrbracket_c \circ \llbracket D_1 \rrbracket_c$;
- On all structural generators $g \in \{e, \mathbb{I}, \sigma, \varepsilon, \eta, H\}$, set $\llbracket g \rrbracket_c := \llbracket g \rrbracket$;
- On every green and red spider ($a, b \in \mathbb{N}$, $\alpha \in [0, 2\pi)$), set
  $$\llbracket R_Z^{(a,b)}(\alpha) \rrbracket_c := c(\alpha)\, \llbracket R_Z^{(a,b)}(\alpha) \rrbracket, \qquad \llbracket R_X^{(a,b)}(\alpha) \rrbracket_c := c(\alpha)\, \llbracket R_X^{(a,b)}(\alpha) \rrbracket.$$
  *(Note: this includes $a = b = 0$, where $\llbracket R_Z^{(0,0)}(\alpha) \rrbracket_c = \llbracket R_X^{(0,0)}(\alpha) \rrbracket_c = c(\alpha)(1 + e^{i\alpha})$.)*

Because $\mathbb{C}$-linear scalar multiplication commutes with matrix multiplication and Kronecker product, an immediate structural induction yields the closed-form formula:
$$\llbracket D \rrbracket_c = c(\Phi(D))\, \llbracket D \rrbracket, \qquad \text{where } \Phi(D) := \sum_{v \in V_{\mathrm{dot}}(D)} \alpha_v \pmod{2\pi}, \tag{1}$$
and $V_{\mathrm{dot}}(D)$ is the multiset of all green and red vertices in $D$, with $\alpha_v$ the phase label of $v$.

Since $c$ takes values in the unit circle ($c(-\alpha) = \overline{c(\alpha)}$), $\llbracket \cdot \rrbracket_c$ is a strict $\dagger$-compact closed functor from the free $\dagger$-compact closed category of ZX-diagrams to $\mathbf{FdHilb}$ (preserving objects $\mathbb{C}^{2^n}$, identities, compositions, tensor products, swaps, cups, caps, and daggers). Moreover, since $\llbracket D \rrbracket$ already satisfies all axioms of $\mathcal{R} \cup \{(\mathrm{K2})\}$ and "only topology matters", for any two diagrams $D_1, D_2$ satisfying $\llbracket D_1 \rrbracket = \llbracket D_2 \rrbracket$,
$$c(\Phi(D_1)) = c(\Phi(D_2)) \;\Longrightarrow\; \llbracket D_1 \rrbracket_c = \llbracket D_2 \rrbracket_c, \tag{2}$$
and conversely, if $\llbracket D_1 \rrbracket = \llbracket D_2 \rrbracket \neq 0$,
$$\llbracket D_1 \rrbracket_c = \llbracket D_2 \rrbracket_c \;\Longleftrightarrow\; c(\Phi(D_1)) = c(\Phi(D_2)) \;\Longleftrightarrow\; \Phi(D_1) \equiv \Phi(D_2) \pmod{\tfrac{\pi}{2}}. \tag{3}$$

Notice also that for any homomorphism $c$ with $c(\pi/2) = 1$, $\llbracket \cdot \rrbracket_c$ preserves:
- **Context:** $\Phi(D \otimes D_1) = \Phi(D) + \Phi(D_1)$ and $\Phi(D \circ D_1) = \Phi(D) + \Phi(D_1)$, so $\llbracket D_1 \rrbracket_c = \llbracket D_2 \rrbracket_c$ implies equality under all contextual embeddings.
- **Only topology matters (incl. Eqs. (A)–(D)):** planar/3D deformation and bending wires with $\eta, \varepsilon$ preserve the multiset of dot angles, so $\Phi$ is invariant.
- **Colour-swap:** swaps $R_Z \leftrightarrow R_X$ without changing angles, so $\Phi(\overline{D}) = \Phi(D)$.
- **Upside-down (vertical reflection):** preserves all angles, so $\Phi(D^{\updownarrow}) = \Phi(D)$.
- **Dagger:** negates all angles, so $\Phi(D^\dagger) = -\Phi(D) \pmod{2\pi}$; hence $c(\Phi(D_1)) = c(\Phi(D_2))$ implies $c(\Phi(D_1^\dagger)) = c(\Phi(D_1))^{-1} = c(\Phi(D_2))^{-1} = c(\Phi(D_2^\dagger))$.

*(Also notice that $\llbracket \cdot \rrbracket_c$ preserves the $\frac{\pi}{4}$-fragment and any fragment closed under phase addition, since $c(\alpha) = e^{4i\alpha} \in \{\pm 1\}$ for $\alpha \in \frac{\pi}{4}\mathbb{Z}$.)*

---

## Step 2: Soundness of $\mathcal{R}$ under $\llbracket \cdot \rrbracket_c$

By `(2)` and the soundness of $\llbracket \cdot \rrbracket$, it suffices to check $\Phi(\mathrm{LHS}) \equiv \Phi(\mathrm{RHS}) \pmod{\pi/2}$ for each axiom in $\mathcal{R}$ (since all symmetries and contextual closure follow from Step 1). Indeed, for every axiom of $\mathcal{R}$ except `(K1)` and `(EU)`, we have exact equality $\Phi(\mathrm{LHS}) \equiv \Phi(\mathrm{RHS}) \pmod{2\pi}$:

| Rule (`MFCS 2016`) | Dot angles in LHS | Dot angles in RHS | $\Phi(\mathrm{LHS}) - \Phi(\mathrm{RHS}) \pmod{2\pi}$ | $\bmod \frac{\pi}{2}$ |
|---|---|---|---|---|
| `(S1)` (any arities, incl. scalars & loops) | $\alpha, \beta$ | $\alpha + \beta$ | $0$ | $0$ |
| `(S2)` | $0$ | *(none)* | $0$ | $0$ |
| `(S3)` | *(none)* | $0$ | $0$ | $0$ |
| `(B1)` | $0, 0, 0, 0$ | $0, 0$ | $0$ | $0$ |
| `(B2)` | $0, 0, 0, 0, 0, 0$ | $0, 0$ | $0$ | $0$ |
| `(K1)` ($k \ge 0$ output legs) | $\pi, 0$ | $0, \underbrace{\pi, \dots, \pi}_{k}$ | $(1 - k)\pi$ | $0$ |
| `(EU)` (Euler decomposition of $H$) | $0, 0, 0, 0$ | $-\frac{\pi}{2}, -\frac{\pi}{2}, \frac{\pi}{2}, \frac{\pi}{2}, \frac{\pi}{2}$ | $-\frac{\pi}{2}$ | $0$ |
| `(H)` (any arities $n, m \ge 0$) | $\alpha$ | $\alpha$ | $0$ | $0$ |
| `(IV)` | $0, 0, 0, 0$ | *(none)* | $0$ | $0$ |
| `(ZO)` (and `(ZO')`, Lemma 9, flipped) | $\pi$ | $\pi, 0, 0$ | $0$ | $0$ |
| `(Sup)` (Eq. (1), p. 76:8) | $\alpha, \alpha + \pi, 0$ | $2\alpha + \pi, 0$ | $0$ | $0$ |

*(Checks on `(Sup)` variants, `(IV)`, `(ZO')`, and `(EU)` details:*
- *In `(Sup)` Eq. (1) (p. 76:8, `suppplenew.tikz`), the LHS is $R_X^{(2,1)}(0) \circ \bigl(R_Z^{(0,1)}(\alpha) \otimes R_Z^{(0,1)}(\alpha + \pi)\bigr)$ (dot angles $\alpha, \alpha + \pi, 0$, sum $2\alpha + \pi$), while the RHS is $R_X^{(2,1)}(0) \circ R_Z^{(0,2)}(2\alpha + \pi)$ (two parallel wires connecting a green $2\alpha + \pi$ spider to a red $0$ spider, with no external scalar factor; dot angles $2\alpha + \pi, 0$, sum $2\alpha + \pi$). The scalar inverse rule `(IV)` (Fig. 1, p. 76:5) is $\bigl(R_Z^{(1,0)}(0) \circ R_X^{(0,1)}(0)\bigr) \otimes \bigl(R_Z^{(3,0)}(0) \circ R_X^{(0,3)}(0)\bigr) = e$, i.e., $s \otimes s^{-1} = e$ with $s = \sqrt{2}$ and the 3-wire dumbbell $s^{-1} = 1/\sqrt{2}$ (four $0$-dots vs. none, difference $0$). The first equation on p. 76:7 (middle equation of Lemma 1, p. 76:8, `prop1sc.tikz = prop2sc.tikz`) has LHS $\bigl(R_Z^{(0,0)}(0) \otimes R_Z^{(0,0)}(0)\bigr) \otimes \bigl(R_X^{(2,1)}(0) \circ (R_Z^{(1,1)}(\alpha) \otimes R_Z^{(1,1)}(\alpha + \pi)) \circ R_X^{(1,2)}(0)\bigr)$ (six dots: $\alpha, \alpha + \pi, 0, 0, 0, 0$) and RHS $R_Z^{(0,0)}(2\alpha + \pi) \otimes \bigl(R_X^{(0,1)}(0) \circ R_X^{(1,0)}(0)\bigr)$ (three dots: $2\alpha + \pi, 0, 0$, no external scalar factor; difference $0$). Theorem 7's general antiphase-twin merge replaces two dots of angles $\alpha$ and $\alpha + \pi$ by a single dot of angle $2\alpha + \pi$ leaving all other dots unchanged (difference $0$).*
- *In `(EU)` (Fig. 1, p. 76:5), every single dot angle belongs to $\{0, \frac{\pi}{2}, -\frac{\pi}{2}\} \subset \frac{\pi}{2}\mathbb{Z}$, so every dot individually has $c(\theta) = 1$ (regardless of exact sign assignments among $\pm\frac{\pi}{2}$ in the scalar gadget).*
- *For the third equation of Lemma 1 (p. 76:8) / second equation of p. 76:7, Lemma 1 itself states "In the ZX calculus...", i.e., its derivation from Eq. (1) uses `(K2)` to flip a phase $\alpha \to -\alpha$; it is not the axiom `(Sup)` defined in §3 (Eq. (1)).*
- *In `(ZO')` (Lemma 9, p. 76:12), the equation is $R_Z^{(0,0)}(\pi) \otimes \bigl(R_Z^{(1,0)}(0) \circ R_X^{(0,1)}(0)\bigr) = R_Z^{(0,0)}(\pi)$ (three dots $\pi, 0, 0$ vs. one dot $\pi$, difference $0$).*

Thus, by induction on derivation length, for all ZX-diagrams $D_1, D_2$:
$$\mathcal{R} \cup \{(\mathrm{K2})_\beta : \beta \in \tfrac{\pi}{2}\mathbb{Z}\} \;\vdash\; D_1 = D_2 \quad\Longrightarrow\quad \llbracket D_1 \rrbracket_c = \llbracket D_2 \rrbracket_c.$$

*(Note: In fact, $\llbracket \cdot \rrbracket_c$ is even sound if we add the cyclic/cyclotomic rules that preserve total phase mod $\pi/2$!)*

---

## Step 3: Failure of $(\mathrm{K2})_\alpha$ for All $\alpha \notin \frac{\pi}{2}\mathbb{Z}$

Consider rule `(K2)` at angle $\alpha \in [0, 2\pi)$ (Fig. 1, p. 76:5):
- **LHS:** the scalar $s = R_Z^{(1,0)}(0) \circ R_X^{(0,1)}(0)$ ($\llbracket s \rrbracket = \sqrt{2}$) tensored with $R_X^{(1,1)}(\pi) \circ R_Z^{(1,1)}(\alpha)$.
  - Dot angles: $0, 0, \alpha, \pi$, so $\Phi(\mathrm{LHS}) \equiv \alpha + \pi \pmod{2\pi}$.
  - Standard interpretation:
    $$\llbracket \mathrm{LHS} \rrbracket = \sqrt{2} \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \begin{pmatrix} 1 & 0 \\ 0 & e^{i\alpha} \end{pmatrix} = \sqrt{2} \begin{pmatrix} 0 & e^{i\alpha} \\ 1 & 0 \end{pmatrix} \neq 0.$$
- **RHS:** the scalar $s_\alpha = R_X^{(1,0)}(\pi) \circ R_Z^{(0,1)}(\alpha)$ ($\llbracket s_\alpha \rrbracket = \sqrt{2} e^{i\alpha}$, green $\alpha$ on top, red $\pi$ on bottom in Fig. 1) tensored with $R_Z^{(1,1)}(-\alpha) \circ R_X^{(1,1)}(\pi)$.
  - Dot angles: $\alpha, \pi, \pi, -\alpha$, so $\Phi(\mathrm{RHS}) \equiv 2\pi \equiv 0 \pmod{2\pi}$.
  - Standard interpretation:
    $$\llbracket \mathrm{RHS} \rrbracket = \sqrt{2} e^{i\alpha} \begin{pmatrix} 1 & 0 \\ 0 & e^{-i\alpha} \end{pmatrix} \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} = \sqrt{2} \begin{pmatrix} 0 & e^{i\alpha} \\ 1 & 0 \end{pmatrix} = \llbracket \mathrm{LHS} \rrbracket.$$

Hence $\Phi(\mathrm{LHS}) - \Phi(\mathrm{RHS}) \equiv \alpha + \pi \equiv \alpha \pmod{\pi/2}$, so by `(3)` (as $\llbracket \mathrm{LHS} \rrbracket \neq 0$):
$$\llbracket \mathrm{LHS} \rrbracket_c = \llbracket \mathrm{RHS} \rrbracket_c \;\Longleftrightarrow\; e^{4i\alpha} = 1 \;\Longleftrightarrow\; \alpha \equiv 0 \pmod{\tfrac{\pi}{2}}.$$
For every $\alpha \notin \frac{\pi}{2}\mathbb{Z}$, we have $\llbracket \mathrm{LHS} \rrbracket_c = e^{4i\alpha} \llbracket \mathrm{RHS} \rrbracket_c \neq \llbracket \mathrm{RHS} \rrbracket_c$. (For example, at $\alpha = \frac{\pi}{4}$ in the Clifford+T fragment, $\llbracket \mathrm{LHS} \rrbracket_c = -\llbracket \mathrm{RHS} \rrbracket_c \neq \llbracket \mathrm{RHS} \rrbracket_c$.)

The exact same contradiction holds for all symmetry variants of $(\mathrm{K2})_\alpha$:
- **Colour-swapped:** replaces $R_Z \leftrightarrow R_X$ without changing dot angles, leaving $\Phi(\mathrm{LHS}) - \Phi(\mathrm{RHS}) \equiv \alpha \pmod{\pi/2}$ and $\llbracket \mathrm{LHS} \rrbracket \neq 0$.
- **Upside-down:** preserves all dot angles, leaving $\Phi(\mathrm{LHS}) - \Phi(\mathrm{RHS}) \equiv \alpha \pmod{\pi/2}$.
- **Daggered:** negates all dot angles, giving $\Phi(\mathrm{LHS}^\dagger) - \Phi(\mathrm{RHS}^\dagger) \equiv -\alpha \pmod{\pi/2}$, and $e^{-4i\alpha} = 1 \iff \alpha \equiv 0 \pmod{\pi/2}$.

Therefore, by Step 2, $(\mathrm{K2})_\alpha$ is **not derivable** from $\mathcal{R}$ (nor even from $\mathcal{R} \cup \{(\mathrm{K2})_\beta : \beta \in \frac{\pi}{2}\mathbb{Z}\}$) whenever $\alpha \notin \frac{\pi}{2}\mathbb{Z}$. Combined with Backens–Perdrix–Wang `[5]` (the `(K2)` derivation lemma of `[5]`) for the converse direction $\alpha \in \frac{\pi}{2}\mathbb{Z}$, this completes the proof. $\square$

---

## Remarks

1. **Independence even up to global phase (for irrational multiples of $\pi$).** Fix any $\alpha \in \mathbb{R} \setminus \mathbb{Q}\pi$. Extend $\{\pi, \alpha\}$ to a $\mathbb{Q}$-basis of $\mathbb{R}$, pick the $\mathbb{Q}$-linear functional $\ell : \mathbb{R} \to \mathbb{R}$ sending $\ell(\pi) = 0$, $\ell(\alpha) = 1$, and all other basis elements to $0$, and set $c_\ell(\theta) := 2^{\ell(\theta)} \in \mathbb{R}_{>0}$. Then $c_\ell$ is a well-defined homomorphism $(\mathbb{R}/2\pi\mathbb{Z}, +) \to (\mathbb{C}^\times, \cdot)$ with $c_\ell(\theta) = 1$ for all $\theta \in \mathbb{Q}\pi$ (in particular $c_\ell(\pi/2) = c_\ell(\pi) = 1$). Although $c_\ell$ is not unitary (so $\llbracket \cdot \rrbracket_{c_\ell}$ is a symmetric monoidal functor rather than a $\dagger$-functor), the inductive invariant $(\llbracket D_1 \rrbracket = \llbracket D_2 \rrbracket) \land (c_\ell(\Phi(D_1)) = c_\ell(\Phi(D_2)))$ is closed under all rules of $\mathcal{R}$ and all symmetries — including daggered rules, since $c_\ell(-\Phi) = c_\ell(\Phi)^{-1}$. Yet for $(\mathrm{K2})_\alpha$, $\llbracket \mathrm{LHS} \rrbracket_{c_\ell} = 2\, \llbracket \mathrm{RHS} \rrbracket_{c_\ell}$, which fails even up to global phase ($|2| \neq 1$).
2. **Note on projective equality (modulo arbitrary nonzero scalars).** Because every character-twisted interpretation $\llbracket \cdot \rrbracket_c$ multiplies diagrams by nonzero scalars, it refutes strict equality (and global-phase equality via $c_\ell$), which matches the strict-scalar semantics adopted in `MFCS 2016` (p. 76:3). It does *not* settle independence of `(K2)` modulo arbitrary nonzero scalars (where the scalar $s_\alpha$ in `(K2)` is dropped).
3. **Why $\alpha = \pi/4$ gives exact phase $-1$.** For the Clifford+T fragment ($\alpha \in \frac{\pi}{4}\mathbb{Z}$), every angle satisfies $e^{4i\alpha} \in \{\pm 1\}$, so $c(\alpha) = (-1)^{4\alpha/\pi}$ is a $\mathbb{Z}/2\mathbb{Z}$-valued character taking values in $\{\pm 1\}$; the proof works identically in the exact cyclotomic ring $\mathbb{Z}[\zeta_8] = \mathbb{Z}[w]/(w^4 + 1)$ as checked by [verify.py](file:///Users/kolin/Documents/open-math/targets/perdrix-mfcs2016.76-zx-k2-necessary/verify.py).
