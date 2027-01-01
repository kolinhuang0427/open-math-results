# Completeness of the Conjectured Axiomatization of Full $\mathrm{K(A)}$

**Target:** Denisa Diaconescu, George Metcalfe, and Laura Schnüriger, *"A Real-Valued Modal Logic"*, *Logical Methods in Computer Science* **14**(1:10), pp. 1–27 (2018-01-23), `doi:10.23638/LMCS-14(1:10)2018`, `arXiv:1706.02854v4`, §5 *Concluding Remarks*, pp. 25–26.

**Status:** Resolves the §5 conjecture in the affirmative (axiomatization, algebraic semantics, and Kripke frame completeness of full $\mathrm{K(A)}$). Leaves complexity optimality ($\mathrm{EXPTIME}$ / $\mathrm{coNEXPTIME}$), other frame classes, and $\mathrm{K}(\text{\L})$ open.

---

## 1. Preliminaries, Axiom System $\mathrm{C}$, and Variety $\mathbb{MK(A)}$

Recall the syntax and Kripke semantics of $\mathrm{K(A)}$ from §§2.1–2.2 (pp. 3–5) of the paper:
- **Language $\mathcal{L}_{\mathrm{A}}^\Box$:** Countably infinite set of propositional variables $\mathrm{Var}$, constant $\overline{0}$, binary connectives $\wedge, \vee, \&, \to$, and unary connective $\Box$. Abbreviations: $\neg\varphi := \varphi \to \overline{0}$, $\Diamond\varphi := \neg\Box\neg\varphi$, and (for $n \in \mathbb{N}$) $0\varphi := \overline{0}$ and $(n+1)\varphi := \varphi \& (n\varphi)$.
- **Modal depth $\mathrm{md}(\varphi)$:** $\mathrm{md}(p) = \mathrm{md}(\overline{0}) = 0$, $\mathrm{md}(\varphi \circ \psi) = \max(\mathrm{md}(\varphi), \mathrm{md}(\psi))$ for $\circ \in \{\wedge, \vee, \&, \to\}$, and $\mathrm{md}(\Box\psi) = 1 + \mathrm{md}(\psi)$.
- **$\mathrm{K(A)}$-models:** A crisp frame is $\mathfrak{F} = \langle W, R \rangle$ with $W \neq \emptyset$ and $R \subseteq W \times W$; write $R[x] = \{y \in W : Rxy\}$. A $\mathrm{K(A)}$-model $\mathfrak{M} = \langle W, R, V \rangle$ equips $\mathfrak{F}$ with a valuation $V : \mathrm{Var} \times W \to [-r, r]$ for some $r \in \mathbb{R}_0^+$, extended to $V : \mathrm{Fm}(\mathcal{L}_{\mathrm{A}}^\Box) \times W \to \mathbb{R}$ by:
  $$\begin{aligned}
  V(\varphi \wedge \psi, x) &= \min(V(\varphi, x), V(\psi, x)), & V(\varphi \vee \psi, x) &= \max(V(\varphi, x), V(\psi, x)), \\
  V(\varphi \& \psi, x) &= V(\varphi, x) + V(\psi, x), & V(\varphi \to \psi, x) &= V(\psi, x) - V(\varphi, x), \\
  V(\overline{0}, x) &= 0, & V(\Box\varphi, x) &= \bigwedge_{\mathbb{R}}\{V(\varphi, y) : Rxy\},
  \end{aligned}$$
  with the convention $\bigwedge_{\mathbb{R}} \emptyset = \bigvee_{\mathbb{R}} \emptyset = 0$. (By Lemma 2.1, p. 5, $\mathrm{K(A)}$-validity coincides with validity in all finite serial $\mathrm{K(A)}$-models.) A formula $\varphi$ is valid in $\mathfrak{M}$ if $V(\varphi, x) \ge 0$ for all $x \in W$, and $\mathrm{K(A)}$-valid (written $\models_{\mathrm{K(A)}} \varphi$) if it is valid in all $\mathrm{K(A)}$-models.

**The axiom system $\mathrm{C}$.** Over $\mathcal{L}_{\mathrm{A}}^\Box$, let $\mathrm{C}$ extend the axiom system $\mathrm{HA}$ for Abelian logic (Figure 1, p. 4):
- Axioms:
  - $(\mathrm{B})\; (\varphi \to \psi) \to ((\psi \to \chi) \to (\varphi \to \chi))$,
  - $(\mathrm{C})\; (\varphi \to (\psi \to \chi)) \to (\psi \to (\varphi \to \chi))$,
  - $(\mathrm{I})\; \varphi \to \varphi$,
  - $(\mathrm{A})\; ((\varphi \to \psi) \to \psi) \to \varphi$,
  - $(\&1)\; \varphi \to (\psi \to (\varphi \& \psi))$,
  - $(\&2)\; (\varphi \to (\psi \to \chi)) \to ((\varphi \& \psi) \to \chi)$,
  - $(\overline{0}\,1)\; \overline{0}$,
  - $(\overline{0}\,2)\; \varphi \to (\overline{0} \to \varphi)$,
  - $(\wedge 1)\; (\varphi \wedge \psi) \to \varphi$, $\quad(\wedge 2)\; (\varphi \wedge \psi) \to \psi$, $\quad(\wedge 3)\; ((\varphi \to \psi) \wedge (\varphi \to \chi)) \to (\varphi \to (\psi \wedge \chi))$,
  - $(\vee 1)\; \varphi \to (\varphi \vee \psi)$, $\quad(\vee 2)\; \psi \to (\varphi \vee \psi)$, $\quad(\vee 3)\; ((\varphi \to \chi) \wedge (\psi \to \chi)) \to ((\varphi \vee \psi) \to \chi)$,
- Rules:
  - $(\mathrm{mp})\; \dfrac{\varphi \quad \varphi \to \psi}{\psi}$, $\qquad(\mathrm{adj})\; \dfrac{\varphi \quad \psi}{\varphi \wedge \psi}$,

with the modal axiom schemata and rule (Figure 3, p. 17, and §5, p. 25):
- $(\mathrm{K})\; \Box(\varphi \to \psi) \to (\Box\varphi \to \Box\psi)$,
- $(\mathrm{D}_n)\; \Box(n\varphi) \to n\Box\varphi \quad (n \ge 2)$,
- $(\wedge\Box)\; (\Box\varphi \wedge \Box\psi) \to \Box(\varphi \wedge \psi)$,
- $(\mathrm{nec})\; \dfrac{\varphi}{\Box\varphi}$.

*(Note on $(\mathrm{con}_n)$: The rule $n\varphi / \varphi$ present in $\mathrm{K(A_m)}$ is not needed separately in $\mathrm{C}$, because every abelian $\ell$-group is torsion-free; see Lemma 1 below.)*

**The variety $\mathbb{MK(A)}$ of modal abelian $\ell$-groups.** An algebra $\mathbf{A} = \langle G, \wedge, \vee, \&, \to, \overline{0}, \Box \rangle$ belongs to $\mathbb{MK(A)}$ if:
- $\langle G, \wedge, \vee, \&, \to, \overline{0} \rangle$ is an abelian $\ell$-group (we write $x + y := x \& y$, $y - x := x \to y$, $-x := x \to \overline{0}$, $0 := \overline{0}$, and $x \le y \iff x \wedge y = x \iff 0 \le y - x$, with positive cone $G^+ := \{x \in G : 0 \le x\}$; recall that in any abelian $\ell$-group, lattice operations distribute over each other and group addition distributes over $\wedge$ and $\vee$), and
- the unary operation $\Box : G \to G$ satisfies the following equations (expressed using $u \le v$ as shorthand for $u \wedge v = u$):
  - $(\mathrm{V1})\; \Box 0 = 0$,
  - $(\mathrm{V2})\; 0 \le \Box(x \vee 0)$ (equivalently, together with $(\mathrm{V3})$, $x \le y \implies \Box x \le \Box y$),
  - $(\mathrm{V3})\; \Box x + \Box y \le \Box(x + y)$,
  - $(\mathrm{V4})\; \Box(nx) \le n\Box x$ for all $n \ge 2$ (equivalently, together with $(\mathrm{V1})$ and $(\mathrm{V3})$, $\Box(nx) = n\Box x$ for all $n \in \mathbb{N}$),
  - $(\mathrm{V5})\; \Box(x \wedge y) = \Box x \wedge \Box y$.

