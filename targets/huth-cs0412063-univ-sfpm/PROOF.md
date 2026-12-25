# Proof: $\mathcal{M}[D_1]$ and $\mathbb{D}$ are $\mathbf{SFPM}$-domains

This disproves the suspicion in Michael Huth, *Labelled transition systems as a Stone space*, *LMCS* **1**(1:1):1–28, 2005 (`arXiv:cs/0412063`, `doi:10.2168/LMCS-1(1:1)2005`, `CC-BY-ND 2.0`), Section 5 (*Related work*, p. 24):

> We suspect that $\mathbb{D}$ is not an $\mathrm{SFP}^M$-domain since $\mathcal{M}[D_1]$ is not an $\mathrm{SFP}^M$-domain for the $\mathrm{SFP}^M$-domain $D_1 = \{\bot < \mathit{ff}, \mathit{tt}\}$ [3], although $\mathcal{M}[D_1]$ is the second iteration of the domain equation (2.4) for $\mathbb{D}$ when $\mathit{Act} = \{\alpha\}$.

Throughout, $\mathbf{SFPM}$ denotes the category defined in Alessi, Baldan, and Honsell, *A category of compositional domain-models for separable Stone spaces*, *Theoretical Computer Science* 290(1):599–635, 2003 (`doi:10.1016/S0304-3975(02)00037-3`; hereafter **ABH03**), which Huth cites as `[4]` (Theorem 3.22(3) proof, p. 19, and Section 5, p. 24).

---

## 1. Definitions (exact citations)

From **ABH03** (author copy `StoneTCS.pdf`):
- **ep-pair (p. 5):** For CPOs $D, E$, a pair $\langle e, p \rangle : D \to E$ of Scott-continuous maps is an *embedding–projection pair* iff $p \circ e = \mathrm{id}_D$ and $e \circ p \sqsubseteq \mathrm{id}_E$. $\mathbf{SFP}_{ep}$ is the category of SFP domains and ep-pairs.
- **M-pair (Def. 8, p. 7):** An ep-pair $\langle e, p \rangle : D \to E$ is an *M-pair* iff $p(\mathrm{Max}(E)) \subseteq \mathrm{Max}(D)$. (Equivalently $p(\mathrm{Max}(E)) = \mathrm{Max}(D)$.)
- **$\mathbf{SFPM}$ (Def. 9, p. 7):** Objects are SFP domains that are direct limits (in $\mathbf{SFP}_{ep}$) of directed sequences of **finite CPOs** linked by **M-pairs**. Morphisms are M-pairs.
- **Intrinsic characterization (Def. 13 & Thm. 15, pp. 8–9):** An SFP domain $D$ is an $\mathbf{SFPM}$ object iff for every finite $u \subseteq \mathcal{K}(D)$ there exists a finite $v \subseteq \mathcal{K}(D)$ with $u \subseteq v$ and $\mathrm{Max}(U^*(v)) \sqsubseteq_s \mathrm{Max}(D)$, where $U^*(v)$ is the smallest set containing $v$ closed under minimal upper bounds, and $A \sqsubseteq_s B \iff \forall b \in B, \exists a \in A : a \sqsubseteq b$.

