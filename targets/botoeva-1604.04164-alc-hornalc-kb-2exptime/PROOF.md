# Exact Complexity of `ALC`-to-`Horn-ALC` KB `CQ`/`UCQ` Query Entailment

## Theorem

**Theorem.** *Given an $\mathcal{ALC}$ knowledge base $\mathcal{K}_1 = (\mathcal{T}_1, \mathcal{A}_1)$, a $\mathrm{Horn}\text{-}\mathcal{ALC}$ knowledge base $\mathcal{K}_2 = (\mathcal{T}_2, \mathcal{A}_2)$, and a signature $\Sigma$ of concept and role names, deciding whether $\mathcal{K}_1$ $\Sigma$-$\mathrm{CQ}$ entails $\mathcal{K}_2$ (equivalently, $\Sigma$-$\mathrm{UCQ}$ entails $\mathcal{K}_2$) is $\mathsf{2EXPTIME}$-complete. Hardness holds already when $\mathcal{K}_1$ and $\mathcal{K}_2$ are both consistent, share the single-assertion ABox $\mathcal{A}_1 = \mathcal{A}_2 = \{\mathrm{Init}(a)\}$, use only two role names $\{R, S\}$ with $\Sigma$ of constant size, and holds for both unrestricted and finite-model entailment.*

This closes the `\ALC to \hALC`, `CQ`/`UCQ` cell (`≤ 2ExpTime` in the extended version, `?` in the *IJCAI 2016* short version) of Figure `\ref{table:kb}` in Botoeva, Lutz, Ryzhikov, Wolter, and Zakharyaschev, `arXiv:1604.04164v2` (`cs.LO`, *IJCAI 2016*; journal version `arXiv:1902.00014`, *Artif. Intell.* **272**:1–51, July 2019, `doi:10.1016/j.artint.2018.09.003`).

*(Scope note: The separate `rCQ`/`rUCQ` row for `\ALC to \hALC` in Figure `\ref{table:kb}` and the `\ALC and \EL` column of `1902.00014` Table 1 are not addressed here. Also note that `1902.00014/1-introduction.tex` L291–292 asserts in prose that `(r)CQ`/`(r)UCQ` entailment of `Horn-ALC` KBs by `ALC` KBs "is 2ExpTime-complete" without proof—its KB lower bound `5-ucq-kbs.tex` L884–889 uses non-Horn disjunctions `⊔` in $\mathcal{T}_2$, and `7-horn-tboxes.tex` proves TBox lower bounds only. The construction below supplies the first self-contained proof for the `CQ`/`UCQ` KB cell.)*

---

## 1. Upper Bound and `CQ`/`UCQ` Equivalence

- **Upper bound (`in 2EXPTIME`).** Every $\mathrm{Horn}\text{-}\mathcal{ALC}$ KB is an $\mathcal{ALC}$ KB, so $\Sigma$-$\mathrm{UCQ}$ entailment of $\mathcal{K}_2$ by $\mathcal{K}_1$ is in $\mathsf{2EXPTIME}$ by Theorem `\ref{thm:ucq}` of `arXiv:1604.04164v2` (Theorem 14 / Section 5 of `arXiv:1902.00014`).
- **Coincidence of `CQ` and `UCQ`.** By Theorem `\ref{UCQtoCQ}` of `arXiv:1604.04164v2`, for any $\mathcal{ALC}$ KB $\mathcal{K}_1$ and $\mathrm{Horn}\text{-}\mathcal{ALC}$ KB $\mathcal{K}_2$, $\mathcal{K}_1$ $\Sigma$-$\mathrm{UCQ}$ entails $\mathcal{K}_2$ iff $\mathcal{K}_1$ $\Sigma$-$\mathrm{CQ}$ entails $\mathcal{K}_2$.
- **Homomorphism criterion.** Since $\mathcal{K}_2$ is $\mathrm{Horn}\text{-}\mathcal{ALC}$, it admits a single canonical model $\mathcal{I}_{\mathcal{K}_2}$ forming a complete singleton class $\{\mathcal{I}_{\mathcal{K}_2}\}$ for $\mathcal{K}_2$. In our reduction below, $\mathcal{I}_{\mathcal{K}_2}$ is **finite**, so by Theorem `\ref{crit:KB}`(1) (and Theorem `\ref{UCQtoCQ}`),
  $$\mathcal{K}_1 \text{ does not } \Sigma\text{-}\mathrm{CQ}/\mathrm{UCQ} \text{ entail } \mathcal{K}_2 \iff \exists \text{ model } \mathcal{I}_1 \models \mathcal{K}_1 \text{ with no } \Sigma\text{-homomorphism } h : \mathcal{I}_{\mathcal{K}_2} \to \mathcal{I}_1 \text{ fixing } a.$$
  *(Note: We verify directly that for finite $\mathcal{I}_{\mathcal{K}_2}$ this equivalence holds verbatim without needing Theorem `\ref{UCQtoCQ}` or `\ref{crit:KB}` as black boxes: if $\mathcal{I}_1 \models \mathcal{K}_1$ admits no $\Sigma$-homomorphism from $\mathcal{I}_{\mathcal{K}_2}$, let $q$ be the Boolean $\Sigma$-CQ whose atoms are all $\Sigma$-concept assertions $A(x)$ and $\Sigma$-role assertions $R(x,y)$ holding in $\mathcal{I}_{\mathcal{K}_2}$, with all elements of $\Delta^{\mathcal{I}_{\mathcal{K}_2}} \setminus \{a\}$ existentially quantified and $a$ as answer variable [or unquantified constant; equivalently, $q(x)$ with answer variable $x$ mapped to $a$]. Then $\mathcal{K}_2 \models q(a)$ since $\mathcal{I}_{\mathcal{K}_2}$ is complete for $\mathcal{K}_2$ and $\mathcal{I}_{\mathcal{K}_2} \models q(a)$, whereas $\mathcal{I}_1 \not\models q(a)$ because any match of $q(a)$ in $\mathcal{I}_1$ is precisely a $\Sigma$-homomorphism $\mathcal{I}_{\mathcal{K}_2} \to \mathcal{I}_1$ fixing $a$! Conversely, if $\mathcal{I}_1 \models \mathcal{K}_1$ admits a $\Sigma$-homomorphism $h : \mathcal{I}_{\mathcal{K}_2} \to \mathcal{I}_1$ fixing $a$, then for every $\Sigma$-UCQ $q(\mathbf{x})$ and tuple $\mathbf{b}$ from $\mathrm{ind}(\mathcal{K}_2) = \{a\}$, $\mathcal{K}_2 \models q(\mathbf{b})$ implies $\mathcal{I}_{\mathcal{K}_2} \models q(\mathbf{b})$, whose witnessing match composes with $h$ to yield $\mathcal{I}_1 \models q(\mathbf{b})$.)*

---

## 2. Polynomial-Time Reduction from `AEXPSPACE` (`= 2EXPTIME`)