(To verify that $(\mathrm{V2})$ and $(\mathrm{V3})$ imply monotonicity: if $x \le y$, then $y - x \ge 0$, so $(y - x) \vee 0 = y - x$, whence $0 \le \Box(y - x)$ by $(\mathrm{V2})$, and thus $\Box x \le \Box x + \Box(y - x) \le \Box y$ by $(\mathrm{V3})$. Conversely, monotonicity and $(\mathrm{V1})$ give $0 = \Box 0 \le \Box(x \vee 0)$. Likewise, $(\mathrm{V3})$ is equivalent to $\Box(y - x) \le \Box y - \Box x$, matching $(\mathrm{K})$, by setting $y = x + z$ and conversely $z = y - x$.)

We write $\mathbb{MK(A)} \models \overline{0} \le \varphi$ if $h(\varphi) \ge 0$ for every $\mathbf{A} \in \mathbb{MK(A)}$ and every homomorphism $h : \mathrm{Fm}(\mathcal{L}_{\mathrm{A}}^\Box) \to \mathbf{A}$.

**Main Theorem.** *For every $\varphi \in \mathrm{Fm}(\mathcal{L}_{\mathrm{A}}^\Box)$, the following are equivalent:*
1. $\vdash_{\mathrm{C}} \varphi$;
2. $\mathbb{MK(A)} \models \overline{0} \le \varphi$;
3. $\models_{\mathrm{K(A)}} \varphi$.

---

## 2. Soundness and Algebraic Semantics ($(1) \implies (2)$ and $(2) \implies (3)$, plus $(2) \implies (1)$)

**$(1) \implies (2)$ (Algebraic soundness).** Let $\mathbf{A} \in \mathbb{MK(A)}$ and let $h : \mathrm{Fm}(\mathcal{L}_{\mathrm{A}}^\Box) \to \mathbf{A}$ be a homomorphism. Since $\mathrm{HA}$ is sound with respect to abelian $\ell$-groups (§2.1, p. 3), every axiom of $\mathrm{HA}$ evaluates to an element of $G^+$, and $(\mathrm{mp})$ and $(\mathrm{adj})$ preserve $G^+$ (if $0 \le x$ and $0 \le y - x$ then $0 \le y$; if $0 \le x$ and $0 \le y$ then $0 \le x \wedge y$). For the modal schemata and rule:
- $(\mathrm{K})$: by $(\mathrm{V3})$, $h(\Box\varphi) + h(\Box(\varphi \to \psi)) \le h(\Box\psi)$, so $0 \le h(\Box(\varphi \to \psi) \to (\Box\varphi \to \Box\psi))$.
- $(\mathrm{D}_n)$ ($n \ge 2$): by $(\mathrm{V4})$, $h(\Box(n\varphi)) \le n h(\Box\varphi) = h(n\Box\varphi)$, so $0 \le h(\Box(n\varphi) \to n\Box\varphi)$.
- $(\wedge\Box)$: by $(\mathrm{V5})$, $h(\Box\varphi) \wedge h(\Box\psi) = h(\Box(\varphi \wedge \psi))$, so $0 \le h((\Box\varphi \wedge \Box\psi) \to \Box(\varphi \wedge \psi))$.
- $(\mathrm{nec})$: if $0 \le h(\varphi)$, then $h(\varphi) = h(\varphi) \vee 0$, so $0 \le \Box(h(\varphi) \vee 0) = h(\Box\varphi)$ by $(\mathrm{V2})$.

By induction on derivation length, $\vdash_{\mathrm{C}} \varphi$ implies $\mathbb{MK(A)} \models \overline{0} \le \varphi$.

**$(2) \implies (1)$ (Algebraic completeness).** First record four elementary derivations in $\mathrm{C}$ (writing $\vdash_{\mathrm{C}} \alpha \leftrightarrow \beta$ when both $\vdash_{\mathrm{C}} \alpha \to \beta$ and $\vdash_{\mathrm{C}} \beta \to \alpha$):
- *Monotonicity and congruence:* If $\vdash_{\mathrm{C}} \alpha \to \beta$, then $(\mathrm{nec})$ gives $\vdash_{\mathrm{C}} \Box(\alpha \to \beta)$, and $(\mathrm{K})$ with $(\mathrm{mp})$ gives $\vdash_{\mathrm{C}} \Box\alpha \to \Box\beta$. Hence $\vdash_{\mathrm{C}} \alpha \leftrightarrow \beta$ implies $\vdash_{\mathrm{C}} \Box\alpha \leftrightarrow \Box\beta$.
- *$\vdash_{\mathrm{C}} \Box\overline{0} \leftrightarrow \overline{0}$:* From $(\overline{0}\,1)$, $(\mathrm{nec})$ yields $\vdash_{\mathrm{C}} \Box\overline{0}$; then $(\overline{0}\,2)$ and $(\mathrm{mp})$ give $\vdash_{\mathrm{C}} \overline{0} \to \Box\overline{0}$. Conversely, pick any variable $p$; since $\overline{0} \to (p \to p)$ and $(\Box p \to \Box p) \to \overline{0}$ are valid in $\mathbf{R}$, they are derivable in $\mathrm{HA}$ (§2.1, p. 3). Monotonicity gives $\vdash_{\mathrm{C}} \Box\overline{0} \to \Box(p \to p)$, $(\mathrm{K})$ gives $\vdash_{\mathrm{C}} \Box(p \to p) \to (\Box p \to \Box p)$, and chaining with $(\mathrm{B})$ and $(\mathrm{mp})$ yields $\vdash_{\mathrm{C}} \Box\overline{0} \to \overline{0}$.
- *Superadditivity $\vdash_{\mathrm{C}} (\Box\alpha \& \Box\beta) \to \Box(\alpha \& \beta)$:* From $(\&1)$, $\vdash_{\mathrm{C}} \alpha \to (\beta \to (\alpha \& \beta))$; monotonicity gives $\vdash_{\mathrm{C}} \Box\alpha \to \Box(\beta \to (\alpha \& \beta))$; chaining with $(\mathrm{K})$ via $(\mathrm{B})$ and $(\mathrm{mp})$ gives $\vdash_{\mathrm{C}} \Box\alpha \to (\Box\beta \to \Box(\alpha \& \beta))$; applying $(\&2)$ and $(\mathrm{mp})$ yields $\vdash_{\mathrm{C}} (\Box\alpha \& \Box\beta) \to \Box(\alpha \& \beta)$.
- *$\vdash_{\mathrm{C}} \Box(n\alpha) \leftrightarrow n\Box\alpha$ for all $n \in \mathbb{N}$:* For $n = 0$ this is $\Box\overline{0} \leftrightarrow \overline{0}$. For $n = 1$, $1\alpha = \alpha \& \overline{0} \leftrightarrow \alpha$ in $\mathrm{HA}$, so congruence yields $\Box(1\alpha) \leftrightarrow \Box\alpha \leftrightarrow 1\Box\alpha$. For $n \ge 2$, the $\to$ direction is $(\mathrm{D}_n)$, and the $\leftarrow$ direction follows by induction on $n$: assuming $\vdash_{\mathrm{C}} (n-1)\Box\alpha \to \Box((n-1)\alpha)$, $\mathrm{HA}$-monotonicity of $\&$ and superadditivity give $\vdash_{\mathrm{C}} \Box\alpha \& (n-1)\Box\alpha \to \Box\alpha \& \Box((n-1)\alpha) \to \Box(\alpha \& (n-1)\alpha)$, i.e., $\vdash_{\mathrm{C}} n\Box\alpha \to \Box(n\alpha)$.
- *$\vdash_{\mathrm{C}} \Box(\alpha \wedge \beta) \leftrightarrow (\Box\alpha \wedge \Box\beta)$:* The $\leftarrow$ direction is $(\wedge\Box)$. For $\to$, applying monotonicity to $(\wedge 1)$ and $(\wedge 2)$ gives $\vdash_{\mathrm{C}} \Box(\alpha \wedge \beta) \to \Box\alpha$ and $\vdash_{\mathrm{C}} \Box(\alpha \wedge \beta) \to \Box\beta$; applying $(\mathrm{adj})$, $(\wedge 3)$, and $(\mathrm{mp})$ yields $\vdash_{\mathrm{C}} \Box(\alpha \wedge \beta) \to (\Box\alpha \wedge \Box\beta)$.

