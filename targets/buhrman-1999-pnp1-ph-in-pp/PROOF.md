# Affirmative Relativizing Resolution of Buhrman–Fortnow (1999) §6 Open Question 4: $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}^{\mathrm{NP}[2]} \implies \mathrm{PH} \subseteq \mathrm{PP}$

## 1. Exact Primary-Source Statement

From **Harry Buhrman and Lance Fortnow**, *"Two Queries"*, *Journal of Computer and System Sciences* 59(2):182–194 (1999) (author manuscript `queries.pdf`, Section 6 "Open Questions", p. 9):

> **6 Open Questions**
>
> Theorem 5.3 still leaves many questions open. In particular we do not know whether $\mathbf{P}^{\mathbf{NP}[1]} = \mathbf{P}^{\mathbf{NP}[2]}$ implies
>
> 1. $\mathbf{PH} = \mathbf{P}^{\mathbf{NP}[1]}$
> 2. $\Sigma_2^p = \Pi_2^p$
> 3. $\overline{\mathbf{SAT}}$ is the union of an $\mathbf{NP}$ set and a $\mathbf{BPP}/1$ set
> 4. $\mathbf{PH} \subseteq \mathbf{PP}$
>
> even in relativized worlds.

## 2. Main Theorem

**Theorem 1 (Affirmative & Relativizing Answer to BF99 §6 Open Question 4).**
*For every oracle $A \subseteq \{0,1\}^*$ (in particular, in the unrelativized setting $A = \emptyset$),*
$$\mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]} \implies \mathrm{PH}^A \subseteq \mathrm{PP}^A.$$
*The implication holds under both standard relativization conventions for bounded $\mathrm{NP}^A$-query classes:*
- *(Convention I, standard in BF99 §4 / FPS08 / Selvam §4 / Fortnow 2021): the base deterministic polynomial-time machine has oracle access to $A$ in addition to at most $k$ adaptive queries to $\mathrm{NP}^A$, i.e. $\mathrm{P}^{A,\mathrm{NP}^A[1]} = \mathrm{P}^{A,\mathrm{NP}^A[2]}$;*
- *(Convention II, strict): the base deterministic polynomial-time machine makes no direct queries to $A$ and at most $k$ adaptive queries to $\mathrm{NP}^A$, i.e. $\mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]}$.*

*(Moreover, since $\mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]}_{||} \iff \mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]}$ relativizably by Chang–Kadin 1995, the same conclusion holds under the nonadaptive two-queries assumption $\mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]}_{||}$.)*

### Proof Roadmap & Attribution

Our proof is **completely self-contained from first principles** (no unproved external black-box theorems) and unifies ideas from Buhrman–Fortnow (1999, Theorem 5.3(1)–(2)), Fortnow–Pavan–Sengupta (2008), Cai (2007), Selvam (ECCC TR13-144, 2013 / MFCS 2014, Theorems 13 & 19 & 21), and Vereshchagin (1992/1995), with four direct simplifications that remove all non-elementary dependencies:
1. **Length-preserving self-reducible $\mathrm{NP}^A$-complete set $K^A$ (Section 3):** An explicit linear-time uniquely decodable prefix-witness encoding ensures every node in a self-reduction tree has identical length $m$, allowing direct advice pairs $(\phi,\alpha)\in\{0,1\}^{2m}$ without general $A$-oracle circuits.
2. **One-sided $\mathrm{OR}$ killing-set dichotomy for $\mathrm{PH}^A = \mathrm{S}_2^{p,A}$ (Section 5):** Replaces general circuit-majority Chernoff bounds in FPS08 with a 1-line union bound $2^m \cdot 2^{-(m+1)} = 1/2 < 1$ on $(m+1)$-tuples of $(\phi,\alpha)$ pairs.
3. **Direct 5-line collapse $\mathrm{PH}^A \subseteq \mathrm{ZPP}^{\mathrm{NP}^A[1]}_{7/16}$ (Sections 6–7):** Combines a self-contained affine-hashing proof of $\mathrm{S}_2^{p,A} \subseteq \mathrm{ZPP}^{\mathrm{NP}^A}$ (with exact rational Markov bounds, no transcendental Chernoff constants) with $\mathrm{P}^{\mathrm{NP}^A} = \mathrm{P}^{\mathrm{NP}^A[1]}$ and a single random bit $c\in\{0,1\}$, completely bypassing Chang–Purini (2008).
4. **Elementary GapP realization of $\overline{L_1} \cap L_2 \in \mathrm{PP}^A$ (Sections 8–9):** Selvam's decomposition $L = \overline{L_1} \cap L_2$ ($L_1 \in \mathrm{NP}^A$, $L_2 \in \mathrm{AM}^A$) yields **one-sided-error** $\mathrm{MA}_1^A$ for $L_2$ directly via $L_2 = L \cup L_1 \in \Sigma_2^{p,A}$ (no $\mathrm{AM} \subseteq \Pi_2^p$ citation needed). An explicit 4-quarter coin-flipping $\mathrm{PP}^A$ machine realizes the exact zero-free integer gap $G(x) = 2a(x) - 3\cdot 2^{R-1} - 2^{w+R+1}s(x)$, completely bypassing Beigel–Reingold–Spielman (1995).

**Verification note:** This is a written proof verified by internal audit and exact-arithmetic finite-model scripts (`verify.py`), not peer review.

---

## 3. Preliminaries: Relativized Classes and Length-Preserving Self-Reducible $K^A$

Fix an arbitrary oracle $A \subseteq \{0,1\}^*$. All complexity classes ($\mathrm{P}^A, \mathrm{NP}^A, \mathrm{coNP}^A, \Sigma_k^{p,A}, \Pi_k^{p,A}, \mathrm{PH}^A, \mathrm{S}_2^{p,A}, \mathrm{ZPP}^{\mathrm{NP}^A}, \mathrm{AM}^A, \mathrm{MA}^A, \mathrm{PP}^A$) are defined with standard oracle access to $A$. Specifically, $L \in \mathrm{PP}^A$ if there exists a polynomial-time probabilistic oracle Turing machine $P^A$ (with equiprobable binary coin flips) such that for all $x \in \{0,1\}^*$, $x \in L \implies \Pr[P^A(x) = 1] > 1/2$ and $x \notin L \implies \Pr[P^A(x) = 1] < 1/2$ (note that strict separation from $1/2$ satisfies both the $> 1/2$ and $\ge 1/2$ conventions for $\mathrm{PP}^A$).

### Lemma 3.1 (Length-Preserving Self-Reducible $\mathrm{NP}^A$-Complete Language $K^A$)
*There exists an $\mathrm{NP}^A$-complete language $K^A \subseteq \{0,1\}^*$ (under $\le_m^p$ reductions making no oracle queries) equipped with a deterministic linear-time parsing predicate, length-preserving self-reduction children $\phi \mapsto (\phi_0, \phi_1)$ with $|\phi_0| = |\phi_1| = |\phi|$, and polynomial-time padding to any sufficiently large target length $m$.*

**Proof.** Fix a standard universal enumeration $\{N_e^A\}_{e \in \{0,1\}^*}$ of nondeterministic oracle Turing machines, where $N_e^A(w; u)$ denotes the deterministic simulation of $N_e^A$ on input $w$ for at most $|u|$ steps using the $i$-th bit of $u \in \{0,1\}^*$ as the $i$-th binary nondeterministic choice (if $N_e^A$ halts in fewer than $|u|$ steps, its accept/reject output is preserved; if it has not halted after $|u|$ steps, it rejects). For $e, w \in \{0,1\}^*$, integer $t \ge 0$, prefix $u \in \{0,1\}^{\le t}$, and padding $p \ge 0$, define the binary encoding
$$\mathrm{enc}(e, w, t, u, p) := 0^{|e|} 1 e \;\|\; 0^{|w|} 1 w \;\|\; 1^t 0 \;\|\; u \;\|\; 0 \;\|\; 1^{t - |u| + p}.$$
1. **Exact length independence of $|u|$:**
   $$|\mathrm{enc}(e, w, t, u, p)| = (2|e|+1) + (2|w|+1) + (t+1) + |u| + 1 + (t - |u| + p) = 2|e| + 2|w| + 2t + 4 + p.$$
2. **Linear-time unique decodability:** Given any string $s \in \{0,1\}^*$, read leading $0$s until the first $1$ to obtain $|e|$ and the next $|e|$ bits for $e$; repeat to obtain $w$; count consecutive $1$s followed by $0$ to obtain $t$; locate the **last** $0$ in $s$ (valid because the suffix $1^{t-|u|+p}$ contains only $1$s). The substring between the $0$ after $1^t$ and the last $0$ is $u$, and the trailing count $c$ of $1$s satisfies $c = t - |u| + p$. The string $s$ is *well-formed* iff all delimiters exist, $|u| \le t$, and $c \ge t - |u|$ (yielding $p = c - (t - |u|) \ge 0$).
3. **Language definition:** Put $s \in K^A$ iff $s = \mathrm{enc}(e, w, t, u, p)$ is well-formed and there exists $v \in \{0,1\}^{t-|u|}$ such that $N_e^A(w; uv)$ accepts. Every malformed string is outside $K^A$. Clearly $K^A \in \mathrm{NP}^A$ (guess $v \in \{0,1\}^{t-|u|}$ of length $< |s|/2$ and simulate $N_e^A(w; uv)$ in $\mathrm{P}^A$), and any $L \in \mathrm{NP}^A$ decided by $N_e^A$ in time $t(|w|)$ reduces to $K^A$ via $w \mapsto \mathrm{enc}(e, w, t(|w|), \varepsilon, p)$ with any desired padding $p \ge 0$ (making zero oracle queries).
4. **Self-reduction tree:** A string $s \in \{0,1\}^m$ is a *leaf* if either $s$ is malformed (*false leaf*) or $s = \mathrm{enc}(e, w, t, u, p)$ has $|u| = t$ (*true leaf* iff $N_e^A(w; u)$ accepts, *false leaf* otherwise, decidable in $\mathrm{P}^A$). If $s = \mathrm{enc}(e, w, t, u, p)$ has $|u| < t$, it is an *internal node* with children
   $$s_0 := \mathrm{enc}(e, w, t, u0, p), \qquad s_1 := \mathrm{enc}(e, w, t, u1, p).$$
   Both children are well-formed (since $t - (|u|+1) + p \ge p \ge 0$), have **identical length** $|s_0| = |s_1| = |s| = m$, satisfy $s \in K^A \iff (s_0 \in K^A \lor s_1 \in K^A)$, and the tree has depth $t - |u| < m/2$. $\square$

