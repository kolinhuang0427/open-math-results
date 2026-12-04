# Resolution of Open Problems in Hempel–Wechsung (`ECCC TR97-025`, 1997 / *IJFCS* 2000)

This note settles the two explicitly separate open questions from Harald Hempel and Gerd Wechsung, *"The Operators min and max on the Polynomial Hierarchy"* (`ECCC TR97-025`, May 12, 1997, Section 3 p. 6, Section 6 p. 22 & p. 24, Section 7 Conclusions p. 24; published in *International Journal of Foundations of Computer Science* **11**(2):315–342, 2000, `doi:10.1142/S0129054100000181`), and resolves a relativized erratum while sharply strengthening all six items of Theorem 6.6:

1. **Open Problem 1 (`TR97-025` Section 3 p. 6 & Section 7 p. 24 — completely settled):**
   $$\min\cdot\mathrm{P} \subseteq \#\cdot\mathrm{NP} \implies \mathrm{coNP} \subseteq \mathrm{AM} \implies \mathrm{PH} = \Sigma_2^p = \Pi_2^p = \mathrm{AM}.$$
   In particular, $\min\cdot\mathrm{P} \subseteq \#\cdot\mathrm{NP}$ collapses the entire polynomial hierarchy to its second level (explaining why deterministic counting/threshold/modular operators could not detect a collapse while probabilistic approximate counting succeeds, and giving a conceptual explanation of Glaßer–Wechsung's oracle $E$).
2. **Open Problem 2 for Theorem 6.4 (`TR97-025` Section 6 p. 22 & Section 7 p. 24 — completely settled):**
   $$\#\cdot\mathrm{P} \subseteq \max\cdot\mathrm{coNP} \iff \#\cdot\mathrm{P} \subseteq \min\cdot\mathrm{coNP} \iff \mathrm{C_=P} \subseteq \mathrm{coNP},$$
   derived as the $(\mathcal{K}, \mathcal{C}) = (\mathrm{P}, \mathrm{coNP})$ specialization of a general master equivalence $\#\cdot\mathcal{K} \subseteq \max\cdot\mathcal{C} \iff \#\cdot\mathcal{K} \subseteq \min\cdot\mathcal{C} \iff \mathrm{C_=}\cdot\#\cdot\mathcal{K} \subseteq \mathcal{C}$.
3. **Relativized Erratum & Sharp Strengthenings for Theorem 6.6 (1)–(6) (`TR97-025` p. 24):**
   - We construct a self-contained recursive oracle $A$ with $\mathrm{P}^A = \mathrm{NP}^A \subsetneq \oplus\mathrm{P}^A$, refuting the equality claims $\Delta_3^p = \oplus\mathrm{P}^{\mathrm{NP}}$ in `TR97-025` Theorem 6.6(5)–(6) in a relativized world (the valid relativizing implication is $\subseteq$).
   - Via a Universal Gap Extraction Lemma ($f_1 - f_0 = g$ for $g \in \mathrm{FP}^{\exists\cdot\mathcal{K}}$) and gap-amplified set lower bounds, we strictly strengthen all six items of Theorem 6.6 (placing $\Delta_2^p \subseteq \mathrm{SPP}$ or $\Delta_3^p \subseteq \mathrm{SPP}^{\mathrm{NP}}$, and collapsing $\mathrm{PH}$ to level $2$ in items (2)–(4) and level $3$ in item (6)). Exact `iff` decision-class equivalences for Theorem 6.6(1)–(6) are explicitly left open.

---

## 1. Exact Definitions (`TR97-025` pp. 2–5, 9–14)

Let $\Sigma = \{0, 1\}$, let $\mathrm{Pol}$ be the set of polynomials with natural-number coefficients, and let $\langle \cdot, \cdot \rangle : \Sigma^* \times \mathbb{N} \to \Sigma^*$ and $\langle\!\langle \cdot, \cdot \rangle\!\rangle : \Sigma^* \times \Sigma^* \to \Sigma^*$ be standard polynomial-time computable and polynomial-time invertible pairing functions. Throughout, a *complexity class* $\mathcal{K}$ denotes a set of languages over $\Sigma^*$ containing at least one nontrivial language ($\emptyset \neq L \neq \Sigma^*$).

For any complexity class $\mathcal{K}$, the function classes $\#\cdot\mathcal{K}$, $\max\cdot\mathcal{K}$, and $\min\cdot\mathcal{K}$ (mapping $\Sigma^* \to \mathbb{N}$) are defined in `TR97-025` pp. 2–4 by:
- $f \in \#\cdot\mathcal{K} \iff \exists A \in \mathcal{K},\; \exists p \in \mathrm{Pol},\; \forall x \in \Sigma^*:\; f(x) = |\{y \in \mathbb{N} : 0 \le y < 2^{p(|x|)} \land \langle x, y \rangle \in A\}|$.
- $f \in \max\cdot\mathcal{K} \iff \exists A \in \mathcal{K},\; \exists p \in \mathrm{Pol},\; \forall x \in \Sigma^*:\; f(x) = \max\{y \in \mathbb{N} : 0 \le y < 2^{p(|x|)} \land \langle x, y \rangle \in A\}$ (with $f(x) = 0$ if the set is empty).
- $g \in \min\cdot\mathcal{K} \iff \exists A \in \mathcal{K},\; \exists p \in \mathrm{Pol},\; \forall x \in \Sigma^*:\; g(x) = \min\{y \in \mathbb{N} : 0 \le y < 2^{p(|x|)} \land \langle x, y \rangle \in A\}$ (with $g(x) = 2^{p(|x|)}$ if the set is empty).

Standard counting/decision classes used below:
- For a function class $\mathcal{F}$, $\mathrm{C_=}\cdot\mathcal{F} := \{L \subseteq \Sigma^* : \exists f \in \mathcal{F},\; \exists g \in \mathrm{FP},\; \forall x \in \Sigma^*,\; (x \in L \iff f(x) = g(x))\}$. In particular, $\mathrm{C_=}\cdot\#\cdot\mathrm{P} = \mathrm{C_=P}$ (Wagner 1986).
- $\mathrm{GapP} := \#\cdot\mathrm{P} - \#\cdot\mathrm{P} = \{f_1 - f_2 : f_1, f_2 \in \#\cdot\mathrm{P}\}$, and $\mathrm{SPP} := \{L \subseteq \Sigma^* : c_L \in \mathrm{GapP}\}$ (where $c_L : \Sigma^* \to \{0,1\}$ is the characteristic function of $L$). Relativized to $\mathrm{NP}$: $\mathrm{GapP}^{\mathrm{NP}} = \#\mathrm{P}^{\mathrm{NP}} - \#\mathrm{P}^{\mathrm{NP}}$ and $\mathrm{SPP}^{\mathrm{NP}} = \{L : c_L \in \mathrm{GapP}^{\mathrm{NP}}\}$.
- $\mathrm{SBP}$ (Böhler–Glaßer–Meister 2006) is the class of languages $L$ for which there exist $f \in \#\cdot\mathrm{P}$ and $p \in \mathrm{Pol}$ such that $x \in L \implies f(x) \ge 2^{p(|x|)}$ and $x \notin L \implies f(x) \le \frac{1}{2}\cdot 2^{p(|x|)}$.
- $\mathrm{AM}$ (Babai 1985; Goldwasser–Sipser 1986) is the class of languages $L$ for which there exist $V \in \mathrm{P}$ and $r, s \in \mathrm{Pol}$ such that $x \in L \implies \Pr_{\rho \in \{0,1\}^{r(|x|)}}[\exists w \in \{0,1\}^{s(|x|)} : V(x, \rho, w) = 1] \ge \frac{2}{3}$, and $x \notin L \implies \Pr_{\rho \in \{0,1\}^{r(|x|)}}[\exists w \in \{0,1\}^{s(|x|)} : V(x, \rho, w) = 1] \le \frac{1}{3}$.
- Recall from Köbler–Schöning–Torán (`KST89`, cited in `TR97-025` p. 6 & p. 19) that $\#\cdot\mathrm{coNP} = \#\cdot\Delta_2^p = \#\mathrm{P}^{\mathrm{NP}}$.

---

## 2. Theorem 1: Structural Consequence of $\min\cdot\mathrm{P} \subseteq \#\cdot\mathrm{NP}$

We first establish a completely self-contained pairwise-independent hashing lemma (Goldwasser–Sipser 1986) and reverse-Lautemann inclusion $\mathrm{AM} \subseteq \Pi_2^p$.

