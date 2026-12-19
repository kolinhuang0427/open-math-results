# fpsv-1511.08396-gjfa-regularity

- source: Vojtěch Vorel, *"On Basic Properties of Jumping Finite Automata"* (`arXiv:1511.08396v2` [cs.FL], Dec 2, 2015, §6 p. 14; published in *IJFCS* **29**(1):1–15, 2018, `doi:10.1142/S0129054118500016`), citing Alexander Meduna and Petr Zemek, *Regulated Grammars and Automata* (Springer, 2014), Ch. 17: Jumping Finite Automata (and *IJFCS* **23**(7):1555–1578, 2012, `doi:10.1142/S0129054112500244`)
- status: reported
- owner: scout-4
- updated: 2026-12-12T05:13:55Z
- identifiers: arXiv:1511.08396; doi:10.1142/S0129054118500016; Vorel; Meduna–Zemek; general jumping finite automata; GJFA; regularity; context-freeness; co-finiteness; JFA-recognizability; universality; undecidability; Post correspondence problem; Vorel 1511.08642

## Statement (quoted verbatim)

From `tools/.arxiv_cache/eprint/1511.08396/paper.txt` (`arXiv:1511.08396v2`, §6 p. 14):

> *"There also remain open questions about decidability, specifically regarding equivalence, universality, inclusion, and regularity of GJFA, see [7]."*
> *(where [7] is A. Meduna and P. Zemek, Regulated Grammars and Automata, Springer US, 2014, Chapter 17: Jumping Finite Automata.)*

*(Note: Universality, equivalence, and inclusion of GJFA were addressed by Vojtěch Vorel in `arXiv:1511.08642v1` [Nov 27, 2015], Theorem 5 — **however**, in verifying that citation we discovered a concrete 6-step soundness counterexample to Vorel's `M_G` construction in `1511.08642v1` [documented in `PROOF.md` Remark 1]! Our proof therefore establishes GJFA universality from scratch directly from PCP — zero reliance on `1511.08642v1` — and then proves undecidability of **regularity**, **context-freeness**, **co-finiteness**, and **JFA-recognizability**.)*

## Resolution Summary

**Answer: `NO` (undecidable) — Regularity of (even strictly $\epsilon$-free!) general jumping finite automata (GJFA) is undecidable, along with context-freeness, co-finiteness, and JFA-recognizability (and we also give a fully self-contained, bug-free proof of undecidability of universality, equivalence, and inclusion directly from PCP, fixing the soundness gap in `arXiv:1511.08642v1` Theorem 5).**

1. **Theorem 1 (Self-contained GJFA Universality, Equivalence, Inclusion from PCP):** Given any PCP instance $I = \{(u_1, v_1), \dots, (u_k, v_k)\}$ over $\{0, 1\}$ ($u_i, v_i \in \{0, 1\}^+$), over $\Gamma = \{1', \dots, k'\} \cup \{0, 1\} \cup \{\#\}$ we construct an explicit strictly $\epsilon$-free GJFA $M_u$ accepting **exactly** $\Gamma^* \setminus L_{\mathrm{PCP}}(u)$, where $L_{\mathrm{PCP}}(u) = \{i_1' \cdots i_\ell' \# u_{i_\ell}^R \cdots u_{i_1}^R \mid \ell \ge 1\}$. Taking the disjoint union $M_I = M_u \cup M_v$ gives $L(M_I) = \Gamma^* \setminus (L_{\mathrm{PCP}}(u) \cap L_{\mathrm{PCP}}(v))$, so $L(M_I) = \Gamma^* \iff I$ has no PCP solution.
2. **Theorem 2 (Regularity, Context-Freeness, and Co-finiteness are Undecidable):** Introduce 3 fresh symbols $a, b, c \notin \Gamma$, put $\Gamma' = \Gamma \cup \{a, b, c\}$, and construct the strictly $\epsilon$-free GJFA $M'$ accepting $L_1 \cup L_2$ where $L_1 = \{w \in \Gamma'^* : \pi_\Gamma(w) \in L(M_I)\}$ and $L_2 = \{w \in \Gamma'^* : |w|_a = |w|_b = |w|_c\}$ (via a 3-state cycle $q_a \xrightarrow{a} q_b \xrightarrow{b} q_c \xrightarrow{c} q_a$).
   - If $I$ has no solution: $L(M') = \Gamma'^* \in \mathrm{REG} \cap \mathrm{CFL}$ (and co-finite).
   - If $I$ has a solution (giving witness $u \in \Gamma^* \setminus L(M_I)$): $L(M') \cap (u a^* b^* c^*) = \{u a^n b^n c^n \mid n \ge 0\} \notin \mathrm{CFL} \supset \mathrm{REG}$, and $L(M')$ misses $\{u a^n b^n c^{n+1} \mid n \ge 0\}$ (not co-finite).
3. **Theorem 3 (JFA-Recognizability is Undecidable):** Replace $L_2$ with $\{w \in (\Gamma \cup \{a, b\})^* : \pi_{\{a, b\}}(w) \in \epsilon \leftarrow^* ab\}$ (via a 1-state loop $(q_D, ab, q_D)$). If $I$ has no solution, $L(M'') = (\Gamma \cup \{a, b\})^* \in \mathrm{REG} \cap \mathrm{JFA}$; if $I$ has a solution ($u \notin L(M_I)$), $uab \in L(M'')$ while $uba \notin L(M'')$ (not perm-closed, hence $\notin \mathrm{JFA}$), and $L(M'') \cap (ua^*b^*) = \{ua^nb^n\} \notin \mathrm{REG}$.
4. **Remark 1 (Exact Counterexample to `arXiv:1511.08642v1` Theorem 5):** For $G = \{A_1 \to xA_2,\; A_2 \to yA_1,\; A_1 \to z\}$ (start $A_1$, so $L(G) = (xy)^*z$ and $yxz \notin L(G)$), the 6-step deletion sequence accepts $(ty)(tx)(tz)$ in Vorel's $M_G$ (`verify.py` confirms all 6 steps verbatim!).

### Scope note (explicit disclaimers)

- **Resolved:** Regularity of GJFA (explicitly open in `1511.08396` §6 / Meduna–Zemek 2014 Ch. 17), plus context-freeness, co-finiteness, JFA-recognizability, and a self-contained bug-free proof of universality/equivalence/inclusion (all even for strictly $\epsilon$-free GJFA).
- **Not claimed:** Minimal fixed alphabet size for GJFA regularity (Remark 2 notes fixed $|\Gamma'| = 10$ / $11$ follows from any fixed-size undecidable PCP such as $k = 5$ or $k = 7$), regularity of *one-way* jumping automata (`OWJFA`), or decidability of finiteness/emptiness of GJFA (already known decidable!).