We also fix canonical length-$m$ trivial instances $\phi_{\mathrm{true}, m} \in K^A_m$ and $\phi_{\mathrm{false}, m} \notin K^A_m$ for all $m \ge 10$ (using trivial machines $e_{\mathrm{true}}, e_{\mathrm{false}}$ that immediately accept/reject in $t=0$ steps, padded to length $m$; for $m < 10$ we may trivially hardcode finite tables or assume without loss of generality that padded lengths satisfy $m \ge 16$).

### Lemma 3.2 (Single-Query Normal Form Under Both Relativization Conventions)
*Let $F^A := (K^A \times \{+\}) \cup (\overline{K^A} \times \{-\})$.*
1. *Under Convention I, every $L \in \mathrm{P}^{A, \mathrm{NP}^A[1]}$ reduces to $F^A$ via a deterministic polynomial-time $A$-oracle function $f^A \in \mathrm{FP}^A$: $x \in L \iff f^A(x) \in F^A$.*
2. *Under Convention II, every $L \in \mathrm{P}^{\mathrm{NP}^A[1]}$ reduces to $F^A$ via a deterministic polynomial-time function $f \in \mathrm{FP}$ (making no direct queries to $A$): $x \in L \iff f(x) \in F^A$.*

**Proof.** Let $M$ decide $L$ making at most one query to $K^A$ (and in Convention I, polynomially many direct queries to $A$, possibly both before and after the $K^A$-query). On input $x$, simulate $M$ deterministically (using $A$ in Convention I) until it either halts with output $o \in \{0,1\}$ (in which case output $(\phi_{\mathrm{true},16}, +)$ if $o=1$ and $(\phi_{\mathrm{true},16}, -)$ if $o=0$) or issues its single query $q$ to $K^A$. In the latter case, continue simulating $M$ deterministically under both hypothetical oracle answers $0$ and $1$ to obtain bits $o_0, o_1 \in \{0,1\}$. Output:
- $(\phi_{\mathrm{true},16}, -)$ if $(o_0, o_1) = (0,0)$;
- $(\phi_{\mathrm{true},16}, +)$ if $(o_0, o_1) = (1,1)$;
- $(q, +)$ if $(o_0, o_1) = (0,1)$;
- $(q, -)$ if $(o_0, o_1) = (1,0)$.

In all four cases, $x \in L \iff f(x) \in F^A$, and $f$ runs in $\mathrm{FP}^A$ (Convention I) or $\mathrm{FP}$ (Convention II). $\square$

---

## 4. Relativized Buhrman–Fortnow (1999) Theorem 5.3(1) and 5.3(2)

Assume $\mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]}$ (under either Convention I or Convention II). Define the two equal-length languages:
$$D^A := \{(\phi,\psi) : |\phi|=|\psi| \land [(\phi \in K^A \land \psi \notin K^A) \lor (\phi \notin K^A \land \psi \in K^A)]\},$$
$$E^A := \{(\phi,\psi) : |\phi|=|\psi| \land \phi \notin K^A \land \psi \in K^A\}.$$
Both $D^A$ and $E^A$ belong to $\mathrm{P}^{\mathrm{NP}^A[2]}$ without making any direct queries to $A$, hence under either convention they belong to $\mathrm{P}^{\mathrm{NP}^A[1]}$. By Lemma 3.2, there exist polynomial-time computable functions $g^A, h^A \in \mathrm{FP}^A$ (in fact in $\mathrm{FP}$ under Convention II) reducing $D^A \le_m^p F^A$ and $E^A \le_m^p F^A$ respectively. Let $p_{gh}(m)$ be a polynomial bounding $|\tau|$ whenever $g^A(\phi,\psi) = (\tau,s)$ or $h^A(\phi,\psi) = (\tau,s)$ for $|\phi|=|\psi|=m$, and write $\mathrm{sign}(\tau, s) := s \in \{+, -\}$.

### Definition 4.1 (`Easy-I`..`Easy-IV` and `Hard-I`..`Hard-IV` at Fixed Length $m$)
For any integer $m \ge 1$ and $\phi \in \{0,1\}^m$:
1. $\phi \in \mathrm{Easy\text{-}I}_m^A \iff \exists \psi \in \{0,1\}^m\; \exists \tau\; [h^A(\phi,\psi) = (\tau, +) \land \tau \in K^A]$.
2. $\phi \in \mathrm{Easy\text{-}II}_m^A \iff \phi \in \mathrm{Easy\text{-}I}_m^A$, or $\phi$ is a false leaf of $K^A$'s self-reduction tree, or $\phi$ is an internal node whose two length-$m$ children $\phi_0, \phi_1$ both lie in $\mathrm{Easy\text{-}I}_m^A$.
3. $\phi \in \mathrm{Easy\text{-}III}_m^A \iff \phi \in \mathrm{Easy\text{-}II}_m^A$, or $\exists \psi \in \mathrm{Easy\text{-}II}_m^A\; \exists \tau\; [h^A(\psi,\phi) = (\tau, -) \land \tau \in K^A]$.
4. $\phi \in \mathrm{Easy\text{-}IV}_m^A \iff \phi \in \mathrm{Easy\text{-}III}_m^A$, or $\exists \psi \in K^A_m\; \exists \tau\; [g^A(\phi,\psi) = (\tau, +) \land \tau \in K^A]$, or $\exists \psi \in \mathrm{Easy\text{-}III}_m^A\; \exists \tau\; [g^A(\phi,\psi) = (\tau, -) \land \tau \in K^A]$.
5. For each $r \in \{\mathrm{I, II, III, IV}\}$, $\mathrm{Hard\text{-}}r_m^A := \overline{K^A}_m \setminus \mathrm{Easy\text{-}}r_m^A$.

### Lemma 4.2 (Unconditional Soundness and Properties of `Easy`/`Hard`)
*For every $m \ge 1$:*
1. *$\mathrm{Easy\text{-}I}_m^A \subseteq \mathrm{Easy\text{-}II}_m^A \subseteq \mathrm{Easy\text{-}III}_m^A \subseteq \mathrm{Easy\text{-}IV}_m^A \subseteq \overline{K^A}_m$, and every $\mathrm{Easy\text{-}}r^A$ lies in $\mathrm{NP}^A$ with a uniform $\mathrm{P}^A$ verifier $\mathrm{VerifyEasy4}^A(\phi, z)$ (witness length $|z| = p_4(m) = O(m + p_{gh}(m))$) accepting $\phi \in \{0,1\}^m$ for some $z$ iff $\phi \in \mathrm{Easy\text{-}IV}_m^A$.*
2. *$\mathrm{Hard\text{-}IV}_m^A \subseteq \mathrm{Hard\text{-}III}_m^A \subseteq \mathrm{Hard\text{-}II}_m^A \subseteq \mathrm{Hard\text{-}I}_m^A \subseteq \overline{K^A}_m$, and for each $r$, $\{K^A_m, \mathrm{Easy\text{-}}r_m^A, \mathrm{Hard\text{-}}r_m^A\}$ partitions $\{0,1\}^m$.*
3. *For every $\phi \in \mathrm{Hard\text{-}I}_m^A$ and every $\psi \in \{0,1\}^m$:*
   $$\psi \in K^A_m \iff h^A(\phi, \psi) = (\tau, -) \text{ with } \tau \notin K^A.$$
   *Equivalently, $\psi \notin K^A_m \iff [h^A(\phi,\psi) = (\tau, +)] \lor [h^A(\phi,\psi) = (\tau, -) \land \tau \in K^A]$.*

**Proof.**
(1) Each inclusion $\mathrm{Easy\text{-}I}_m^A \subseteq \dots \subseteq \mathrm{Easy\text{-}IV}_m^A$ is immediate from Definition 4.1. For soundness into $\overline{K^A}_m$:
- If $\phi \in \mathrm{Easy\text{-}I}_m^A$, then $h^A(\phi,\psi) = (\tau, +) \in F^A$, so $(\phi,\psi) \in E^A$, forcing $\phi \notin K^A_m$.
- If $\phi \in \mathrm{Easy\text{-}II}_m^A$, then $\phi$ is either in $\mathrm{Easy\text{-}I}_m^A$, a false leaf ($\notin K^A_m$), or an internal node with both children in $\mathrm{Easy\text{-}I}_m^A \subseteq \overline{K^A}_m$, so $\phi \notin K^A_m$.
- If $\phi \in \mathrm{Easy\text{-}III}_m^A \setminus \mathrm{Easy\text{-}II}_m^A$, there is $\psi \in \mathrm{Easy\text{-}II}_m^A \subseteq \overline{K^A}_m$ with $h^A(\psi,\phi) = (\tau, -) \notin F^A$ (as $\tau \in K^A$), so $(\psi,\phi) \notin E^A$; since $\psi \notin K^A_m$, we must have $\phi \notin K^A_m$.
- If $\phi \in \mathrm{Easy\text{-}IV}_m^A \setminus \mathrm{Easy\text{-}III}_m^A$, then either (i) $\psi \in K^A_m$ and $g^A(\phi,\psi) = (\tau, +) \in F^A$, so $(\phi,\psi) \in D^A$ and $\psi \in K^A_m \implies \phi \notin K^A_m$; or (ii) $\psi \in \mathrm{Easy\text{-}III}_m^A \subseteq \overline{K^A}_m$ and $g^A(\phi,\psi) = (\tau, -) \notin F^A$, so $(\phi,\psi) \notin D^A$ and $\psi \notin K^A_m \implies \phi \notin K^A_m$.

