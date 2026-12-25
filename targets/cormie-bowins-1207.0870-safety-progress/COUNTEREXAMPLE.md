# Counterexample: Safety Properties Fail the Reverse Implication for Progress Measures

We disprove the conjecture in Section 3 (p. 38) of Elise Cormie-Bowins and Franck van Breugel, *Measuring Progress of Probabilistic LTL Model Checking*, QAPL 2012, EPTCS 85, pp. 33–47 (`doi:10.4204/EPTCS.85.3`, `arXiv:1207.0870v1`):

> *Conjecture.* If the search $T$ of the PTS $\mathcal{S}$ has found a violation of a safety property $\phi$ (in the sense of `[2, Definition 3.22]`, i.e., Baier & Katoen 2008, Definition 3.22; Ref. [2] of Cormie-Bowins & van Breugel), then $\mathrm{prog}_{\mathcal{S}}(T, \neg\phi) > 0$.

---

## 1. Explicit Counterexample ($\mathit{AP} = \{a, b, c\}$, 6 states, 8 transitions, 4-transition search)

Define the probabilistic transition system (VoR Definition 1, p. 34) $\mathcal{S} = \langle S, T_{\mathcal{S}}, \mathit{AP}, s_0, \mathrm{source}, \mathrm{target}, \mathrm{prob}, \mathrm{label}\rangle$ as follows:

- States: $S = \{s_0, s_1, s_2, s_3, s_4, s_5\}$, with initial state $s_0$.
- Atomic propositions: $\mathit{AP} = \{a, b, c\}$.
- Labelling function:
  $$\mathrm{label}(s_0) = \emptyset,\quad \mathrm{label}(s_1) = \{a\},\quad \mathrm{label}(s_2) = \{b\},\quad \mathrm{label}(s_3) = \{c\},\quad \mathrm{label}(s_4) = \{a\},\quad \mathrm{label}(s_5) = \{b\}.$$
  *(In particular, the four states touched by the search $T$ carry pairwise distinct labels.)*
- Transitions $T_{\mathcal{S}}$ (8 transitions, exact probabilities summing to $1$ at every state):
  - $t_{01} : s_0 \xrightarrow{1/2} s_1$, $\quad t_{02} : s_0 \xrightarrow{1/2} s_2$ (sum at $s_0$: $\frac{1}{2}+\frac{1}{2}=1$),
  - $t_{13} : s_1 \xrightarrow{1} s_3$ (sum at $s_1$: $1$),
  - $t_{23} : s_2 \xrightarrow{1} s_3$ (sum at $s_2$: $1$),
  - $t_{34} : s_3 \xrightarrow{1/2} s_4$, $\quad t_{35} : s_3 \xrightarrow{1/2} s_5$ (sum at $s_3$: $\frac{1}{2}+\frac{1}{2}=1$),
  - $t_{44} : s_4 \xrightarrow{1} s_4$ (sum at $s_4$: $1$),
  - $t_{55} : s_5 \xrightarrow{1} s_5$ (sum at $s_5$: $1$).

Take the finite connected BFS search (VoR Definition 6, p. 35)
$$T = \{ t_{01}, t_{02}, t_{13}, t_{23} \} \subseteq T_{\mathcal{S}}.$$

Take the linear-time property $\phi \subseteq (2^{\mathit{AP}})^\omega$ given in LTL by
$$\phi = \square(a \to \bigcirc\bigcirc a) \land \square(b \to \bigcirc\bigcirc b) \land \square\neg(a \land b),$$
that is, an infinite word $w = w_0 w_1 w_2 \cdots \in (2^{\mathit{AP}})^\omega$ belongs to $\phi$ iff for every $i \ge 0$:
1. $a \in w_i \implies a \in w_{i+2}$,
2. $b \in w_i \implies b \in w_{i+2}$, and
3. $\{a, b\} \not\subseteq w_i$.

---

## 2. Verification of All Three Conditions

### (A) $\phi$ is a safety property (Baier & Katoen 2008, Definition 3.22; VoR Ref. [2])
Recall that $P \subseteq (2^{\mathit{AP}})^\omega$ is a safety property if for every $w \in (2^{\mathit{AP}})^\omega \setminus P$, there exists a finite prefix $\hat{w} \in \mathrm{pref}(w)$ such that no infinite extension $\hat{w} w'$ belongs to $P$ (i.e., $P \cap \{\hat{w} w' \mid w' \in (2^{\mathit{AP}})^\omega\} = \emptyset$).

If $w \notin \phi$, then for some $i \ge 0$ one of conditions (1)–(3) fails at $i$:
- if $a \in w_i$ and $a \notin w_{i+2}$, or $b \in w_i$ and $b \notin w_{i+2}$, then the finite prefix $\hat{w} = w_0 w_1 \cdots w_{i+2}$ of length $i+3$ has no infinite extension in $\phi$;
- if $\{a, b\} \subseteq w_i$, then the finite prefix $\hat{w} = w_0 \cdots w_i$ of length $i+1$ has no infinite extension in $\phi$.

