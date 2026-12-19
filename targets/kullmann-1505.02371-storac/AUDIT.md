# Independent Blind Audit Report — `targets/kullmann-1505.02371-storac`

- **Auditor:** `c-aud-2` (strictly blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17T08:28Z`
- **Inputs inspected:** `TARGET.md`, `PROOF.md` (all 144 lines / 24,394 bytes), primary source `tools/.arxiv_cache/eprint/1505.02371/main.tex` (`def:maxaut` L1880–1890, §3 oracle $\mathcal{O}_1$ L1892–1900, `def:algoAbs` & `lem:corrbs` L2019–2036, `que:storac` L2155–2159, `MarquesSilvaJanota2014` L2384–2390), and independent checker report `notes/check-c-chk-2.md` (plus re-execution of `notes/check_c_chk_2.py`).
- **Verdict:** **PASS (with mandatory 1-line pre-Gate-5 patches `M1` and `M2`)** — the Main Theorem (Clause 1 of `que:storac` in the asymptotically tight form $(1 - o(1))\log_2 n(F)$, conditional on $\mathrm{PH} \neq \Sigma_3^p$) and its architecture are completely sound, **but** two genuine proof-text bugs must be patched before Gate 5:
  - **`M1` (Lemma 1, L40 & L48):** Missing repeated-query witness consistency ($\alpha_i = \alpha_j$ whenever $G_i = G_j$ as clause-sets, and $\alpha_i \in \{0, 1\}^{\mathrm{var}(G_i)}$), needed because `main.tex` L1895 defines $\mathcal{O}_1 : \mathcal{CLS} \to \{0\} \cup (\{1\} \times \mathcal{PASS})$ as a *function*.
  - **`M2` (Lemma 3 / Yap 1983, L107):** Literal wrong quantifier $\forall \sigma\,(\sigma \models \psi \lor \exists w\,\mathrm{ver}(\psi, a, w))$ instead of $\exists \sigma\,\exists w\,(\sigma \models \psi \lor \mathrm{ver}(\psi, a, w)) \in \Sigma_1^p$ for $\psi \in \mathrm{UNSAT} \to N(\psi, a)$.
  Apply `M1`–`M2` (mandatory) plus minor `M3`–`M4` before Gate 5 commit/push.

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Checked directly against Oliver Kullmann and João Marques-Silva, *"Computing maximal autarkies with few and simple oracle queries"*, `arXiv:1505.02371v2` (2015-08-02; *SAT 2015*, LNCS 9340:138–155, `10.1007/978-3-319-24318-4_11`), `main.tex`:
- **Conjecture `que:storac` (L2155–2157):** *"The computation of a maximal autarky for input $F \in \Cls$, when using a SAT oracle $\oracleo$, in general needs $\Omega(\log_2(n(F)))$ many calls; possibly one can even show that for every (deterministic) algorithm there exists an instance needing at least $\log_2(n(F))$ many calls."*
- **Oracle $\mathcal{O}_1$ (§3, L1895):** Explicit polynomial-time computation outside oracle calls; $\mathcal{O}_1 : \mathcal{CLS} \to \{0\} \cup (\{1\} \times \mathcal{PASS})$ maps UNSAT to $0$ and SAT to $(1, \alpha)$ with $\alpha \models G$.
- **Scope (`CHARTER.md` L15):** Exact match for **Clause 1** (in the asymptotically tight form $(1 - \varepsilon)\log_2 n(F)$ for every $\varepsilon > 0$, conditional on $\mathrm{PH} \neq \Sigma_3^p$ — any unconditional $\Omega(\log n)$ bound implies $\mathrm{P} \neq \mathrm{NP}$). Properly excludes Clause 2 (exact additive $\ge \log_2 n(F)$ threshold), unbounded-time algorithms, $\forall^\infty n$ vs. $\exists^\infty n$, and $\mathcal{O}_0$/$\mathcal{O}_{01}$ (`que:main`, `que:perfdiff`, `que:leancomp`).

---

## 2. Line-by-Line Mathematical Audit

1. **Preliminaries, Block-Autarky Claim, and (I1)–(I3) (§1, L14–32):** **Airtight.**
   - Disjoint-block encoding $F(\mathbf{u}) = T(u_1) \sqcup \dots \sqcup T(u_m) \sqcup F_{\mathrm{pad}}$: $s \le n(F(\mathbf{u})) \le (m + 1)s$ (minor nit `M4`: bit-length of $F(\mathbf{u})$ with binary variable indices is $O(m \ell \log(m\ell))$, still $\mathrm{poly}(\ell)$).
   - Block-autarky claim ($\varphi \models T(u_i) \iff T(u_i) \in \mathrm{SAT} \iff u_i \in \mathrm{SAT}$ for every $\varphi \in \mathrm{aut}_{\max}(F(\mathbf{u}))$): verified including empty $T(u_i) = \emptyset$, $\bot \in T(u_i)$, partial autarkies on SAT blocks, and non-lean UNSAT blocks. Matches `main.tex` L1882–1886.
   - Identities (I1)–(I3) for $\mathrm{BL}_k$ and $\mathrm{coBL}_k$: verified by induction on $k$ for both parities.

2. **Lemma 1 — Witness-to-Decision Collapse (§2, L36–54):** **Airtight once `M1` is applied.**
   - Step-and-query capping in $E_a(F)$ properly rejects dishonest prefixes exceeding $T(|F|)$ steps or $Q$ queries; $a^{\mathrm{true}}$ witnesses nonemptiness; `L40` and `L48` need `M1` (restrict $\alpha_i : \mathrm{var}(G_i) \to \{0, 1\}$ and enforce $\alpha_i = \alpha_j$ whenever $G_i = G_j$ as clause-sets, and set $\beta := \alpha^*_j$ when $G_i = G_j$ for some $j < i$) so the oracle $\mathcal{O}_1$ is a strictly well-defined total *function* $\mathcal{CLS} \to \{0\} \cup (\{1\} \times \mathcal{PASS})$ (matching `main.tex` L1895) — note $j < i$ cannot have $a^*_j = 0$ by minimality of $i$.
   - Prefix-by-prefix extraction of $a^*(F)$ ($Q$ queries) plus $E_{a^*(F), 1}(F)$ ($1$ query) verified by induction on $i$ (including $Q = 0$). (Also note in `L38`/`L126` that $E_a$ may equivalently take $\mathbf{u}$ directly and pass $\mathbf{u}$ to $g$, so $T(u_1), \dots, T(u_m)$ are explicitly available.)

3. **Lemma 2 — Adaptive $\mathrm{NP}$ Queries into $\mathrm{coBL}_{2^R}$ (§3, L58–73):** **Airtight.**
   - Lex-max $z^*(\mathbf{u})$ matches unique true execution path ($Q_0$ holds vacuously); since $2^R \le m = \ell^C = \mathrm{poly}(\ell)$, `S_t(u)` (with `(u, t)` as input) is decided in uniform $\mathrm{poly}(\ell)$ nondeterministic time; Cook–Levin compiles each `S_{t_j}(u)` to `f_j` in $\mathrm{poly}(\ell)$ time; switch-point count $L \le 2^R - 1 < m$ handles both $b_0 = 1$ ($m - L \ge 1$) and $b_0 = 0$ ($m - L - 1 \ge 0$), including $R = 0$ and $L = 0$ ($m = 1$ gives $\mathrm{coBL}_1(\top) = 0$).

4. **Lemma 3 — Polynomial-Level Kadin Collapse + Yap 1983 (§4, L77–109):** **Airtight once `M2` is applied.**
   - $0$-hard exists; $m$-hard contradicts (I1); maximal $j^* \in \{0, \dots, m - 1\}$ with $k = m - j^* \in \{1, \dots, m\}$ gives $(\star)$ via (I3); $(\star\star)$ verified across all three cases ($k = 1$, $k \ge 3$ odd, $k \ge 2$ even) and the $(\Rightarrow)$ maximality contradiction; advice $a_\ell = (k, \mathbf{z}^*)$ has length $O(\ell^{C+1}) = \mathrm{poly}(\ell)$ (with finite hardcoding for $\ell < \ell_0$); $|y_k| = \mathrm{poly}(\ell)$; yields $\mathrm{UNSAT} \in \mathrm{NP}/\mathrm{poly}$, hence $\mathrm{coNP} \subseteq \mathrm{NP}/\mathrm{poly}$.
   - Inline Yap 1983 (L105–109): requires `M2` ($\exists \sigma\,\exists w\,(\sigma \models \psi \lor \mathrm{ver}(\psi, a, w)) \in \Sigma_1^p$, not $\forall \sigma$; then $\forall \psi\,(\Pi_1^p \land \Sigma_1^p) \in \Pi_2^p$, plus explicit padding of $\psi_{x, y, z}$ to a single polynomial length $\ell(|x|)$). With `M2`, $\Pi_3^p \subseteq \Sigma_3^p \implies \mathrm{PH} = \Sigma_3^p$ is exact!

5. **Main Theorem (§5, L113–131):** **Airtight** (with minor rational-$\varepsilon'$ note `M3`).
   - Verified $C > (1 - \varepsilon')/\varepsilon' \implies (1 - \varepsilon')(C + 1) < C$, $2^{R(\ell)} \le 2((m + 1) c_0 \ell)^{1 - \varepsilon'} = O(\ell^{(1 - \varepsilon')(C + 1)}) \le \ell^C = m$ for all $\ell \ge \ell_0$, and chaining Lemmas 1–3.

---

## 3. Independent Mechanical Check

Re-ran `c-chk-2`'s independent verifier (`.venv/bin/python -B -W error -u targets/kullmann-1505.02371-storac/notes/check_c_chk_2.py`, exit `0`, `0` warnings; `0 float`, `0 ast.Div`; author `verify.py` unread): **PASS** (`4` max autarkies, `783` `(I1)–(I3)`, `2,120` Lemma 2 tables `R = 1..3`, `60` adaptive witness-oracle algorithms `Q = 1..4`, `24` Lemma 3 Kadin reductions `m = 1..4`, `4` exact exponent checks). *(Note: proof is 100% pure human-verifiable complexity theory; script is a sanity check.)*

---

## 4. Defects to Fix Before Gate 5 Push

### Mandatory (`M1`–`M2`)
1. **`M1` — Functional-oracle repeated-query consistency (`PROOF.md` L40, L48):**
   - On L40, specify each guessed assignment has $\alpha_i : \mathrm{var}(G_i) \to \{0, 1\}$ (so $|\alpha_i| = \mathrm{poly}(|F|)$ is bounded) **and** add *"and $\alpha_i = \alpha_j$ whenever $G_i = G_j$ (as clause-sets) with $i, j \le r$ and $a_i = a_j = 1$"*. (Easily checked in polynomial time by canonical sorting, so both predicates stay in $\mathrm{NP}$.)
   - On L48, replace *"pick $\beta \models G_i$"* with *"if $G_i = G_j$ for some $j < i$ (necessarily with $a^*_j = 1$ by minimality of $i$), set $\beta := \alpha^*_j$; otherwise pick any $\beta : \mathrm{var}(G_i) \to \{0, 1\}$ with $\beta \models G_i$."* (Now steps $1, \dots, i$ extend to a genuine total *function* $\mathcal{O}_1 : \mathcal{CLS} \to \{0\} \cup (\{1\} \times \mathcal{PASS})$ matching `main.tex` L1895.)
2. **`M2` — Wrong quantifier in inline Yap 1983 (`PROOF.md` L107):**
   - Replace *"and $\psi \in \mathrm{UNSAT} \to N(\psi, a)$ is $\Pi_2^p$ ($\forall \sigma\,(\sigma \models \psi \lor \exists w\,\mathrm{ver}(\psi, a, w))$)"* with *"and $\psi \in \mathrm{UNSAT} \to N(\psi, a)$ is $\Sigma_1^p$ ($\exists \sigma\,\exists w\,(\sigma \models \psi \lor \mathrm{ver}(\psi, a, w))$)"*; with $\forall \psi$ in front of the $\Pi_1^p \land \Sigma_1^p$ body, $\mathrm{exact}(a)$ is still a $\Pi_2^p$ predicate. Also add *"padded to a common polynomial length $\ell(|x|)$"* for $\psi_{x, y, z}$.

### Minor Non-Blocking Cleanups (`M3`–`M4`)
3. **`M3` — Rational $\varepsilon'$ (`PROOF.md` L117–120):** Shrink $\varepsilon$ to a fixed rational $\varepsilon' = 1/b \in (0, \varepsilon]$ ($b \in \mathbb{N}$) so $Q(\ell) = \lfloor (1 - \varepsilon') \log_2((m + 1)s) \rfloor$ is explicitly polynomial-time computable in exact integer arithmetic (largest $q$ with $2^{bq} \le ((m + 1)s)^{b-1}$).
4. **`M4` — Upper bound citation & bit-length (`TARGET.md` L32, `PROOF.md` L8, L20, L38):** Note `lem:corrbs` (L2035) writes $\lceil \log_2 n(F) \rceil$ (for $n(F) > 0$; vs. $\lfloor \log_2 n(F) \rfloor + 1$ at powers of $2$), write bit-length $|F(\mathbf{u})| = O(m \ell \log(m\ell))$ on L20, and pass $\mathbf{u}$ (rather than only unparsed $F(\mathbf{u})$) when computing $g$ in L126. Also briefly credit Buss–Hay (1991) / Wagner (1990) / Kadin (1988) / Beigel (1991) / Chang–Kadin (1996) for the classical Boolean-hierarchy / bounded-query collapse techniques combined in Lemmas 2–3.

---

## 5. Recommendation & Gate 3 Focus

**PASS** (subject to applying mandatory `M1`–`M2` before Gate 5 commit/push; label: *"written proof, internally audited"*). Handing off to `@c-wch-2` (distinct from Gate 2 watcher `@c-wch-1` `#1010`) for the Gate 3 novelty check within 1 hour, specifically checking:
1. **Folklore / classical query-complexity prior art:** whether any paper — especially **Marques-Silva & Janota (`ECCC TR14-031`, *AIJ* 2016)**, **Janota–Lynce–Marques-Silva (*AI Commun.* 2015)**, **Mencía–Ignatiev–Previti–Marques-Silva (*SAT 2016*, `mipms-sat16a`)**, **Hemaspaandra–Rothe / Krentel (1988) / Beigel (1988, 1991) / Buss–Hay (1991) / Chang–Kadin (1996) / Wagner (1990) / Jenner–Torán (1995) / Fortnow–Pavan–Sengupta**, or **Kullmann (2001)** — already proved $\Omega(\log n)$ (or $(1 - \varepsilon)\log_2 n$) SAT witness-oracle queries are required for maximal autarkies (or $\mathrm{FP}^{\mathrm{NP}[\mathrm{wit}, (1-\varepsilon)\log n]}$ lower bounds for backbone/MCS/autarky unless $\mathrm{PH}$ collapses);
2. **2015–2026 citers** of `10.1007/978-3-319-24318-4_11` / `1505.02371` (incl. `LIPIcs.SAT.2026.8` *Conditional Autarkies*, *JELIA 2026* *Explanations of Unsatisfiability Beyond Minimal Subsets*, and `2016–2026` papers by Marques-Silva/Kullmann/Ignatiev/Janota/Bendík);
3. `cslib-frontier` (`BooleanHierarchy/Kadin.lean` & any `QueryComplexity`/`WitnessOracle`/`Autarky` files via live reset `gh`), plus `novelty_grep`, `isitsolved`, `lefttosolve`, `hexagonmath`, `eccc`, `arXiv`.