Because the four levels have fixed constant nesting depth, any $\mathrm{Easy\text{-}IV}_m^A$ certificate consists of at most a constant number of $m$-bit strings and $K^A$-witnesses of length $< p_{gh}(m)/2$, verifiable in $\mathrm{P}^A$ by $\mathrm{VerifyEasy4}^A(\phi, z)$ (padding witnesses to fixed length $p_4(m)$).

(2) Immediate from (1).

(3) Since $\phi \in \mathrm{Hard\text{-}I}_m^A \subseteq \overline{K^A}_m$, we have $(\phi,\psi) \in E^A \iff \psi \in K^A_m$. If $\psi \in K^A_m$, then $h^A(\phi,\psi) \in F^A$; it cannot have the form $(\tau, +)$ with $\tau \in K^A$, else $\phi \in \mathrm{Easy\text{-}I}_m^A$, contradiction; hence $h^A(\phi,\psi) = (\tau, -)$ with $\tau \notin K^A$. Conversely, if $h^A(\phi,\psi) = (\tau, -)$ with $\tau \notin K^A$, then $h^A(\phi,\psi) \in F^A$, so $(\phi,\psi) \in E^A$, hence $\psi \in K^A_m$. $\square$

### Theorem 4.3 (Local Dichotomy at Every Length $m$ — Relativized BF99 Theorem 5.3(1))
*For every $m \ge 1$, at least one of the following holds:*
- ***(Case 1a)*** *$\overline{K^A}_m = \mathrm{Easy\text{-}IV}_m^A$ (so every $\psi \in \overline{K^A}_m$ has a witness $z \in \{0,1\}^{p_4(m)}$ with $\mathrm{VerifyEasy4}^A(\psi, z) = 1$).*
- ***(Case 1b)*** *There exists a pair $c^* = (\phi^*, \alpha^*) \in \{0,1\}^m \times \{0,1\}^m$ such that for every $\psi \in \{0,1\}^m$,*
  $$\psi \in K^A_m \iff P_{c^*}^A(\psi) := \mathbf{1}\bigl[\mathrm{sign}(g^A(\phi^*, \psi)) = - \;\land\; \mathrm{sign}(h^A(\alpha^*, \psi)) = -\bigr] = 1.$$

**Proof.** If $\mathrm{Hard\text{-}IV}_m^A = \emptyset$, then by Lemma 4.2(2), $\overline{K^A}_m = \mathrm{Easy\text{-}IV}_m^A$ (Case 1a). Otherwise, choose $\phi^* \in \mathrm{Hard\text{-}IV}_m^A$. By Lemma 4.2(2), $\phi^* \in \mathrm{Hard\text{-}I}_m^A$. Consider the length-$m$ self-reduction tree rooted at $\phi^*$ (Lemma 3.1): since $\phi^* \notin K^A_m$, every node in this finite tree lies in $\overline{K^A}_m$. Walk downward from $\phi^*$ as long as the current $\mathrm{Hard\text{-}I}_m^A$ node is internal and has a $\mathrm{Hard\text{-}I}_m^A$ child; this terminates at a node $\alpha^* \in \mathrm{Hard\text{-}I}_m^A$ that is either a false leaf or an internal node whose two length-$m$ children are in $\overline{K^A}_m \setminus \mathrm{Hard\text{-}I}_m^A = \mathrm{Easy\text{-}I}_m^A$. Thus $\alpha^* \in \mathrm{Hard\text{-}I}_m^A \cap \mathrm{Easy\text{-}II}_m^A$.

Now verify $P_{(\phi^*,\alpha^*)}^A(\psi) = \mathbf{1}[\psi \in K^A_m]$ for every $\psi \in \{0,1\}^m$:
1. If $\psi \in K^A_m$: then $(\phi^*,\psi) \in D^A$, so $g^A(\phi^*,\psi) \in F^A$. If $g^A(\phi^*,\psi) = (\tau, +)$, then $\tau \in K^A$, putting $\phi^* \in \mathrm{Easy\text{-}IV}_m^A$, contradiction; hence $\mathrm{sign}(g^A(\phi^*,\psi)) = -$. Similarly $(\alpha^*,\psi) \in E^A$, so by Lemma 4.2(3), $\mathrm{sign}(h^A(\alpha^*,\psi)) = -$. Thus $P_{(\phi^*,\alpha^*)}^A(\psi) = 1$.
2. If $\psi \notin K^A_m$: by Lemma 4.2(2), either $\psi \in \mathrm{Easy\text{-}III}_m^A$ or $\psi \in \mathrm{Hard\text{-}III}_m^A$.
   - If $\psi \in \mathrm{Easy\text{-}III}_m^A$: then $(\phi^*,\psi) \notin D^A$, so $g^A(\phi^*,\psi) \notin F^A$. If $g^A(\phi^*,\psi) = (\tau, -)$, then $\tau \in K^A$, putting $\phi^* \in \mathrm{Easy\text{-}IV}_m^A$, contradiction; hence $\mathrm{sign}(g^A(\phi^*,\psi)) = +$, giving $P_{(\phi^*,\alpha^*)}^A(\psi) = 0$.
   - If $\psi \in \mathrm{Hard\text{-}III}_m^A$: then $(\alpha^*,\psi) \notin E^A$, so $h^A(\alpha^*,\psi) \notin F^A$. If $h^A(\alpha^*,\psi) = (\tau, -)$, then $\tau \in K^A$; since $\alpha^* \in \mathrm{Easy\text{-}II}_m^A$, this puts $\psi \in \mathrm{Easy\text{-}III}_m^A$, contradiction; hence $\mathrm{sign}(h^A(\alpha^*,\psi)) = +$, giving $P_{(\phi^*,\alpha^*)}^A(\psi) = 0$. $\square$

### Theorem 4.4 (Query Collapse $\mathrm{P}^{A,\mathrm{NP}^A} = \mathrm{P}^{A,\mathrm{NP}^A[1]}$ — Relativized BF99 Theorem 5.3(2))
*Under either Convention I or Convention II, $\mathrm{P}^{A,\mathrm{NP}^A} = \mathrm{P}^{\mathrm{NP}^A} \subseteq \mathrm{P}^{A,\mathrm{NP}^A[1]}$ (and under Convention II, $\mathrm{P}^{A,\mathrm{NP}^A} = \mathrm{P}^{\mathrm{NP}^A[1]}$).*

**Proof.** First observe that $\mathrm{P}^{A,\mathrm{NP}^A} = \mathrm{P}^{K^A}$ (any direct query "$z \in A$" is replaced by a query to $K^A$ encoding the machine that checks $z \in A$). We prove $\mathrm{P}^{K^A} \subseteq \mathrm{P}^{K^A}_{tt} \subseteq \mathrm{P}^{K^A[2]}$ (where in $\mathrm{P}^{K^A}_{tt}$ the base machine computes its parallel query list without direct $A$-queries; hence under Convention I we get $\mathrm{P}^{K^A[2]} \subseteq \mathrm{P}^{A,K^A[2]} = \mathrm{P}^{A,K^A[1]}$, and under Convention II we get $\mathrm{P}^{K^A[2]} = \mathrm{P}^{K^A[1]}$).

**Part 1 ($\mathrm{P}^{K^A}_{tt} \subseteq \mathrm{P}^{K^A[2]}$).** Let $M^{K^A}_{tt}$ be a polynomial-time nonadaptive oracle machine making at most $k = n^c$ queries $q_1,\dots,q_k$ to $K^A$ on input $x$ of length $n$. Replace every malformed $q_j$ by $\phi_{\mathrm{false},m}$ and pad every well-formed $q_j$ (via Lemma 3.1) to a common length $m = m(n) \ge 16$, forming $\tilde{Q} = \{\tilde{q}_1,\dots,\tilde{q}_k\} \subseteq \{0,1\}^m$ with $\tilde{q}_j \in K^A_m \iff q_j \in K^A$. Simulate $M(x)$ using two adaptive queries to $\mathrm{NP}^A$:
- *Query 1:* Does every $\tilde{q} \in \tilde{Q}$ lie in $K^A_m \cup \mathrm{Easy\text{-}I}_m^A$? (Single $\mathrm{NP}^A$ query: guess for each $\tilde{q} \in \tilde{Q}$ either a $K^A_m$-witness or an $\mathrm{Easy\text{-}I}_m^A$-witness.)
- *Query 2 (if Query 1 = YES):* Does there exist a valid $K^A_m$- or $\mathrm{Easy\text{-}I}_m^A$-witness for each $\tilde{q} \in \tilde{Q}$ such that $M(x)$ accepts when $K^A_m$-witnessed queries are answered YES and $\mathrm{Easy\text{-}I}_m^A$-witnessed queries are answered NO? Since $K^A_m \cap \mathrm{Easy\text{-}I}_m^A = \emptyset$, the unique valid assignment matches the true oracle answers.
- *Query 2 (if Query 1 = NO):* Then $\tilde{Q} \cap \mathrm{Hard\text{-}I}_m^A \neq \emptyset$. Ask the $\mathrm{NP}^A$ query: do there exist disjoint subsets $S, E \subseteq \tilde{Q}$ such that (i) every $\tilde{q} \in S$ has a $K^A_m$-witness, (ii) every $\tilde{q} \in E$ has an $\mathrm{Easy\text{-}I}_m^A$-witness, (iii) for every ordered pair $(\phi,\psi) \in (\tilde{Q} \setminus (S \cup E))^2$, either $h^A(\phi,\psi) = (\tau,+)$ or ($h^A(\phi,\psi) = (\tau,-)$ with a $K^A$-witness for $\tau$), and (iv) $M(x)$ accepts using YES on $S$ and NO on $\tilde{Q} \setminus S$?
  *Correctness:* Taking $S = \tilde{Q} \cap K^A_m$ and $E = \tilde{Q} \cap \mathrm{Easy\text{-}I}_m^A$ leaves $\tilde{Q} \setminus (S \cup E) = \tilde{Q} \cap \mathrm{Hard\text{-}I}_m^A$, which passes (iii) by Lemma 4.2(3). Conversely, for any passing $(S, E)$, we have $S \subseteq \tilde{Q} \cap K^A_m$ and $E \subseteq \tilde{Q} \cap \mathrm{Easy\text{-}I}_m^A$; picking any $\phi^* \in \tilde{Q} \cap \mathrm{Hard\text{-}I}_m^A$, necessarily $\phi^* \in \tilde{Q} \setminus (S \cup E)$, so for every $\psi \in \tilde{Q} \setminus (S \cup E)$ condition (iii) on $(\phi^*,\psi)$ forces $\psi \notin K^A_m$ by Lemma 4.2(3). Hence $S = \tilde{Q} \cap K^A_m$ identically.