Hence $\phi$ is a safety property (indeed, a regular, purely $\square$-formula LTL safety property).

### (B) $T$ has found a violation of $\phi$ (VoR Definition 20, p. 38)
Suppose for contradiction that there exists a PTS $\mathcal{S}'$ extending $T$ of $\mathcal{S}$ (VoR Definition 8, pp. 35–36) such that $e \models_{\mathcal{S}'} \phi$ for all $e \in \mathrm{Exec}_{\mathcal{S}'}$ (VoR Definition 3, p. 35).

Because $\mathcal{S}'$ extends $T$:
- $s_0$ is the initial state of $\mathcal{S}'$,
- $t_{01}, t_{02}, t_{13}, t_{23} \in T_{\mathcal{S}'}$ with $\mathrm{source}_{\mathcal{S}'}(t_{01}) = \mathrm{source}_{\mathcal{S}'}(t_{02}) = s_0$, $\mathrm{target}_{\mathcal{S}'}(t_{01}) = \mathrm{source}_{\mathcal{S}'}(t_{13}) = s_1$, $\mathrm{target}_{\mathcal{S}'}(t_{02}) = \mathrm{source}_{\mathcal{S}'}(t_{23}) = s_2$, and $\mathrm{target}_{\mathcal{S}'}(t_{13}) = \mathrm{target}_{\mathcal{S}'}(t_{23}) = s_3$,
- $\mathrm{label}_{\mathcal{S}'}(s_0) = \emptyset$, $\mathrm{label}_{\mathcal{S}'}(s_1) = \{a\}$, $\mathrm{label}_{\mathcal{S}'}(s_2) = \{b\}$, $\mathrm{label}_{\mathcal{S}'}(s_3) = \{c\}$.

Since $\sum\{\mathrm{prob}_{\mathcal{S}'}(t) \mid \mathrm{source}_{\mathcal{S}'}(t) = s_3\} = 1$, there exists at least one transition $t \in T_{\mathcal{S}'}$ with $\mathrm{source}_{\mathcal{S}'}(t) = s_3$. Since every state of $\mathcal{S}'$ has outgoing probability sum $1$ (hence at least one outgoing transition), there exists an infinite transition sequence $t_4 t_5 \cdots$ in $\mathcal{S}'$ starting at $\mathrm{target}_{\mathcal{S}'}(t)$. Therefore both
$$e_1 := t_{01} t_{13} t t_4 t_5 \cdots \qquad\text{and}\qquad e_2 := t_{02} t_{23} t t_4 t_5 \cdots$$
lie in $\mathrm{Exec}_{\mathcal{S}'}$. Let $L := \mathrm{label}_{\mathcal{S}'}(\mathrm{target}_{\mathcal{S}'}(t))$ (which may even be a subset of a larger proposition set $\mathit{AP}_{\mathcal{S}'} \supseteq \{a, b, c\}$). Note that:
- $\mathrm{trace}_{\mathcal{S}'}(e_1) = \emptyset\,\{a\}\,\{c\}\,L\,\cdots$,
- $\mathrm{trace}_{\mathcal{S}'}(e_2) = \emptyset\,\{b\}\,\{c\}\,L\,\cdots$.

Check all four possibilities for $L \cap \{a, b\}$:
- If $a \notin L$, then $e_1$ has $a$ at index $1$ and $\neg a$ at index $3$, violating $\square(a \to \bigcirc\bigcirc a)$, so $e_1 \not\models_{\mathcal{S}'} \phi$.
- If $b \notin L$, then $e_2$ has $b$ at index $1$ and $\neg b$ at index $3$, violating $\square(b \to \bigcirc\bigcirc b)$, so $e_2 \not\models_{\mathcal{S}'} \phi$.
- If $a \in L$ and $b \in L$, then $e_1$ has $\{a, b\} \subseteq L$ at index $3$, violating $\square\neg(a \land b)$, so $e_1 \not\models_{\mathcal{S}'} \phi$.

In every case some execution of $\mathcal{S}'$ violates $\phi$, contradiction. Hence by Definition 20 (VoR p. 38), **$T$ has found a violation of $\phi$**.

### (C) $\mathrm{prog}_{\mathcal{S}}(T, \neg\phi) = 0$ (VoR Definitions 5, 12, 16, 17, pp. 35–37)
The PTS $\mathcal{S}$ itself trivially extends $T$ of $\mathcal{S}$. Consider the two execution paths in $\mathrm{Exec}_{\mathcal{S}}$:
- $e_1^* := t_{01} t_{13} t_{34} t_{44}^\omega$, with $\mathrm{trace}_{\mathcal{S}}(e_1^*) = \emptyset\,\{a\}\,\{c\}\,\{a\}^\omega$,
- $e_2^* := t_{02} t_{23} t_{35} t_{55}^\omega$, with $\mathrm{trace}_{\mathcal{S}}(e_2^*) = \emptyset\,\{b\}\,\{c\}\,\{b\}^\omega$.

Both satisfy $\phi$:
- For $e_1^*$: $a$ holds at indices $\{1\} \cup \{k \ge 3\}$ (so $i \in \{1\} \cup \{k \ge 3\} \implies i+2 \ge 3$), $b$ never holds, and $\{a, b\}$ never holds. Thus $e_1^* \models_{\mathcal{S}} \phi$, i.e., $e_1^* \not\models_{\mathcal{S}} \neg\phi$.
- For $e_2^*$: symmetrically, $b$ holds at indices $\{1\} \cup \{k \ge 3\}$, $a$ never holds, and $\{a, b\}$ never holds. Thus $e_2^* \models_{\mathcal{S}} \phi$, i.e., $e_2^* \not\models_{\mathcal{S}} \neg\phi$.

Since $T = \{t_{01}, t_{02}, t_{13}, t_{23}\}$ has no outgoing transitions from $s_3$, the finite execution prefixes in $T^* \cap \mathrm{pref}(\mathrm{Exec}_{\mathcal{S}})$ are precisely
$$\{ \varepsilon,\; t_{01},\; t_{02},\; t_{01} t_{13},\; t_{02} t_{23} \}$$
(or the four nonempty ones if $\varepsilon$ is excluded from $\mathrm{pref}(\mathrm{Exec}_{\mathcal{S}})$). Every one of these cylinders contains a path satisfying $\phi$:
- $e_1^* \in B_{\mathcal{S}}^\varepsilon \cap B_{\mathcal{S}}^{t_{01}} \cap B_{\mathcal{S}}^{t_{01} t_{13}}$,
- $e_2^* \in B_{\mathcal{S}}^{t_{02}} \cap B_{\mathcal{S}}^{t_{02} t_{23}}$.

(For any $e \in T^* \setminus \mathrm{pref}(\mathrm{Exec}_{\mathcal{S}})$, no execution path has prefix $e$, so $B_{\mathcal{S}}^e = \emptyset$ contributes nothing to the union.) Therefore $\mathcal{B}_{\mathcal{S}}^{\neg\phi}(T) = \emptyset$, so $\mu_{\mathcal{S}}(\mathcal{B}_{\mathcal{S}}^{\neg\phi}(T)) = 0$. Since $\mu_{\mathcal{S}'}(\mathcal{B}_{\mathcal{S}'}^{\neg\phi}(T)) \ge 0$ for every $\mathcal{S}'$ extending $T$,
$$\mathrm{prog}_{\mathcal{S}}(T, \neg\phi) = \inf_{\mathcal{S}' \text{ extends } T} \mu_{\mathcal{S}'}\bigl(\mathcal{B}_{\mathcal{S}'}^{\neg\phi}(T)\bigr) = 0.$$

---

## 3. Minimal 1-Proposition Variant (Remark)

Over a single atomic proposition $\mathit{AP} = \{a\}$, the exact same mechanism works with $\phi_1 = \square(a \leftrightarrow \bigcirc\bigcirc a)$, $\mathrm{label}(s_0) = \mathrm{label}(s_2) = \mathrm{label}(s_3) = \mathrm{label}(s_5) = \emptyset$, $\mathrm{label}(s_1) = \mathrm{label}(s_4) = \{a\}$, transitions $t_{43}: s_4 \xrightarrow{1} s_3$ and $t_{53}: s_5 \xrightarrow{1} s_3$ (instead of self-loops), and the same search $T = \{t_{01}, t_{02}, t_{13}, t_{23}\}$: $e_1^* = t_{01} t_{13}(t_{34} t_{43})^\omega$ has trace $\emptyset\{a\}(\emptyset\{a\})^\omega \models \phi_1$, $e_2^* = t_{02} t_{23}(t_{35} t_{53})^\omega$ has trace $\emptyset^\omega \models \phi_1$, so $\mathrm{prog}_{\mathcal{S}}(T, \neg\phi_1) = 0$, while any outgoing transition $t$ from $s_3$ forces either $t_{01} t_{13} t \cdots$ (if $a \notin L$) or $t_{02} t_{23} t \cdots$ (if $a \in L$) to violate $\phi_1$. (We keep the 3-proposition counterexample above as primary because all four states in $T$ carry pairwise distinct labels and the two extensions terminate in self-loops.)

---

## 4. Scope and Non-Claims

- Section 3's conjecture (VoR p. 38, following Proposition 21 and preceding Proposition 23) is stated over general linear-time safety properties in the sense of Baier & Katoen (2008, Definition 3.22; VoR Ref. [2]), preceding Section 4's introduction of $\mathrm{LTL}_+$ (and matching Proposition 23, where $\neg\square a = \lozenge\neg a \notin \mathrm{LTL}_+$).
- Proposition 23 (the reverse implication for invariants $\square a$, VoR p. 38) and the $\mathrm{LTL}_+$ progress-computation results in Sections 4–6 are completely unaffected.
- Strictly narrower subclasses between invariants and general safety properties (such as $\mathrm{LTL}_+$ safety properties) are outside the scope of this refutation.