By Chandra, Kozen, and Stockmeyer (*J. ACM* **28**(1):114–133, 1981, `doi:10.1145/322234.322243`), $\mathsf{2EXPTIME} = \mathsf{AEXPSPACE}$. Let $M = (Q, \Sigma_{\mathrm{in}}, \Gamma, q_0, \Delta)$ be an alternating Turing machine (ATM) deciding a $\mathsf{2EXPTIME}$-complete language $L$ in space $2^{p(n)}$ on inputs of length $n$, where:
- $Q = Q_\exists \uplus Q_\forall \uplus \{q_a, q_r\}$ (accepting state $q_a$, rejecting state $q_r$);
- $\Sigma_{\mathrm{in}} \subseteq \Gamma$, blank symbol $\square \in \Gamma$;
- $\Delta \subseteq (Q \setminus \{q_a, q_r\}) \times \Gamma \times Q \times \Gamma \times \{L, R\}$;
- w.l.o.g. $q_0 \in Q_\exists \cup Q_\forall$, $|\Delta(q, \sigma)| = 2$ for every $(q, \sigma) \in (Q_\exists \cup Q_\forall) \times \Gamma$ (duplicating a transition if needed), and on input $w = w_0 \cdots w_{n-1} \in \Sigma_{\mathrm{in}}^n$ ($n \ge 1$), $M$ never attempts to move left from cell $0$ or right from cell $2^{p(n)} - 1$.

*(For halting/acyclic termination in arbitrary—possibly infinite or cyclic—models of $\mathcal{K}_1$, we attach a $2^m$-digit base-$B$ step clock directly to the tape cells!)*

### 2.1 Parameters and Clock-Extended Tape Alphabet

Fix:
- $m := \max\bigl(p(n),\, \lceil \log_2(\max(n+1, |Q|)) \rceil,\, 1\bigr)$ (polynomial in $n$; satisfies $2^m \ge n + 1$, $2^m \ge |Q|$, and $2^m + 1 \le 2^{m+1} - 1$);
- constant clock base $B := 4 |\Gamma|$ (note $B \ge 4$ since $|\Gamma| \ge 1$; if $|\Gamma| = 1$, $B = 4$ still works).

**Lemma 1 (Clock Bound).** *If $M$ accepts $w$ in space $2^m$, then $M$ admits a finite accepting computation tree on $w$ in which every root-to-leaf path has at most $B^{2^m} - 1$ transitions (i.e., at most $B^{2^m}$ configurations).*

*Proof.* Take an accepting computation tree of $M$ on $w$ of minimal height. No configuration can repeat along any root-to-leaf path (otherwise replacing the upper occurrence's subtree with the lower occurrence's subtree strictly reduces height while preserving acceptance). The total number of distinct configurations of $M$ on $2^m$ tape cells is $|Q| \cdot 2^m \cdot |\Gamma|^{2^m}$. Since $|Q| \le 2^m$ and $2^m < 2^{2^m}$ for all $m \ge 1$,
$$|Q| \cdot 2^m \cdot |\Gamma|^{2^m} \le (2^m)^2 \cdot |\Gamma|^{2^m} < (2^{2^m})^2 \cdot |\Gamma|^{2^m} = (4|\Gamma|)^{2^m} = B^{2^m}.$$
Hence every root-to-leaf path contains at most $B^{2^m} - 1$ configurations (fewer than $B^{2^m}$), so at most $B^{2^m} - 1$ transitions. $\square$

Define:
- $\Gamma_{\mathrm{tape}} := \Gamma \cup (Q \times \Gamma)$ (cell content: either a tape symbol $\sigma$ without head, or $(q, \sigma)$ with head in state $q$);
- $\Gamma_{\mathrm{all}} := \Gamma_{\mathrm{tape}} \times \{0, 1, \dots, B - 1\}$ (pairing each tape cell with its base-$B$ clock digit $t$);
- $k := |\Gamma_{\mathrm{all}}| = B(|\Gamma| + |Q||\Gamma|) \ge 4$ (a fixed constant depending only on $M$), and enumerate $\Gamma_{\mathrm{all}} = \{\alpha_0, \dots, \alpha_{k-1}\}$.

A configuration $v$ with clock value $\mathrm{clk}(v) = \sum_{j=0}^{2^m-1} t_j B^j \in [0, B^{2^m} - 1]$ is encoded by $2^m$ cells $c_0, \dots, c_{2^m-1}$ where $c_j$ carries $\alpha = (u_j, t_j) \in \Gamma_{\mathrm{all}}$.

### 2.2 Signature and ABoxes

- **Signature:** $\Sigma := \{R\} \cup \{A_\alpha, B_\alpha \mid \alpha \in \Gamma_{\mathrm{all}}\}$ (size $1 + 2k = O(1)$).
- **Non-$\Sigma$ role:** $S$ (used only in $\mathcal{T}_2$). All other concept names below are outside $\Sigma$.
- **ABoxes:** $\mathcal{A}_1 := \{\mathrm{Init}(a)\}$ and $\mathcal{A}_2 := \{\mathrm{Init}(a)\}$ (identical single-assertion ABox).

### 2.3 The $\mathrm{Horn}\text{-}\mathcal{ALC}$ TBox $\mathcal{T}_2$ (Defect-Tree Generator)

We encode a binary counter $D^\ell$ with $m + 1$ bit pairs $(D^\ell_i, \overline{D}^\ell_i)$ for $i \in \{0, \dots, m\}$ (bit $0$ is LSB) that counts from $0$ to $2^m + 1$. Note that in binary, $2^m + 1$ has bit $m = 1$, bit $0 = 1$, and bits $1, \dots, m-1 = 0$; starting from $0$ and halting the first time both bit $m = 1$ and bit $0 = 1$ stops at value exactly $2^m + 1$ (since $2^m$ has bit $0 = 0$ and all values $< 2^m$ have bit $m = 0$).

Let $\mathcal{T}_2$ consist of the following pure $\mathrm{Horn}\text{-}\mathcal{ALC}$ concept inclusions (no $\sqcup$, no $\neg$, no $\bot$):
1. $\mathrm{Init} \sqsubseteq \exists S.\, U$,
2. For each $\ell \in \{0, \dots, k-1\}$:
   - $U \sqsubseteq \exists R.\, W_\ell$,
   - $W_\ell \sqsubseteq A_{\alpha_\ell}$, $\quad W_\ell \sqsubseteq H^\ell$, $\quad W_\ell \sqsubseteq \overline{D}^\ell_i$ for all $i \in \{0, \dots, m\}$,
   - $H^\ell \sqcap \overline{D}^\ell_m \sqsubseteq \exists R.\, H^\ell$, $\quad H^\ell \sqcap D^\ell_m \sqcap \overline{D}^\ell_0 \sqsubseteq \exists R.\, H^\ell$,
   - For each $i \in \{0, \dots, m\}$:
     - $H^\ell \sqcap D^\ell_i \sqcap \bigsqcap_{j < i} D^\ell_j \sqsubseteq \forall R.\, \overline{D}^\ell_i$,
     - $H^\ell \sqcap \overline{D}^\ell_i \sqcap \bigsqcap_{j < i} D^\ell_j \sqsubseteq \forall R.\, D^\ell_i$,
     - For each $j < i$:
       - $H^\ell \sqcap D^\ell_i \sqcap \overline{D}^\ell_j \sqsubseteq \forall R.\, D^\ell_i$,
       - $H^\ell \sqcap \overline{D}^\ell_i \sqcap \overline{D}^\ell_j \sqsubseteq \forall R.\, \overline{D}^\ell_i$,
   - $H^\ell \sqcap D^\ell_m \sqcap D^\ell_0 \sqsubseteq B_{\alpha_\ell}$.