**Part 2 ($\mathrm{P}^{K^A} \subseteq \mathrm{P}^{K^A}_{tt}$).** Let $M^{K^A}(x)$ run in time $k = n^c$. Without loss of generality, pad $M$ so that on every input $x$ of length $n$ and every oracle answer sequence, $M$ makes exactly $k$ queries $q_1,\dots,q_k$ to $K^A$, each padded to a common length $m = m(n) \ge 16$ (replacing malformed queries by $\phi_{\mathrm{false},m}$ and appending dummy $\phi_{\mathrm{true},m}$ queries after halting). For $1 \le i \le k$, let $\phi_i \in K^A$ encode the $\mathrm{NP}^A$ statement:
> *There exist answer bits $a_1,\dots,a_i \in \{0,1\}$ producing queries $q_1,\dots,q_i$ of $M(x)$ such that for every $1 \le j \le i$, either ($a_j=1$ and $q_j \in K^A_m$) or ($a_j=0$ and $q_j \in \mathrm{Easy\text{-}I}_m^A$).*

For $0 \le i \le k$, let $\psi_i \in K^A$ encode the $\mathrm{NP}^A$ statement:
> *There exists an accepting run of $M(x)$ with answers $a_1,\dots,a_k$ and queries $q_1,\dots,q_k$ such that: (1) for $1 \le j \le i$, either ($a_j=1$ and $q_j \in K^A_m$) or ($a_j=0$ and $q_j \in \mathrm{Easy\text{-}I}_m^A$); and (2) if $i < k$, then $a_{i+1} = 0$, and for every $i+1 \le j \le k$, either ($a_j=1$ and $q_j \in K^A_m$) or ($a_j=0$ and [$h^A(q_{i+1}, q_j) = (\tau,+)$ or ($h^A(q_{i+1}, q_j) = (\tau,-)$ with $\tau \in K^A$)]).*

A $\mathrm{P}^{K^A}_{tt}$ machine queries $\phi_1,\dots,\phi_k, \psi_0,\dots,\psi_k$ in parallel (making no direct $A$-queries), sets $i^* \in \{0,\dots,k\}$ to the largest index with $\phi_{i^*} \in K^A$ (with $\phi_0$ true by convention), and accepts iff $\psi_{i^*} \in K^A$.

*Correctness:* Because $K^A_m$ and $\mathrm{Easy\text{-}I}_m^A$ are disjoint and sound, any witness for $\phi_i$ (or condition (1) of $\psi_i$) forces $a_1,\dots,a_i$ and $q_1,\dots,q_{i+1}$ to match the unique true computation prefix of $M^{K^A}(x)$. If $i^* = k$, all $k$ true queries lie in $K^A_m \cup \mathrm{Easy\text{-}I}_m^A$, so $\psi_k \in K^A \iff M^{K^A}(x)$ accepts. If $i^* < k$, maximality of $i^*$ implies $q_{i^*+1}^* \notin K^A_m \cup \mathrm{Easy\text{-}I}_m^A$, so $q_{i^*+1}^* \in \mathrm{Hard\text{-}I}_m^A$. In any witness for $\psi_{i^*}$, condition (1) fixes $q_{i^*+1} = q_{i^*+1}^* \in \mathrm{Hard\text{-}I}_m^A$ with true answer $a_{i^*+1} = 0$; by induction on $j = i^*+1,\dots,k$, condition (2) forces $a_j = \mathbf{1}[q_j \in K^A_m]$ by Lemma 4.2(3) (including at $j = i^*+1$, since $(q_{i^*+1}^*, q_{i^*+1}^*) \notin E^A$). Conversely, the true accepting run satisfies (1) and (2) by Lemma 4.2(3). Thus $\psi_{i^*} \in K^A \iff M^{K^A}(x)$ accepts. $\square$

---

## 5. Self-Contained Collapse $\mathrm{PH}^A = \mathrm{S}_2^{p,A}$ via One-Sided $\mathrm{OR}$ Killing Sets

For each length $m \ge 1$, let $\mathcal{C}_m := \{0,1\}^m \times \{0,1\}^m$ ($|\mathcal{C}_m| = 2^{2m}$). For any $c = (\phi,\alpha) \in \mathcal{C}_m$, define the **self-reduction verifier** $V^A(\psi, c)$ on $\psi \in \{0,1\}^m$:
- If $\psi$ is malformed, return $0$. Otherwise parse $\psi = \mathrm{enc}(e, w, t, u, p)$ and set $u^{(0)} := u$.
- For $j = 0, 1, \dots, t - |u| - 1$: compute $b_j := P_c^A(\mathrm{enc}(e, w, t, u^{(j)}0, p)) \in \{0,1\}$ (note this child has length $m$), and set $u^{(j+1)} := u^{(j)}0$ if $b_j = 1$, else $u^{(j)}1$.
- At the leaf $u_{\mathrm{leaf}} := u^{(t - |u|)}$ of length $t$, simulate $N_e^A(w; u_{\mathrm{leaf}})$ and return $1$ iff it accepts.

Clearly $V^A(\psi, c)$ runs in deterministic polynomial time with oracle $A$ ($\mathrm{P}^A$), and satisfies:
- **(One-sided soundness)** For *every* $c \in \mathcal{C}_m$ and *every* $\psi \in \{0,1\}^m$, $V^A(\psi, c) = 1 \implies \psi \in K^A_m$.
- **(Completeness under Case 1b)** If $c^* \in \mathcal{C}_m$ satisfies $P_{c^*}^A(\psi') = \mathbf{1}[\psi' \in K^A_m]$ for all $\psi' \in \{0,1\}^m$, then by induction down the length-$m$ self-reduction tree, $V^A(\psi, c^*) = \mathbf{1}[\psi \in K^A_m]$ for all $\psi \in \{0,1\}^m$.

For any $(m+1)$-tuple $M = (c_1,\dots,c_{m+1}) \in (\mathcal{C}_m)^{m+1}$, define the **one-sided $\mathrm{OR}$ verifier**
$$W^A(\psi, M) := \bigvee_{j=1}^{m+1} V^A(\psi, c_j).$$
Note that $W^A$ retains exact one-sided soundness ($W^A(\psi, M) = 1 \implies \psi \in K^A_m$) and runs in $\mathrm{P}^A$.

### Lemma 5.1 (One-Sided $\mathrm{OR}$ Killing-Set Dichotomy)
*For every $m \ge 1$, at least one of the following holds:*
1. *There exists $M \in (\mathcal{C}_m)^{m+1}$ such that $W^A(\psi, M) = 1$ for all $\psi \in K^A_m$ (hence $W^A(\psi, M) = \mathbf{1}[\psi \in K^A_m]$ for all $\psi \in \{0,1\}^m$).*
2. *There exists a set $S \subseteq K^A_m$ of size $|S| \le 2m + 1$ such that for every $c \in \mathcal{C}_m$, there is some $\psi \in S$ with $V^A(\psi, c) = 0$. (In this case, Case 1b of Theorem 4.3 cannot hold at length $m$, so Case 1a holds: $\overline{K^A}_m = \mathrm{Easy\text{-}IV}_m^A$.)*

**Proof.** Suppose (1) fails; in particular, $K^A_m \neq \emptyset$ (otherwise any $M$ satisfies (1) vacuously). Construct $S_0 \subseteq S_1 \subseteq \dots \subseteq K^A_m$ and $T_0 \supseteq T_1 \supseteq \dots$ starting with $S_0 := \emptyset$, $T_0 := \mathcal{C}_m$ ($|T_0| = 2^{2m}$).

While $T_i \neq \emptyset$, we claim there exists $\psi_i \in K^A_m$ such that $\Pr_{c \sim T_i}[V^A(\psi_i, c) = 0] \ge 1/2$. Suppose for contradiction that $\Pr_{c \sim T_i}[V^A(\psi, c) = 0] < 1/2$ for every $\psi \in K^A_m$. Sampling $c_1,\dots,c_{m+1}$ independently and uniformly from $T_i$ and setting $M = (c_1,\dots,c_{m+1})$, each $\psi \in K^A_m$ satisfies $\Pr[W^A(\psi, M) = 0] = (\Pr_{c \sim T_i}[V^A(\psi, c) = 0])^{m+1} < 2^{-(m+1)}$. By a union bound over $|K^A_m| \le 2^m$ strings,
$$\Pr\bigl[\exists \psi \in K^A_m : W^A(\psi, M) = 0\bigr] < 2^m \cdot 2^{-(m+1)} = \frac{1}{2} < 1,$$
so some $M \in (\mathcal{C}_m)^{m+1}$ satisfies $W^A(\psi, M) = 1$ for all $\psi \in K^A_m$, contradicting that (1) fails.

Pick such $\psi_i \in K^A_m$, set $S_{i+1} := S_i \cup \{\psi_i\}$, and set $T_{i+1} := \{c \in T_i : V^A(\psi_i, c) = 1\}$. Then $|T_{i+1}| \le \frac{1}{2}|T_i|$, so inductively $|T_i| \le 2^{2m - i}$. At $i = 2m + 1$ (or earlier), $|T_{2m+1}| \le 1/2 < 1$, forcing $T_{2m+1} = \emptyset$. Thus $S := S_{2m+1} \subseteq K^A_m$ has $|S| \le 2m + 1$ and eliminates every $c \in \mathcal{C}_m$. Finally, if Case 1b of Theorem 4.3 held via $c^*$, then $V^A(\psi, c^*) = 1$ for all $\psi \in K^A_m \supseteq S$, impossible; hence Case 1a holds ($\overline{K^A}_m = \mathrm{Easy\text{-}IV}_m^A$). $\square$