**Lemma 1.1 (Affine Linear Pairwise-Independent Hash Family).**
*For integers $q \ge m \ge 1$, let $\mathcal{H}_{q,m} = \{h_{H,b} : \mathbb{F}_2^q \to \mathbb{F}_2^m \mid H \in \mathbb{F}_2^{m \times q},\; b \in \mathbb{F}_2^m\}$ where $h_{H,b}(z) = Hz + b \pmod 2$. When $(H, b)$ is drawn uniformly from $\mathbb{F}_2^{m \times q} \times \mathbb{F}_2^m$:*
1. *For every $z \in \mathbb{F}_2^q$ and $c \in \mathbb{F}_2^m$, $\Pr[h_{H,b}(z) = c] = 2^{-m}$.*
2. *For every distinct $z_1 \neq z_2 \in \mathbb{F}_2^q$ and $c_1, c_2 \in \mathbb{F}_2^m$, $\Pr[h_{H,b}(z_1) = c_1 \land h_{H,b}(z_2) = c_2] = 2^{-2m}$.*

*Proof.* For (1), given any fixed $H \in \mathbb{F}_2^{m \times q}$, the unique solution to $Hz + b = c$ is $b = c + Hz$, yielding probability $2^{-m}$. For (2), pick an index $j \in \{1,\dots,q\}$ with $(z_1)_j \neq (z_2)_j$, so $(z_1 + z_2)_j = 1$. Conditioning on all columns of $H$ except column $j$, the equation $H(z_1 + z_2) = c_1 + c_2$ uniquely determines column $H_{\cdot,j} = c_1 + c_2 + \sum_{k \neq j} (z_1 + z_2)_k H_{\cdot,k} \in \mathbb{F}_2^m$, after which $b = c_1 + Hz_1 \in \mathbb{F}_2^m$ is uniquely determined. Thus exactly $2^{-2m}$ of all pairs $(H, b)$ satisfy both equations. $\square$

**Lemma 1.2 (Self-Contained Collapse $\mathrm{coNP} \subseteq \mathrm{AM} \implies \mathrm{PH} = \Sigma_2^p = \Pi_2^p = \mathrm{AM}$, cf. Boppana–Håstad–Zachos 1987).**
*If $\mathrm{coNP} \subseteq \mathrm{AM}$, then $\mathrm{PH} = \Sigma_2^p = \Pi_2^p = \mathrm{AM}$. More generally, the implication relativizes to any oracle $O$: $\mathrm{coNP}^O \subseteq \mathrm{AM}^O \implies \mathrm{PH}^O = \Sigma_2^{p,O} = \Pi_2^{p,O} = \mathrm{AM}^O$.*

*Proof.* We prove the two inclusions $\mathrm{AM} \subseteq \Pi_2^p$ and $\Sigma_2^p \subseteq \mathrm{AM}$ (all steps relativize uniformly to any oracle $O$).