*(For $i = 0$, the empty conjunction $\bigsqcap_{j < 0} D^\ell_j$ is $\top$, so $H^\ell \sqcap D^\ell_0 \sqsubseteq \forall R.\, \overline{D}^\ell_0$ and $H^\ell \sqcap \overline{D}^\ell_0 \sqsubseteq \forall R.\, D^\ell_0$.)*

**Structure of $\mathcal{I}_{\mathcal{K}_2}$.** $\mathcal{T}_2$ has no $\bot$ and no $\sqcup$, so $\mathcal{K}_2 = (\mathcal{T}_2, \{\mathrm{Init}(a)\})$ is consistent, and its canonical model $\mathcal{I}_{\mathcal{K}_2}$ is the **finite** ditree of size $2 + k(2^m + 2)$ consisting of:
- root $a$ (satisfying $\mathrm{Init}$), with a single $S$-edge to $u$ (satisfying $U$);
- $k$ disjoint $R$-chains $w_{\ell, 0} \xrightarrow{R} w_{\ell, 1} \xrightarrow{R} \cdots \xrightarrow{R} w_{\ell, 2^m + 1}$ ($\ell = 0, \dots, k-1$) with an $R$-edge $u \xrightarrow{R} w_{\ell, 0}$.
On $\Sigma$-symbols, the exact interpretation in $\mathcal{I}_{\mathcal{K}_2}$ is:
- $A_{\alpha_\ell}^{\mathcal{I}_{\mathcal{K}_2}} = \{w_{\ell, 0}\}$ for each $\ell \in \{0, \dots, k-1\}$;
- $B_{\alpha_\ell}^{\mathcal{I}_{\mathcal{K}_2}} = \{w_{\ell, 2^m + 1}\}$ for each $\ell \in \{0, \dots, k-1\}$;
- $R^{\mathcal{I}_{\mathcal{K}_2}} = \{(u, w_{\ell, 0})\} \cup \{(w_{\ell, s}, w_{\ell, s+1}) \mid 0 \le s \le 2^m\}$.

Let $\mathcal{D}$ denote the $\Sigma$-reduct of the subtree of $\mathcal{I}_{\mathcal{K}_2}$ rooted at $u$. Because $S \notin \Sigma$ and $a$ carries no $\Sigma$-concept and no outgoing $\Sigma$-role, for any interpretation $\mathcal{I}_1$ with $a \in \Delta^{\mathcal{I}_1}$:
$$\text{there is a } \Sigma\text{-homomorphism } h : \mathcal{I}_{\mathcal{K}_2} \to \mathcal{I}_1 \text{ fixing } a \iff \text{there is a } \Sigma\text{-homomorphism } h : \mathcal{D} \to \mathcal{I}_1.$$

### 2.4 The $\mathcal{ALC}$ TBox $\mathcal{T}_1$

Every $\mathcal{ALC}$ concept inclusion below uses only role $R$, Boolean connectives, $\exists R$, and $\forall R$. We abbreviate $(P = j)$ for the conjunction over $\{P_i, \overline{P}_i \mid 0 \le i < m\}$ encoding $j \in [0, 2^m - 1]$ in binary ($P_0$ LSB), $\mathrm{LastPos} := P_0 \sqcap \cdots \sqcap P_{m-1}$ (encoding $P = 2^m - 1$), and $C \sqcap D \sqsubseteq \bot$ for unsatisfiability.

**(A) Root switch (ensuring $\mathcal{K}_1$ is always consistent).**
- $\mathrm{Init} \sqsubseteq \mathrm{Run} \sqcup \mathrm{Fail}$,
- $\mathrm{Run} \sqsubseteq \mathrm{Gen} \sqcap \exists R.\,\mathrm{Cell} \sqcap \forall R.\bigl(\neg \mathrm{Cell} \sqcup (\overline{P}_0 \sqcap \cdots \sqcap \overline{P}_{m-1} \sqcap \mathrm{InitCfg} \sqcap \mathrm{NoHead})\bigr)$,
- $\mathrm{Fail} \sqsubseteq \exists R.\, \mathrm{Fail}_D$,
- $\mathrm{Fail}_D \sqsubseteq \bigsqcap_{\ell=0}^{k-1} \exists R.\, V_\ell$ *(embedding a full copy of $\mathcal{D}$ whenever $\mathrm{Fail}$ is chosen).*