### Theorem 5.2 ($\mathrm{PH}^A = \mathrm{S}_2^{p,A}$)
*Under $\mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]}$, $\mathrm{PH}^A = \mathrm{S}_2^{p,A}$ (hence $\mathrm{PH}^A = \Sigma_2^{p,A} = \Pi_2^{p,A} = \mathrm{S}_2^{p,A}$).*

**Proof.** Recall that $L \in \mathrm{S}_2^{p,A}$ iff there exists a $\mathrm{P}^A$ predicate $R^A(x, u, v)$ and polynomial $q$ such that:
- $x \in L \implies \exists u \in \{0,1\}^{q(|x|)}\; \forall v \in \{0,1\}^{q(|x|)}\; R^A(x, u, v) = 1$,
- $x \notin L \implies \exists v \in \{0,1\}^{q(|x|)}\; \forall u \in \{0,1\}^{q(|x|)}\; R^A(x, u, v) = 0$.

Since $\mathrm{S}_2^{p,A}$ is closed under complement and satisfies $\mathrm{S}_2^{p,A} \subseteq \Sigma_2^{p,A} \cap \Pi_2^{p,A}$, proving $\Pi_2^{p,A} \subseteq \mathrm{S}_2^{p,A}$ gives $\Sigma_2^{p,A} = \Pi_2^{p,A} = \mathrm{S}_2^{p,A}$, which collapses $\mathrm{PH}^A$ to $\Sigma_2^{p,A} = \mathrm{S}_2^{p,A}$ by standard induction on levels.

Let $L \in \Pi_2^{p,A}$ be arbitrary. Using Lemma 3.1, there exist a polynomial $q_0$ and a $\mathrm{P}^A$-computable function $\rho^A(x, y)$ padded to exact length $m = m(|x|) \ge 16$ such that
$$x \in L \iff \forall y \in \{0,1\}^{q_0(|x|)}\; \rho^A(x, y) \in K^A_m.$$
Define the $\mathrm{S}_2^{p,A}$ game $R^A(x, u, v)$ (padding $u$ and $v$ to equal polynomial length):
- **YES-prover message $u$** is either:
  - $(\mathsf{C1}, M)$ with $M \in (\mathcal{C}_m)^{m+1}$, or
  - $(\mathsf{C2}, S, W_S)$ where $S = (\psi_1,\dots,\psi_{2m+1}) \in (\{0,1\}^m)^{2m+1}$ (duplicating elements if $|S| < 2m+1$) and $W_S$ are claimed $K^A_m$-witnesses for $\psi_1,\dots,\psi_{2m+1}$.
- **NO-prover message $v$** is a triple $(y, z, c)$ with $y \in \{0,1\}^{q_0(|x|)}$, $z \in \{0,1\}^{p_4(m)}$, and $c \in \mathcal{C}_m$.
- **$\mathrm{P}^A$ verifier $R^A(x, u, v)$:**
  - If $u = (\mathsf{C1}, M)$: accept iff $W^A(\rho^A(x, y), M) = 1$.
  - If $u = (\mathsf{C2}, S, W_S)$: (a) if any $\psi_j \in S$ fails its $K^A_m$-witness in $W_S$, **reject**; (b) if $V^A(\psi_j, c) = 1$ for all $j \in \{1,\dots,2m+1\}$, **reject**; (c) otherwise, **accept** iff $\mathrm{VerifyEasy4}^A(\rho^A(x, y), z) = 0$.

*Verification:*
- **Suppose $x \in L$ (so $\forall y,\; \rho^A(x,y) \in K^A_m$).** Apply Lemma 5.1 at length $m$:
  - If (1) holds with $M^*$, the YES-prover sends $u^* = (\mathsf{C1}, M^*)$. For every $v = (y, z, c)$, $\rho^A(x,y) \in K^A_m \implies W^A(\rho^A(x,y), M^*) = 1$, so $R^A(x, u^*, v) = 1$.
  - If (2) holds with killing set $S^* \subseteq K^A_m$ and valid witnesses $W_{S^*}$, the YES-prover sends $u^* = (\mathsf{C2}, S^*, W_{S^*})$. For every $v = (y, z, c)$: step (a) passes; step (b) never rejects because $S^*$ eliminates every $c \in \mathcal{C}_m$; and step (c) always accepts because $\rho^A(x,y) \in K^A_m$ while $\mathrm{Easy\text{-}IV}_m^A \subseteq \overline{K^A}_m$ unconditionally (Lemma 4.2(1)). Thus $R^A(x, u^*, v) = 1$.
- **Suppose $x \notin L$.** Pick $y^* \in \{0,1\}^{q_0(|x|)}$ with $\rho^A(x, y^*) \notin K^A_m$. Apply Theorem 4.3 at length $m$:
  - If Case 1a holds ($\overline{K^A}_m = \mathrm{Easy\text{-}IV}_m^A$), pick a witness $z^*$ with $\mathrm{VerifyEasy4}^A(\rho^A(x, y^*), z^*) = 1$ and let the NO-prover send $v^* = (y^*, z^*, 0^{2m})$. Against any $u = (\mathsf{C1}, M)$, one-sided soundness gives $W^A(\rho^A(x, y^*), M) = 0$ (reject). Against any $u = (\mathsf{C2}, S, W_S)$, either (a) or (b) rejects, or (c) rejects because $\mathrm{VerifyEasy4}^A(\rho^A(x, y^*), z^*) = 1$.
  - If Case 1b holds with $c^* \in \mathcal{C}_m$, let the NO-prover send $v^* = (y^*, 0^{p_4(m)}, c^*)$. Against any $u = (\mathsf{C1}, M)$, $W^A(\rho^A(x, y^*), M) = 0$ (reject). Against any $u = (\mathsf{C2}, S, W_S)$, either (a) rejects, or $S \subseteq K^A_m$, in which case $V^A(\psi_j, c^*) = 1$ for all $\psi_j \in S$ and (b) rejects.

Hence $L \in \mathrm{S}_2^{p,A}$, proving $\Pi_2^{p,A} \subseteq \mathrm{S}_2^{p,A}$ and therefore $\mathrm{PH}^A = \mathrm{S}_2^{p,A}$. $\square$

---

## 6. Self-Contained Relativized Proof of $\mathrm{S}_2^{p,A} \subseteq \mathrm{ZPP}^{\mathrm{NP}^A}$ (Cai 2007)

### Lemma 6.1 (Pairwise-Independent 2-Approximate-Uniform Isolation)
*Let $Y \subseteq \mathbb{F}_2^m$ be nonempty ($1 \le |Y| \le 2^m$), and let $k^* \in \{1,\dots,m+1\}$ be the unique integer with $2^{k^*-1} \le |Y| < 2^{k^*}$. Draw $M \in \mathbb{F}_2^{(k^*+1)\times m}$ and $b \in \mathbb{F}_2^{k^*+1}$ independently and uniformly, and set $h(y) := My + b$. Then:*
1. *$p_{\mathrm{iso}} := \Pr_h[|Y \cap h^{-1}(0)| = 1] > \frac{1}{8}$.*
2. *Conditioned on $|Y \cap h^{-1}(0)| = 1$, let $y_{\mathrm{iso}}$ be the unique element of $Y \cap h^{-1}(0)$. For every subset $B \subseteq Y$,*
   $$\Pr\bigl[y_{\mathrm{iso}} \in B \;\big|\; |Y \cap h^{-1}(0)| = 1\bigr] \le 2 \cdot \frac{|B|}{|Y|}.$$

**Proof.** For every $y \in \mathbb{F}_2^m$, $\Pr[h(y) = 0] = 2^{-(k^*+1)}$, and for distinct $y \neq y'$, $h(y)$ and $h(y')$ are independent (since $y - y' \neq 0$ makes $M(y-y')$ uniform in $\mathbb{F}_2^{k^*+1}$, independent of $b$). Thus for any fixed $y \in Y$, by a union bound over $|Y| - 1 < 2^{k^*}$ elements $y' \in Y \setminus \{y\}$,
$$\Pr[\exists y' \in Y \setminus \{y\} : h(y') = 0 \mid h(y) = 0] \le (|Y|-1) \cdot 2^{-(k^*+1)} < 2^{k^*} \cdot 2^{-(k^*+1)} = \frac{1}{2}.$$
Hence for every $y \in Y$,
$$\frac{1}{2} \cdot 2^{-(k^*+1)} < \Pr[Y \cap h^{-1}(0) = \{y\}] \le 2^{-(k^*+1)}.$$
Summing over $y \in Y$ yields $p_{\mathrm{iso}} > |Y| \cdot 2^{-(k^*+2)} \ge 2^{k^*-1} \cdot 2^{-(k^*+2)} = \frac{1}{8}$. For any $B \subseteq Y$,
$$\Pr[y_{\mathrm{iso}} \in B \mid |Y \cap h^{-1}(0)| = 1] = \frac{\sum_{y \in B} \Pr[Y \cap h^{-1}(0) = \{y\}]}{\sum_{y \in Y} \Pr[Y \cap h^{-1}(0) = \{y\}]} \le \frac{|B| \cdot 2^{-(k^*+1)}}{|Y| \cdot \frac{1}{2} \cdot 2^{-(k^*+1)}} = 2 \cdot \frac{|B|}{|Y|}. \quad \square$$