1. **Error amplification and $\mathrm{AM} \subseteq \Pi_2^p$:** Let $L \in \mathrm{AM}$ be witnessed by $(V, r_0, s_0)$ with completeness $\ge \frac{3}{4}$ and soundness $\le \frac{1}{4}$ (obtained if needed by taking the majority of $O(1)$ parallel repetitions). For any polynomial $k(n) \ge 1$, repeating the protocol independently $k = k(|x|)$ times in parallel and accepting iff at least $\lceil k/2 \rceil$ runs accept yields a single-round $\mathrm{AM}$ protocol $(V', r', s')$ with random-string length $r' = k r_0$, witness length $s' = k s_0$, and both completeness error and soundness error bounded by
   $$\varepsilon(k) := \sum_{j = \lceil k/2 \rceil}^k \binom{k}{j} \left(\frac{1}{4}\right)^j \left(\frac{3}{4}\right)^{k-j} \le 2^k \cdot \left(\frac{1}{4}\right)^{k/2}\left(\frac{3}{4}\right)^{k/2} = \left(\frac{3}{4}\right)^{k/2}.$$
   Set $k(|x|) := 8 r_0(|x|) + 40$, $m' := r'(|x|) = k r_0$, and $\ell := m' + 1$. Then $4^{4 r_0 + 20} > 2(k r_0 + 1)\cdot 3^{4 r_0 + 20}$ for all integers $r_0 \ge 1$: at $r_0 = 1$, $k = 48$, $\ell = 49$, and $4^{24} > 996 \cdot 3^{24} > 98 \cdot 3^{24} = 2\ell \cdot 3^{24}$; incrementing $r_0 \mapsto r_0 + 1$ multiplies $(4/3)^{4 r_0 + 20}$ by $(4/3)^4 = 256/81 > 3$, whereas $113(8r_0^2+40r_0+1) - 49(8r_0^2+56r_0+49) = 16(r_0-1)(32r_0+143) \ge 0$ gives $\frac{8(r_0+1)^2+40(r_0+1)+1}{8r_0^2+40r_0+1} \le \frac{113}{49} < 3$ for all $r_0 \ge 1$. Hence $\varepsilon(k) \le (3/4)^{4 r_0 + 20} < \frac{1}{2\ell} \le \frac{1}{4}$ for every $r_0 \ge 1$. Let $G_x := \{\rho \in \{0,1\}^{m'} : \exists w \in \{0,1\}^{s'},\; V'(x, \rho, w) = 1\}$.
   - If $x \in L$: $|G_x| \ge (1 - \varepsilon(k)) 2^{m'}$. For **every** tuple $(t_1, \dots, t_\ell) \in (\{0,1\}^{m'})^\ell$, a uniform $\rho \in \{0,1\}^{m'}$ satisfies $\Pr_\rho[\exists i \in [\ell] : \rho \oplus t_i \notin G_x] \le \ell \varepsilon(k) < \frac{1}{2} < 1$, so there **exists** $\rho \in \{0,1\}^{m'}$ such that $\rho \oplus t_i \in G_x$ for all $i \in [\ell]$.
   - If $x \notin L$: $|G_x| \le \varepsilon(k) 2^{m'}$. Drawing $t_1, \dots, t_\ell$ i.i.d. uniformly from $\{0,1\}^{m'}$, for each fixed $\rho$ the shifted strings $\rho \oplus t_1, \dots, \rho \oplus t_\ell$ are i.i.d. uniform, so by the union bound over all $2^{m'}$ values of $\rho$,
     $$\Pr_{t_1, \dots, t_\ell}[\exists \rho \in \{0,1\}^{m'} \; \forall i \in [\ell],\; \rho \oplus t_i \in G_x] \le 2^{m'} \varepsilon(k)^\ell \le 2^{m'} \cdot 4^{-(m'+1)} = 2^{-m'-2} < 1.$$
     Hence there **exists** a tuple $(t_1, \dots, t_\ell)$ for which no $\rho$ satisfies $\forall i, \rho \oplus t_i \in G_x$.
   Therefore
   $$x \in L \iff \forall (t_1, \dots, t_\ell) \in (\{0,1\}^{m'})^\ell \; \exists (\rho, w_1, \dots, w_\ell) \; \bigwedge_{i=1}^\ell V'(x, \rho \oplus t_i, w_i) = 1,$$
   placing $L \in \Pi_2^p$.

2. **$\mathrm{coNP} \subseteq \mathrm{AM} \implies \Sigma_2^p \subseteq \mathrm{AM}$:** Let $L \in \Sigma_2^p$, so $x \in L \iff \exists u \in \{0,1\}^{t(|x|)} : \langle\!\langle x, u \rangle\!\rangle \in C$ for some $C \in \mathrm{coNP}$ and $t \in \mathrm{Pol}$. Since $C \in \mathrm{AM}$, amplify its $\mathrm{AM}$ protocol $(V_C, r_C, s_C)$ by $k'(|x|) := 6 t(|x|) + 12$ parallel repetitions so both errors are $\le (3/4)^{3t(|x|)+6} < 2^{-(t(|x|)+2)}$ (since $(3/4)^3 = 27/64 < 1/2$ and $(3/4)^6 < 1/4$). Define an $\mathrm{AM}$ protocol for $L$: Arthur samples a single amplified random string $\rho$, Merlin sends $(u, w)$ with $u \in \{0,1\}^{t(|x|)}$, and Arthur verifies $V'_C(\langle\!\langle x, u \rangle\!\rangle, \rho, w) = 1$.
   - If $x \in L$, fix any $u^*$ with $\langle\!\langle x, u^* \rangle\!\rangle \in C$; Merlin can answer with $u^*$ and succeed with probability $\ge 1 - 2^{-(t(|x|)+2)} > \frac{2}{3}$.
   - If $x \notin L$, then $\langle\!\langle x, u \rangle\!\rangle \notin C$ for all $u \in \{0,1\}^{t(|x|)}$; by the union bound over all $2^{t(|x|)}$ choices of $u$, $\Pr_\rho[\exists u, w : V'_C(\langle\!\langle x, u \rangle\!\rangle, \rho, w) = 1] \le 2^{t(|x|)} \cdot 2^{-(t(|x|)+2)} = \frac{1}{4} < \frac{1}{3}$.
   Thus $L \in \mathrm{AM}$.

Combining (1) and (2) yields $\Sigma_2^p \subseteq \mathrm{AM} \subseteq \Pi_2^p$, so $\Sigma_2^p = \Pi_2^p = \mathrm{AM}$ and the polynomial hierarchy collapses to $\mathrm{PH} = \Sigma_2^p = \Pi_2^p = \mathrm{AM}$. $\square$

**Theorem 1 (Resolution of `TR97-025` Section 3 & Section 7 Open Problem 1).**
*If $\min\cdot\mathrm{P} \subseteq \#\cdot\mathrm{NP}$, then $\mathrm{coNP} \subseteq \mathrm{AM}$, and consequently $\mathrm{PH} = \Sigma_2^p = \Pi_2^p = \mathrm{AM}$.*

*Proof.* Let $L \in \mathrm{coNP}$ be arbitrary. There exist $B \in \mathrm{P}$ and a polynomial $p \in \mathrm{Pol}$ (without loss of generality $p(n) \ge 1$ for all $n \ge 0$) such that for every $x \in \Sigma^*$:
$$x \in L \iff \forall y \in \{0, 1, \dots, 2^{p(|x|)} - 1\},\; \langle x, y \rangle \notin B.$$
Define the gap-amplified sentinel language
$$B'' := \bigl\{\langle x, y \rangle : (0 \le y < 2^{p(|x|)} \land \langle x, y \rangle \in B) \;\lor\; y = 2^{p(|x|)+6}\bigr\}.$$
Clearly $B'' \in \mathrm{P}$, because given $\langle x, y \rangle$ one unpacks $(x, y)$ in polynomial time, checks whether $y < 2^{p(|x|)}$ or $y = 2^{p(|x|)+6}$ by inspecting the binary length of $y$, and decides $\langle x, y \rangle \in B$ when $y < 2^{p(|x|)}$. Set $p''(n) := p(n) + 7 \in \mathrm{Pol}$ and define $f : \Sigma^* \to \mathbb{N}$ by
$$f(x) := \min\bigl\{y \in \mathbb{N} : 0 \le y < 2^{p''(|x|)} \land \langle x, y \rangle \in B''\bigr\}.$$
Because $2^{p(|x|)+6} < 2^{p''(|x|)}$ and $\langle x, 2^{p(|x|)+6} \rangle \in B''$, the set is **nonempty for every $x \in \Sigma^*$** (making the construction independent of empty-set conventions). Thus $f \in \min\cdot\mathrm{P}$, and:
- If $x \in L$, no $y < 2^{p(|x|)}$ lies in $B$, so the set is $\{2^{p(|x|)+6}\}$ and $f(x) = 2^{p(|x|)+6}$.
- If $x \notin L$, there exists $y_0 < 2^{p(|x|)}$ with $\langle x, y_0 \rangle \in B$, so $f(x) \le y_0 < 2^{p(|x|)}$.

Now assume $\min\cdot\mathrm{P} \subseteq \#\cdot\mathrm{NP}$. Then $f \in \#\cdot\mathrm{NP}$, so there exist $A \in \mathrm{NP}$ and $q \in \mathrm{Pol}$ such that for all $x \in \Sigma^*$,
$$f(x) = \bigl|\{z \in \mathbb{N} : 0 \le z < 2^{q(|x|)} \land \langle x, z \rangle \in A\}\bigr|.$$
Identifying $\{0, \dots, 2^{q(|x|)} - 1\}$ bijectively with $\{0,1\}^{q(|x|)}$ via $q(|x|)$-bit binary strings and expressing $A \in \mathrm{NP}$ via a polynomial-time verifier $V \in \mathrm{P}$ and witness length $r \in \mathrm{Pol}$, the set $S_x := \{z \in \{0,1\}^{q(|x|)} : \exists w \in \{0,1\}^{r(|x|)} : V(x, z, w) = 1\}$ satisfies $|S_x| = f(x)$ for every $x \in \Sigma^*$.

Consider the following 2-message Arthur–Merlin protocol on input $x$:
1. If $q(|x|) < p(|x|) + 6$, Arthur immediately rejects (since $|S_x| \le 2^{q(|x|)} < 2^{p(|x|)+6}$ guarantees $x \notin L$).
2. Otherwise $q(|x|) \ge p(|x|) + 6 > m := p(|x|) + 4$. Arthur samples $(H, b) \in \mathbb{F}_2^{m \times q(|x|)} \times \mathbb{F}_2^m$ uniformly at random (using $m(q(|x|) + 1) = \mathrm{poly}(|x|)$ random bits) and sends $(H, b)$ to Merlin.
3. Merlin replies with $(z, w) \in \{0,1\}^{q(|x|)} \times \{0,1\}^{r(|x|)}$.
4. Arthur accepts iff $H z + b \equiv 0^m \pmod 2$ and $V(x, z, w) = 1$.

Notice that Arthur accepts for some $(z, w)$ iff $X(H, b) := |\{z \in S_x : h_{H,b}(z) = 0^m\}| \ge 1$.
- **Soundness ($x \notin L$):** If $q(|x|) < p(|x|)+6$, acceptance probability is $0$. Otherwise $|S_x| = f(x) < 2^{p(|x|)}$, so by Lemma 1.1(1) and the union bound:
  $$\Pr[X \ge 1] \le \sum_{z \in S_x} \Pr[h_{H,b}(z) = 0^m] = \frac{|S_x|}{2^m} < \frac{2^{p(|x|)}}{2^{p(|x|)+4}} = \frac{1}{16} < \frac{1}{3}.$$
- **Completeness ($x \in L$):** Necessarily $2^{q(|x|)} \ge |S_x| = 2^{p(|x|)+6}$, so $q(|x|) \ge p(|x|) + 6$ and $|S_x| = 4 \cdot 2^m$. Write $X = \sum_{z \in S_x} I_z$ with $I_z = \mathbf{1}[h_{H,b}(z) = 0^m]$. By Lemma 1.1(1)–(2), $\mathbb{E}[X] = |S_x| 2^{-m} = 4$ and the indicators $\{I_z : z \in S_x\}$ are pairwise independent, so
  $$\operatorname{Var}(X) = \sum_{z \in S_x} \operatorname{Var}(I_z) = |S_x| 2^{-m}(1 - 2^{-m}) = 4(1 - 2^{-m}) < 4.$$
  By Chebyshev's inequality,
  $$\Pr[X = 0] \le \Pr[|X - 4| \ge 4] \le \frac{\operatorname{Var}(X)}{16} < \frac{4}{16} = \frac{1}{4},$$
  hence $\Pr[X \ge 1] > \frac{3}{4} > \frac{2}{3}$. (Equivalently, Paley–Zygmund gives $\Pr[X \ge 1] \ge \frac{16}{20 - 4\cdot 2^{-m}} > \frac{4}{5}$.)

Therefore $L \in \mathrm{AM}$. Since $L \in \mathrm{coNP}$ was arbitrary, $\mathrm{coNP} \subseteq \mathrm{AM}$, and Lemma 1.2 yields $\mathrm{PH} = \Sigma_2^p = \Pi_2^p = \mathrm{AM}$. $\square$

*(Remark on Glaßer–Wechsung [GW97 / J.UCS 2003]: Because Theorem 1 relativizes uniformly, every oracle $E$ with $\mathrm{UP}^E = \mathrm{NP}^E$ and $\mathrm{coNP}^E \not\subseteq \mathrm{AM}^E$ automatically satisfies $\#\cdot\mathrm{P}^E = \#\cdot\mathrm{NP}^E$ and $\min\cdot\mathrm{P}^E \not\subseteq \#\cdot\mathrm{NP}^E = \#\cdot\mathrm{P}^E$.)*

---

## 3. Theorem 2: Exact Structural Equivalence for `TR97-025` Theorem 6.4

**Theorem 2 (Master Graph-Equality Equivalence).**
*Let $\mathcal{K}, \mathcal{C}$ be complexity classes (each containing a nontrivial language) such that:*
- *$\mathcal{K}$ is closed under $\le_m^p$ and complement ($\mathcal{K} = \mathrm{co}\mathcal{K}$), and*
- *$\mathcal{C}$ is closed under $\le_m^p$, finite intersection ($\cap$), and finite union ($\cup$).*

*Then the following three statements are equivalent:*
1. $\#\cdot\mathcal{K} \subseteq \max\cdot\mathcal{C}$,
2. $\#\cdot\mathcal{K} \subseteq \min\cdot\mathcal{C}$,
3. $\mathrm{C_=}\cdot\#\cdot\mathcal{K} \subseteq \mathcal{C}$.

*Proof.* Since $\mathcal{C}$ contains a nontrivial language $C_0$ (with fixed $z_{\mathrm{yes}} \in C_0, z_{\mathrm{no}} \notin C_0$) and is closed under $\le_m^p$, we have $\mathrm{P} \subseteq \mathcal{C}$ (every $D \in \mathrm{P}$ reduces to $C_0$ via $u \mapsto z_{\mathrm{yes}}$ if $u \in D$ else $z_{\mathrm{no}}$).

- **$(1) \iff (2)$:** By `TR97-025` Theorem 3.1(1) (p. 5), for any $\le_m^p$-closed classes $\mathcal{K}, \mathcal{C}$, $\#\cdot\mathcal{K} \subseteq \max\cdot\mathcal{C} \iff \#\cdot\mathrm{co}\mathcal{K} \subseteq \min\cdot\mathcal{C}$. (For completeness: if $f \in \#\cdot\mathcal{K}$ via $(B, p)$, then $2^{p(|x|)} - f(x) \in \#\cdot\mathrm{co}\mathcal{K}$; if $2^{p(|x|)} - f(x) = \max\{y < 2^{q_0(|x|)} : \langle x, y \rangle \in A\} \in \max\cdot\mathcal{C}$, replacing $A$ by $A' := (A \cap \{\langle x, y \rangle : y < 2^{q_0(|x|)}\}) \cup \{\langle x, 0 \rangle : x \in \Sigma^*\} \in \mathcal{C}$ ensures $\langle x, 0 \rangle \in A'$ and clamping to $0 \le y \le 2^{p(|x|)}$ with $y' = 2^{p(|x|)} - y$ yields $f(x) = \min\{y' < 2^{p(|x|)+1} : y' \le 2^{p(|x|)} \land \langle x, 2^{p(|x|)} - y' \rangle \in A'\} \in \min\cdot\mathcal{C}$, and symmetrically in reverse.) Since $\mathcal{K} = \mathrm{co}\mathcal{K}$, we obtain $(1) \iff (2)$.

- **$(1) \land (2) \implies (3)$:** Let $L \in \mathrm{C_=}\cdot\#\cdot\mathcal{K}$, so there exist $f \in \#\cdot\mathcal{K}$ and $g \in \mathrm{FP}$ such that $x \in L \iff f(x) = g(x)$ for all $x \in \Sigma^*$. By (1) and (2), $f \in \max\cdot\mathcal{C}$ via $(A_1, q_1)$ and $f \in \min\cdot\mathcal{C}$ via $(A_2, q_2)$ for some $A_1, A_2 \in \mathcal{C}$ and $q_1, q_2 \in \mathrm{Pol}$. Define the $\mathrm{P}$ sets (all in $\mathcal{C}$):
  $$P_0 := \{\langle x, 0 \rangle : x \in \Sigma^*\}, \quad P_{\mathrm{lt}} := \{\langle x, y \rangle : 0 \le y < 2^{q_2(|x|)}\}, \quad P_{\mathrm{top}} := \{\langle x, 2^{q_2(|x|)} \rangle : x \in \Sigma^*\},$$
  $$P_{\mathrm{rng}} := \{\langle x, y \rangle : 0 \le y < 2^{q_1(|x|)} \land 0 \le y \le 2^{q_2(|x|)}\}.$$
  Because $\mathcal{C}$ is closed under $\cap$ and $\cup$, the sets $A'_1 := A_1 \cup P_0$, $A'_2 := (A_2 \cap P_{\mathrm{lt}}) \cup P_{\mathrm{top}}$, and
  $$G_f := P_{\mathrm{rng}} \cap A'_1 \cap A'_2$$
  all belong to $\mathcal{C}$. We verify that for every $x \in \Sigma^*$ and every $y \in \mathbb{N}$, $\langle x, y \rangle \in G_f \iff y = f(x)$:
  - *If $y = f(x)$:* By the definition of $\max\cdot\mathcal{C}$ (with $\max\emptyset = 0$), $0 \le f(x) < 2^{q_1(|x|)}$ and either $f(x) = 0$ (so $\langle x, 0 \rangle \in P_0 \subseteq A'_1$) or $\langle x, f(x) \rangle \in A_1 \subseteq A'_1$. By the definition of $\min\cdot\mathcal{C}$ (with $\min\emptyset = 2^{q_2(|x|)}$), $0 \le f(x) \le 2^{q_2(|x|)}$ and either $f(x) = 2^{q_2(|x|)}$ (so $\langle x, f(x) \rangle \in P_{\mathrm{top}} \subseteq A'_2$) or $f(x) < 2^{q_2(|x|)}$ and $\langle x, f(x) \rangle \in A_2 \cap P_{\mathrm{lt}} \subseteq A'_2$. Hence $\langle x, f(x) \rangle \in G_f$.
  - *If $y > f(x)$:* Either $y \ge 2^{q_1(|x|)}$ (so $\langle x, y \rangle \notin P_{\mathrm{rng}}$) or $0 \le f(x) < y < 2^{q_1(|x|)}$, in which case $y > 0$ (so $\langle x, y \rangle \notin P_0$) and $\langle x, y \rangle \notin A_1$ (otherwise $\max \ge y > f(x)$), so $\langle x, y \rangle \notin A'_1$. Hence $\langle x, y \rangle \notin G_f$.
  - *If $y < f(x)$:* Then $y < f(x) \le 2^{q_2(|x|)}$, so $\langle x, y \rangle \notin P_{\mathrm{top}}$ and $\langle x, y \rangle \notin A_2$ (otherwise $\min \le y < f(x)$), so $\langle x, y \rangle \notin A'_2$. Hence $\langle x, y \rangle \notin G_f$.

  Therefore $x \in L \iff f(x) = g(x) \iff \langle x, g(x) \rangle \in G_f$. Since $x \mapsto \langle x, g(x) \rangle$ is in $\mathrm{FP}$ and $\mathcal{C}$ is closed under $\le_m^p$, we conclude $L \in \mathcal{C}$.

- **$(3) \implies (1) \land (2)$:** Let $f \in \#\cdot\mathcal{K}$ via $B \in \mathcal{K}$ and non-decreasing $p \in \mathrm{Pol}$, so $f(x) = |\{w : 0 \le w < 2^{p(|x|)} \land \langle x, w \rangle \in B\}|$. If $B = \emptyset$ or $B = \Sigma^*$, then $f(x) = 0$ or $f(x) = 2^{p(|x|)}$, so $f \in \mathrm{FP} \subseteq \max\cdot\mathcal{C} \cap \min\cdot\mathcal{C}$ trivially (using $\mathrm{P} \subseteq \mathcal{C}$). Otherwise $B$ is nontrivial; fix $z_{\mathrm{no}} \notin B$. Because the pairing function $\langle \cdot, \cdot \rangle$ is polynomial-time invertible, there is a non-decreasing polynomial $r \in \mathrm{Pol}$ with $|x| \le r(|\langle x, y \rangle|)$ for all $(x, y)$; set $\tilde{p}(n) := p(r(n)) \in \mathrm{Pol}$. Define
  $$\tilde{B} := \bigl\{\langle u, w \rangle : \exists x, y,\; u = \langle x, y \rangle \land 0 \le w < 2^{p(|x|)} \land \langle x, w \rangle \in B\bigr\}.$$
  Mapping $\langle u, w \rangle \mapsto \langle x, w \rangle$ if $u = \langle x, y \rangle$ and $0 \le w < 2^{p(|x|)}$, and to $z_{\mathrm{no}}$ otherwise, shows $\tilde{B} \le_m^p B \in \mathcal{K}$, hence $\tilde{B} \in \mathcal{K}$. Define $\tilde{f}(u) := |\{w : 0 \le w < 2^{\tilde{p}(|u|)} \land \langle u, w \rangle \in \tilde{B}\}| \in \#\cdot\mathcal{K}$ and $\tilde{g} \in \mathrm{FP}$ by $\tilde{g}(\langle x, y \rangle) = y$ (and $\tilde{g}(u) = 2^{\tilde{p}(|u|)} + 1$ for non-pairs $u$). For every $u = \langle x, y \rangle$, since $p(|x|) \le \tilde{p}(|u|)$, we have $\tilde{f}(\langle x, y \rangle) = f(x)$, and thus
  $$G_f := \{u \in \Sigma^* : \tilde{f}(u) = \tilde{g}(u)\} = \{\langle x, y \rangle : f(x) = y\} \in \mathrm{C_=}\cdot\#\cdot\mathcal{K} \subseteq \mathcal{C}.$$
  Since $0 \le f(x) \le 2^{p(|x|)} < 2^{p(|x|)+1}$ for all $x$, the set $\{y : 0 \le y < 2^{p(|x|)+1} \land \langle x, y \rangle \in G_f\}$ is the singleton $\{f(x)\}$, so
  $$f(x) = \max\{y : 0 \le y < 2^{p(|x|)+1} \land \langle x, y \rangle \in G_f\} = \min\{y : 0 \le y < 2^{p(|x|)+1} \land \langle x, y \rangle \in G_f\},$$
  which shows $f \in \max\cdot\mathcal{C} \cap \min\cdot\mathcal{C}$. $\square$

**Corollary 2.1 (Exact Structural Equivalence for `TR97-025` Theorem 6.4(1)–(2)).**
*Taking $\mathcal{K} = \mathrm{P}$ and $\mathcal{C} = \mathrm{coNP}$ in Theorem 2 yields:*
$$\#\cdot\mathrm{P} \subseteq \max\cdot\mathrm{coNP} \iff \#\cdot\mathrm{P} \subseteq \min\cdot\mathrm{coNP} \iff \mathrm{C_=P} \subseteq \mathrm{coNP}.$$

*(Note: All consequences noted on `TR97-025` p. 22 follow immediately from $\mathrm{C_=P} \subseteq \mathrm{coNP}$: $\mathrm{PP} \subseteq \exists\cdot\mathrm{C_=P} \subseteq \Sigma_2^p$ since $f(x) \ge g(x) \iff \exists y \in [g(x), 2^{p(|x|)}], f(x) = y$, yielding $\mathrm{PH} = \Sigma_2^p = \Pi_2^p = \mathrm{P}^{\mathrm{PP}}$ via Toda; $\mathrm{UP} \subseteq \mathrm{C_=P} \subseteq \mathrm{coNP}$; and $\#\cdot\mathrm{P} \subseteq \mathrm{F}\Delta_3^p$ by binary search via $\mathrm{PP} \subseteq \Sigma_2^p$, giving $\oplus\mathrm{P} \subseteq \Delta_3^p$. Moreover, setting $(\mathcal{K},\mathcal{C}) = (\mathrm{P}, \mathrm{NP})$ and $(\mathrm{P}, \mathrm{P})$ in Theorem 2 recovers `TR97-025` Theorems 6.1(5–6) and 6.2(3–4).)*

---

## 4. Theorem 3: Relativized Refutation of `TR97-025` Theorem 6.6(5)–(6)

`TR97-025` Theorem 6.6(5)–(6) (p. 24) states:
> `(5) max · coNP ⊆ # · coNP => Δ_3^p = ⊕P^NP`, `(6) min · coNP ⊆ # · coNP => Δ_3^p = ⊕P^NP`,
> with proof: *"All claims follow from an application of the operator $\oplus$."*

However, applying the monotone operator $\oplus$ via Corollary 4.4(4),(8) and Proposition 4.2(7) yields only $\Delta_3^p \subseteq \oplus\mathrm{P}^{\mathrm{NP}}$, not equality. We prove that the equality claim is false in a relativized world.

**Theorem 3 (Relativized Counterexample to Theorem 6.6(5)–(6) Equality).**
*There exists a recursive oracle $A$ such that $\mathrm{P}^A = \mathrm{NP}^A \subsetneq \oplus\mathrm{P}^A$. Relative to $A$:*
1. *$\max\cdot\mathrm{coNP}^A = \min\cdot\mathrm{coNP}^A = \mathrm{FP}^A \subseteq \#\cdot\mathrm{coNP}^A$, so both hypotheses of Theorem 6.6(5)–(6) hold;*
2. *$\Delta_3^{p,A} = \mathrm{P}^A \subsetneq \oplus\mathrm{P}^A = \oplus\mathrm{P}^{\mathrm{NP}^A}$, so the claimed equality $\Delta_3^{p,A} = \oplus\mathrm{P}^{\mathrm{NP}^A}$ fails.*

*Proof.* Fix an effective enumeration $\{N_e\}_{e \ge 0}$ of all nondeterministic oracle Turing machines and an enumeration $\{(M_i, c_i)\}_{i \ge 0}$ of all deterministic polynomial-time oracle Turing machines where $M_i$ runs in time $\le n^{c_i} + c_i$ ($c_i \ge 2$).

- **Self-delimiting quadratic coding scheme:** For any $x \in \{0,1\}^*$, let $\hat{x}$ denote the bit-doubling encoding (`0 -> 00`, `1 -> 11`, length $2|x|$). For $e, t \in \mathbb{N}$ and $x \in \{0,1\}^*$, define the coding string
  $$\mathrm{code}(e, x, t) := 0 \, 1^e \, 0 \, \hat{x} \, 01 \, 0^{r(e,x,t)},$$
  where $r(e,x,t) := (e + 2|x| + t + 4)^2 - (e + 2|x| + 4) > 0$ so that $|\mathrm{code}(e, x, t)| = (e + 2|x| + t + 4)^2$. This map is polynomial-time computable and injective on $(e, x, t)$ (the leading `0`, run of `1`s, bit-pairs until `01`, and $\sqrt{|\mathrm{code}|} - (e + 2|x| + 4)$ uniquely recover $(e, x, t)$), and satisfies $t < \sqrt{|\mathrm{code}(e, x, t)|}$ for all $e, x, t \ge 0$.
- **Unique oracle extension $A(D)$:** For any subset $D \subseteq 1\Sigma^*$ of `1`-prefixed *diagonal strings*, define $A(D) \subseteq \Sigma^*$ uniquely by induction on string length $\ell$:
  - $A(D) \cap 1\Sigma^* = D$;
  - A `0`-prefixed string $u$ lies in $A(D)$ iff $u = \mathrm{code}(e, x, t)$ for some $(e, x, t)$ and $N_e^{A(D)}(x)$ has an accepting computation path of length $\le t$.
  This is well-founded because $N_e^{A(D)}(x)$ in $\le t$ steps can only query strings of length $\le t < |\mathrm{code}(e, x, t)|$. Moreover, for **every** $D \subseteq 1\Sigma^*$, $\mathrm{P}^{A(D)} = \mathrm{NP}^{A(D)}$: any $L \in \mathrm{NP}^{A(D)}$ accepted by $N_e^{A(D)}$ in time $p(|x|)$ is decided in $\mathrm{P}^{A(D)}$ via the single query $\mathrm{code}(e, x, p(|x|)) \in A(D)$ of length $(e + 2|x| + p(|x|) + 4)^2 = \mathrm{poly}(|x|)$.
- **Diagonalization against $\mathrm{P}^{A(D)}$ for $L_\oplus(A) := \{0^n : |\{w \in \{0,1\}^n : 1w \in A\}| \equiv 1 \pmod 2\} \in \oplus\mathrm{P}^A$:**
  Construct $D = \bigcup_{i \ge 0} D_i$ in stages with frozen length bounds $0 = m_0 < m_1 < \dots$ ($D_i \subseteq 1\Sigma^{\le m_i}$). At stage $i$:
  - Pick $n_i > m_i$ sufficiently large (specified below), set $T := n_i^{c_i} + c_i \le 2 n_i^{c_i}$, fix $D \cap 1\Sigma^{(m_i, n_i)} = \emptyset$ and $D \cap 1\Sigma^{(n_i, T]} = \emptyset$, and treat $X_w := \mathbf{1}[1w \in D]$ ($w \in \{0,1\}^{n_i}$) as $N := 2^{n_i}$ Boolean variables.
  - Because $M_i^{A(D)}(0^{n_i})$ runs in time $\le T$, its output depends only on $A(D) \cap \Sigma^{\le T}$, hence solely on $D_i$ and $X \in \{0,1\}^N$.
  - Expand $M_i^{A(D)}(0^{n_i})$ recursively into a constant-depth Boolean circuit in $X$:
    - Top level: $M_i^{A(D)}(0^{n_i})$ has a deterministic query decision tree of depth $\le T$, hence $\le 2^T$ accepting paths, each an $\mathrm{AND}$ of $\le T$ query literals of length $\le T$ (depth $2$, top fan-in $\le 2^T$, bottom fan-in $\le T$).
    - Diagonal query $1w$ ($|1w| \le T$): constant if $|w| \neq n_i$; input literal $X_w$ if $|w| = n_i$.
    - Coding query $u = \mathrm{code}(e, x, t)$ of length $\ell \le T$: recall $t < \sqrt{\ell}$. If $t \le n_i$, then $N_e^{A(D)}(x)$ running in $\le t \le n_i$ steps cannot query any string of length $\ge n_i + 1$ (since writing a query of length $n_i + 1$ requires $\ge n_i + 1$ steps), so $\mathbf{1}[u \in A(D)]$ is a constant independent of $X$. If $t > n_i$, each nondeterministic choice string $r \in \{0,1\}^t$ and oracle-answer string $a \in \{0,1\}^t$ leading $N_e$ to accept specifies a conjunction of $\le t$ oracle-query literals of length $\le t < \sqrt{\ell}$; taking the $\mathrm{OR}$ over all accepting $(r, a)$ yields a depth-$2$ DNF (and by De Morgan, its negation is a depth-$2$ CNF) of fan-in $\le 2^{2t}$ over sub-queries of length $< \sqrt{\ell}$.
  - After $k$ levels of coding-query expansion, every remaining query has length $< T^{2^{-k}}$. Setting constant $d_i := \lceil \log_2(2c_i) \rceil + 1$ gives $2^{d_i} \ge 4c_i$, so for $n_i \ge 4$, $T^{2^{-d_i}} \le (2n_i^{c_i})^{1/(4c_i)} < \sqrt{n_i} < n_i$, forcing termination in at most $d_i$ levels. Sharing the two sub-circuit nodes ($\mathbf{1}[u \in A(D)]$ and $\mathbf{1}[u \notin A(D)]$) for each of the $2^{T+1} - 1$ strings $u \in \Sigma^{\le T}$ yields a DAG Boolean circuit in $X \in \{0,1\}^N$ of constant depth $D_i^{\mathrm{circ}} := 2(d_i + 1)$ and size at most $2\cdot 2^{T+1}(2^{2T} + 1) + (2^T + 1) \le 2^{3T + 4} = 2^{O(n_i^{c_i})} = 2^{O((\log N)^{c_i})}$.
  - By Håstad's parity lower bound for $\mathrm{AC}^0$ (Håstad 1986), any depth-$D_i^{\mathrm{circ}}$ circuit computing $\mathrm{PARITY}_N$ on $N = 2^{n_i}$ variables requires size $2^{\Omega(N^{1/(D_i^{\mathrm{circ}}-1)})} = 2^{\Omega(2^{n_i / (2d_i + 1)})}$. Choosing $n_i$ sufficiently large so this exceeds $2^{O(n_i^{c_i})}$, there exists $X^* \in \{0,1\}^N$ with $M_i^{A(D)}(0^{n_i}) \neq \mathrm{PARITY}_N(X^*)$. Set $D_{i+1} := D_i \cup \{1w : X^*_w = 1\}$ and $m_{i+1} := T$.

Setting $A := A(\bigcup_{i \ge 0} D_i)$ yields $\mathrm{P}^A = \mathrm{NP}^A$ (hence $\mathrm{P}^A = \mathrm{NP}^A = \mathrm{coNP}^A = \Delta_3^{p,A}$ and $\max\cdot\mathrm{coNP}^A = \min\cdot\mathrm{coNP}^A = \mathrm{FP}^A \subseteq \#\cdot\mathrm{coNP}^A$) while $L_\oplus(A) \in \oplus\mathrm{P}^A \setminus \mathrm{P}^A$, so $\Delta_3^{p,A} = \mathrm{P}^A \subsetneq \oplus\mathrm{P}^A = \oplus\mathrm{P}^{\mathrm{NP}^A}$. $\square$

---

## 5. Theorem 4: Universal Gap Extraction & Strengthenings for All Six Items of `TR97-025` Theorem 6.6

**Lemma 4.1 (Universal Gap Extraction for $\max\cdot\mathcal{K}$ and $\min\cdot\mathcal{K}$).**
*Let $\mathcal{K}$ be a complexity class (containing a nontrivial language) closed under $\le_{ctt}^p$. Then for every function $g \in \mathrm{FP}^{\exists\cdot\mathcal{K}}$:*
1. *There exist $f_0, f_1 \in \max\cdot\mathcal{K}$ such that $f_1(x) - f_0(x) = g(x)$ for all $x \in \Sigma^*$.*
2. *There exist $h_0, h_1 \in \min\cdot\mathcal{K}$ such that $h_1(x) - h_0(x) = g(x)$ for all $x \in \Sigma^*$.*

*Proof.* Let $g \in \mathrm{FP}^{\exists\cdot\mathcal{K}}$ be computed by a deterministic oracle machine $M^B$ where $B \in \exists\cdot\mathcal{K}$ is witnessed by $C \in \mathcal{K}$ and non-decreasing $q \in \mathrm{Pol}$ ($y \in B \iff \exists w \in \{0,1\}^{q(|y|)} : \langle\!\langle y, w \rangle\!\rangle \in C$). If $C = \emptyset$ or $C = \Sigma^*$, then $B \in \{\emptyset, \Sigma^*\} \subseteq \mathrm{P}$, so $g \in \mathrm{FP}$ and taking $f_0 \equiv 0, f_1 = g$ (and $h_0 \equiv 0, h_1 = g$) suffices immediately since $\mathrm{FP} \subseteq \max\cdot\mathcal{K} \cap \min\cdot\mathcal{K}$ (as $\mathcal{K}$ contains a nontrivial language and is closed under $\le_{ctt}^p$, hence $\mathrm{P} \subseteq \mathcal{K}$). Assume therefore that $C$ is nontrivial (fixing $z_{\mathrm{yes}} \in C$ and $z_{\mathrm{no}} \notin C$). Without loss of generality, on input $x$, $M^B(x)$ makes exactly $p = p(|x|)$ queries of length $p(|x|)$ and outputs $g(x) \in \{0, \dots, 2^{m(|x|)} - 1\}$ for polynomials $p, m \in \mathrm{Pol}$. Let $r := q(p(|x|))$.

For any candidate answer vector $a = a_1 \cdots a_p \in \{0,1\}^p$ and witness tuple $w = (w_1, \dots, w_p) \in (\{0,1\}^r)^p$, deterministically simulate $M(x)$ using oracle answers $a_1, \dots, a_p$ to obtain queries $y_1(a), \dots, y_p(a)$ and output $c(a) \in [0, 2^m)$. Call $(a, w)$ *valid for $x$* iff for every $i \in [p]$, ($a_i = 1 \implies \langle\!\langle y_i(a), w_i \rangle\!\rangle \in C$) and ($a_i = 0 \implies w_i = 0^r$).
- Validity is decidable via a $\le_{ctt}^p$-reduction to $C \in \mathcal{K}$ (mapping all-$0$ answer vectors to $z_{\mathrm{yes}}$ and any syntax/residue violation to $z_{\mathrm{no}}$), so the set of valid $(x, a, w)$ lies in $\mathcal{K}$.
- $(0^p, (0^r, \dots, 0^r))$ is always valid for $x$ (nonemptiness).
- Let $a^*$ be the true oracle-answer sequence of $M^B(x)$. Clearly $(a^*, w^*)$ is valid for some $w^*$. Conversely, for any valid $(a, w)$ with $a \neq a^*$, at the first index $j$ where $a_j \neq a^*_j$ we have $y_j(a) = y_j(a^*)$, so $a_j = 1, a^*_j = 0$ is impossible (as $y_j(a^*) \notin B$ has no witness); hence $a_j = 0 < 1 = a^*_j$ and $a <_{\mathrm{lex}} a^*$. Thus $a^*$ is the unique lexicographically largest valid answer vector.

Let $\operatorname{pref}(a, w) := \operatorname{num}(a_1 \cdots a_p w_1 \cdots w_p) \in [0, 2^{p+pr})$ and $P^*(x) := \max\{\operatorname{pref}(a, w) : (a, w) \text{ valid for } x\}$. Every valid $(a, w)$ achieving $P^*(x)$ has $a = a^*$ and therefore $c(a) = c(a^*) = g(x)$.
1. Define $D_0 := \{\langle x, \operatorname{pref}(a, w) \cdot 2^m \rangle : (a, w) \text{ valid}\}$ and $D_1 := \{\langle x, \operatorname{pref}(a, w) \cdot 2^m + c(a) \rangle : (a, w) \text{ valid}\}$. Both belong to $\mathcal{K}$ (unpack $(a, w)$ and the low $m$-bit residue $c$, verify $c = 0$ or $c = c(a)$, and check validity via $\le_{ctt}^p$ to $C$). Since $0 \le c(a) < 2^m$, both $f_0(x) := \max\{z < 2^{p+pr+m} : \langle x, z \rangle \in D_0\} = P^*(x)\cdot 2^m$ and $f_1(x) := \max\{z < 2^{p+pr+m} : \langle x, z \rangle \in D_1\} = P^*(x)\cdot 2^m + g(x)$ attain their maxima at $\operatorname{pref}(a, w) = P^*(x)$, giving $f_1(x) - f_0(x) = g(x)$ with $f_0, f_1 \in \max\cdot\mathcal{K}$.
2. Setting $\operatorname{rpref}(a, w) := (2^{p+pr} - 1) - \operatorname{pref}(a, w)$ and $Q^*(x) := (2^{p+pr} - 1) - P^*(x)$, the analogous sets $E_0, E_1 \in \mathcal{K}$ using $\operatorname{rpref}(a, w)\cdot 2^m$ and $\operatorname{rpref}(a, w)\cdot 2^m + c(a)$ attain their minima at $\operatorname{rpref}(a, w) = Q^*(x)$ (since $(Q^* + 1)\cdot 2^m > Q^*\cdot 2^m + g(x)$), giving $h_0, h_1 \in \min\cdot\mathcal{K}$ with $h_1(x) - h_0(x) = g(x)$. $\square$

**Lemma 4.2 (Self-Contained $\mathrm{GapP}$/$\mathrm{SPP}$ Equivalences and `#·NP` Gap Closure).**
1. *For any oracle $O$, $\mathrm{NP}^O \subseteq \mathrm{SPP}^O \iff \mathrm{P}^{\mathrm{NP}^O} \subseteq \mathrm{SPP}^O \iff \mathrm{FP}^{\mathrm{NP}^O} \subseteq \mathrm{GapP}^O$.*
2. *$\#\cdot\mathrm{NP} - \#\cdot\mathrm{NP} = \#\cdot\mathrm{coNP} - \#\cdot\mathrm{coNP} = \mathrm{GapP}^{\mathrm{NP}}$.*

*Proof.*
1. Clearly $\mathrm{FP}^{\mathrm{NP}^O} \subseteq \mathrm{GapP}^O \implies \mathrm{NP}^O \subseteq \mathrm{SPP}^O$ (via characteristic functions). If $\mathrm{NP}^O \subseteq \mathrm{SPP}^O$, let $L \in \mathrm{P}^{\mathrm{NP}^O}$ be decided by deterministic $M^B(x)$ making $k = p(|x|)$ queries to $B \in \mathrm{NP}^O \subseteq \mathrm{SPP}^O$ with $c_B \in \mathrm{GapP}^O$. For each candidate answer string $a \in \{0,1\}^k$ causing $M$ to accept with queries $y_1(a), \dots, y_k(a)$, form
   $$c_L(x) = \sum_{\substack{a \in \{0,1\}^k \\ M^{(a)}(x) = 1}} \prod_{i=1}^k \Bigl(a_i c_B(y_i(a)) + (1 - a_i)\bigl(1 - c_B(y_i(a))\bigr)\Bigr).$$
   For the unique true answer vector $a^*$, every factor equals $1$; for every $a \neq a^*$, at the first index $j$ with $a_j \neq a^*_j$ we have $y_j(a) = y_j(a^*)$ and the $j$-th factor vanishes. Since $\mathrm{GapP}^O$ is closed under polynomial products and exponential sums, $c_L \in \mathrm{GapP}^O$, so $L \in \mathrm{SPP}^O$. Finally, for any $g \in \mathrm{FP}^{\mathrm{NP}^O}$ with $0 \le g(x) < 2^{m(|x|)}$, each bit predicate $b_i(x) \in \{0,1\}$ lies in $\mathrm{P}^{\mathrm{NP}^O} \subseteq \mathrm{SPP}^O$, so $g(x) = \sum_{i=0}^{m(|x|)-1} 2^i b_i(x) \in \mathrm{GapP}^O$.
2. By `KST89`, $\#\cdot\mathrm{coNP} = \#\cdot\Delta_2^p = \#\mathrm{P}^{\mathrm{NP}}$, so $\#\cdot\mathrm{coNP} - \#\cdot\mathrm{coNP} = \mathrm{GapP}^{\mathrm{NP}}$. Conversely, given $f_1, f_2 \in \#\cdot\mathrm{coNP}$ via $(B_1, p_1), (B_2, p_2)$, set $p := p_1 + p_2$ and $B'_i := \{\langle x, y \rangle : y < 2^{p_i(|x|)} \land \langle x, y \rangle \in B_i\} \in \mathrm{coNP}$, so $f_i(x) = |\{y < 2^{p(|x|)} : \langle x, y \rangle \in B'_i\}|$. Then $g_i(x) := 2^{p(|x|)} - f_i(x) = |\{y < 2^{p(|x|)} : \langle x, y \rangle \notin B'_i\}| \in \#\cdot\mathrm{NP}$ and $f_1(x) - f_2(x) = g_2(x) - g_1(x) \in \#\cdot\mathrm{NP} - \#\cdot\mathrm{NP}$. $\square$

**Theorem 4 (Sharp Structural Consequences for All Six Items of `TR97-025` Theorem 6.6).**
1. $\max\cdot\mathrm{P} \subseteq \#\cdot\mathrm{P} \implies \mathrm{F}\Delta_2^p \subseteq \mathrm{GapP} \iff \Delta_2^p \subseteq \mathrm{SPP} \iff \mathrm{NP} \subseteq \mathrm{SPP}$ (in particular $\Delta_2^p \subseteq \bigcap_{k \ge 2} \mathrm{Mod}_k\mathrm{P} \cap \mathrm{C_=P} \cap \mathrm{coC_=P}$).
2. $\min\cdot\mathrm{P} \subseteq \#\cdot\mathrm{P} \implies (\mathrm{coNP} \subseteq \mathrm{SBP} \subseteq \mathrm{AM}) \land (\Delta_2^p \subseteq \mathrm{SPP})$, hence $\mathrm{PH} = \Sigma_2^p = \Pi_2^p = \mathrm{AM}$ and $\Delta_2^p \subseteq \mathrm{SPP}$.
3. $\min\cdot\mathrm{coNP} \subseteq \#\cdot\mathrm{P} \iff (\mathrm{NP} = \mathrm{UP}) \land (\min\cdot\mathrm{coNP} \subseteq \#\cdot\mathrm{NP}) \implies (\mathrm{NP} = \mathrm{UP}) \land (\mathrm{PH} = \Sigma_2^p = \Pi_2^p = \mathrm{AM} \subseteq \Delta_3^p \subseteq \mathrm{SPP})$.
4. $\min\cdot\mathrm{coNP} \subseteq \#\cdot\mathrm{NP} \implies (\mathrm{PH} = \Sigma_2^p = \Pi_2^p = \mathrm{AM}) \land (\Delta_3^p \subseteq \mathrm{SPP}^{\mathrm{NP}})$ (hence $\mathrm{PH} \subseteq \mathrm{SPP}^{\mathrm{NP}}$).
5. $\max\cdot\mathrm{coNP} \subseteq \#\cdot\mathrm{coNP} \implies \mathrm{F}\Delta_3^p \subseteq \mathrm{GapP}^{\mathrm{NP}} \iff \Delta_3^p \subseteq \mathrm{SPP}^{\mathrm{NP}} \iff \Sigma_2^p \subseteq \mathrm{SPP}^{\mathrm{NP}}$ (correcting the false `=` in `TR97-025`).
6. $\min\cdot\mathrm{coNP} \subseteq \#\cdot\mathrm{coNP} \implies (\Pi_2^p \subseteq \mathrm{AM}^{\mathrm{NP}}) \land (\Delta_3^p \subseteq \mathrm{SPP}^{\mathrm{NP}})$, hence $\mathrm{PH} = \Sigma_3^p = \Pi_3^p = \mathrm{AM}^{\mathrm{NP}}$ and $\Delta_3^p \subseteq \mathrm{SPP}^{\mathrm{NP}}$ (correcting the false `=` in `TR97-025`).

*Proof.*
- **(1):** Apply Lemma 4.1(1) with $\mathcal{K} = \mathrm{P}$ ($\exists\cdot\mathrm{P} = \mathrm{NP}$): every $g \in \mathrm{F}\Delta_2^p$ writes as $f_1 - f_0$ with $f_0, f_1 \in \max\cdot\mathrm{P} \subseteq \#\cdot\mathrm{P}$, so $\mathrm{F}\Delta_2^p \subseteq \mathrm{GapP}$; apply Lemma 4.2(1) ($O = \emptyset$).
- **(2):** Lemma 4.1(2) with $\mathcal{K} = \mathrm{P}$ gives $\mathrm{F}\Delta_2^p \subseteq \mathrm{GapP} \iff \Delta_2^p \subseteq \mathrm{SPP}$. Furthermore, for any $L \in \mathrm{coNP}$, the sentinel function $f \in \min\cdot\mathrm{P}$ from Theorem 1 satisfies $f \in \#\cdot\mathrm{P}$ with $x \in L \implies f(x) = 2^{p(|x|)+6}$ and $x \notin L \implies f(x) < 2^{p(|x|)} < \frac{1}{2}\cdot 2^{p(|x|)+6}$, witnessing $L \in \mathrm{SBP} \subseteq \mathrm{AM}$ (and Theorem 1 gives $\mathrm{PH} = \Sigma_2^p = \Pi_2^p = \mathrm{AM}$).
- **(3):** For the equivalence: ($\Rightarrow$) applying $\mathrm{U}$ (`TR97-025` Cor. 4.4(5) & Prop. 4.2(1)) yields $\mathrm{NP} = \mathrm{U}\cdot\min\cdot\mathrm{coNP} \subseteq \mathrm{U}\cdot\#\cdot\mathrm{P} = \mathrm{UP} \subseteq \mathrm{NP}$, and $\#\cdot\mathrm{P} \subseteq \#\cdot\mathrm{NP}$; ($\Leftarrow$) $\mathrm{NP} = \mathrm{UP}$ implies $\#\cdot\mathrm{P} = \#\cdot\mathrm{NP}$ by `TR97-025` Theorem 6.1(1), so $\min\cdot\mathrm{coNP} \subseteq \#\cdot\mathrm{NP} = \#\cdot\mathrm{P}$. For the consequence: Lemma 4.1(2) with $\mathcal{K} = \mathrm{coNP}$ ($\exists\cdot\mathrm{coNP} = \Sigma_2^p$) gives $\mathrm{F}\Delta_3^p \subseteq \mathrm{GapP}$, hence $\Delta_3^p \subseteq \mathrm{SPP}$, while $\min\cdot\mathrm{P} \subseteq \min\cdot\mathrm{coNP} \subseteq \#\cdot\mathrm{P} \subseteq \#\cdot\mathrm{NP}$ yields $\mathrm{PH} = \Sigma_2^p = \Pi_2^p = \mathrm{AM} \subseteq \Delta_3^p \subseteq \mathrm{SPP}$.
- **(4):** Lemma 4.1(2) with $\mathcal{K} = \mathrm{coNP}$ plus Lemma 4.2(2) gives $\mathrm{F}\Delta_3^p \subseteq \#\cdot\mathrm{NP} - \#\cdot\mathrm{NP} = \mathrm{GapP}^{\mathrm{NP}}$, hence $\Delta_3^p \subseteq \mathrm{SPP}^{\mathrm{NP}}$. Moreover, $\min\cdot\mathrm{P} \subseteq \min\cdot\mathrm{coNP} \subseteq \#\cdot\mathrm{NP}$ yields $\mathrm{PH} = \Sigma_2^p = \Pi_2^p = \mathrm{AM}$ by Theorem 1 (in fact, applying Theorem 1's sentinel construction directly to any $L \in \Pi_2^p$ via $B \in \mathrm{coNP}$ gives $\Pi_2^p \subseteq \mathrm{AM}$ directly), so $\mathrm{PH} = \Sigma_2^p \subseteq \Delta_3^p \subseteq \mathrm{SPP}^{\mathrm{NP}}$.
- **(5):** Lemma 4.1(1) with $\mathcal{K} = \mathrm{coNP}$ plus Lemma 4.2(2) gives $\mathrm{F}\Delta_3^p \subseteq \mathrm{GapP}^{\mathrm{NP}}$; apply Lemma 4.2(1) with $O = \mathrm{SAT}$.
- **(6):** Lemma 4.1(2) with $\mathcal{K} = \mathrm{coNP}$ plus Lemma 4.2(2) gives $\mathrm{F}\Delta_3^p \subseteq \mathrm{GapP}^{\mathrm{NP}} \iff \Delta_3^p \subseteq \mathrm{SPP}^{\mathrm{NP}}$. For any $L \in \Pi_2^p$, write $x \in L \iff \forall y < 2^{p(|x|)}, \langle x, y \rangle \notin B$ with $B \in \mathrm{coNP}$, and form the sentinel function $f \in \min\cdot\mathrm{coNP} \subseteq \#\cdot\mathrm{coNP}$ with $f(x) = 2^{p(|x|)+6}$ for $x \in L$ and $f(x) < 2^{p(|x|)}$ for $x \notin L$. Since $f \in \#\cdot\mathrm{coNP}$, $f(x) = |S_x|$ for a set $S_x \in \mathrm{coNP} \subseteq \mathrm{P}^{\mathrm{SAT}}$. Running the exact affine-hash protocol of Theorem 1 with Arthur using one $\mathrm{SAT}$ query to check $z \in S_x$ places $L \in \mathrm{AM}^{\mathrm{SAT}} = \mathrm{AM}^{\mathrm{NP}}$. Hence $\mathrm{coNP}^{\mathrm{SAT}} = \Pi_2^p \subseteq \mathrm{AM}^{\mathrm{SAT}}$, and Lemma 1.2 relativized to $\mathrm{SAT}$ yields $\mathrm{PH} = \Sigma_3^p = \Pi_3^p = \mathrm{AM}^{\mathrm{NP}}$. $\square$

---

## 6. Computational Verification Summary (`verify.py`)

`verify.py` verifies all finite combinatorial, algebraic, probabilistic, and encoding invariants via strictly exact integer and $\mathbb{F}_2$ arithmetic (`Suite 0` AST purity check: zero floats, zero divisions, zero randomness):
- **Suite 1 (Theorem 1 — Sentinel `min·P`, Affine Pairwise-Independent Hashing & Reverse-Lautemann Amplification):** Exhaustively verifies the sentinel `min·P` gap over all `65,536` predicates on $\{0,\dots,15\}$; exhaustively enumerates all `1,024` affine hash functions in $\mathcal{H}_{4,2}$ and all `4,096` in $\mathcal{H}_{5,2}$, verifying exact pairwise independence across every distinct pair $(z_1, z_2)$ and every target pair $(c_1, c_2)$, exact Chebyshev/Paley–Zygmund completeness ($> 3/4$ and $> 4/5$) and union-bound soundness ($< 1/16$); and verifies exact integer majority-amplification inequalities (`4^(4*r0+20) > 2*(8*r0^2+40*r0+1) * 3^(4*r0+20)` for `r0 = 1..50`) and exact binomial tail bounds for $\mathrm{AM} \subseteq \Pi_2^p$.
- **Suite 2 (Theorem 2 — Master Graph-Equality Equivalence & Theorem 6.4):** Exhaustively verifies counting duality $16 - |B| = |\overline{B}|$ across all `65,536` predicates $B \subseteq \{0,\dots,15\}$, exhaustively verifies singleton representation $\max G_f = \min G_f = f$ and exact graph recovery $G_f = P_{\mathrm{rng}} \cap A'_1 \cap A'_2 = \{f\}$ across ALL `1,408` valid pairs $(A_1, A_2)$ over $\{0,\dots,7\}$ (covering every $f \in \{0,\dots,8\}$ including empty-set boundary cases $f = 0$ and $f = 2^{q_2} = 8$ and spurious $y \ge 2^{q_2}$ elements), and verifies adversarial boundary cases for $N = 16$.
- **Suite 3 (Theorem 3 — Self-Delimiting Quadratic Coding & Relativized `P^A = NP^A != ⊕P^A` Structure):** Verifies bijective parsing and strict length separation $t < \sqrt{|\mathrm{code}(e,x,t)|}$ across `1,350` triples $(e, x, t)$, exact recursion-depth collapse $T^{2^{-d}} < n$ for $c \in \{2,3,4,5,8\}$, unique well-founded oracle fixed point $A(D)$ on all `256` assignments to $8$ diagonal bits, and exact full-width DNF obstruction for $\mathrm{PARITY}_8$.
- **Suite 4 (Theorem 4 — Universal Gap Extraction `f_1 - f_0 = g`, `P^{SPP} = SPP` Telescoping Identity & `#·NP` Gap Closure):** Exhaustively verifies Lemma 4.1 (`f_1 - f_0 = g` and `h_1 - h_0 = g` for BOTH $\max$ and $\min$ encodings) across all adaptive $2$-query machines with multi-bit outputs $g \in \{0,\dots,7\}$ and multiple witnesses per YES query; exhaustively verifies the exact telescoping $\mathrm{P}^{\mathrm{SPP}} = \mathrm{SPP}$ indicator-product identity across all `128` 3-query oracle tables and all `256` leaf assignments; and exhaustively verifies the padded `#·coNP - #·coNP = #·NP - #·NP` reduction across distinct witness lengths.