Now define the equivalence relation $\alpha \approx \beta \iff \vdash_{\mathrm{C}} \alpha \leftrightarrow \beta$ on $\mathrm{Fm}(\mathcal{L}_{\mathrm{A}}^\Box)$. Because $\mathrm{HA}$ is algebraized by abelian $\ell$-groups and $\approx$ respects $\Box$ by congruence, the Lindenbaum–Tarski quotient $\mathbf{L} = \langle G, \wedge, \vee, \&, \to, \overline{0}, \Box \rangle$ (with $\Box[\alpha] := [\Box\alpha]$) has an abelian $\ell$-group reduct satisfying $[\alpha] \le [\beta] \iff \vdash_{\mathrm{C}} \alpha \to \beta$ and $0 \le [\alpha] \iff \vdash_{\mathrm{C}} \alpha$ (using $(\overline{0}\,1)$, $(\overline{0}\,2)$, $(\mathrm{mp})$). By the derivations above (and $(\mathrm{nec})$ giving $0 \le [\alpha] \implies 0 \le \Box[\alpha]$, hence $0 = \Box 0 \le \Box([\alpha] \vee 0)$ since $0 \le [\alpha] \vee 0$), $\mathbf{L}$ satisfies $(\mathrm{V1})$–$(\mathrm{V5})$, so $\mathbf{L} \in \mathbb{MK(A)}$. If $\mathbb{MK(A)} \models \overline{0} \le \varphi$, evaluating $\varphi$ under the canonical map $p \mapsto [p]$ yields $0 \le [\varphi]$, hence $\vdash_{\mathrm{C}} \varphi$.

**$(2) \implies (3)$ (Kripke soundness).**
Every $\mathrm{K(A)}$-model $\mathfrak{M} = \langle W, R, V \rangle$ directly induces an algebra $\mathbf{A}_{\mathfrak{M}} \in \mathbb{MK(A)}$ on the subalgebra of $\mathbb{R}^W$ generated by $\{w \mapsto V(p, w) : p \in \mathrm{Var}\}$ under pointwise $\min, \max, +, -, 0$ and $(\Box f)(x) := \bigwedge_{\mathbb{R}}\{f(y) : Rxy\}$ (with $\bigwedge_{\mathbb{R}} \emptyset = 0$). Indeed, let us verify that $(\Box f)(x)$ is finite for every $f \in \mathrm{Fm}(\mathcal{L}_{\mathrm{A}}^\Box)$ evaluated in $\mathfrak{M}$: because $V(\mathrm{Var} \times W) \subseteq [-r, r]$, structural induction on $\theta$ yields a finite bound $r_\theta \in \mathbb{R}_0^+$ with $|V(\theta, y)| \le r_\theta$ for all $y \in W$ (taking $r_{\Box\psi} = r_\psi$, since $\bigwedge_{\mathbb{R}} \emptyset = 0 \in [-r_\psi, r_\psi]$). On bounded functions $f, g : W \to \mathbb{R}$ and every $x \in W$:
- $(\mathrm{V1})$: $\bigwedge_{\mathbb{R}}\{0 : Rxy\} = 0$ (both when $R[x] \neq \emptyset$ and when $R[x] = \emptyset$).
- $(\mathrm{V2})$: if $f(y) \ge 0$ for all $y \in W$, then $\bigwedge_{\mathbb{R}}\{f(y) : Rxy\} \ge 0$ (and $0 \ge 0$ when $R[x] = \emptyset$).
- $(\mathrm{V3})$: for every $y \in R[x]$, $f(y) + g(y) \ge \inf_{R[x]} f + \inf_{R[x]} g$, so $\inf_{R[x]} (f + g) \ge \inf_{R[x]} f + \inf_{R[x]} g$ (and $0 \ge 0 + 0$ when $R[x] = \emptyset$).
- $(\mathrm{V4})$: for every $n \ge 2$, $\inf_{R[x]} (n f) = n \inf_{R[x]} f$ (and $0 = 0$ when $R[x] = \emptyset$).
- $(\mathrm{V5})$: for every $y \in R[x]$, $\min(f(y), g(y)) \ge \min(\inf_{R[x]} f, \inf_{R[x]} g)$, and conversely $\inf_{R[x]} \min(f, g) \le \inf_{R[x]} f$ and $\le \inf_{R[x]} g$, so $\inf_{R[x]} \min(f, g) = \min(\inf_{R[x]} f, \inf_{R[x]} g)$ (and $0 = \min(0, 0)$ when $R[x] = \emptyset$).

Hence $\mathbf{A}_{\mathfrak{M}} \in \mathbb{MK(A)}$ (closed under $\Box$ on the image of $\mathrm{Fm}(\mathcal{L}_{\mathrm{A}}^\Box)$, since every element is bounded). Therefore $\mathbb{MK(A)} \models \overline{0} \le \varphi$ implies $V(\varphi, x) \ge 0$ for all $x \in W$ in every $\mathrm{K(A)}$-model $\mathfrak{M}$, i.e., **$(2) \implies (3)$**, and with $(1) \implies (2)$ this gives $(1) \implies (3)$!

It remains to prove **$(3) \implies (1)$** (equivalently, $\not\vdash_{\mathrm{C}} \varphi \implies \not\models_{\mathrm{K(A)}} \varphi$).

---

## 3. Divisible Hull and Key Separation Lemma

We first recall standard elementary facts about abelian $\ell$-groups (with complete 3-line proofs so the argument is self-contained).

**Lemma 1 (Torsion-freeness and divisible hull of modal abelian $\ell$-groups).** *Let $\mathbf{A} = \langle G, \wedge, \vee, \&, \to, \overline{0}, \Box \rangle \in \mathbb{MK(A)}$. Then:*
1. *$G$ is torsion-free as an ordered group: for every $x \in G$ and $n \in \mathbb{N}_{\ge 1}$, $nx \ge 0 \implies x \ge 0$ (hence $nx = 0 \implies x = 0$), and $n(x \wedge y) = (nx) \wedge (ny)$.*
2. *The divisible hull $G_{\mathbb{Q}} := \{x / n : x \in G, n \in \mathbb{N}_{\ge 1}\}$ (modulo $x/n = x'/n' \iff n'x = nx'$, with addition $x/n + y/m = (mx + ny)/(nm)$, order $x/n \le y/m \iff mx \le ny$, meet $(x/n) \wedge (y/m) = ((mx) \wedge (ny))/(nm)$, join $(x/n) \vee (y/m) = ((mx) \vee (ny))/(nm)$, and modal operator $\Box(x/n) := (\Box x)/n$) is a well-defined divisible abelian $\ell$-group containing $G$ via $x \mapsto x/1$, satisfying $(\mathrm{V1})$–$(\mathrm{V5})$ with $\Box(qx) = q\Box x$ for all $q \in \mathbb{Q}_{\ge 0}$.*

*Proof.* (1) First note that for any $u, v, b \in G^+$, we have $(u + v) \wedge b \le (u \wedge b) + (v \wedge b)$: indeed, expanding by addition-distributivity, $(u \wedge b) + (v \wedge b) = (u + v) \wedge (u + b) \wedge (v + b) \wedge (2b)$, and $u + b \ge b$, $v + b \ge b$, $2b \ge b$ give $(u \wedge b) + (v \wedge b) \ge (u + v) \wedge b$. By induction on $n$, if $a, b \in G^+$ satisfy $a \wedge b = 0$, then $(na) \wedge b = 0$, and applying this again yields $(na) \wedge (nb) = 0$. Now for any $a, b \in G$, note that $(a \vee b) - a = 0 \vee (b - a) = -(0 \wedge (a - b)) = b - (a \wedge b)$, so $(a \vee b) + (a \wedge b) = a + b$. Setting $x^+ := x \vee 0 \in G^+$ and $x^- := (-x) \vee 0 = -(x \wedge 0) \in G^+$, we obtain $x^+ - x^- = (x \vee 0) + (x \wedge 0) = x$ and $x^+ \wedge x^- = (x \vee 0) \wedge ((x \vee 0) - x) = (x \vee 0) - (0 \vee x) = 0$ (since $x^+ - x = (x \vee 0) - x = 0 \vee (-x) = x^-$). Thus $(nx^+) \wedge (nx^-) = 0$. If $nx \ge 0$, then $nx^- \le nx^+$, so $0 \le x^- \le nx^- = (nx^+) \wedge (nx^-) = 0$, giving $x^- = 0$ and $x = x^+ \ge 0$. For $n(x \wedge y) = (nx) \wedge (ny)$, clearly $n(x \wedge y) \le (nx) \wedge (ny)$; conversely, putting $a = x - (x \wedge y) \ge 0$ and $b = y - (x \wedge y) \ge 0$, we have $a \wedge b = 0$, hence $(nx) \wedge (ny) - n(x \wedge y) = (na) \wedge (nb) = 0$.