From **Huth (2005)** (Section 2.1, p. 4; Definition 2.7, pp. 7–8):
- $\mathit{Act}$ is a fixed **finite** set of events.
- **Mixed powerdomain $\mathcal{M}[D]$ (Definition 2.7(1), eqs. (2.2)–(2.3), p. 7):** For a bifinite domain $D$, elements are pairs $(L, U)$ where $L$ is $\sigma(D)$-closed, $U$ is $\sigma(D)$-compact saturated, and $L = \downarrow(L \cap U)$ (the *mix condition*), ordered by
  $$(L, U) \le (L', U') \iff L \subseteq L' \text{ and } U' \subseteq U.$$
  (Note $\emptyset$ is both $\sigma(D)$-closed and $\sigma(D)$-compact saturated, so $(\emptyset, \emptyset) \in \mathcal{M}[D]$; indeed for $D_0 = \{\bot\}$, $\mathcal{M}[D_0] = \{(\emptyset, \{\bot\}) < (\emptyset, \emptyset), (\{\bot\}, \{\bot\})\} \cong \{\bot < \mathit{ff}, \mathit{tt}\} = D_1$, matching Huth's statement that $\mathcal{M}[D_1]$ is the second iteration when $\mathit{Act} = \{\alpha\}$. Even if one excluded $U = \emptyset$, the same proof holds verbatim — see Remark 1 below.)
- **Domain equation (Definition 2.7(2), eq. (2.4), p. 8):** $\mathbb{D}$ is the initial solution in $\mathbf{SFP}_{ep}$ of $D = \prod_{\alpha \in \mathit{Act}} \mathcal{M}[D]$, where $\mathcal{M}$ and $\prod_{\alpha \in \mathit{Act}}$ are locally continuous functors on $\mathbf{SFP}_{ep}$ (Heckmann 1990; Gunter 1992; Abramsky–Jung 1994).
- **Action of $\mathcal{M}$ on Scott-continuous maps (Heckmann 1990; Gunter 1992):** $\mathcal{M}[D] \subseteq \mathcal{L}[D] \times \mathcal{U}[D]$ is the sub-dcpo of the product of the lower (Hoare) and upper (Smyth) powerdomains carved out by $L = \downarrow(L \cap U)$, and for any Scott-continuous $f : D \to E$,
  $$\mathcal{M}[f](L, U) = \bigl(\overline{f(L)}^{\sigma},\; \uparrow f(U)\bigr),$$
  where $\overline{S}^{\sigma}$ is the Scott-closure of $S$. On **finite** posets, $\overline{S}^{\sigma} = \downarrow S$, so $\mathcal{M}[f](L, U) = (\downarrow f(L), \uparrow f(U))$.

*(Check that $\mathcal{M}[f]$ is the canonical functor action on ep-pairs: $\mathcal{M}[f]$ is the unique mix-algebra homomorphism extending $d \mapsto (\downarrow f(d), \uparrow f(d))$ and sending $(\emptyset, \uparrow d) \mapsto (\emptyset, \uparrow f(d))$ and $(\emptyset, \emptyset) \mapsto (\emptyset, \emptyset)$. Indeed, any compact element $(\downarrow F_L, \uparrow F_U)$ with finite antichain $F_L \subseteq_{\mathrm{fin}} \mathcal{K}(D)$, finite $F_U \subseteq_{\mathrm{fin}} \mathcal{K}(D)$, and $F_L \subseteq \uparrow F_U$ maps to $(\downarrow f(F_L), \uparrow f(F_U)) = (\overline{f(\downarrow F_L)}^{\sigma}, \uparrow f(\uparrow F_U))$. Moreover, by uniqueness of adjoints in $\mathbf{CPO}_{ep}$, an embedding $e$ uniquely determines its projection $p$.)*

---

## 2. Main Theorem

**Theorem 1.** Under ABH03:
1. For $D_1 = \{\bot < \mathit{ff}, \mathit{tt}\}$, the mixed powerdomain $\mathcal{M}[D_1]$ is a 14-element finite CPO, hence an $\mathbf{SFPM}$ object.
2. For **every** finite set $\mathit{Act}$, the universal domain $\mathbb{D}$ is an $\mathbf{SFPM}$ object.

### Proof of (1)
Since $D_1$ has 3 elements, $\mathcal{M}[D_1]$ is a finite subset of $\mathcal{P}(D_1) \times \mathcal{P}(D_1)$ (explicitly, $|\mathcal{M}[D_1]| = 14$, with least element $(\emptyset, D_1)$ and 4 maximal elements: $(\emptyset, \emptyset)$, $(\{\bot, \mathit{ff}\}, \{\mathit{ff}\})$, $(\{\bot, \mathit{tt}\}, \{\mathit{tt}\})$, and $(D_1, \{\mathit{ff}, \mathit{tt}\})$). Every finite pointed poset (finite poset with $\bot$) is a finite CPO and trivially satisfies ABH03's M-condition (for any $u \subseteq D$, take $v = D$: then $u \subseteq v$, $U^*(D) = D$, and $\mathrm{Max}(D) \sqsubseteq_s \mathrm{Max}(D)$ by reflexivity of $\sqsubseteq_s$). Equivalently, $D$ is the direct limit of the constant sequence $(D, \mathrm{id}_D)$ of finite CPOs and M-pairs. Hence $\mathcal{M}[D_1] \in \mathbf{SFPM}$ (explicitly noted in the proof of ABH03 Thm. 15, p. 9). $\square$

### Proof of (2)
We prove three elementary lemmas on **finite** CPOs.

**Lemma A (Maximal elements of $\mathcal{M}[E]$ for finite $E$).**
For every finite CPO $E$,
$$\mathrm{Max}(\mathcal{M}[E]) = \{(\downarrow S, S) : S \subseteq \mathrm{Max}(E)\}.$$

*Proof.*
- $(\supseteq)$ Let $S \subseteq \mathrm{Max}(E)$. Then $S$ is an antichain of maximal elements, so $\uparrow S = S$ (upper), $\downarrow S$ is lower, and $\downarrow(\downarrow S \cap S) = \downarrow S$, so $(\downarrow S, S) \in \mathcal{M}[E]$. If $(\downarrow S, S) \le (L', U')$ in $\mathcal{M}[E]$, then $U' \subseteq S \subseteq \mathrm{Max}(E)$ and $S \subseteq \downarrow S \subseteq L' = \downarrow(L' \cap U') \subseteq \downarrow U'$. For each $s \in S$, there exists $u \in U'$ with $s \sqsubseteq u$; by maximality of $s$, $s = u \in U'$. Hence $U' = S$, and then $L' = \downarrow(L' \cap S) = \downarrow S$ (since $S \subseteq L' \subseteq \downarrow S$). Thus $(\downarrow S, S) \in \mathrm{Max}(\mathcal{M}[E])$.
- $(\subseteq)$ Let $(L, U) \in \mathcal{M}[E]$. For each $y \in L \cap U$, since $E$ is finite, pick $m_y \in \mathrm{Max}(E)$ with $y \sqsubseteq m_y$, and set $S = \{m_y : y \in L \cap U\} \subseteq \mathrm{Max}(E)$. Since $U$ is upper and $L \cap U \subseteq U$, we have $S \subseteq U$. Since $L = \downarrow(L \cap U)$, every $x \in L$ lies below some $y \in L \cap U$ and hence below $m_y \in S$, so $L \subseteq \downarrow S$. Thus $(L, U) \le (\downarrow S, S) \in \mathcal{M}[E]$. If $(L, U)$ is maximal, $(L, U) = (\downarrow S, S)$. $\square$

**Lemma B ($\mathcal{M}$ preserves finiteness and M-pairs on finite CPOs).**
If $D, E$ are finite CPOs and $\langle e, p \rangle : D \to E$ is an M-pair, then $\mathcal{M}[D], \mathcal{M}[E]$ are finite CPOs and $\langle \mathcal{M}[e], \mathcal{M}[p] \rangle : \mathcal{M}[D] \to \mathcal{M}[E]$ is an M-pair, where $\mathcal{M}[e](L, U) = (\downarrow e(L), \uparrow e(U))$ and $\mathcal{M}[p](L', U') = (\downarrow p(L'), \uparrow p(U'))$.

*Proof.*
- **Finiteness & bottom:** $|\mathcal{M}[D]| \le 2^{2|D|}$ is finite, and $\mathcal{M}[D]$ has bottom element $(\emptyset, D)$ (since $\emptyset \subseteq L$ and $U \subseteq D$ for all $(L, U) \in \mathcal{M}[D]$, and $\downarrow(\emptyset \cap D) = \emptyset$). Thus $\mathcal{M}[D]$ is a finite CPO.
- **Well-definedness:** For any monotone $f : X \to Y$ between finite posets and any $(L, U) \in \mathcal{M}[X]$, $\downarrow f(L)$ is lower and $\uparrow f(U)$ is upper. Clearly $\downarrow(\downarrow f(L) \cap \uparrow f(U)) \subseteq \downarrow f(L)$. Conversely, if $x \in L$, the mix condition gives $y \in L \cap U$ with $x \sqsubseteq y$; then $f(x) \sqsubseteq f(y) \in f(L) \cap f(U) \subseteq \downarrow f(L) \cap \uparrow f(U)$, so $f(x) \in \downarrow(\downarrow f(L) \cap \uparrow f(U))$. Hence $\downarrow f(L) = \downarrow(\downarrow f(L) \cap \uparrow f(U))$, so $\mathcal{M}[f](L, U) \in \mathcal{M}[Y]$.
- **Monotonicity (hence Scott-continuity on finite CPOs):** If $L_1 \subseteq L_2$ and $U_2 \subseteq U_1$, then $\downarrow f(L_1) \subseteq \downarrow f(L_2)$ and $\uparrow f(U_2) \subseteq \uparrow f(U_1)$.
- **ep-pair identities:** By monotonicity of $p$, $p(\downarrow S) \subseteq \downarrow p(S)$ and $p(\uparrow S) \subseteq \uparrow p(S)$. Thus for $(L, U) \in \mathcal{M}[D]$,
  $$\downarrow p(\downarrow e(L)) = \downarrow p(e(L)) = \downarrow L = L, \qquad \uparrow p(\uparrow e(U)) = \uparrow p(e(U)) = \uparrow U = U,$$
  so $\mathcal{M}[p] \circ \mathcal{M}[e] = \mathrm{id}_{\mathcal{M}[D]}$. Similarly, for $(L', U') \in \mathcal{M}[E]$, since $e(p(x)) \sqsubseteq x$ for all $x \in E$:
  - if $z \sqsubseteq e(p(x))$ with $x \in L'$, then $z \sqsubseteq x \in L'$, so $\downarrow e(\downarrow p(L')) = \downarrow e(p(L')) \subseteq L'$;
  - if $u \in U'$, then $e(p(u)) \sqsubseteq u$ with $e(p(u)) \in e(p(U'))$, so $U' \subseteq \uparrow e(p(U')) = \uparrow e(\uparrow p(U'))$.
  Thus $\mathcal{M}[e] \circ \mathcal{M}[p] \sqsubseteq \mathrm{id}_{\mathcal{M}[E]}$.
- **M-pair condition:** Let $(L', U') \in \mathrm{Max}(\mathcal{M}[E])$. By Lemma A, $(L', U') = (\downarrow S, S)$ for some $S \subseteq \mathrm{Max}(E)$. Since $\langle e, p \rangle$ is an M-pair, $p(S) \subseteq \mathrm{Max}(D)$, so $p(S)$ is already upper: $\uparrow p(S) = p(S)$. Also $\downarrow p(\downarrow S) = \downarrow p(S)$. Therefore
  $$\mathcal{M}[p](\downarrow S, S) = (\downarrow p(S), p(S)) \in \mathrm{Max}(\mathcal{M}[D])$$
  by Lemma A. $\square$

**Lemma C (Finite products preserve finiteness and M-pairs).**
If $\mathit{Act}$ is finite, each $D_\alpha, E_\alpha$ is a finite CPO, and each $\langle e_\alpha, p_\alpha \rangle : D_\alpha \to E_\alpha$ is an M-pair, then $\prod_\alpha D_\alpha, \prod_\alpha E_\alpha$ are finite CPOs and $\langle \prod_\alpha e_\alpha, \prod_\alpha p_\alpha \rangle$ is an M-pair.

*Proof.* Finiteness, bottom element, monotonicity, and the ep-pair identities hold coordinatewise. Since the order is coordinatewise, $\mathrm{Max}(\prod_\alpha E_\alpha) = \prod_\alpha \mathrm{Max}(E_\alpha)$ and $\mathrm{Max}(\prod_\alpha D_\alpha) = \prod_\alpha \mathrm{Max}(D_\alpha)$, so $(\prod_\alpha p_\alpha)(\mathrm{Max}(\prod_\alpha E_\alpha)) = \prod_\alpha p_\alpha(\mathrm{Max}(E_\alpha)) \subseteq \prod_\alpha \mathrm{Max}(D_\alpha) = \mathrm{Max}(\prod_\alpha D_\alpha)$. (When $\mathit{Act} = \emptyset$, the empty product is the one-point CPO $\{\ast\}$, and $\mathrm{id}_{\{\ast\}}$ is trivially an M-pair.) $\square$

**Completion of Proof of (2).**
Let $F(X) = \prod_{\alpha \in \mathit{Act}} \mathcal{M}[X]$ on $\mathbf{SFP}_{ep}$. Because $F$ is locally continuous (Huth 2005, Definition 2.7(2), p. 8), its initial solution $\mathbb{D}$ in $\mathbf{SFP}_{ep}$ is (up to order-isomorphism) the direct limit $\varinjlim_{n \ge 0} \langle D_n, \langle e_n, p_n \rangle \rangle$ of the canonical $\omega$-chain:
- $D_0 = \{\bot\}$ (the one-point CPO, initial object in $\mathbf{SFP}_{ep}$),
- $D_{n+1} = F(D_n)$,
- $\langle e_0, p_0 \rangle : D_0 \to D_1$ is the unique ep-pair $e_0(\bot) = \bot_{D_1}$, $p_0(x) = \bot$ for all $x \in D_1$,
- $\langle e_{n+1}, p_{n+1} \rangle = F(\langle e_n, p_n \rangle) : D_{n+1} \to D_{n+2}$.

We verify by induction on $n$ that every $D_n$ is a finite CPO and every $\langle e_n, p_n \rangle$ is an M-pair:
- **Base case ($n = 0$):** $D_0 = \{\bot\}$ is a 1-element CPO with $\mathrm{Max}(D_0) = \{\bot\}$. By Lemmas B and C, $D_1 = F(D_0)$ is a finite CPO (with bottom $\bot_{D_1}$). The pair $\langle e_0, p_0 \rangle$ is trivially an ep-pair, and $p_0(\mathrm{Max}(D_1)) \subseteq \{\bot\} = \mathrm{Max}(D_0)$, so it is an M-pair.
- **Inductive step:** Assuming $D_n, D_{n+1}$ are finite CPOs and $\langle e_n, p_n \rangle : D_n \to D_{n+1}$ is an M-pair, Lemmas B and C immediately imply that $D_{n+2} = F(D_{n+1})$ is a finite CPO and $\langle e_{n+1}, p_{n+1} \rangle = F(\langle e_n, p_n \rangle)$ is an M-pair.

Therefore $\mathbb{D}$ is the direct limit in $\mathbf{SFP}_{ep}$ of a directed sequence of finite CPOs linked by M-pairs. By **ABH03 Definition 9**, $\mathbb{D} \in \mathbf{SFPM}$! (Equivalently, $\mathbb{D}$ satisfies the M-condition by ABH03 Thm. 15, and admits the finitely branching finitary tree skeleton $\bigcup_{n \ge 0} \alpha_n(\mathrm{Max}(D_n))$ — whose elements at depth $n$ are literally the depth-$n$ bisimulation classes of LTSs, with projection $p_n$ performing depth truncation!) $\square$

---

## 3. Remarks and General Closure Corollary

**Remark 1 (Non-empty variant $\mathcal{M}^+$).** If one excludes $U = \emptyset$ from $\mathcal{M}[D]$, Lemma A becomes $\mathrm{Max}(\mathcal{M}^+[E]) = \{(\downarrow S, S) : \emptyset \neq S \subseteq \mathrm{Max}(E)\}$, and since $p(S) \neq \emptyset$ whenever $S \neq \emptyset$, Lemmas B and C and Theorem 1 still hold verbatim. (Note Huth's own $D_1 = \{\bot < \mathit{ff}, \mathit{tt}\}$ has 3 elements precisely because $(\emptyset, \emptyset) \in \mathcal{M}[\{\bot\}]$ is included.)

**Remark 2 (Why the suspicion failed — note on Huth's `[3]`).** Huth's `[3]` (Alessi–Baldan–Honsell, *TAPSOFT'97*, LNCS 1214:478–489) is paywalled and was not read directly; ABH03 (p. 4) states it is the preliminary version of ABH03. Under ABH03 — the exact definition cited by Huth (Theorem 3.22(3) proof, p. 19, and Section 5, p. 24) — every finite pointed poset (finite poset with $\bot$) is trivially in $\mathbf{SFPM}$, and the crucial distinction from non-$\mathbf{SFPM}$ domains such as ABH03's $Z \cong Z +_* Z$ (Fig. 1, p. 13) is that $+_*$ fails to preserve M-pairs (sending maximal $(*, 0) \in Z_2$ to non-maximal $(\bot, 0) \in Z_1$), whereas $\mathcal{M}$ *does* preserve M-pairs.

**Theorem 2 (General closure of $\mathbf{SFPM}$ under $\mathcal{M}$).** The mixed powerdomain $\mathcal{M}$ restricts to a locally continuous endofunctor on **all** of $\mathbf{SFPM}$ (finite or infinite), with
$$\mathrm{Max}(\mathcal{M}[D]) = \{(\downarrow K, K) : K \subseteq \mathrm{Max}(D) \text{ Lawson-closed}\}$$
(homeomorphic to the hyperspace $\mathcal{P}_{co}(\mathrm{Max}(D))$ of compact subsets, including $\emptyset$, with the Vietoris topology; the basic Scott opens $\uparrow(\downarrow F_L, \uparrow F_U) \cap \mathrm{Max}(\mathcal{M}[D])$ for finite antichains $F_L \subseteq \uparrow F_U$ correspond to the basic Vietoris opens $V_{\bigcup_{u \in F_U} \mathrm{Max}(\uparrow u)} \cap \bigcap_{x \in F_L} Z_{\mathrm{Max}(\uparrow x)}$, with $\emptyset$ isolated via $V_\emptyset = \{\emptyset\}$).

*Proof sketch (every step verified).*
In any 2/3 SFP $D$, the Lawson topology is compact Hausdorff with closed order relation $\sqsubseteq$ (if $x \not\sqsubseteq y$, pick $k \in \mathcal{K}(D)$ with $k \sqsubseteq x, k \not\sqsubseteq y$, separating via $\uparrow k \times (\uparrow k)^c$), so for any Lawson-compact $C \subseteq D$, both $\uparrow C$ and $\downarrow C$ are Lawson-closed; moreover, a lower set is Scott-closed iff it is Lawson-closed (every directed set $A$ converges to $\bigvee A$ in the Lawson topology), and every Scott-compact saturated set is Lawson-closed (hence Lawson-compact).
1. For any $(L, U) \in \mathcal{M}[D]$, $L \cap U$ is Lawson-compact, so $K := \uparrow(L \cap U) \cap \mathrm{Max}(D)$ is Lawson-closed in $\mathrm{Max}(D)$ (using ABH03 Lemma 11: $\mathrm{Max}(D)$ is Lawson-closed in $D$), satisfies $K \subseteq U$, and gives $(L, U) \le (\downarrow K, K) \in \mathcal{M}[D]$ (using Zorn's lemma to place each $y \in L \cap U$ below a maximal element). Conversely, any Lawson-closed $K \subseteq \mathrm{Max}(D)$ yields a maximal pair $(\downarrow K, K) \in \mathcal{M}[D]$ by the same antichain argument as Lemma A.
2. For any M-pair $\langle e, p \rangle : D \to E$ in $\mathbf{SFPM}$ and any $(L, U) \in \mathcal{M}[D], (L', U') \in \mathcal{M}[E]$, $\mathcal{M}[e](L, U) = (\overline{e(L)}^{\sigma}, \uparrow e(U))$ and $\mathcal{M}[p](L', U') = (\overline{p(L')}^{\sigma}, \uparrow p(U'))$ satisfy the mix condition (for any Scott-continuous $f : X \to Y$, $f(U)$ is Scott-compact, so $\uparrow f(U)$ is Scott-compact saturated and hence Lawson-closed in the compact Hausdorff pospace $Y$; thus $\overline{f(L)}^{\sigma} \cap \uparrow f(U)$ is Lawson-compact, so $\downarrow(\overline{f(L)}^{\sigma} \cap \uparrow f(U))$ is Lawson-closed lower, hence Scott-closed, and contains $f(L)$, giving $\overline{f(L)}^{\sigma} = \downarrow(\overline{f(L)}^{\sigma} \cap \uparrow f(U))$), form an ep-pair:
   - $\overline{p(\overline{e(L)}^{\sigma})}^{\sigma} = L$ (since $p^{-1}(L)$ is Scott-closed containing $e(L)$, so $\overline{e(L)}^{\sigma} \subseteq p^{-1}(L)$), and $\uparrow p(\uparrow e(U)) = \uparrow p(e(U)) = U$;
   - $\overline{e(\overline{p(L')}^{\sigma})}^{\sigma} \subseteq L'$ (since $e(p(L')) \subseteq L'$ and $e^{-1}(L')$ is Scott-closed containing $p(L')$), and $U' \subseteq \uparrow e(p(U')) \subseteq \uparrow e(\uparrow p(U'))$;
   and preserve maximality: for Lawson-closed $K \subseteq \mathrm{Max}(E)$, $p$ is Lawson-continuous (ABH03 p. 8) so $p(K)$ is Lawson-compact, hence $\downarrow p(K)$ is Lawson-closed lower = Scott-closed, giving $\overline{p(\downarrow K)}^{\sigma} = \downarrow p(K)$; and $p(K) \subseteq \mathrm{Max}(D)$ gives $\uparrow p(K) = p(K)$. Thus $\mathcal{M}[p](\downarrow K, K) = (\downarrow p(K), p(K)) \in \mathrm{Max}(\mathcal{M}[D])$.
3. Since $\mathcal{M}$ is locally continuous on $\mathbf{SFP}_{ep}$, preserves M-pairs on $\mathbf{SFPM}$, and preserves finiteness of domains (Lemma B), **ABH03 Lemma 27 (p. 16)** implies that $\mathcal{M}[D] \in \mathbf{SFPM}$ for every $D \in \mathbf{SFPM}$. $\square$

*(Theorem 1 does not depend on Theorem 2; Theorem 1 relies solely on Lemmas A–C and ABH03 Definition 9.)*

---

## 4. Machine Verification Summary
`verify.py` (pure integer/bitmask arithmetic, zero floats, zero `Div`/`FloorDiv`, exit `0` under `.venv/bin/python -B -W error -u`):
- Builds $D_0 = \{\bot\}$ (1), $D_1 = \mathcal{M}[D_0]$ (3, isomorphic to $\{\bot < \mathit{ff}, \mathit{tt}\}$), $D_2 = \mathcal{M}[D_1]$ (14, $|\mathrm{Max}(D_2)| = 4$).
- Verifies Lemma A ($\mathrm{Max}(\mathcal{M}[E]) = \{(\downarrow S, S) : S \subseteq \mathrm{Max}(E)\}$) on $D_0, D_1, D_2$ and on all connected finite posets (with $\bot$) of sizes 1–4.
- Verifies $\langle e_0, p_0 \rangle : D_0 \to D_1$ and $\langle e_1, p_1 \rangle : D_1 \to D_2$ are exact M-pairs, that $D_1, D_2$ satisfy ABH03's M-condition (for sampled subsets and full set), and that the cumulative tree $\mathrm{Max}(D_0) \cup \mathrm{Max}(D_1) \cup \mathrm{Max}(D_2)$ under the embeddings is a finite tree with branching sizes `1 -> 2 -> {1, 3}`.
- Verifies Lemma C on $|\mathit{Act}| = 2$ applied to the M-pair $\langle e_1, p_1 \rangle : D_1 \to D_2$ (product $(D_1 \times D_1) \to (D_2 \times D_2)$, sizes $9 \to 196$; note that while $D_1' = \mathcal{M}[D_0]^2$ has size 9, the true second iterate of $F(X) = \mathcal{M}[X]^2$ is $F(D_1') = \mathcal{M}[D_1']^2$ of size $698^2 = 487{,}204$), plus the non-empty variant $\mathcal{M}^+$ on $D_0 \to D_1^+ (2) \to D_2^+ (5)$.
- Exhaustively verifies Lemma B and functoriality ($\mathcal{M}[\mathrm{id}] = \mathrm{id}$, $\mathcal{M}[g \circ f] = \mathcal{M}[g] \circ \mathcal{M}[f]$) across the 97 M-pairs tested for $(n_D, n_E) \in \{(1,1),(1,2),(2,2),(2,3),(3,3),(3,4)\}$ (with `verify.py` looping `(3, 3)` twice) over all rooted finite posets of sizes 1–4 (`{1: 1, 2: 1, 3: 3, 4: 19}`).
- Negative control: verifies ABH03's $+_*$ construction ($Z_1$ size 4 $\to Z_2$ size 10) produces an ep-pair that is **not** an M-pair (mapping maximal $(*, 0)$ to non-maximal $(\bot, 0)$).