**(B) Disjointness and cell symbol decoding.**
- $\mathrm{Cell} \sqsubseteq \neg \mathrm{Mid}$, $\quad G^\ell \sqsubseteq \neg \mathrm{Cell} \sqcap \neg \mathrm{Mid}$ for all $\ell \in \{0, \dots, k-1\}$,
- $\mathrm{Cell} \sqsubseteq \bigsqcup_{\alpha \in \Gamma_{\mathrm{all}}} A_\alpha$, $\quad A_\alpha \sqcap A_\beta \sqsubseteq \bot$ ($\alpha \ne \beta$),
- $\mathrm{Cell} \sqsubseteq \bigsqcup_{\beta \in \Gamma_{\mathrm{all}}} A'_\beta$, $\quad A'_\beta \sqcap A'_{\beta'} \sqsubseteq \bot$ ($\beta \ne \beta'$),
- For each $\alpha = (u, t) \in \Gamma_{\mathrm{all}}$:
  - $\mathrm{Cell} \sqcap A_\alpha \sqsubseteq \mathrm{CurTape}_u \sqcap \mathrm{CurClk}_t$, $\quad \mathrm{Cell} \sqcap A'_\alpha \sqsubseteq \mathrm{PrevTape}_u \sqcap \mathrm{PrevClk}_t$,
  - If $u = \sigma \in \Gamma$, $\mathrm{Cell} \sqcap A_\alpha \sqsubseteq \mathrm{CurNoHead}$; if $u = (q, \sigma) \in Q \times \Gamma$, $\mathrm{Cell} \sqcap A_\alpha \sqsubseteq \mathrm{CurHead}_{q,\sigma}$,
- Pairwise disjointness for $\{\mathrm{CurTape}_u\}$, $\{\mathrm{PrevTape}_u\}$, $\{\mathrm{CurClk}_t\}$, $\{\mathrm{PrevClk}_t\}$, $\{\mathrm{Left}_x \mid x \in \Gamma_{\mathrm{tape}} \cup \{\mathrm{wall}\}\}$, $\{\mathrm{Right}_x \mid x \in \Gamma_{\mathrm{tape}} \cup \{\mathrm{wall}\}\}$, $\{\mathrm{Plan}_{q',\tau,d}\}$, $\{\mathrm{Carry}_0, \mathrm{Carry}_1\}$, $\{P_i, \overline{P}_i\}$ (for each $i$), $\{\mathrm{NoHead}\} \cup \{\mathrm{SawHead}_{q,\sigma}\}$, and $\{C^\ell_i, \overline{C}^\ell_i\}$ (for each $\ell, i$).
- *(Defect-marker implication)* $\mathrm{Cell} \sqcap A'_\beta \sqsubseteq B_\alpha$ for all distinct $\alpha, \beta \in \Gamma_{\mathrm{all}}$.

**(C) Copying-defect counter gadgets (the `k - 1` complement branches).**
- $\mathrm{Mid} \sqsubseteq \mathrm{Gen}$, $\quad \mathrm{Cell} \sqcap \neg \mathrm{LastPos} \sqsubseteq \mathrm{Gen}$,
- $\mathrm{Gen} \sqsubseteq \exists R.\,\mathrm{Cell} \sqcap \forall R.\,\neg \mathrm{Mid}$,
- $\exists R.\,(\mathrm{Cell} \sqcap A_{\alpha_i}) \sqcap \exists R.\,(\mathrm{Cell} \sqcap A_{\alpha_j}) \sqsubseteq \bot$ for all $i \ne j$,
- $\mathrm{Gen} \sqcap \exists R.\,(\mathrm{Cell} \sqcap A_{\alpha_i}) \sqsubseteq \bigsqcap_{\ell \in \{0,\dots,k-1\}\setminus\{i\}} \exists R.\, V_\ell$ for each $i \in \{0, \dots, k-1\}$,
- For each $\ell \in \{0, \dots, k-1\}$:
  - $V_\ell \sqsubseteq A_{\alpha_\ell} \sqcap G^\ell \sqcap \overline{C}^\ell_0 \sqcap \cdots \sqcap \overline{C}^\ell_m$,
  - Exact same $m+1$-bit counter axioms as in $\mathcal{T}_2$ (with $G^\ell, C^\ell_i, \overline{C}^\ell_i$ in place of $H^\ell, D^\ell_i, \overline{D}^\ell_i$), stopping at $C^\ell = 2^m + 1$ and deriving $B_{\alpha_\ell}$ via $G^\ell \sqcap C^\ell_m \sqcap C^\ell_0 \sqsubseteq B_{\alpha_\ell}$.

*(Notice: every `∀ R` rule of the computation tree below is guarded by `¬Cell ⊔ ·`, so it never constrains `G^ℓ` gadget children or `Mid` nodes! And `Cell ⊓ LastPos` does not carry `Gen` and has `Cell ⊓ LastPos ⊑ ∀ R. ¬Cell`.)*

**(D) Position counter $P$ (`0` to `2^m - 1`) and `InitCfg`.**
- $\mathrm{Mid} \sqsubseteq \forall R.\bigl(\neg \mathrm{Cell} \sqcup (\overline{P}_0 \sqcap \cdots \sqcap \overline{P}_{m-1} \sqcap \neg \mathrm{InitCfg} \sqcap \mathrm{Carry}_1 \sqcap \mathrm{NoHead} \sqcap \mathrm{Left}_{\mathrm{wall}})\bigr)$,
- $\mathrm{Cell} \sqcap \mathrm{LastPos} \sqsubseteq \forall R.\,\neg \mathrm{Cell}$,
- For each $i \in \{0, \dots, m-1\}$:
  - $\mathrm{Cell} \sqcap \neg \mathrm{LastPos} \sqcap P_i \sqcap \bigsqcap_{j < i} P_j \sqsubseteq \forall R.\,(\neg \mathrm{Cell} \sqcup \overline{P}_i)$,
  - $\mathrm{Cell} \sqcap \neg \mathrm{LastPos} \sqcap \overline{P}_i \sqcap \bigsqcap_{j < i} P_j \sqsubseteq \forall R.\,(\neg \mathrm{Cell} \sqcup P_i)$,
  - For each $j < i$:
    - $\mathrm{Cell} \sqcap \neg \mathrm{LastPos} \sqcap P_i \sqcap \overline{P}_j \sqsubseteq \forall R.\,(\neg \mathrm{Cell} \sqcup P_i)$,
    - $\mathrm{Cell} \sqcap \neg \mathrm{LastPos} \sqcap \overline{P}_i \sqcap \overline{P}_j \sqsubseteq \forall R.\,(\neg \mathrm{Cell} \sqcup \overline{P}_i)$.
- $\mathrm{Cell} \sqcap \mathrm{InitCfg} \sqcap \neg \mathrm{LastPos} \sqsubseteq \forall R.\,(\neg \mathrm{Cell} \sqcup \mathrm{InitCfg})$,
- $\mathrm{Cell} \sqcap \neg \mathrm{InitCfg} \sqcap \neg \mathrm{LastPos} \sqsubseteq \forall R.\,(\neg \mathrm{Cell} \sqcup \neg \mathrm{InitCfg})$,
- $\mathrm{Cell} \sqcap \mathrm{InitCfg} \sqcap (P = 0) \sqsubseteq A_{((q_0, w_0),\, 0)}$,
- $\mathrm{Cell} \sqcap \mathrm{InitCfg} \sqcap (P = j) \sqsubseteq A_{(w_j,\, 0)}$ for $1 \le j \le n - 1$,
- $\mathrm{Cell} \sqcap \mathrm{InitCfg} \sqcap \bigsqcap_{j=0}^{n-1} \neg(P = j) \sqsubseteq A_{(\square,\, 0)}$.

**(E) Base-$B$ step clock increment (ruling out infinite/cyclic paths).**
- $\mathrm{Cell} \sqcap \neg \mathrm{InitCfg} \sqsubseteq \mathrm{Carry}_0 \sqcup \mathrm{Carry}_1$,
- For $0 \le t' < B - 1$: $\mathrm{Cell} \sqcap \neg \mathrm{InitCfg} \sqcap \mathrm{Carry}_1 \sqcap \mathrm{PrevClk}_{t'} \sqsubseteq \mathrm{CurClk}_{t'+1} \sqcap \forall R.\,(\neg \mathrm{Cell} \sqcup \mathrm{Carry}_0)$,
- $\mathrm{Cell} \sqcap \neg \mathrm{InitCfg} \sqcap \mathrm{Carry}_1 \sqcap \mathrm{PrevClk}_{B-1} \sqsubseteq \mathrm{CurClk}_0 \sqcap \forall R.\,(\neg \mathrm{Cell} \sqcup \mathrm{Carry}_1)$,
- $\mathrm{Cell} \sqcap \neg \mathrm{InitCfg} \sqcap \mathrm{Carry}_1 \sqcap \mathrm{PrevClk}_{B-1} \sqcap \mathrm{LastPos} \sqsubseteq \bot$ *(no overflow)*,
- For $0 \le t' \le B - 1$: $\mathrm{Cell} \sqcap \neg \mathrm{InitCfg} \sqcap \mathrm{Carry}_0 \sqcap \mathrm{PrevClk}_{t'} \sqsubseteq \mathrm{CurClk}_{t'} \sqcap \forall R.\,(\neg \mathrm{Cell} \sqcup \mathrm{Carry}_0)$.

**(F) Single head tracking and alternating branching.**
- $\mathrm{Cell} \sqsubseteq \mathrm{NoHead} \sqcup \bigsqcup_{q \in Q, \sigma \in \Gamma} \mathrm{SawHead}_{q,\sigma}$,
- $\mathrm{Cell} \sqcap \mathrm{NoHead} \sqcap \mathrm{CurNoHead} \sqsubseteq \forall R.\,(\neg \mathrm{Cell} \sqcup \mathrm{NoHead})$,
- $\mathrm{Cell} \sqcap \mathrm{NoHead} \sqcap \mathrm{CurHead}_{q_r,\sigma} \sqsubseteq \bot$ (for all $\sigma \in \Gamma$),
- $\mathrm{Cell} \sqcap \mathrm{NoHead} \sqcap \mathrm{CurHead}_{q,\sigma} \sqsubseteq \forall R.\,(\neg \mathrm{Cell} \sqcup \mathrm{SawHead}_{q,\sigma})$ (for $q \ne q_r$),
- $\mathrm{Cell} \sqcap \mathrm{SawHead}_{q,\sigma} \sqcap \mathrm{CurHead}_{q',\sigma'} \sqsubseteq \bot$,
- $\mathrm{Cell} \sqcap \mathrm{SawHead}_{q,\sigma} \sqsubseteq \forall R.\,(\neg \mathrm{Cell} \sqcup \mathrm{SawHead}_{q,\sigma})$,
- At $\mathrm{LastPos}$:
  - $\mathrm{Cell} \sqcap \mathrm{LastPos} \sqcap \mathrm{NoHead} \sqcap \mathrm{CurNoHead} \sqsubseteq \bot$,
  - $\mathrm{Cell} \sqcap \mathrm{LastPos} \sqcap \mathrm{NoHead} \sqcap \mathrm{CurHead}_{q,\sigma} \sqsubseteq \mathrm{EndHead}_{q,\sigma}$,
  - $\mathrm{Cell} \sqcap \mathrm{LastPos} \sqcap \mathrm{SawHead}_{q,\sigma} \sqcap \mathrm{CurNoHead} \sqsubseteq \mathrm{EndHead}_{q,\sigma}$,
  - $\mathrm{EndHead}_{q_a, \sigma} \sqsubseteq \forall R.\,\neg \mathrm{Mid}$, $\quad \mathrm{EndHead}_{q_r, \sigma} \sqsubseteq \bot$,
  - For $q \in Q_\exists$ with $\Delta(q, \sigma) = \{\tau_1, \tau_2\}$: $\mathrm{EndHead}_{q,\sigma} \sqsubseteq \exists R.\,(\mathrm{Mid} \sqcap \mathrm{Plan}_{\tau_1}) \sqcup \exists R.\,(\mathrm{Mid} \sqcap \mathrm{Plan}_{\tau_2})$,
  - For $q \in Q_\forall$ with $\Delta(q, \sigma) = \{\tau_1, \tau_2\}$: $\mathrm{EndHead}_{q,\sigma} \sqsubseteq \exists R.\,(\mathrm{Mid} \sqcap \mathrm{Plan}_{\tau_1}) \sqcap \exists R.\,(\mathrm{Mid} \sqcap \mathrm{Plan}_{\tau_2})$.

**(G) Local 3-cell transition window.**
- $\mathrm{Mid} \sqcap \mathrm{Plan}_\tau \sqsubseteq \forall R.\,(\neg \mathrm{Cell} \sqcup \mathrm{Plan}_\tau)$, $\quad \mathrm{Cell} \sqcap \mathrm{Plan}_\tau \sqsubseteq \forall R.\,(\neg \mathrm{Cell} \sqcup \mathrm{Plan}_\tau)$,
- $\mathrm{Cell} \sqcap \neg \mathrm{LastPos} \sqcap \mathrm{PrevTape}_x \sqsubseteq \forall R.\,(\neg \mathrm{Cell} \sqcup \mathrm{Left}_x)$ ($x \in \Gamma_{\mathrm{tape}}$),
- $\mathrm{Cell} \sqcap \neg \mathrm{LastPos} \sqsubseteq \bigsqcup_{y \in \Gamma_{\mathrm{tape}}} \bigl(\mathrm{Right}_y \sqcap \forall R.\,(\neg \mathrm{Cell} \sqcup \mathrm{PrevTape}_y)\bigr)$,
- $\mathrm{Cell} \sqcap \mathrm{LastPos} \sqsubseteq \mathrm{Right}_{\mathrm{wall}}$,
- For every transition $\tau = (q', \sigma', d) \in Q \times \Gamma \times \{L, R\}$ and every triple $(x, y, z) \in (\Gamma_{\mathrm{tape}} \cup \{\mathrm{wall}\}) \times \Gamma_{\mathrm{tape}} \times (\Gamma_{\mathrm{tape}} \cup \{\mathrm{wall}\})$:
  - If $y = (q, \sigma)$ for some $q, \sigma$: forbid $\mathrm{Cell} \sqcap \neg \mathrm{InitCfg} \sqcap \mathrm{Plan}_\tau \sqcap \mathrm{Left}_x \sqcap \mathrm{PrevTape}_y \sqcap \mathrm{Right}_z$ with $\sqsubseteq \bot$ if $(q, \sigma, q', \sigma', d) \notin \Delta$ or ($d = L \land x = \mathrm{wall}$) or ($d = R \land z = \mathrm{wall}$); otherwise require $\mathrm{CurTape}_{\sigma'}$.
  - Else if $x = (q, \sigma)$ and $d = R$: require $\mathrm{CurTape}_{(q', y)}$ (forbidding $y \in Q \times \Gamma$);
  - Else if $z = (q, \sigma)$ and $d = L$: require $\mathrm{CurTape}_{(q', y)}$ (forbidding $y \in Q \times \Gamma$);
  - Else: require $\mathrm{CurTape}_y$.

*(Here $\tau = (q', \sigma', d)$ ranges over all tuples appearing in $\Delta$. Since `A'` copies the parent configuration's unique head `(q, σ)` faithfully once copying holds, the three head cases are mutually exclusive on valid triples `(x, y, z)` and enforce exact local transition fidelity.)*

### 2.5 Size Analysis

Since $M$ is fixed, $|Q|, |\Gamma|, B, k = O(1)$. Hence $|\Sigma| = 1 + 2k = O(1)$, $|\mathcal{A}_1| = |\mathcal{A}_2| = 1$, $|\mathcal{T}_2| = O(m^2)$, and $|\mathcal{T}_1| = O(m^2 + n m) = \mathrm{poly}(n)$. Every CI is constructed in polynomial time.

---

## 3. Correctness Proof

### 3.1 Consistency

- $\mathcal{K}_2$ is consistent (no $\bot$ or $\neg$ in $\mathcal{T}_2$).
- $\mathcal{K}_1$ is always consistent: let $\Delta^{\mathcal{I}_0} = \{a, f\} \cup \bigcup_{\ell=0}^{k-1} \{d_{\ell, 0}, \dots, d_{\ell, 2^m+1}\}$, set $a \in \mathrm{Init}^{\mathcal{I}_0} \cap \mathrm{Fail}^{\mathcal{I}_0}$, $(a, f) \in R^{\mathcal{I}_0}$, $f \in \mathrm{Fail}_D^{\mathcal{I}_0}$, $(f, d_{\ell, 0}) \in R^{\mathcal{I}_0}$, $(d_{\ell, s}, d_{\ell, s+1}) \in R^{\mathcal{I}_0}$, with $d_{\ell, s}$ satisfying $G^\ell$ and $(C^\ell = s)$ (plus $V_\ell, A_{\alpha_\ell}$ at $s = 0$ and $B_{\alpha_\ell}$ at $s = 2^m + 1$), and all other concepts empty. Every axiom of (A)–(G) is vacuously or directly satisfied in $\mathcal{I}_0$.

### 3.2 Soundness: $M$ accepts $w \implies \mathcal{K}_1 \not\models_\Sigma^{\mathrm{CQ}/\mathrm{UCQ}} \mathcal{K}_2$

Suppose $M$ accepts $w$. By Lemma 1, let $T$ be a finite accepting computation tree of $M$ on $w$ whose root-to-leaf paths have length at most $B^{2^m} - 1$. For each node $v$ of $T$, assign clock value $\mathrm{clk}(v) := \mathrm{depth}_T(v) \in [0, B^{2^m} - 1]$, written in base $B$ as digits $t(v, 0), \dots, t(v, 2^m - 1) \in \{0, \dots, B - 1\}$.

Construct a **finite** interpretation $\mathcal{I}_1$ as follows:
1. Root $a$ carries $\{\mathrm{Init}, \mathrm{Run}, \mathrm{Gen}\}$.
2. For each node $v$ of $T$, create $2^m$ cell elements $c_{v, 0}, \dots, c_{v, 2^m - 1}$ linked by $(c_{v, j}, c_{v, j+1}) \in R^{\mathcal{I}_1}$ for $0 \le j < 2^m - 1$. Put $(a, c_{v_{\mathrm{root}}, 0}) \in R^{\mathcal{I}_1}$.
3. For each non-leaf node $v$ of $T$ and each child $v'$ of $v$ in $T$ reached by transition $\tau = (q', \sigma', d)$, create a midpoint element $m_{v, v'}$ carrying $\{\mathrm{Mid}, \mathrm{Gen}, \mathrm{Plan}_\tau\}$ and add $(c_{v, 2^m - 1}, m_{v, v'}) \in R^{\mathcal{I}_1}$ and $(m_{v, v'}, c_{v', 0}) \in R^{\mathcal{I}_1}$.
   *(If $v$ is existential, $v$ has one child $v'$, satisfying one disjunct of (F); if $v$ is universal, $v$ has two children $v'_1, v'_2$ corresponding to the two transitions in $\Delta(q, \sigma)$, satisfying the conjunction in (F).)*
4. On each cell $c_{v, j}$:
   - set $\mathrm{Cell}$, $(P = j)$, and $\mathrm{Gen}$ iff $j < 2^m - 1$;
   - set $\mathrm{InitCfg}$ iff $v = v_{\mathrm{root}}$;
   - set $A_{\alpha(v, j)}$ where $\alpha(v, j) = (u(v, j), t(v, j))$ is the tape symbol/head and clock digit of cell $j$ in $v$;
   - set $A'_{\beta(v, j)}$ where $\beta(v, j) = \alpha(\mathrm{parent}_T(v), j)$ if $v \ne v_{\mathrm{root}}$, and $\beta(v_{\mathrm{root}}, j) = (\square, 0)$ otherwise;
   - set $B_\gamma$ for **precisely** those $\gamma \in \Gamma_{\mathrm{all}} \setminus \{\beta(v, j)\}$;
   - set the implied decoding concepts ($\mathrm{CurTape}$, $\mathrm{PrevTape}$, $\mathrm{CurClk}$, $\mathrm{PrevClk}$, $\mathrm{CurNoHead}$/$\mathrm{CurHead}$, $\mathrm{NoHead}$/$\mathrm{SawHead}$/$\mathrm{EndHead}$, $\mathrm{Carry}_0$/$\mathrm{Carry}_1$ for $v \ne v_{\mathrm{root}}$ matching the exact carry bit of $\mathrm{clk}(\mathrm{parent}_T(v)) + 1$, $\mathrm{Left}_x$ = tape content of cell $j-1$ in $\mathrm{parent}_T(v)$ or $\mathrm{wall}$ at $j=0$, $\mathrm{Right}_y$ = tape content of cell $j+1$ in $\mathrm{parent}_T(v)$ or $\mathrm{wall}$ at $j=2^m-1$, and $\mathrm{Plan}_\tau$ for $v \ne v_{\mathrm{root}}$ matching $m_{\mathrm{parent}_T(v), v}$).
5. For every element $x \in \mathrm{Gen}^{\mathcal{I}_1}$ (namely $a$, every $c_{v, j}$ with $j < 2^m - 1$, and every $m_{v, v'}$), let $y$ be its unique $\mathrm{Cell}$ $R$-successor and let $\alpha_i$ be the unique element of $\Gamma_{\mathrm{all}}$ with $y \in A_{\alpha_i}^{\mathcal{I}_1}$. For every $\ell \in \{0, \dots, k-1\} \setminus \{i\}$, attach a fresh $R$-chain $d_{x,\ell,0} \xrightarrow{R} \cdots \xrightarrow{R} d_{x,\ell,2^m+1}$ with $(x, d_{x,\ell,0}) \in R^{\mathcal{I}_1}$, placing $V_\ell, A_{\alpha_\ell}$ at $s = 0$, $G^\ell$ and $(C^\ell = s)$ at each $0 \le s \le 2^m + 1$, and $B_{\alpha_\ell}$ at $s = 2^m + 1$ (and no other concepts—in particular, no $\mathrm{Cell}$, no $\mathrm{Mid}$, no $\mathrm{Gen}$, no $A_\gamma$ for $s \ge 1$, and no $B_\gamma$ for $s \le 2^m$).

By construction, every axiom in (A)–(G) holds at every element of $\mathcal{I}_1$, so $\mathcal{I}_1 \models \mathcal{K}_1$ (and $\mathcal{I}_1$ is finite!).

**Claim 1.** *There is no $\Sigma$-homomorphism $h : \mathcal{D} \to \mathcal{I}_1$.*

*Proof.* Suppose for contradiction that $h : \mathcal{D} \to \mathcal{I}_1$ is a $\Sigma$-homomorphism, and let $x := h(u)$. Since $u$ has $k$ $R$-children $w_{0,0}, \dots, w_{k-1,0}$ carrying $A_{\alpha_0}, \dots, A_{\alpha_{k-1}}$ respectively, $x$ must have $R$-successors in $A_{\alpha_\ell}^{\mathcal{I}_1}$ for all $\ell \in \{0, \dots, k-1\}$.
- If $x = d_{x',\ell',s}$ (a gadget node), $x$ has at most one $R$-successor, which carries no $A_\gamma$ (impossible since $k \ge 4$).
- If $x = c_{v, 2^m - 1}$ (last cell of a config), every $R$-successor of $x$ is a midpoint $m_{v, v'}$, which carries no $A_\gamma$ (impossible).
- Therefore $x \in \mathrm{Gen}^{\mathcal{I}_1}$. Its $R$-successors consist of one cell $y = c_{v, j}$ carrying only $A_{\alpha_i}$, plus one gadget head $d_{x,\ell,0}$ carrying only $A_{\alpha_\ell}$ for each $\ell \ne i$. Hence $h$ must map $w_{i, 0}$ to $y = c_{v, j}$.

Since $w_{i, 0} \xrightarrow{R^{2^m + 1}} w_{i, 2^m + 1}$ and $w_{i, 2^m + 1} \in B_{\alpha_i}^{\mathcal{D}}$, there must be an $R$-path $y = z_0 \xrightarrow{R} z_1 \xrightarrow{R} \cdots \xrightarrow{R} z_{2^m + 1}$ in $\mathcal{I}_1$ with $z_{2^m + 1} \in B_{\alpha_i}^{\mathcal{I}_1}$.
- Suppose the path enters a gadget chain for the first time at some step $t \ge 1$ (so $z_{t-1} \in \mathrm{Gen}^{\mathcal{I}_1}$ and $z_t = d_{z_{t-1}, \ell', 0}$). Because gadget chains have no edges back to $\mathrm{Cell}/\mathrm{Mid}$ and are deterministic paths, $z_{2^m + 1} = d_{z_{t-1}, \ell', 2^m + 1 - t}$. Since $t \ge 1$, the index $s = 2^m + 1 - t \le 2^m$, so $z_{2^m + 1}$ carries no $B$-concept—contradiction.
- Otherwise, the path stays entirely within $\mathrm{Cell} \cup \mathrm{Mid}$ nodes. Because each configuration consists of $2^m$ cell nodes followed by $1$ midpoint node before the next configuration's cell $0$, if $v$ is a leaf of $T$ then the longest such path from $c_{v, j}$ has length $2^m - 1 - j < 2^m + 1$ (impossible). If $v$ is non-leaf, after $(2^m - 1 - j) + 1 + 1 + j = 2^m + 1$ steps, the path lands at $z_{2^m + 1} = c_{v', j}$ for some child $v'$ of $v$ in $T$. By construction of $\mathcal{I}_1$, $\beta(v', j) = \alpha(v, j) = \alpha_i$, so $c_{v', j} \notin B_{\alpha_i}^{\mathcal{I}_1}$—contradiction. $\square$

Thus $\mathcal{I}_{\mathcal{K}_2}$ has no $\Sigma$-homomorphism into $\mathcal{I}_1$ fixing $a$, so $\mathcal{K}_1 \not\models_\Sigma^{\mathrm{CQ}/\mathrm{UCQ}} \mathcal{K}_2$.

### 3.3 Completeness: $\mathcal{K}_1 \not\models_\Sigma^{\mathrm{CQ}/\mathrm{UCQ}} \mathcal{K}_2 \implies M$ accepts $w$

Suppose $\mathcal{K}_1$ does not $\Sigma$-$\mathrm{CQ}/\mathrm{UCQ}$ entail $\mathcal{K}_2$. Then there exists a model $\mathcal{I}_1 \models \mathcal{K}_1$ with no $\Sigma$-homomorphism $h : \mathcal{I}_{\mathcal{K}_2} \to \mathcal{I}_1$ fixing $a$, hence no $\Sigma$-homomorphism $h : \mathcal{D} \to \mathcal{I}_1$.

**Claim 2 (Exact Copying Lemma).** *For every $x \in \mathrm{Gen}^{\mathcal{I}_1}$, every $\mathrm{Cell}$ $R$-successor $y$ of $x$ with $y \in A_{\alpha_i}^{\mathcal{I}_1}$, and every element $z \in \mathrm{Cell}^{\mathcal{I}_1}$ reachable from $y$ by an $R$-path of length exactly $2^m + 1$ in $\mathcal{I}_1$, we have $z \in (A'_{\alpha_i})^{\mathcal{I}_1}$.*

*Proof.* Suppose for contradiction that $z \notin (A'_{\alpha_i})^{\mathcal{I}_1}$. Since $z \in \mathrm{Cell}^{\mathcal{I}_1}$, by (B) there exists $\beta \in \Gamma_{\mathrm{all}} \setminus \{\alpha_i\}$ with $z \in (A'_\beta)^{\mathcal{I}_1}$, and therefore $z \in B_{\alpha_i}^{\mathcal{I}_1}$ by the defect-marker axiom $\mathrm{Cell} \sqcap A'_\beta \sqsubseteq B_{\alpha_i}$. Let $y = z_0 \xrightarrow{R} z_1 \xrightarrow{R} \cdots \xrightarrow{R} z_{2^m + 1} = z$ be the witnessing $R$-path. Since $x \in (\mathrm{Gen} \sqcap \exists R.(\mathrm{Cell} \sqcap A_{\alpha_i}))^{\mathcal{I}_1}$, group (C) forces that for every $\ell \in \{0, \dots, k-1\} \setminus \{i\}$, $x$ has an $R$-successor $d_{\ell, 0} \in V_\ell^{\mathcal{I}_1} \subseteq A_{\alpha_\ell}^{\mathcal{I}_1}$ initiating an $R$-path $d_{\ell, 0} \xrightarrow{R} \cdots \xrightarrow{R} d_{\ell, 2^m + 1}$ with $d_{\ell, 2^m + 1} \in B_{\alpha_\ell}^{\mathcal{I}_1}$ (by the $C^\ell$ counter axioms). Defining $h : \mathcal{D} \to \mathcal{I}_1$ by $h(u) := x$, $h(w_{i, s}) := z_s$, and $h(w_{\ell, s}) := d_{\ell, s}$ ($\ell \ne i$) for $0 \le s \le 2^m + 1$ gives a valid $\Sigma$-homomorphism $\mathcal{D} \to \mathcal{I}_1$, contradicting our assumption. $\square$

Now extract an accepting computation tree $T$ of $M$ on $w$ directly from $\mathcal{I}_1$:
1. Since $a \in \mathrm{Init}^{\mathcal{I}_1}$, by (A) either $a \in \mathrm{Run}^{\mathcal{I}_1}$ or $a \in \mathrm{Fail}^{\mathcal{I}_1}$. If $a \in \mathrm{Fail}^{\mathcal{I}_1}$, then $a$ has an $R$-successor in $\mathrm{Fail}_D^{\mathcal{I}_1}$ which initiates all $k$ chains $V_0, \dots, V_{k-1}$ of length $2^m + 1$ ending in $B_{\alpha_0}, \dots, B_{\alpha_{k-1}}$, yielding a $\Sigma$-homomorphism $\mathcal{D} \to \mathcal{I}_1$—contradiction. Hence $a \in \mathrm{Run}^{\mathcal{I}_1}$.
2. For any node $x \in \mathrm{Gen}^{\mathcal{I}_1}$ whose $\mathrm{Cell}$ $R$-successor $y_0$ satisfies $(P = 0)$ (starting with $x = a$), axioms (C)–(D) inductively produce a sequence of elements $y_0 \xrightarrow{R} y_1 \xrightarrow{R} \cdots \xrightarrow{R} y_{2^m - 1}$ in $\mathrm{Cell}^{\mathcal{I}_1}$ with $y_j \in (P = j)^{\mathcal{I}_1}$ for every $0 \le j \le 2^m - 1$, each carrying a unique $A_{\alpha(y_j)}$ and unique $A'_{\beta(y_j)}$ (by (B)).
3. For $x = a$: by (A) and (D), every $y_j$ carries $\mathrm{InitCfg}$, so $\alpha(y_0) = ((q_0, w_0), 0)$, $\alpha(y_j) = (w_j, 0)$ for $1 \le j < n$, and $\alpha(y_j) = (\square, 0)$ for $n \le j < 2^m$. Thus $y_0, \dots, y_{2^m-1}$ encodes the initial configuration $q_0 w \square^{2^m - n}$ with clock $\mathrm{clk} = 0$.
4. For any configuration sequence $y_0, \dots, y_{2^m - 1}$ produced above, by (F) (since $\mathrm{NoHead}$ holds at $y_0$ and $\mathrm{EndHead}_{q_r, \sigma} \sqsubseteq \bot$), there is a unique head position $p \in [0, 2^m - 1]$ with cell symbol $(q, \sigma)$ and $q \ne q_r$, and $y_{2^m - 1} \in \mathrm{EndHead}_{q, \sigma}^{\mathcal{I}_1}$:
   - If $q = q_a$, this configuration is accepting (a leaf of $T$).
   - If $q \in Q_\exists$ (resp. $q \in Q_\forall$), group (F) gives one (resp. two) $\mathrm{Mid}$ $R$-successor(s) $m$ of $y_{2^m - 1}$ carrying $\mathrm{Plan}_\tau$ for $\tau \in \Delta(q, \sigma)$ (resp. for both transitions $\tau_1, \tau_2 \in \Delta(q, \sigma)$).
   - For each such $m \in \mathrm{Mid}^{\mathcal{I}_1} \subseteq \mathrm{Gen}^{\mathcal{I}_1}$, step 2 gives a child configuration sequence $y'_0 \xrightarrow{R} \cdots \xrightarrow{R} y'_{2^m - 1}$ in $\mathrm{Cell}^{\mathcal{I}_1}$ with $\neg \mathrm{InitCfg}$ and $\mathrm{Plan}_\tau$ holding at every $y'_j$.
   - For every $j \in [0, 2^m - 1]$, the path $y_j \xrightarrow{R^{2^m-1-j}} y_{2^m-1} \xrightarrow{R} m \xrightarrow{R} y'_0 \xrightarrow{R^j} y'_j$ has length $(2^m - 1 - j) + 2 + j = 2^m + 1$. By Claim 2, $y'_j \in (A'_{\alpha(y_j)})^{\mathcal{I}_1}$, so $\beta(y'_j) = \alpha(y_j)$ for **all** $j \in [0, 2^m - 1]$!
   - By (G) (since $\mathrm{Left}_x$ propagates $\mathrm{PrevTape}$ forward from $y'_{j-1}$ and $\mathrm{Right}_z$ checks $\mathrm{PrevTape}$ at $y'_{j+1}$, with $\mathrm{wall}$ at $j = 0$ and $j = 2^m - 1$), and since $y_0, \dots, y_{2^m - 1}$ has a unique head $(q, \sigma)$ at position $p$, the tape component of $y'_0, \dots, y'_{2^m - 1}$ is the **exact** successor configuration of $y_0, \dots, y_{2^m - 1}$ under transition $\tau$ (with head staying within $[0, 2^m - 1]$).
   - By (E), the clock value strictly satisfies $\mathrm{clk}(y') = \mathrm{clk}(y) + 1 \le B^{2^m} - 1$ (since $\mathrm{Carry}_1 \sqcap \mathrm{PrevClk}_{B-1} \sqcap \mathrm{LastPos} \sqsubseteq \bot$ forbids overflow).
5. Because $\mathrm{clk}$ starts at $0$, strictly increases by $1$ on every parent-to-child configuration edge, and cannot exceed $B^{2^m} - 1$, the unfolding tree $T$ of extracted configurations is **finite** (depth $\le B^{2^m} - 1$). Every leaf is accepting ($q_a$), every existential internal node has one child from $\Delta$, and every universal internal node has both children from $\Delta$. Hence $M$ accepts $w$. $\square$

*(Remark: Note that the exact same proof applies verbatim to finite-model entailment, since $\mathcal{I}_1$ in Section 3.2 is finite and every finite model is a model in Section 3.3.)*

---

## 4. Verification Summary

[`verify.py`](verify.py) implements the exact reduction from Section 2 in pure zero-float integer Python (`AST`-audited), constructs the literal $\mathcal{T}_1$, $\mathcal{T}_2$, $\mathcal{A}_1 = \mathcal{A}_2 = \{\mathrm{Init}(a)\}$, and $\Sigma$ in memory, and checks:
1. Syntactic purity of $\mathcal{T}_2$ ($\mathrm{Horn}\text{-}\mathcal{ALC}$) and $\mathcal{T}_1$ ($\mathcal{ALC}$), exact signature containment, and exact polynomial axiom counts for $m \in \{1, 2, 3, 4\}$.
2. Exact chase construction of $\mathcal{I}_{\mathcal{K}_2}$ verifying size $2 + k(2^m + 2)$ and exact $\Sigma$-labels at every node ($A_{\alpha_\ell}$ solely at $s = 0$, $B_{\alpha_\ell}$ solely at $s = 2^m + 1$).
3. Exact model checking of every CI of $\mathcal{T}_1$ and assertion of $\mathcal{A}_1$ on both $\mathcal{I}_0$ (the `Fail` model, verifying universal consistency) and $\mathcal{I}_1$ (for accepting runs of concrete ATMs using universal branching, existential branching, left/right moves, $m = 1$ [$2$ cells] and $m = 2$ [$4$ cells]), together with exact backtracking proof that no $\Sigma$-homomorphism $\mathcal{D} \to \mathcal{I}_1$ exists.
4. Exhaustive copying-defect checks (injecting $B_{\beta_{\mathrm{true}}}$ at every child cell $j \in [0, 2^m - 1]$ across all $3$ non-root configs of the $m=2, B=2$ witness, modeling any wrong $A'_\beta$ via $\mathrm{Cell} \sqcap A'_\beta \sqsubseteq B_\alpha$): confirms $\mathcal{I}_1^{\mathrm{mut}} \models \mathcal{K}_1$ and finds + verifies an explicit $\Sigma$-homomorphism $\mathcal{D} \to \mathcal{I}_1^{\mathrm{mut}}$ (`defects_checked=12`), plus checks $7$ local-violation mutations (2 heads, 0 heads, wrong clock, clock overflow, missing universal branch, $q_r$ state, bad window) are rejected by $\mathcal{T}_1$.