(2) Equivalence, addition, and order on $G_{\mathbb{Q}}$ are well-defined by (1): if $n'x = nx'$, then $n'mx = nmx'$, so $mx \le ny \iff n'mx \le n'ny \iff nmx' \le n'ny \iff mx' \le n'y$ (using (1) to divide by $n, n' > 0$). Meet is well-defined because $k(a \wedge b) = (ka) \wedge (kb)$ for all $k \ge 1$ by (1): if $x/n = x'/n'$, then $n'mx = nmx'$, so $n'((mx) \wedge (ny)) = (n'mx) \wedge (n'ny) = (nmx') \wedge (n'ny) = n((mx') \wedge (n'y))$, giving $((mx) \wedge (ny))/(nm) = ((mx') \wedge (n'y))/(n'm)$; join follows via $u \vee v = -((-u) \wedge (-v))$. Thus $G_{\mathbb{Q}}$ is a divisible abelian $\ell$-group (a $\mathbb{Q}$-vector space with a translation-invariant lattice order), and $x \mapsto x/1$ is an $\ell$-group embedding. For $\Box$: if $n'x = nx'$, then by $(\mathrm{V4})$ (which gives $\Box(ka) = k\Box a$ for all $k \in \mathbb{N}$ via $(\mathrm{V1})$, $(\mathrm{V3})$, $(\mathrm{V4})$), $n'\Box x = \Box(n'x) = \Box(nx') = n\Box x'$, so $(\Box x)/n = (\Box x')/n'$. Axioms $(\mathrm{V1})$–$(\mathrm{V5})$ transfer immediately from $G$ to $G_{\mathbb{Q}}$ by clearing common denominators $nm > 0$:
- $(\mathrm{V1})$: $\Box(0/1) = (\Box 0)/1 = 0/1$.
- $(\mathrm{V2})$: if $x/n \ge 0$, then $x \ge 0$, so $\Box x \ge 0$, hence $\Box(x/n) = (\Box x)/n \ge 0$.
- $(\mathrm{V3})$: $\Box(x/n + y/m) = \Box((mx + ny)/(nm)) = (\Box(mx + ny))/(nm) \ge (\Box(mx) + \Box(ny))/(nm) = (m\Box x + n\Box y)/(nm) = \Box(x/n) + \Box(y/m)$.
- $(\mathrm{V4})$: for $q = r/s \in \mathbb{Q}_{\ge 0}$ ($r \in \mathbb{N}$, $s \in \mathbb{N}_{\ge 1}$), $\Box((r/s)(x/n)) = \Box((rx)/(sn)) = (\Box(rx))/(sn) = (r\Box x)/(sn) = (r/s)\Box(x/n)$.
- $(\mathrm{V5})$: $\Box((x/n) \wedge (y/m)) = (\Box((mx) \wedge (ny)))/(nm) = ((\Box(mx)) \wedge (\Box(ny)))/(nm) = ((m\Box x) \wedge (n\Box y))/(nm) = \Box(x/n) \wedge \Box(y/m)$. $\square$

*(Notice we also record a standard 3-line corollary of Lemma 1(1): for any $u, v \in G_{\mathbb{Q}}^+$ with $u \wedge v = 0$ and any $\nu, \nu' \in \mathbb{Q}_{\ge 0}$, putting $c = \max(\nu, \nu')$ gives $0 \le (\nu u) \wedge (\nu' v) \le (cu) \wedge (cv) = c(u \wedge v) = 0$.)*

**Lemma 2 (Non-Archimedean Hahn–Banach-with-Meet Lemma).** *Let $G$ be a divisible abelian $\ell$-group, let $H$ be a non-trivial divisible totally ordered abelian group, and let $\rho : G \to H$ satisfy:*
- *$(\mathrm{P1})\; \rho(0) = 0$,*
- *$(\mathrm{P2})\; x \in G^+ \implies \rho(x) \ge 0$ (and hence $x \le y \implies \rho(x) \le \rho(y)$ via $(\mathrm{P3})$),*
- *$(\mathrm{P3})\; \rho(x + y) \ge \rho(x) + \rho(y)$ for all $x, y \in G$,*
- *$(\mathrm{P4})\; \rho(qx) = q\rho(x)$ for all $x \in G$ and $q \in \mathbb{Q}_{\ge 0}$,*
- *$(\mathrm{P5})\; \rho(x \wedge y) = \min(\rho(x), \rho(y))$ for all $x, y \in G$.*

*Then for every $z \in G$, there exist a non-trivial divisible totally ordered abelian group $H'$ containing $H$ as an ordered subgroup and an $\ell$-group homomorphism $\psi : G \to H'$ such that $\psi(x) \ge \rho(x)$ for all $x \in G$ and $\psi(z) = \rho(z)$.*

*Proof.* Consider the first-order language $\mathcal{L}_{\mathrm{ord}}(H, G) = \langle +, -, 0, < \rangle$ expanded with one constant symbol $\underline{h}$ for each $h \in H$ and one constant symbol $c_x$ for each $x \in G$. Let $T$ be the first-order theory consisting of:
1. the axioms of non-trivial divisible totally ordered abelian groups ($\mathrm{DOAG}$), plus the quantifier-free diagram $\mathrm{Diag}(H)$ of $H$ (using constants $\underline{h}$);
2. $c_0 = 0$ and $c_{x+y} = c_x + c_y$ for all $x, y \in G$;
3. $c_x \ge \underline{\rho(x)}$ for all $x \in G$, and $c_z = \underline{\rho(z)}$;
4. $(c_u = 0) \vee (c_v = 0)$ for all pairs $u, v \in G^+$ with $u \wedge v = 0$.

In any model $\mathcal{H}'$ of $T$, its $\langle +, -, 0, < \rangle$-reduct is a non-trivial divisible totally ordered abelian group $H'$ containing $H$ as an ordered subgroup (via $h \mapsto \underline{h}^{\mathcal{H}'}$). Define $\psi : G \to H'$ by $\psi(x) := c_x^{\mathcal{H}'}$. By (2), $\psi$ is a group homomorphism (hence also $\mathbb{Q}$-linear since $H'$ is torsion-free and divisible). By (3), $\psi(x) \ge \rho(x)$ for all $x \in G$ and $\psi(z) = \rho(z)$. In particular, for any $x \in G^+$, $\psi(x) \ge \rho(x) \ge 0$ by $(\mathrm{P2})$, so $\psi$ is order-preserving. For arbitrary $x, y \in G$, put $u := x - (x \wedge y) \in G^+$ and $v := y - (x \wedge y) \in G^+$; then $u \wedge v = 0$, so by (4) either $\psi(u) = 0$ (giving $\psi(x) = \psi(x \wedge y) \le \psi(y)$) or $\psi(v) = 0$ (giving $\psi(y) = \psi(x \wedge y) \le \psi(x)$). In either case, $\psi(x \wedge y) = \min(\psi(x), \psi(y))$, and hence also $\psi(x \vee y) = -\psi((-x) \wedge (-y)) = \max(\psi(x), \psi(y))$. Thus $\psi$ is an $\ell$-group homomorphism.

By First-Order Compactness, it suffices to show that every finite subset $T_0 \subseteq T$ is satisfiable in $H$ (interpreting each $\underline{h}$ as $h$). Fix a finite $T_0 \subseteq T$. Let $(u_1, v_1), \dots, (u_m, v_m)$ ($m \ge 0$) be all pairs from clauses of type (4) occurring in $T_0$, and let $F \subseteq G$ be the finite set consisting of $z$, all $u_i, v_i$ ($1 \le i \le m$), and all $x \in G$ whose constant $c_x$ appears in $T_0$. It suffices to find a choice $s_i \in \{u_i, v_i\}$ ($1 \le i \le m$) and a $\mathbb{Q}$-linear map $\psi : \mathrm{span}_{\mathbb{Q}}(F) \to H$ such that
$$\psi(x) \ge \rho(x) \;\; (x \in F), \qquad \psi(z) = \rho(z), \qquad \psi(s_i) = 0 \;\; (1 \le i \le m). \tag{$\dagger$}$$
(Indeed, setting $c_x := \psi(x)$ for $x \in F$ satisfies every clause of type (2) in $T_0$ by linearity, every clause of type (3) in $T_0$, every clause of type (4) in $T_0$ since $s_i \in \{u_i, v_i\}$, and type (1) since $H \models \mathrm{DOAG} \cup \mathrm{Diag}(H)$.)

*Claim (Fourier–Motzkin criterion for $(\dagger)$).* For any finite subset $S = \{s_1, \dots, s_k\} \subseteq G^+$, let $s^* := \sum_{j=1}^k s_j \in G^+$ (with $s^* = 0$ if $k = 0$). Call $S$ *admissible* if it satisfies:
> $(\star)_S$: *For all $a \in G$, $\mu \in \mathbb{Q}$, and $t \in \mathbb{Q}_{\ge 0}$, if $a + \mu z \le t s^*$ in $G$, then $\rho(a) + \mu \rho(z) \le 0$ in $H$.*

If $S$ is admissible, then $(\dagger)$ (with $S$ in place of $\{s_1, \dots, s_m\}$) has a $\mathbb{Q}$-linear solution $\psi : \mathrm{span}_{\mathbb{Q}}(F) \to H$.

*Proof of Claim.* Let $E := \mathrm{span}_{\mathbb{Q}}(F \cup S) \subseteq G$, and choose a $\mathbb{Q}$-basis $e_1, \dots, e_\ell$ of $E$. (If $\ell = 0$, then $F \cup S = \{0\}$, $z = 0$, $\rho(0) = 0$, and $\psi = 0$ solves $(\dagger)$.) A $\mathbb{Q}$-linear map $\psi : E \to H$ corresponds bijectively to a tuple $(y_1, \dots, y_\ell) \in H^\ell$ via $y_r = \psi(e_r)$, turning the constraints $\{\psi(x) \ge \rho(x)\ (x \in F),\; \psi(z) \ge \rho(z),\; \psi(-z) \ge -\rho(z),\; \psi(s_j) \ge 0,\; \psi(-s_j) \ge 0\ (1 \le j \le k)\}$ into a finite system of linear inequalities $\sum_{r=1}^\ell A_{i, r} y_r \ge h_i$ with rational coefficients $A_{i, r} \in \mathbb{Q}$ and right-hand sides $h_i \in H$.

We eliminate $y_1, \dots, y_\ell$ successively by Fourier–Motzkin elimination over the divisible totally ordered abelian group $H$: at step $r$, partition the current rows into those with $c > 0$ (divide by $c$ to write $y_r \ge L_p$), those with $c < 0$ (divide by $-c$ to write $U_q \ge y_r$), and those with $c = 0$, replacing the first two sets by all pairwise sums $U_q - L_p \ge 0$ (i.e., linear combinations with positive rational weights eliminating $y_r$). Since $H$ is a totally ordered $\mathbb{Q}$-vector space, a value $y_r \in H$ satisfies all lower bounds $L_p$ and upper bounds $U_q$ iff $L_p \le U_q$ for all $p, q$ (taking $y_r = \max_p L_p$ when lower bounds exist, $\min_q U_q$ when only upper bounds exist, or $0$ when neither exists). Hence the system has no solution in $H^\ell$ iff eliminating all $\ell$ variables yields a trivial inequality $0 \ge h^*$ with $h^* > 0$ in $H$. Tracking the nonnegative rational multipliers from every elimination step produces nonnegative rationals $\lambda_x \in \mathbb{Q}_{\ge 0}$ ($x \in F$), $\mu_+, \mu_- \in \mathbb{Q}_{\ge 0}$, and $\nu_{j,+}, \nu_{j,-} \in \mathbb{Q}_{\ge 0}$ ($1 \le j \le k$) such that, setting $\mu := \mu_+ - \mu_- \in \mathbb{Q}$ and $\nu_j := \nu_{j,+} - \nu_{j,-} \in \mathbb{Q}$:
$$\sum_{x \in F} \lambda_x x + \mu z + \sum_{j=1}^k \nu_j s_j = 0 \quad \text{in } G, \qquad \sum_{x \in F} \lambda_x \rho(x) + \mu \rho(z) > 0 \quad \text{in } H.$$
Set $a := \sum_{x \in F} \lambda_x x \in G$ and $t := \max(\{0\} \cup \{-\nu_j : 1 \le j \le k\}) \in \mathbb{Q}_{\ge 0}$. Because every $s_j \in G^+$, we have $(-\nu_j) s_j \le t s_j$, and therefore
$$a + \mu z = \sum_{j=1}^k (-\nu_j) s_j \le t \sum_{j=1}^k s_j = t s^*.$$
On the other hand, by $(\mathrm{P1})$ (if all $\lambda_x = 0$) or repeated application of $(\mathrm{P3})$ and $(\mathrm{P4})$ (since $\lambda_x \in \mathbb{Q}_{\ge 0}$), we have $\rho(a) \ge \sum_{x \in F} \lambda_x \rho(x)$, so $\rho(a) + \mu \rho(z) \ge \sum_{x \in F} \lambda_x \rho(x) + \mu \rho(z) > 0$, contradicting $(\star)_S$. Thus the system is feasible in $H^\ell$, and restricting $\psi$ to $\mathrm{span}_{\mathbb{Q}}(F)$ solves $(\dagger)$. $\triangle$

We now construct an admissible set $S = \{s_1, \dots, s_m\}$ with $s_i \in \{u_i, v_i\}$ by induction on $m$.

- **Base case ($S = \emptyset$, so $s^* = 0$):** Let $a \in G$, $\mu \in \mathbb{Q}$, and $t \in \mathbb{Q}_{\ge 0}$ satisfy $a + \mu z \le 0$.
  - If $\mu = 0$, then $a \le 0$, so $\rho(a) \le \rho(0) = 0$ by $(\mathrm{P1}), (\mathrm{P2})$.
  - If $\mu > 0$, then by $(\mathrm{P1})$–$(\mathrm{P4})$, $\rho(a) + \mu \rho(z) = \rho(a) + \rho(\mu z) \le \rho(a + \mu z) \le \rho(0) = 0$.
  - If $\mu < 0$, then $a \le (-\mu) z$ with $-\mu > 0$, so by $(\mathrm{P2}), (\mathrm{P4})$, $\rho(a) \le \rho((-\mu)z) = (-\mu)\rho(z)$, i.e., $\rho(a) + \mu \rho(z) \le 0$.

  Hence $\emptyset$ is admissible.

- **Induction step:** Suppose $S \subseteq G^+$ is admissible (with sum $s^* \in G^+$), and let $u, v \in G^+$ satisfy $u \wedge v = 0$. We show that at least one of $S \cup \{u\}$ or $S \cup \{v\}$ is admissible. Suppose for contradiction that both fail. Then there exist $a, b \in G$, $\mu, \mu' \in \mathbb{Q}$, and $t_1, t_2 \in \mathbb{Q}_{\ge 0}$ such that:
  $$\begin{aligned}
  a + \mu z &\le t_1 (s^* + u) \quad \text{and} \quad \rho(a) + \mu \rho(z) > 0, \\
  b + \mu' z &\le t_2 (s^* + v) \quad \text{and} \quad \rho(b) + \mu' \rho(z) > 0.
  \end{aligned}$$
  (We must have $t_1 > 0$ and $t_2 > 0$, since $t_1 = 0$ yields $a + \mu z \le 0 \le 0 \cdot s^*$, directly contradicting $(\star)_S$, and likewise for $t_2$.) Dividing the first pair by $|\mu|$ if $\mu \neq 0$ (using $(\mathrm{P4})$ and divisibility of $G$, preserving positivity of $\rho(a/|\mu|) + \mathrm{sgn}(\mu)\rho(z)$), and similarly dividing the second pair by $|\mu'|$ if $\mu' \neq 0$, we may assume $\mu, \mu' \in \{-1, 0, +1\}$. Write the rescaled inequalities as $a + \mu z \le t_1 s^* + \nu u$ and $b + \mu' z \le t_2 s^* + \nu' v$ with $t_1, t_2, \nu, \nu' \in \mathbb{Q}_{> 0}$. Set
  $$w := \max(t_1, t_2) s^* \in G^+, \qquad \tilde{u} := \nu u \in G^+, \qquad \tilde{v} := \nu' v \in G^+.$$
  By the remark after Lemma 1, $\tilde{u} \wedge \tilde{v} = 0$. Since $s^* \in G^+$, we have $t_1 s^* \le w$ and $t_2 s^* \le w$, so:
  $$\text{(I)}\quad a + \mu z \le w + \tilde{u}, \;\; \rho(a) + \mu \rho(z) > 0; \qquad \text{(II)}\quad b + \mu' z \le w + \tilde{v}, \;\; \rho(b) + \mu' \rho(z) > 0.$$
  Observe two immediate consequences of $(\star)_S$ (with $t := \max(t_1, t_2)$ so $w = t s^*$):
  - *$\rho(w) = 0$:* Since $w \in G^+$, $(\mathrm{P2})$ gives $\rho(w) \ge 0$; since $w + 0 \cdot z \le t s^*$, $(\star)_S$ gives $\rho(w) \le 0$.
  - *$\rho(z + w) = \rho(z)$:* Since $w \in G^+$, $z \le z + w$, so $(\mathrm{P2})$ gives $\rho(z) \le \rho(z + w)$; since $(z + w) + (-1) z = w \le t s^*$, $(\star)_S$ gives $\rho(z + w) - \rho(z) \le 0$.

  Also, by translation invariance of $\wedge$ in the $\ell$-group $G$ and $\tilde{u} \wedge \tilde{v} = 0$:
  $$(w + \tilde{u}) \wedge (w + \tilde{v}) = w \qquad \text{and} \qquad (z + w + \tilde{u}) \wedge (z + w + \tilde{v}) = z + w.$$
  By symmetry between $(a, \mu, \tilde{u})$ and $(b, \mu', \tilde{v})$, six cases for $(\mu, \mu') \in \{-1, 0, +1\}^2$ exhaust all possibilities:

  1. *$(\mu, \mu') = (0, 0)$:* From (I) and (II), $a \le w + \tilde{u}$ and $b \le w + \tilde{v}$ with $\rho(a) > 0$ and $\rho(b) > 0$. By $(\mathrm{P2})$ and $(\mathrm{P5})$, $0 = \rho(w) = \rho((w + \tilde{u}) \wedge (w + \tilde{v})) = \min(\rho(w + \tilde{u}), \rho(w + \tilde{v})) \ge \min(\rho(a), \rho(b)) > 0$, a contradiction.
  2. *$(\mu, \mu') = (1, 1)$:* From (I) and (II), $a + z \le w + \tilde{u}$ and $b + z \le w + \tilde{v}$, so $(a \wedge b) + z = (a + z) \wedge (b + z) \le (w + \tilde{u}) \wedge (w + \tilde{v}) = w = t s^*$. By $(\star)_S$ and $(\mathrm{P5})$, $\min(\rho(a), \rho(b)) + \rho(z) = \rho(a \wedge b) + \rho(z) \le 0$. Yet $\rho(a) + \rho(z) > 0$ and $\rho(b) + \rho(z) > 0$ imply $\min(\rho(a), \rho(b)) + \rho(z) > 0$, a contradiction.
  3. *$(\mu, \mu') = (-1, -1)$:* From (I) and (II), $a - z \le w + \tilde{u}$ and $b - z \le w + \tilde{v}$, so $(a \wedge b) - z \le (w + \tilde{u}) \wedge (w + \tilde{v}) = w = t s^*$. By $(\star)_S$ and $(\mathrm{P5})$, $\min(\rho(a), \rho(b)) - \rho(z) = \rho(a \wedge b) - \rho(z) \le 0$, contradicting $\rho(a) - \rho(z) > 0$ and $\rho(b) - \rho(z) > 0$.
  4. *$(\mu, \mu') = (1, -1)$:* From (II), $b \le z + w + \tilde{v}$, so $(\mathrm{P2})$ gives $\rho(z + w + \tilde{v}) \ge \rho(b) > \rho(z)$. By $(\mathrm{P5})$,
     $$\rho(z) = \rho(z + w) = \rho((z + w + \tilde{u}) \wedge (z + w + \tilde{v})) = \min(\rho(z + w + \tilde{u}), \rho(z + w + \tilde{v})).$$
     Since $H$ is totally ordered and $\rho(z + w + \tilde{v}) > \rho(z)$, we must have $\rho(z + w + \tilde{u}) = \rho(z)$. By $(\mathrm{P3})$, $\rho(z) + \rho(w + \tilde{u}) \le \rho(z + w + \tilde{u}) = \rho(z)$, so $\rho(w + \tilde{u}) \le 0$; since $w + \tilde{u} \in G^+$, $(\mathrm{P2})$ forces $\rho(w + \tilde{u}) = 0$. Now from (I), $a \le -z + w + \tilde{u}$, so $(\mathrm{P2})$ gives $\rho(-z + w + \tilde{u}) \ge \rho(a)$. Applying $(\mathrm{P4})$ and $(\mathrm{P3})$ to $2(w + \tilde{u}) = (z + w + \tilde{u}) + (-z + w + \tilde{u})$ yields
     $$0 = 2\rho(w + \tilde{u}) = \rho(2w + 2\tilde{u}) \ge \rho(z + w + \tilde{u}) + \rho(-z + w + \tilde{u}) \ge \rho(z) + \rho(a) > 0,$$
     a contradiction.
  5. *$(\mu, \mu') = (1, 0)$:* From (II), $b \le w + \tilde{v}$, so $(\mathrm{P2})$ gives $\rho(w + \tilde{v}) \ge \rho(b) > 0$. By $(\mathrm{P3})$, $\rho(z + w + \tilde{v}) \ge \rho(z) + \rho(w + \tilde{v}) > \rho(z)$. The argument of Case 4 now applies verbatim from $\rho(z) = \min(\rho(z + w + \tilde{u}), \rho(z + w + \tilde{v}))$ onward, yielding $0 > 0$, a contradiction.
  6. *$(\mu, \mu') = (-1, 0)$:* From (II), $\rho(w + \tilde{v}) \ge \rho(b) > 0$, so $(\mathrm{P3})$ gives $\rho(z + w + \tilde{v}) \ge \rho(z) + \rho(w + \tilde{v}) > \rho(z)$. From (I), $a \le z + w + \tilde{u}$, so $(\mathrm{P2})$ gives $\rho(z + w + \tilde{u}) \ge \rho(a) > \rho(z)$. By $(\mathrm{P5})$, $\rho(z) = \rho(z + w) = \min(\rho(z + w + \tilde{u}), \rho(z + w + \tilde{v})) > \rho(z)$, a contradiction.

  In all six cases we reach a contradiction. Therefore either $S \cup \{u\}$ or $S \cup \{v\}$ is admissible.

By induction, there exists an admissible set $S = \{s_1, \dots, s_m\}$ with $s_i \in \{u_i, v_i\}$. By the Claim, $T_0$ is satisfiable in $H$. By First-Order Compactness, $T$ has a model, completing the proof of Lemma 2. $\square$

---

## 4. Frame Completeness ($(3) \implies (1)$)

Suppose $\not\vdash_{\mathrm{C}} \varphi$ for some $\varphi \in \mathrm{Fm}(\mathcal{L}_{\mathrm{A}}^\Box)$. We construct a finite $\mathrm{K(A)}$-model refuting $\varphi$.

**Step 1 (Root homomorphism).** By §2, the Lindenbaum–Tarski algebra $\mathbf{L} = \langle G, \wedge, \vee, \&, \to, \overline{0}, \Box \rangle$ lies in $\mathbb{MK(A)}$, and $a_0 := [\varphi] \not\ge 0$ in $G$. Let $G_{\mathbb{Q}}$ be the divisible hull of $G$ from Lemma 1(2); then $a_0 \not\ge 0$ in $G_{\mathbb{Q}}$ (writing $a_0$ for $a_0/1$), so $a_0^- := (-a_0) \vee 0 > 0$ in $G_{\mathbb{Q}}^+$.

By Zorn's Lemma, let $P_0$ be a maximal convex $\ell$-subgroup ($\ell$-ideal) of $G_{\mathbb{Q}}$ not containing $a_0^-$ (the family is non-empty since $\{0\}$ omits $a_0^-$, and closed under unions of chains). Note $P_0$ is closed under $\mathbb{Q}$-scaling: for $x \in P_0$ and $q \in \mathbb{Q}_{>0}$, pick $m \in \mathbb{N}$ with $m \ge q$; then $0 \le q|x| \le m|x| \in P_0$ (where $|x| = x^+ + x^- \in P_0$), so $qx \in P_0$ by convexity (and similarly for $q < 0$). Moreover, the quotient $H_0 := G_{\mathbb{Q}} / P_0$ is a totally ordered divisible abelian group: for any $u, v \in G_{\mathbb{Q}}^+$ with $u \wedge v = 0$, if $u \notin P_0$ and $v \notin P_0$, then by maximality $a_0^-$ lies in the convex $\ell$-subgroups generated by $P_0 \cup \{u\}$ and by $P_0 \cup \{v\}$, so there exist $p_1, p_2 \in P_0^+$ and $n_1, n_2 \in \mathbb{N}$ with $a_0^- \le p_1 + n_1 u$ and $a_0^- \le p_2 + n_2 v$; putting $p := p_1 \vee p_2 \in P_0^+$ and $n := \max(n_1, n_2)$ yields $0 \le a_0^- \le (p + nu) \wedge (p + nv) = p + n(u \wedge v) = p \in P_0$, forcing $a_0^- \in P_0$, a contradiction. Thus for any $x \in G_{\mathbb{Q}}$, applying this to $x^+ \wedge x^- = 0$ shows either $x^+ \in P_0$ ($x + P_0 \le 0$) or $x^- \in P_0$ ($x + P_0 \ge 0$). In particular, since $a_0^+ \wedge a_0^- = 0$ and $a_0^- \notin P_0$, we have $a_0^+ \in P_0$, so the quotient $\ell$-group homomorphism $h_0 : G_{\mathbb{Q}} \to H_0$ satisfies $h_0(a_0) = -h_0(a_0^-) < 0$ (hence $H_0$ is non-trivial).

**Step 2 (Finite tree countermodel over a divisible totally ordered abelian group).** Let $S$ be the finite set of all subformulas of $\varphi$, and let $d := \mathrm{md}(\varphi) \in \mathbb{N}$. We inductively construct a finite rooted tree frame $\langle W, R \rangle$ of depth at most $d$ with root $w_0$, a non-trivial divisible totally ordered abelian group $H_t$ (growing by ordered-subgroup inclusions as nodes are expanded), and an $\ell$-group homomorphism $h_w : G_{\mathbb{Q}} \to H_t$ for each $w \in W$:
- Initialize $W := \{w_0\}$ ($\mathrm{depth}(w_0) = 0$), $R := \emptyset$, $H_0$ as in Step 1, and $h_{w_0} := h_0$.
- For $k = 0, 1, \dots, d - 1$ (skipping entirely if $d = 0$), iterate over all nodes $w \in W$ of depth $k$. Set
  $$B_w := \{\psi : \Box\psi \in S \text{ and } \mathrm{md}(\Box\psi) \le d - k\}.$$
  If $B_w = \emptyset$, leave $R[w] = \emptyset$. Otherwise, define $\rho_w : G_{\mathbb{Q}} \to H_t$ by $\rho_w(x) := h_w(\Box x)$. Since $h_w$ is an $\ell$-group homomorphism and $\Box$ on $G_{\mathbb{Q}}$ satisfies $(\mathrm{V1})$–$(\mathrm{V5})$ with $\mathbb{Q}_{\ge 0}$-homogeneity (Lemma 1(2)), the map $\rho_w$ satisfies hypotheses $(\mathrm{P1})$–$(\mathrm{P5})$ of Lemma 2. For each $\psi \in B_w$ (in any fixed order):
  - Apply Lemma 2 to $\rho_w : G_{\mathbb{Q}} \to H_t$ and $z := [\psi] \in G_{\mathbb{Q}}$ to obtain a non-trivial divisible totally ordered abelian group $H' \supseteq H_t$ and an $\ell$-group homomorphism $h_{w,\psi} : G_{\mathbb{Q}} \to H'$ satisfying
    $$h_{w,\psi}(x) \ge \rho_w(x) = h_w(\Box x) \quad (\forall x \in G_{\mathbb{Q}}) \qquad \text{and} \qquad h_{w,\psi}([\psi]) = \rho_w([\psi]) = h_w([\Box\psi]).$$
  - Add a fresh child node $u = (w, \psi)$ to $W$ with $\mathrm{depth}(u) = k + 1$, add $\langle w, u \rangle$ to $R$, replace $H_t$ by $H'$, and view all previously constructed homomorphisms $h_{w'}$ as maps into $H'$ via the ordered-subgroup inclusion $H_t \hookrightarrow H'$ (preserving all equalities and inequalities among them).

Because $S$ and $d$ are finite, this procedure terminates in finitely many steps with $|W| \le \sum_{k=0}^d |S|^k < \infty$. Denote the final non-trivial divisible totally ordered abelian group by $H_{\mathrm{final}}$, with $\ell$-group homomorphisms $h_w : G_{\mathbb{Q}} \to H_{\mathrm{final}}$ for all $w \in W$.

Notice the key property at every $w \in W$ and every $\Box\psi \in S$ with $\mathrm{md}(\Box\psi) \le d - \mathrm{depth}(w)$: since $\mathrm{md}(\Box\psi) \ge 1$, we have $\mathrm{depth}(w) \le d - 1$ and $\psi \in B_w$, so $R[w] = \{(w, \chi) : \chi \in B_w\}$ is finite and non-empty; every $u \in R[w]$ satisfies $h_u([\psi]) \ge h_w([\Box\psi])$; and the specific child $u = (w, \psi) \in R[w]$ achieves equality $h_u([\psi]) = h_w([\Box\psi])$. Hence
$$h_w([\Box\psi]) = \min_{u \in R[w]} h_u([\psi]). \tag{$\ddagger$}$$

**Step 3 (Transfer from $H_{\mathrm{final}}$ to $\mathbb{R}$ via $\mathrm{DOAG}$ completeness).** Let $P := \mathrm{Var}(\varphi)$ be the finite set of propositional variables occurring in $\varphi$, and define the finite set of admissible pairs
$$\mathcal{I} := \{(\theta, w) \in S \times W : \mathrm{md}(\theta) \le d - \mathrm{depth}(w)\}.$$
(Note $(\varphi, w_0) \in \mathcal{I}$, and whenever $(\theta, w) \in \mathcal{I}$: if $\theta = \theta_1 \circ \theta_2$ for $\circ \in \{\wedge, \vee, \&, \to\}$, then $(\theta_1, w), (\theta_2, w) \in \mathcal{I}$; if $\theta = \Box\psi$, then $\mathrm{depth}(w) \le d - 1$, $R[w] \neq \emptyset$, and $(\psi, u) \in \mathcal{I}$ for every $u \in R[w]$, since $\mathrm{md}(\psi) = \mathrm{md}(\Box\psi) - 1 \le d - \mathrm{depth}(w) - 1 = d - \mathrm{depth}(u)$.)

Consider the existential first-order sentence $\Sigma$ in the language $\langle +, -, 0, < \rangle$ with variables $\{v_{p, w} : (p, w) \in \mathcal{I},\; p \in P\}$ and $\{t_{\theta, w} : (\theta, w) \in \mathcal{I}\}$ asserting the conjunction of:
- $t_{p, w} = v_{p, w}$ for $(p, w) \in \mathcal{I}$ with $p \in P$, and $t_{\overline{0}, w} = 0$ for $(\overline{0}, w) \in \mathcal{I}$;
- $t_{\alpha \& \beta, w} = t_{\alpha, w} + t_{\beta, w}$ and $t_{\alpha \to \beta, w} = t_{\beta, w} - t_{\alpha, w}$ for $(\alpha \& \beta, w), (\alpha \to \beta, w) \in \mathcal{I}$;
- $(t_{\alpha \wedge \beta, w} \le t_{\alpha, w}) \wedge (t_{\alpha \wedge \beta, w} \le t_{\beta, w}) \wedge ((t_{\alpha \wedge \beta, w} = t_{\alpha, w}) \vee (t_{\alpha \wedge \beta, w} = t_{\beta, w}))$ for $(\alpha \wedge \beta, w) \in \mathcal{I}$;
- $(t_{\alpha \vee \beta, w} \ge t_{\alpha, w}) \wedge (t_{\alpha \vee \beta, w} \ge t_{\beta, w}) \wedge ((t_{\alpha \vee \beta, w} = t_{\alpha, w}) \vee (t_{\alpha \vee \beta, w} = t_{\beta, w}))$ for $(\alpha \vee \beta, w) \in \mathcal{I}$;
- $\bigl(\bigwedge_{u \in R[w]} t_{\Box\psi, w} \le t_{\psi, u}\bigr) \wedge \bigl(\bigvee_{u \in R[w]} t_{\Box\psi, w} = t_{\psi, u}\bigr)$ for $(\Box\psi, w) \in \mathcal{I}$ (finite non-empty $R[w]$);
- $t_{\varphi, w_0} < 0$.

(Here $x \le y$ abbreviates $(x < y) \vee (x = y)$, and $x \ge y$ abbreviates $y \le x$. Since $\mathcal{I}$, $P$, and every $R[w]$ are finite, $\Sigma$ is a single first-order sentence.)

Setting $v_{p, w} := h_w([p]) \in H_{\mathrm{final}}$ and $t_{\theta, w} := h_w([\theta]) \in H_{\mathrm{final}}$ satisfies $\Sigma$ in $H_{\mathrm{final}}$: the propositional/group clauses hold because each $h_w$ is an $\ell$-group homomorphism, the modal clauses hold by $(\ddagger)$, and $t_{\varphi, w_0} = h_{w_0}([\varphi]) = h_0(a_0) < 0$ in $H_{\mathrm{final}}$.

Because the theory $\mathrm{DOAG}$ of non-trivial divisible totally ordered abelian groups admits quantifier elimination and is complete, $H_{\mathrm{final}}$ is elementarily equivalent to $\langle \mathbb{R}, +, -, 0, < \rangle$. Therefore $\langle \mathbb{R}, +, -, 0, < \rangle \models \Sigma$. Let $(v_{p, w}^*, t_{\theta, w}^*) \in \mathbb{R}$ witness $\Sigma$ in $\mathbb{R}$. Define $V : \mathrm{Var} \times W \to \mathbb{R}$ by
$$V(p, w) := \begin{cases} v_{p, w}^* & \text{if } (p, w) \in \mathcal{I} \text{ and } p \in P, \\ 0 & \text{otherwise.} \end{cases}$$
Since $W$ and $P$ are finite, $V$ takes values in $[-r, r]$ for $r := \max(\{0\} \cup \{|V(p, w)| : (p, w) \in \mathcal{I},\; p \in P\}) \in \mathbb{R}_0^+$. Thus $\mathfrak{M} := \langle W, R, V \rangle$ is a finite $\mathrm{K(A)}$-model (note $W \neq \emptyset$ since $w_0 \in W$). By induction on the complexity of $\theta$, $V(\theta, w) = t_{\theta, w}^*$ for every $(\theta, w) \in \mathcal{I}$:
- Base cases $\theta = p \in P$ and $\theta = \overline{0}$ hold by definition and $t_{\overline{0}, w}^* = 0$.
- Binary connectives $\&, \to, \wedge, \vee$ follow directly from the induction hypothesis and the defining clauses of $\Sigma$ (for $\wedge$, the clause asserts $t_{\alpha\wedge\beta, w}^* = \min(t_{\alpha, w}^*, t_{\beta, w}^*)$, and similarly $\max$ for $\vee$).
- Modal case $\theta = \Box\psi$: $(\Box\psi, w) \in \mathcal{I}$ ensures $R[w]$ is finite and non-empty and $(\psi, u) \in \mathcal{I}$ for all $u \in R[w]$; by the induction hypothesis and the modal clause of $\Sigma$, $V(\Box\psi, w) = \bigwedge_{\mathbb{R}}\{t_{\psi, u}^* : u \in R[w]\} = \min_{u \in R[w]} t_{\psi, u}^* = t_{\Box\psi, w}^*$.

In particular, $V(\varphi, w_0) = t_{\varphi, w_0}^* < 0$, so $\not\models_{\mathrm{K(A)}} \varphi$. (By Lemma 2.1, p. 5, $\varphi$ also fails in a finite serial $\mathrm{K(A)}$-model.)

This proves $(3) \implies (1)$ and completes the proof of the Main Theorem. $\blacksquare$

---

## 5. Verification

Independent pure-integer, zero-float verification script: [`verify.py`](verify.py) (SHA-256 `8a50bc609d32ef22580133ca4c36d2c36b6845188c44f1dd89fd47dbcbdec24a`, `38,053` bytes, `1,099` lines, `9,666` AST nodes; imports strictly `ast`, `signal`, `sys`; integer `+`, `-`, `*` only; `signal.alarm(30)`; self-AST audit; zero CLI flags).

Executed twice with `.venv/bin/python -u -B -W error targets/diaconescu-metcalfe-schnueriger-lmcs2018-real-valued-modal/verify.py` under `PYTHONHASHSEED=1` (`0.200s`) and `PYTHONHASHSEED=2` (`0.203s`): both exited with `RC=0`, empty stderr, zero `__pycache__`, and byte-identical stdout:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=9666
SUITE1_MK_ALGEBRA=PASS v_checks=60 neg_controls=6
SUITE2_NONARCH_HB=PASS fm_solved=20 six_cases=OK neg_p3_p4_p5=OK
SUITE3_KRIPKE_DOAG=PASS pairs=21 nonarch_to_q=OK dead_end_box0=OK
SUITE4_NEG_MODALS=PASS d_valid=OK refuted=6
ALL_CHECKS_PASSED
```

Coverage:
- **Suite 1 (`SUITE1_MK_ALGEBRA`):** finite checks of Lemma 1(1)–(2) (torsion-freeness, lattice scaling, disjoint positive scaling, divisible hull of $\mathbb{Z}^3$ with dead-end crisp $\Box$), `(V1)–(V5)`, $\mathrm{HA}$ axioms, $(\mathrm{K})$, $(\mathrm{D}_2)$, $(\mathrm{D}_3)$, and $(\wedge\Box)$ on $\mathbb{Q}^3$, plus 6 negative controls failing `(V1)–(V5)` or torsion-freeness.
- **Suite 2 (`SUITE2_NONARCH_HB`):** exact Fourier–Motzkin elimination over the non-Archimedean divisible totally ordered abelian group $H = \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Q}$; checks `(P1)–(P5)` on three coordinate-meet maps (`rho_na`, `rho_na2`, `rho_inf`, including infinitesimal weight $(0, 1)$), greedy disjoint-pair extension solving `20` instances of $(\dagger)$, concrete verification of all 6 $(\mu, \mu')$ cases of $(\star)_S$, and 3 sharp negative controls each dropping exactly one of `(P3)` ($2x$ if $x>0$ else $x$), `(P4)` ($\lfloor x \rfloor$), or `(P5)` ($(x_0+x_1)/2$).
- **Suite 3 (`SUITE3_KRIPKE_DOAG`):** exact $\mathrm{K(A)}$ evaluator (with $\bigwedge_{\mathbb{R}} \emptyset = 0$), soundness of $\mathrm{C}$ on a mixed dead-end/cycle/self-loop frame, Step 2/3 tree unraveling and clause-by-clause verification of the $\mathrm{DOAG}$ sentence $\Sigma$ over $\mathbb{Q} \times_{\mathrm{lex}} \mathbb{Q}$ (`21` formula-world pairs across depth-1 and depth-2 trees, plus depth-0 $\neg p$) and transfer to bounded valuations in $\mathbb{Q} \subset \mathbb{R}$.
- **Suite 4 (`SUITE4_NEG_MODALS`):** validity of $(\mathrm{D})\; \Box p \to \Diamond p$ on dead-end and serial frames, and explicit refutations of 6 invalid candidates ($\mathrm{T}$, contraction, $\overline{0} \to \Box p$, $\Box p \to \Box(p \wedge q)$, reversed $\mathrm{K}$, and $\Box(p \vee q) \to (\Box p \vee \Box q)$).

These finite exact-arithmetic checks complement, and do not substitute for, the general infinite-dimensional proof above (which relies on First-Order Compactness, Zorn's Lemma, and quantifier elimination for $\mathrm{DOAG}$).

---

## 6. Non-Claims and Remaining Open Questions

- This proof is **not externally peer-reviewed and not formalized in Lean 4**.
- It establishes completeness of $\mathrm{C}$ with respect to both the variety $\mathbb{MK(A)}$ and the crisp $\mathrm{K(A)}$ Kripke semantics of §2.2 (with $\bigwedge_{\mathbb{R}} \emptyset = 0$, equivalently finite serial models by Lemma 2.1).
- It does **not** resolve the other open questions in §5 (pp. 25–26): axiomatization/algebraic semantics of $\mathrm{K}(\text{\L})$ and Jónsson–Tarski duality, general completeness methods for restricted frame classes (reflexive, symmetric, transitive, etc.), or lower bounds matching the $\mathrm{EXPTIME}$ bound for $\mathrm{K(A_m)}$ (Theorem 4.13) and the $\mathrm{coNEXPTIME}$ bound for full $\mathrm{K(A)}$ (Theorem 3.8).