### Theorem 6.2 ($\mathrm{S}_2^{p,A} \subseteq \mathrm{ZPP}^{\mathrm{NP}^A}$ with Success Probability $\ge 7/8$)
*For every oracle $A$ and every $L \in \mathrm{S}_2^{p,A}$, there exists a zero-error probabilistic polynomial-time machine $M^{\mathrm{NP}^A}(x, r) \in \{0, 1, \text{`?'}\}$ such that for all $x \in \{0,1\}^*$: (i) $M^{\mathrm{NP}^A}(x,r) = 1 \implies x \in L$, (ii) $M^{\mathrm{NP}^A}(x,r) = 0 \implies x \notin L$, and (iii) $\Pr_r[M^{\mathrm{NP}^A}(x,r) \neq \text{`?'}] \ge 7/8$.*

**Proof.** Let $R^A(x, y, z)$ be the $\mathrm{P}^A$ verifier for $L \in \mathrm{S}_2^{p,A}$ with $|y| = |z| = m = m(|x|)$. By padding $y, z$ with ignored bits if necessary, assume $m \ge 10$ for all inputs $x$. For any finite set $Z \subseteq \{0,1\}^m$, define $Y(Z) := \{y \in \{0,1\}^m : \forall z \in Z,\; R^A(x, y, z) = 1\}$.

Consider the following $\mathrm{ZPP}^{\mathrm{NP}^A}$ algorithm on input $x$. Initialize $Z := \emptyset$ and repeat for at most $T := 3m$ rounds:
1. Query $\mathrm{NP}^A$: *"Is $Y(Z) \neq \emptyset$?"* If **NO**, output **`0`** and halt.
2. Otherwise, initialize $Y_{\mathrm{round}} := \emptyset$. For each $k \in \{1, \dots, m+1\}$, draw $N_{\mathrm{tr}} := 40m$ independent uniform affine maps $h_{k,1}, \dots, h_{k,40m} : \mathbb{F}_2^m \to \mathbb{F}_2^{k+1}$. For each $(k, j)$:
   - Query $\mathrm{NP}^A$: (a) *"$\exists y \in Y(Z),\; h_{k,j}(y) = 0$?"* and (b) *"$\exists y_1 \neq y_2 \in Y(Z),\; h_{k,j}(y_1) = h_{k,j}(y_2) = 0$?"*
   - If (a) is YES and (b) is NO, extract the unique $y \in Y(Z) \cap h_{k,j}^{-1}(0)$ bit-by-bit via $m$ $\mathrm{NP}^A$ queries (*"$\exists y \in Y(Z),\; h_{k,j}(y) = 0 \land y_\ell = 1$?"*) and add $y$ to $Y_{\mathrm{round}}$.
3. Query $\mathrm{NP}^A$: *"$\exists z \in \{0,1\}^m\; \forall y \in Y_{\mathrm{round}},\; R^A(x, y, z) = 0$?"*
   - If **NO**, output **`1`** and halt.
   - If **YES**, extract the lexicographically least such $z_{\mathrm{new}} \in \{0,1\}^m$ bit-by-bit via $m$ adaptive $\mathrm{NP}^A$ queries, set $Z \leftarrow Z \cup \{z_{\mathrm{new}}\}$, and continue to the next round.
4. If all $3m$ rounds finish without halting, output **`?`**.

*Runtime:* $|Z| \le 3m$ and $|Y_{\mathrm{round}}| \le 40m(m+1)$, so every $\mathrm{NP}^A$ query has polynomial size and the total number of queries is $O(m^4) = \mathrm{poly}(|x|)$.

*Zero error:* If Step 1 outputs `0`, then $Y(Z) = \emptyset$, so no $y^* \in \{0,1\}^m$ satisfies $\forall z\, R^A(x,y^*,z) = 1$, certifying $x \notin L$. If Step 3 outputs `1`, then $\forall z\, \exists y \in Y_{\mathrm{round}}\, R^A(x,y,z) = 1$, so no $z^* \in \{0,1\}^m$ satisfies $\forall y\, R^A(x,y,z^*) = 0$, certifying $x \in L$.

*Success probability:* Condition on the state $Z$ at the start of round $t$ (assuming $Y(Z) \neq \emptyset$) and let $k^* \in \{1,\dots,m+1\}$ satisfy $2^{k^*-1} \le |Y(Z)| < 2^{k^*}$. Let $X = \sum_{j=1}^{40m} I_j$ be the number of unique isolations among the $40m$ i.i.d. trials at level $k^*$, where $I_j = \mathbf{1}[|Y(Z) \cap h_{k^*,j}^{-1}(0)| = 1]$ has expectation $p_{\mathrm{iso}} > 1/8$ (Lemma 6.1(1)).
- **Bad event $E_1^{(t)}$ ($X < 2m$):** For each $j$, $\mathbb{E}[2^{-I_j}] = 1 - p_{\mathrm{iso}}/2 < 15/16$. By Markov's inequality on $2^{-X} > 0$,
  $$\Pr[X < 2m] = \Pr[2^{-X} > 2^{-2m}] \le 2^{2m} \cdot \mathbb{E}[2^{-X}] < 4^m \cdot \left(\frac{15}{16}\right)^{40m} = \left(4 \cdot \left(\frac{15}{16}\right)^{40}\right)^m < 3^{-m},$$
  since $12 \cdot 15^{40} < 16^{40}$ (exact integer inequality verified in `verify.py`).
- **Bad event $E_2^{(t)}$ ($X \ge 2m$, yet some weak $z$ survives all of $Y_{\mathrm{round}}$):** Call $z \in \{0,1\}^m$ *weak* if $B_z := \{y \in Y(Z) : R^A(x,y,z) = 0\}$ satisfies $|B_z| \le \frac{1}{4}|Y(Z)|$. Conditioned on the indicator vector $(I_1,\dots,I_{40m})$ with $\sum I_j \ge 2m$, the isolated elements $\{y_j : I_j = 1\}$ are mutually independent draws from $(y_{\mathrm{iso}} \mid \text{unique})$. By Lemma 6.1(2), for any fixed weak $z$, each such $y_j$ lies in $B_z$ with probability $\le 2 \cdot \frac{1}{4} = \frac{1}{2}$. Taking the first $2m$ isolated elements at level $k^*$, the probability that $z$ kills all of $Y_{\mathrm{round}}$ (hence all $2m$ of these elements) is at most $2^{-2m}$. Union bounding over all $2^m$ strings $z \in \{0,1\}^m$ gives $\Pr[E_2^{(t)}] \le 2^m \cdot 2^{-2m} = 2^{-m}$.

Thus in every round $t$, $\Pr[E_1^{(t)} \cup E_2^{(t)}] < 3^{-m} + 2^{-m}$. Whenever neither $E_1^{(t)}$ nor $E_2^{(t)}$ occurs and the round does not halt, $z_{\mathrm{new}}$ cannot be weak, so $|Y(Z \cup \{z_{\mathrm{new}}\})| < \frac{3}{4}|Y(Z)|$. Since $|Y(\emptyset)| = 2^m$ and
$$\left(\frac{3}{4}\right)^{3m} \cdot 2^m = \left(\frac{27}{32}\right)^m < 1,$$
if no bad event occurs across the $3m$ rounds, the algorithm cannot complete all $3m$ rounds without $Y(Z)$ becoming empty (halting at Step 1) or halting earlier at Step 3. Hence, for all $m \ge 10$,
$$\Pr[M^{\mathrm{NP}^A}(x, r) = \text{`?'}] < 3m(3^{-m} + 2^{-m}) \le 30(3^{-10} + 2^{-10}) < \frac{1}{8}. \quad \square$$

---

## 7. Direct 5-Line Collapse $\mathrm{PH}^A \subseteq \mathrm{ZPP}^{\mathrm{NP}^A[1]}_{7/16}$ (Bypassing Chang–Purini 2008)

### Theorem 7.1 ($\mathrm{PH}^A \subseteq \mathrm{ZPP}^{\mathrm{NP}^A[1]}_{7/16}$)
*Under $\mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]}$, for every $L \in \mathrm{PH}^A$, there exist a polynomial $q_r$ and $\mathrm{FP}^A$-computable functions $Q^A(x, \tilde{r}) \in \{0,1\}^*$ and $P^A(x, \tilde{r}, b) \in \{0, 1, \text{`?'}\}$ (for $|\tilde{r}| = q_r(|x|)$, $b \in \{0,1\}$) such that for every $x \in \{0,1\}^*$:*
1. *(Zero error)* $P^A(x, \tilde{r}, \mathbf{1}[Q^A(x, \tilde{r}) \in K^A]) \in \{\mathbf{1}[x \in L], \text{`?'}\}$ for all $\tilde{r} \in \{0,1\}^{q_r(|x|)}$;
2. *(Success rate)* $\Pr_{\tilde{r}}[P^A(x, \tilde{r}, \mathbf{1}[Q^A(x, \tilde{r}) \in K^A]) = \mathbf{1}[x \in L]] \ge \frac{7}{16}$.

**Proof.** Let $L \in \mathrm{PH}^A$. By Theorems 5.2 and 6.2, $L$ is decided by a zero-error $\mathrm{ZPP}^{\mathrm{NP}^A}$ machine $M^{\mathrm{NP}^A}(x, r)$ ($|r| = q(|x|)$) with success probability $\ge 7/8$. Define the two languages
$$A_{\mathrm{yes}} := \{\langle x, r \rangle : M^{\mathrm{NP}^A}(x, r) = 1\}, \qquad A_{\mathrm{no}} := \{\langle x, r \rangle : M^{\mathrm{NP}^A}(x, r) = 0\}.$$
Both $A_{\mathrm{yes}}$ and $A_{\mathrm{no}}$ lie in $\mathrm{P}^{A,\mathrm{NP}^A}$. By Theorem 4.4 and Lemma 3.2, both belong to $\mathrm{P}^{A,\mathrm{NP}^A[1]}$, so there exist $\mathrm{FP}^A$ functions $f_{\mathrm{yes}}^A(x,r) = (q_{\mathrm{yes}}, s_{\mathrm{yes}})$ and $f_{\mathrm{no}}^A(x,r) = (q_{\mathrm{no}}, s_{\mathrm{no}})$ reducing $A_{\mathrm{yes}}, A_{\mathrm{no}}$ to $F^A = (K^A \times \{+\}) \cup (\overline{K^A} \times \{-\})$.

Set $q_r(n) := q(n) + 1$ and write $\tilde{r} = (r, c) \in \{0,1\}^{q(n)} \times \{0,1\}$. Define:
- If $c = 1$: $Q^A(x, (r, 1)) := q_{\mathrm{yes}}$, and $P^A(x, (r, 1), b) := 1$ if $(s_{\mathrm{yes}} = + \land b = 1)$ or $(s_{\mathrm{yes}} = - \land b = 0)$, else `'?'`.
- If $c = 0$: $Q^A(x, (r, 0)) := q_{\mathrm{no}}$, and $P^A(x, (r, 0), b) := 0$ if $(s_{\mathrm{no}} = + \land b = 1)$ or $(s_{\mathrm{no}} = - \land b = 0)$, else `'?'`.

Then $P^A(x, (r, 1), \mathbf{1}[Q^A \in K^A]) = 1 \iff \langle x, r \rangle \in A_{\mathrm{yes}} \iff M^{\mathrm{NP}^A}(x, r) = 1$, and $P^A(x, (r, 0), \mathbf{1}[Q^A \in K^A]) = 0 \iff \langle x, r \rangle \in A_{\mathrm{no}} \iff M^{\mathrm{NP}^A}(x, r) = 0$. Zero error of $M$ directly gives (1). For (2), if $x \in L$ then $\Pr_{r,c}[c = 1 \land M^{\mathrm{NP}^A}(x,r) = 1] \ge \frac{1}{2} \cdot \frac{7}{8} = \frac{7}{16}$; if $x \notin L$ then $\Pr_{r,c}[c = 0 \land M^{\mathrm{NP}^A}(x,r) = 0] \ge \frac{1}{2} \cdot \frac{7}{8} = \frac{7}{16}$. $\square$

---

## 8. Decomposition into $\overline{\mathrm{NP}^A} \cap \mathrm{MA}_1^A$ (Relativized Selvam Theorems 19 & 13)

### Theorem 8.1 (Decomposition $L = \overline{L_1} \cap L_2$ with $L_1 \in \mathrm{NP}^A$ and $L_2 \in \mathrm{AM}_1^A$)
*For every $L \in \mathrm{PH}^A$ (assuming $\mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]}$), there exist $L_1 \in \mathrm{NP}^A$ and $L_2 \in \mathrm{AM}_1^A \cap \Sigma_2^{p,A}$ such that $L = \overline{L_1} \cap L_2$, where $L_2$ has a two-round Arthur–Merlin protocol with completeness $1$ and soundness $\le (9/16)^{10} < 1/3$.*

**Proof.** Take $(Q^A, P^A, q_r)$ for $L$ from Theorem 7.1, and define
$$L_1 := \{x \in \{0,1\}^* : \exists \tilde{r} \in \{0,1\}^{q_r(|x|)}\; (Q^A(x, \tilde{r}) \in K^A \land P^A(x, \tilde{r}, 1) = 0)\}, \qquad L_2 := L \cup L_1.$$
1. Clearly $L_1 \in \mathrm{NP}^A$ (guess $\tilde{r}$ and a $K^A$-witness for $Q^A(x, \tilde{r})$, verify $P^A(x, \tilde{r}, 1) = 0$ in $\mathrm{P}^A$).
2. By zero error (Theorem 7.1(1)), $x \in L \implies \forall \tilde{r},\; \neg(Q^A(x, \tilde{r}) \in K^A \land P^A(x, \tilde{r}, 1) = 0)$, so $L \cap L_1 = \emptyset$. Therefore $\overline{L_1} \cap L_2 = \overline{L_1} \cap (L \cup L_1) = L$.
3. Since $L \in \mathrm{PH}^A = \Sigma_2^{p,A}$ (Theorem 5.2) and $L_1 \in \mathrm{NP}^A \subseteq \Sigma_2^{p,A}$, their union satisfies $L_2 = L \cup L_1 \in \Sigma_2^{p,A}$ directly (without invoking $\mathrm{AM}^A \subseteq \Pi_2^{p,A}$).
4. **$\mathrm{AM}_1^A$ protocol for $L_2$:** On input $x$:
   - Arthur samples $\mathbf{r} = (\tilde{r}_1, \dots, \tilde{r}_{10})$ independently and uniformly from $\{0,1\}^{q_r(|x|)}$, and sets $R(\mathbf{r}) := \{\tilde{r}_j : 1 \le j \le 10,\; P^A(x, \tilde{r}_j, 0) = 0\}$.
   - Merlin sends either a witness proving $x \in L_1$, or a tuple of $K^A$-witnesses proving $Q^A(x, \tilde{r}) \in K^A$ for every $\tilde{r} \in R(\mathbf{r})$.
   - Arthur accepts iff Merlin's submitted proof verifies in $\mathrm{P}^A$.

   *Completeness ($x \in L_2$):* If $x \in L_1$, Merlin proves $x \in L_1$ and Arthur accepts with probability $1$. If $x \in L \setminus L_1$, zero error forbids $P^A(x, \tilde{r}, 0) = 0 \land Q^A(x, \tilde{r}) \notin K^A$, so every $\tilde{r} \in R(\mathbf{r})$ satisfies $Q^A(x, \tilde{r}) \in K^A$ (vacuously if $R(\mathbf{r}) = \emptyset$), and honest Merlin convinces Arthur with probability **$1$**.

   *Soundness ($x \notin L_2$):* Since $x \notin L_1$, the event $(Q^A(x, \tilde{r}) \in K^A \land P^A(x, \tilde{r}, 1) = 0)$ holds for *zero* strings $\tilde{r}$. Since $x \notin L$, Theorem 7.1(2) gives
   $$\Pr_{\tilde{r}}\bigl[(Q^A(x, \tilde{r}) \in K^A \land P^A(x, \tilde{r}, 1) = 0) \lor (Q^A(x, \tilde{r}) \notin K^A \land P^A(x, \tilde{r}, 0) = 0)\bigr] \ge \frac{7}{16},$$
   so $\Pr_{\tilde{r}}[Q^A(x, \tilde{r}) \notin K^A \land P^A(x, \tilde{r}, 0) = 0] \ge 7/16$. Thus the probability that none of $\tilde{r}_1,\dots,\tilde{r}_{10}$ falls in this bad set is at most $(1 - 7/16)^{10} = (9/16)^{10} < 1/3$ (exact: $3 \cdot 9^{10} < 16^{10}$). Whenever at least one $\tilde{r}_j \in R(\mathbf{r})$ satisfies $Q^A(x, \tilde{r}_j) \notin K^A$, no Merlin proof can verify (and $x \notin L_1$), so Arthur accepts with probability at most $(9/16)^{10} < 1/3$. $\square$

### Theorem 8.2 (One-Sided $\mathrm{MA}_1^A$ Protocol for $L_2$)
*Under $\mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]}$, the language $L_2$ of Theorem 8.1 belongs to $\mathrm{MA}_1^A$: there exist polynomials $w(n) \ge 1, \ell(n) \ge 1$ and a $\mathrm{P}^A$ verifier $\mathrm{Art}^A(x, \pi, \mathbf{r})$ such that:*
- $x \in L_2 \implies \exists \pi^* \in \{0,1\}^{w(|x|)}\; \Pr_{\mathbf{r} \in \{0,1\}^{\ell(|x|)}}[\mathrm{Art}^A(x, \pi^*, \mathbf{r}) = 1] = 1$;
- $x \notin L_2 \implies \forall \pi \in \{0,1\}^{w(|x|)}\; \Pr_{\mathbf{r} \in \{0,1\}^{\ell(|x|)}}[\mathrm{Art}^A(x, \pi, \mathbf{r}) = 1] < 1/3$.

**Proof.** From Theorem 8.1:
1. $L_2 \in \Sigma_2^{p,A}$, so via Lemma 3.1 there exist a polynomial $q_1$ and a $\mathrm{P}^A$ function $S^A(x, y)$ such that $x \in L_2 \iff \exists y \in \{0,1\}^{q_1(|x|)}\; S^A(x, y) \in \overline{K^A}$.
2. $L_2 \in \mathrm{AM}_1^A$, so letting $Q_2^A(x, \mathbf{r})$ be the $K^A$-instance (via Lemma 3.1) encoding *"there exists a valid Merlin response in Theorem 8.1's protocol on $(x, \mathbf{r})$"* ($\ell(|x|) := 10 q_r(|x|) \ge 1$), we have:
   $$x \in L_2 \implies \Pr_{\mathbf{r}}[Q_2^A(x, \mathbf{r}) \in K^A] = 1, \qquad x \notin L_2 \implies \Pr_{\mathbf{r}}[Q_2^A(x, \mathbf{r}) \in K^A] < 1/3.$$

By Lemma 3.1, pad both $S^A(x, y)$ and $Q_2^A(x, \mathbf{r})$ to a **single common length** $m = m(|x|) \ge 16$ depending only on $|x|$. Define the $\mathrm{MA}_1^A$ protocol $\mathrm{Art}^A(x, \pi, \mathbf{r})$:
- Merlin sends $\pi = (y, z, c)$ where $y \in \{0,1\}^{q_1(|x|)}$, $z \in \{0,1\}^{p_4(m)}$, and $c = (\phi, \alpha) \in \mathcal{C}_m = \{0,1\}^{2m}$ (total length $w(|x|) = q_1(|x|) + p_4(m) + 2m \ge 1$).
- Arthur draws $\mathbf{r} \in \{0,1\}^{\ell(|x|)}$ uniformly and accepts iff
  $$V^A\bigl(Q_2^A(x, \mathbf{r}), c\bigr) = 1 \;\lor\; \mathrm{VerifyEasy4}^A\bigl(S^A(x, y), z\bigr) = 1.$$

*Completeness ($x \in L_2$):* Apply Theorem 4.3 at length $m$:
- If Case 1a holds ($\overline{K^A}_m = \mathrm{Easy\text{-}IV}_m^A$): pick $y^*$ with $S^A(x, y^*) \in \overline{K^A}_m$ and witness $z^*$ with $\mathrm{VerifyEasy4}^A(S^A(x, y^*), z^*) = 1$. With $\pi^* = (y^*, z^*, 0^{2m})$, Arthur accepts for **every** $\mathbf{r}$ (probability $1$).
- If Case 1b holds with $c^* \in \mathcal{C}_m$: then $V^A(\psi, c^*) = \mathbf{1}[\psi \in K^A_m]$ for all $\psi \in \{0,1\}^m$. With $\pi^* = (0^{q_1}, 0^{p_4}, c^*)$, $\Pr_{\mathbf{r}}[V^A(Q_2^A(x, \mathbf{r}), c^*) = 1] = \Pr_{\mathbf{r}}[Q_2^A(x, \mathbf{r}) \in K^A_m] = 1$.

*Soundness ($x \notin L_2$):* For every $\pi = (y, z, c)$:
- Since $x \notin L_2$, $S^A(x, y) \in K^A_m$; by unconditional soundness $\mathrm{Easy\text{-}IV}_m^A \subseteq \overline{K^A}_m$ (Lemma 4.2(1)), $\mathrm{VerifyEasy4}^A(S^A(x, y), z) = 0$ always.
- By one-sided soundness of $V^A$, $V^A(Q_2^A(x, \mathbf{r}), c) = 1 \implies Q_2^A(x, \mathbf{r}) \in K^A_m$. Thus
  $$\Pr_{\mathbf{r}}[\mathrm{Art}^A(x, \pi, \mathbf{r}) = 1] \le \Pr_{\mathbf{r}}[Q_2^A(x, \mathbf{r}) \in K^A_m] < \frac{1}{3}. \quad \square$$

---

## 9. Elementary Zero-Free $\mathrm{PP}^A$ Realization of $L = \overline{L_1} \cap L_2$ (Completion of Theorem 1)

### Theorem 9.1 ($\overline{\mathrm{NP}^A} \cap \mathrm{MA}_1^A \subseteq \mathrm{PP}^A$ via Explicit Exact Gap)
*For every oracle $A$, if $L = \overline{L_1} \cap L_2$ with $L_1 \in \mathrm{NP}^A$ and $L_2 \in \mathrm{MA}_1^A$, then $L \in \mathrm{PP}^A$.*

**Proof.** Let $V_1^A(x, u)$ be a $\mathrm{P}^A$ verifier for $L_1 \in \mathrm{NP}^A$ with witness length $K = K(|x|) \ge 0$, and let
$$s(x) := \bigl|\{u \in \{0,1\}^K : V_1^A(x, u) = 1\}\bigr| \in \{0, 1, \dots, 2^K\},$$
so $x \in \overline{L_1} \iff s(x) = 0$ and $x \in L_1 \iff s(x) \ge 1$.

Let $\mathrm{Art}^A(x, \pi, \mathbf{r})$ be the $\mathrm{MA}_1^A$ verifier for $L_2$ (Theorem 8.2) with witness length $w = w(|x|) \ge 1$ and random-bit length $\ell = \ell(|x|) \ge 1$. Amplify by running $\mathrm{Art}^A$ independently $t := w + 2$ times and taking the conjunction:
$$\mathrm{Art}'^A\bigl(x, \pi, (\mathbf{r}_1, \dots, \mathbf{r}_t)\bigr) := \bigwedge_{i=1}^{t} \mathrm{Art}^A(x, \pi, \mathbf{r}_i).$$
Set $R := t \ell = (w + 2)\ell \ge 3$ (since $w \ge 1, \ell \ge 1$), and define the exact integer count
$$a(x) := \bigl|\{(\pi, \vec{\mathbf{r}}) \in \{0,1\}^{w + R} : \mathrm{Art}'^A(x, \pi, \vec{\mathbf{r}}) = 1\}\bigr| \in \{0, 1, \dots, 2^{w+R}\}.$$
- If $x \in L_2$: for the honest witness $\pi^*$, all $2^R$ strings $\vec{\mathbf{r}} \in \{0,1\}^R$ accept, so $a(x) \ge 2^R$.
- If $x \notin L_2$: for every $\pi \in \{0,1\}^w$, at most $(1/3)^t \cdot 2^R < (1/2)^{w+2} \cdot 2^R = 2^{R-w-2}$ strings $\vec{\mathbf{r}}$ accept; summing over all $2^w$ choices of $\pi$ gives $a(x) \le 2^{R-2}$.

Define the exact integer gap
$$G(x) := 2a(x) - 3 \cdot 2^{R-1} - 2^{w+R+1} \cdot s(x).$$
Check all three cases exhaustively:
1. **$x \in L = \overline{L_1} \cap L_2$** ($s(x) = 0$, $a(x) \ge 2^R$):
   $$G(x) = 2a(x) - 3 \cdot 2^{R-1} \ge 2^{R+1} - 3 \cdot 2^{R-1} = +2^{R-1} > 0.$$
2. **$x \in \overline{L_1} \setminus L_2$** ($s(x) = 0$, $a(x) \le 2^{R-2}$):
   $$G(x) = 2a(x) - 3 \cdot 2^{R-1} \le 2^{R-1} - 3 \cdot 2^{R-1} = -2^R < 0.$$
3. **$x \in L_1$** ($s(x) \ge 1$, $a(x) \le 2^{w+R}$):
   $$G(x) \le 2 \cdot 2^{w+R} - 3 \cdot 2^{R-1} - 2^{w+R+1} \cdot 1 = -3 \cdot 2^{R-1} < 0.$$
Thus $G(x) \neq 0$ always, and $G(x) > 0 \iff x \in L$.

**Explicit $\mathrm{PP}^A$ machine $P^A(x)$.** Set $B := w + R + K + 4$. On input $x$, $P^A(x)$ flips $B$ independent uniform random bits, interpreting the first two bits $b_1 b_2 \in \{00, 01, 10, 11\}$ as a quarter selector and the remaining $B - 2 = w + R + K + 2$ bits as follows:
- **Quarter `00`:** Parse as $(\pi, \vec{\mathbf{r}}) \in \{0,1\}^{w+R}$, $d \in \{0,1\}^{K+1}$, $f \in \{0,1\}$. If $d = 0^{K+1}$ and $\mathrm{Art}'^A(x, \pi, \vec{\mathbf{r}}) = 1$, **accept**; otherwise output $f$.
  - *Exact net contribution to $(\#\mathrm{acc} - \#\mathrm{rej})$:* Each accepting $(\pi,\vec{\mathbf{r}})$ gives $+2$ (both $f \in \{0,1\}$ accept); all other branches cancel in pairs ($f=0$ vs $f=1$). Net: $+2a(x)$.
- **Quarter `01`:** Parse as integer $j \in \{0, \dots, 2^{w+R+K+1}-1\}$ (in binary) and $f \in \{0,1\}$. Note $R \ge 3 \implies 3 \cdot 2^{R-2} \in \mathbb{Z}_{>0}$, and $w \ge 1, K \ge 0 \implies 3 \cdot 2^{R-2} < 2^{R+2} \le 2^{w+R+K+1}$. If $j < 3 \cdot 2^{R-2}$ (a linear-time binary comparison), **reject**; otherwise output $f$.
  - *Exact net contribution:* $-2 \cdot (3 \cdot 2^{R-2}) = -3 \cdot 2^{R-1}$.
- **Quarter `10`:** Parse as $u \in \{0,1\}^K$, $v \in \{0,1\}^{w+R+1}$, $f \in \{0,1\}$. If $V_1^A(x, u) = 1$ and the first bit of $v$ is $0$ (exactly $2^{w+R}$ values of $v$), **reject**; otherwise output $f$.
  - *Exact net contribution:* $-2 \cdot 2^{w+R} \cdot s(x) = -2^{w+R+1} \cdot s(x)$.
- **Quarter `11`:** Output the last bit $f \in \{0,1\}$.
  - *Exact net contribution:* $0$.

Summing over all $2^B$ equiprobable computation paths of $P^A(x)$:
$$\#\mathrm{acc}(P^A(x)) - \#\mathrm{rej}(P^A(x)) = 2a(x) - 3 \cdot 2^{R-1} - 2^{w+R+1} \cdot s(x) = G(x).$$
Since $\#\mathrm{acc}(P^A(x)) + \#\mathrm{rej}(P^A(x)) = 2^B$, we obtain
$$\Pr[P^A(x) = 1] = \frac{1}{2} + \frac{G(x)}{2^{B+1}},$$
which is strictly greater than $1/2$ if $x \in L$, and strictly less than $1/2$ if $x \notin L$. Since $P^A$ runs in deterministic polynomial time with oracle $A$ on each random path, $L \in \mathrm{PP}^A$. $\square$

**Proof of Theorem 1.** Let $A \subseteq \{0,1\}^*$ be any oracle satisfying $\mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]}$ (under Convention I or Convention II), and let $L \in \mathrm{PH}^A$. Combining Theorems 4.3, 4.4, 5.2, 6.2, 7.1, 8.1, 8.2, and 9.1 yields $L = \overline{L_1} \cap L_2 \in \mathrm{PP}^A$. Therefore $\mathrm{PH}^A \subseteq \mathrm{PP}^A$. $\square$

---

## 10. Scope Clarification (What Is Not Settled)

- This resolves **Open Question 4** of Buhrman–Fortnow (1999, §6, p. 9) affirmatively in both the unrelativized and every relativized world (and rules out any oracle separating $\mathrm{PH}^A$ from $\mathrm{PP}^A$ under $\mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]}$).
- Open Questions 1 ($\mathrm{PH} = \mathrm{P}^{\mathrm{NP}[1]}$) and 3 ($\overline{\mathrm{SAT}}$ as union of $\mathrm{NP}$ and $\mathrm{BPP}/1$) of BF99 §6 remain open (Open Question 2 was resolved by FPS08).
- Unconditional inclusion $\mathrm{S}_2^p \subseteq \mathrm{PP}$ (without the hypothesis $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}^{\mathrm{NP}[2]}$) remains open (and fails relative to Beigel's 1994 oracle).
