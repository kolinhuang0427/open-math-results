# Blind Pro Adversarial Audit — `abiteboul-bourhis-vianu-icdt2016-max-sim`

- **Auditor:** `audit-3` (blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, compiled *ICDT 2016 / LIPIcs* VoR PDF, and external literature search)
- **Date:** `2027-01-01`
- **Verdict:** **`PASS`**

## Executive Summary

The counterexample and proof in `PROOF.md` refuting the universal existence of a maximum simulation without `hide` (Abiteboul, Bourhis, and Vianu, *ICDT 2016*, *LIPIcs* **48**, Section 5, p. 10:11 / PDF p. 11) are **mathematically sound, complete, non-trivial, and airtight**. Every definition, rule, footnote, page/theorem citation, and verbatim excerpt matches the compiled published VoR PDF; every syntactic and semantic case of distributed Datalog with access control (`d-datalog_{ac}`, Definition 1, Definition 3, Definition 5 + Footnote 1, Definition 13, and Section 5) is handled cleanly — including arbitrary finite helper intensional relations, variable head peers $z$, variable head relations $Z_0$ (even $Z_0 = z$ or $Z_0$ occurring in arguments), $k = 0$ bodyless rules under both peer-domain and full-`adom` evaluation of the fresh variable $y$, self-joins, and arbitrary mutual recursion. All side remarks (`PROOF.md:L54`, `L119`, `L129–130`) are verified true.

`verify.py` (SHA-256 `e2e5250fff9c6449117413ca57e172d6821a43dfc982553b8294ff06e9c037da`, `9689` AST nodes) passes deterministically (`PYTHONHASHSEED=1,2,3`, `RC=0`), obeys the pure-integer `ast`/`signal`-only self-AST contract, leaves zero `__pycache__`, and accurately encodes the paper's semantics. `PROOF.md` has zero internal pipeline leaks and balanced math delimiters.

Only one stale housekeeping line in `TARGET.md` (`L54`, contradicting `TARGET.md:L47–50` — to be cleaned up when updating `TARGET.md`) and five minor, non-blocking exposition/code nits (`N1`–`N5`) are noted below.

---

## 1. Primary Source Verification (Compiled *ICDT 2016 / LIPIcs* VoR PDF)

Checked directly against the compiled published VoR PDF (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol048-icdt2016/LIPIcs.ICDT.2016.10/LIPIcs.ICDT.2016.10.pdf`):

- **Bibliographic & VoR PDF receipts (all EXACT matches with `TARGET.md` and `PROOF.md`):**
  - Authors: Serge Abiteboul, Pierre Bourhis, and Victor Vianu.
  - Title: *A Formal Study of Collaborative Access Control in Distributed Datalog*.
  - Venue: *19th International Conference on Database Theory (ICDT 2016)*, *LIPIcs* **48**, Article No. 10, pp. 10:1–10:17, 2016; `doi:10.4230/LIPIcs.ICDT.2016.10`.
  - VoR PDF: `17` pages, SHA-256 `c678a1fb1271fc8f15de1cb675ecea4edd40f6d6e52095a99ce77e66952c10bb` (exact match).
  - License (PDF p. 1): `© Serge Abiteboul, Pierre Bourhis, and Victor Vianu; licensed under Creative Commons License CC-BY` (exact match).
- **Verbatim open question & definitions verified against VoR PDF:**
  - **Open question (Section 5, p. 10:11 / PDF p. 11):** *"The question of whether a maximum simulation always exists remains open. Moreover, there does not exist an algorithm building a maximum simulation, if such exists."* — Exact verbatim match in `TARGET.md:L33` and `PROOF.md:L38` (plain text omits italics on *if such exists*, nit `N4`).
  - **Definition 1 (p. 10:3):** Distributed Datalog rule syntax ($k \ge 0$, single body peer $p \in \mathrm{dom}(\sigma)$, $z \in \mathrm{dom}(\sigma) \cup \mathcal{V}$, $Z_0 \in \mathrm{Int} \cup \mathcal{V}$, safety: every variable in the head appears in some $\bar{x}_i$ for $i \ge 1$; disjoint infinite $\mathrm{Ext}, \mathrm{Int}, \mathcal{P}, \mathcal{D}_p, \mathcal{V}$; finite instances over $\mathcal{D}$). Matches `PROOF.md:L14–17`.
  - **Definition 3 (p. 10:4):** Immediate consequence operator $\Gamma_P$, monotonicity, active domain (values occurring in $P$, $I$, or $\mathrm{dom}(\sigma)$), improper facts ignored. Matches `PROOF.md:L28, L84–85, L93`.
  - **Section 3 (pp. 10:4–10:5):** Focuses on READ privilege (`acl@p` of arity 2 in `int(p)`), no `acl` in rule bodies, application rules have $Z_0 \neq \mathrm{acl}$, access control rules have head `acl@p(Z, z)` at body peer $p$. Matches `PROOF.md:L17`.
  - **Definition 5 & Footnote 1 (pp. 10:5–10:6):** $\widehat{P}$ construction Rules (1)–(5), Footnote 1 substituting $R_0$ for $Z_0$ everywhere in the rule, Rule (4) explicitly excluding $R_0 = \mathrm{acl}$, state semantics $[P](I) = \{R@p(\bar{a}) \in \widehat{P}(I) \mid p \in \mathrm{dom}(\sigma), R \in \mathrm{int}(p)\}$. Matches `PROOF.md:L18–28`.
  - **Definition 13 (p. 10:9):** *static* (empty bodies in $P_{\mathrm{pol}}$), *simple* (only extensional body atoms in $P_{\mathrm{pol}}$), *local for $P_{\mathrm{app}}$* (body atoms extensional or intensional not depending on non-local relations). Matches `PROOF.md:L54`.
  - **Section 5 (pp. 10:11–10:13):** Simulation definition (uses relations of $P$ and possibly additional intensional relations; agrees on intensional relations of $P$ for every extensional instance $I$), Example 21 (confirms inclusion compares projections onto non-$\mathrm{acl}$ intensional relations of $P$), Theorem 22, maximum simulation definition, Theorem 23, Definition 24 ($\mathrm{MAC}(P_{\mathrm{pol}}, P)$), Theorem 25(ii) (`static` in theorem statement vs `simple` in the immediately following prose sentence on p. 10:12 — `PROOF.md:L54` accurately notes this exact paper quirk!), and Theorem 26 (with `hide` under $(\dagger)$). Matches `PROOF.md:L6, L30–34, L54, L129`.
- **Literature check:** Web search confirms no published journal version or follow-up settling this ICDT 2016 open question.

---

## 2. Line-by-Line Mathematical Audit

### 2.1 Schema, Policy, Goal $P$, and Simulations $P_1, P_2$ (`PROOF.md:L42–73`) — **AIRTIGHT**

- **Schema $\sigma$ (`L44–46`):** $\mathrm{dom}(\sigma) = \{p, q\}$, $\mathrm{ext}(p) = \{A/1, C/1, E/1\}$, $\mathrm{ext}(q) = \emptyset$, $\mathrm{int}(p) = \{T/1, \mathrm{acl}/2\}$, $\mathrm{int}(q) = \{S/1, \mathrm{acl}/2\}$. Valid schema per Section 2–3.
- **Policy $P_{\mathrm{pol}}$ (`L49–50`):** $\mathrm{acl}@p(E, q) \mathrel{:\text{--}} T@p(x)$. Legal access-control rule ($E \in \mathrm{Ext} \subseteq \mathcal{D}$, $q \in \mathcal{P} \subseteq \mathcal{D}$, head peer equals body peer $p$, no head variables, body relation $T \in \sigma(p) \setminus \{\mathrm{acl}\}$). Local for $P, P_1, P_2$ by Definition 13 ($T@p$ depends only on $A@p, C@p \in \mathrm{ext}(p)$). Neither static nor simple — which is mathematically necessary since for simple policies $\mathrm{acl}$ depends only on extensional relations (independent of $P_{\mathrm{app}}$) so $\mathrm{MAC}$ is a maximum simulation.
- **Goal $P$ (`L51–57`):** All 3 rules satisfy Definition 1 (single body peer $p$, head variable $x$ in body, body-only variable $y$ permitted, no `acl`). Access-control-free semantics `L57` is exact for all finite instances $I$.
- **Valid simulations $P_1$ and $P_2$ (`L61–73`):**
  - $P_1$: $T@p(x) \mathrel{:\text{--}} A@p(x)$ yields $[(P_{\mathrm{pol}} \cup P_1)](I) = \{T@p(u) : A@p(u) \in I\} \subseteq P(I)$ (projected on $\{T@p, S@q\}$).
  - $P_2$: $T@p(x) \mathrel{:\text{--}} C@p(x);\, S@q(x) \mathrel{:\text{--}} E@p(x)$. When $I(C@p) = \emptyset$, $\widehat{T}@p$ is empty, so $\mathrm{acl}@p(E, q)$ and $\widehat{E}@p(\cdot, q)$ are empty, blocking Rule (4) for $S@q(x) \mathrel{:\text{--}} E@p(x)$ (which requires $\widehat{E}@p(x, q)$), giving $\emptyset \subseteq P(I)$. When $I(C@p) \neq \emptyset$, $\widehat{T}@p(v, p)$ triggers $\mathrm{acl}@p(E, q)$, enabling $\widehat{E}@p(u, p)$ and $\widehat{E}@p(u, q)$ and giving $\{T@p(v) : C@p(v) \in I\} \cup \{S@q(u) : E@p(u) \in I\} \subseteq P(I)$.
  - Note: even if inclusions in Section 5 also compared `acl` facts (not only $\{T@p, S@q\}$), $P_{\mathrm{app}}$ would still have to match $T@p(d_0)$ on $I_1$ and $S@q(d_1)$ on $I_2$, and the proof goes through unchanged.

### 2.2 Non-Existence Proof & Transfer Lemma (`PROOF.md:L77–123`) — **AIRTIGHT**

- **Setup (`L79–87`):** Arbitrary finite $P_{\mathrm{app}}$ without `hide` over $\sigma' \supseteq \sigma$ ($\mathrm{dom}(\sigma') = \{p, q\}$, $\mathrm{ext}(\sigma') = \mathrm{ext}(\sigma)$, arbitrary finite additional intensional relations of arbitrary arities $a \ge 0$). Distinct $d_0, d_1 \in \mathcal{D}_p$ not occurring in $P_{\mathrm{app}}$ exist since $\mathcal{D}_p$ is infinite and $P_{\mathrm{app}}$ is finite.
  - **Active-domain equality (`L83–85`):** Holds under **both** possible readings of Definition 3 (tuple values only, or tuple values plus relation symbols appearing in $I$), because Rule (2) of Definition 5 explicitly embeds every extensional relation symbol $A, C, E \in \mathrm{ext}(p)$ as a constant in $\widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}$, and both $I_2$ and $I_3$ contribute $\{d_0, d_1\}$.
- **Step 1 (`L89–94`):** Maximality over $P_1$ on $I_1$ gives $T@p(d_0) \in [(P_{\mathrm{pol}} \cup P_{\mathrm{app}})](I_1)$; only Rule (5) derives unbarred intensional $T@p(d_0)$, forcing $\widehat{T}@p(d_0, p)$, hence $\mathrm{acl}@p(E, q)$ by Rule (3). Since $I_1 \subseteq I_3$ and $\mathrm{adom}(I_1) \subseteq \mathrm{adom}(I_3)$, monotonicity of $\Gamma_{\widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}}$ gives $\mathrm{acl}@p(E, q) \in K$, and since $E@p(d_1) \in I_3$, Rules (1) and (2) give both $\widehat{E}@p(d_1, p) \in K$ and $\widehat{E}@p(d_1, q) \in K$. **Airtight.**
- **Step 2 (`L96–100`):** Maximality over $P_2$ on $I_2$ gives $S@q(d_1) \in [(P_{\mathrm{pol}} \cup P_{\mathrm{app}})](I_2)$, so $\widehat{S}@q(d_1, q) \in \widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}(I_2)$ by Rule (5). **Airtight.**
- **Step 3 — Transfer Lemma (`L102–117`):**
  - Base $m = 0$: $J_0 = I_2$ has no barred facts.
  - Step $m \to m + 1$ for $\widehat{R}_0@z_0(\bar{u}, y_0) \in J_{m+1} \setminus J_m$ with $z_0, y_0 \in \{p, q\}$ and ($y_0 = q$ or $z_0 = q$):
    - Rules (3) and (5) never derive barred facts.
    - Rule (1) requires $R \in \mathrm{ext}(r)$, forcing $r = z_0 = y_0 = p$ (since $\mathrm{ext}(q) = \emptyset$), contradicting ($y_0 = q$ or $z_0 = q$).
    - Rule (2) forces $r = p$, hence $y_0 = q$. Since $P_{\mathrm{app}}$ has no `acl` rules, Rule (4) explicitly excludes $R_0 = \mathrm{acl}$ (and derives only barred relations), Rule (5) for `acl` has undefined body $\widehat{\mathrm{acl}}$ (excluded from $\widehat{\sigma'}$), and $P_{\mathrm{pol}}$ has sole rule $\mathrm{acl}@p(E, q) \mathrel{:\text{--}} T@p(x)$, the only `acl` fact derivable in $J_m$ is $\mathrm{acl}@p(E, q)$. Thus $R = E$ and $\bar{u} = (d_1)$, covered by Step 1.
    - Rule (4): handles Footnote 1 substitution of $R_0 \neq \mathrm{acl}$ for $Z_0$ everywhere (note that if $Z_0 = z$, substituting $R_0 \in \mathrm{Int}$ gives $z' = R_0 \notin \mathrm{dom}(\sigma')$ since $\mathrm{Int} \cap \mathcal{P} = \emptyset$, so the rule never fires). Freshness of $y$ guarantees modifying $\nu$ only at $y \mapsto y' \in \{p, q\}$ leaves $z_0, \bar{u}, \nu(\bar{x}'_i)$ untouched.
      - For $k = 0$: safety (Definition 1) forces $z_0$ and $\bar{u}$ to be constants, so instantiating fresh $y$ to $y' = p$ and $y' = q$ yields both in $K$ (and even under full-`adom` evaluation of $y$, any facts $\widehat{R}@r(\bar{u}, a)$ with $a \notin \{p, q\}$ can never participate in deriving any fact with $y \in \{p, q\}$ or $z_0 \in \{p, q\}$).
      - For $k \ge 1$: because $z_0, y_0 \in \{p, q\}$ and ($y_0 = q$ or $z_0 = q$), at least one of $y_0, z_0$ equals $q$, so every body atom satisfies $\widehat{R}_i@r(\nu(\bar{x}'_i), q) \in J_m$. By IH (with $y = q$), both $\widehat{R}_i@r(\nu(\bar{x}'_i), p) \in K$ and $\widehat{R}_i@r(\nu(\bar{x}'_i), q) \in K$. Since $z_0 \in \{p, q\}$, Rule (4) fires in $K$ under both $\nu_p$ and $\nu_q$. **Airtight.**
- **Step 4 (`L121–123`):** Applying Step 3 to $\widehat{S}@q(d_1, q) \in J_m$ gives $\widehat{S}@q(d_1, q) \in K$, hence $S@q(d_1) \in [(P_{\mathrm{pol}} \cup P_{\mathrm{app}})](I_3) \setminus P(I_3)$, contradicting $[(P_{\mathrm{pol}} \cup P_{\mathrm{app}})] \subseteq P$. **Airtight.**
- **Extra-peer remark (`PROOF.md:L119`):** Independently verified **TRUE**: for $\mathrm{dom}(\sigma') = \{p, q\} \cup W$ with $\mathrm{ext}(w) = \emptyset$ ($\forall w \in W$), the invariant holds by strengthening the induction with the auxiliary clause: *"for $y \in W$, $\widehat{R}@r(\bar{u}, y') \in K$ for all $y' \in \mathrm{dom}(\sigma')$"* (since neither Rule (1) nor Rule (2) can derive any $w$-tagged fact, every $w$-tagged fact descends purely from $k = 0$ rules, which handles the $z_0 \in W, y_0 = q$ branch of Rule (4)). *(See non-blocking nit `N2` below.)*

---

## 3. Audit of `verify.py`

- **SHA-256 & filesystem hygiene:**
  - `shasum -a 256 targets/abiteboul-bourhis-vianu-icdt2016-max-sim/verify.py` = `e2e5250fff9c6449117413ca57e172d6821a43dfc982553b8294ff06e9c037da` (prefix `e2e5250f` matches `TARGET.md:L49`).
  - AST node count: `9689` (matches `TARGET.md:L49`).
  - Zero `__pycache__` directories in `targets/abiteboul-bourhis-vianu-icdt2016-max-sim/`.
- **Determinism & contract (`PYTHONHASHSEED=1,2,3`):**
  - Ran `.venv/bin/python -u -B -W error targets/abiteboul-bourhis-vianu-icdt2016-max-sim/verify.py` across `PYTHONHASHSEED=1, 2, 3`: **bit-for-bit identical stdout, `RC=0`**:
    ```
    SUITE1_BASE=PASS inst16=16 inst64=64 tri=4 p12_leak=OK local_not_static=OK
    SUITE2_TRANSFER_2P=PASS progs=320 hat_checks=8993 k0_rules=277 var_rel=223 var_peer=244 adom_xchk=40
    SUITE3_TRANSFER_3P=PASS progs=120 hat_checks=3899
    SUITE4_NEG=PASS controls=4
    ALL_CHECKS_PASSED
    ```
  - `ast_audit` (`L30–54`): stdlib-minimal (`ast`, `signal` only), `signal.alarm(30)`, zero `float`/`complex`/`/`/`**`/`pow`, zero `sys.argv`, restricted `open`.
- **Semantic fidelity & independent adversarial check:**
  - Verified `translate_def5` (`L193–246`), `fire_rule_with_env` (`L275–307`), `eval_fixpoint_stages` (`L322–369`), `is_policy_local` (`L430–464`), and `check_transfer_on_program` (`L670–710`) faithfully match Definitions 1, 3, 5 (Footnote 1), 13, and Section 5.
  - Independently ran an additional adversarial test exercising mixed arities (`0`-ary and `2`-ary intensional relations), `Z_0 = z` (same variable in head relation and head peer), 3-peer chain `r -> r -> q` (triggering $z_0 = r, y_0 = q$), both `y_over_adom=False` and `y_over_adom=True`, and verified the strengthened `r`-tagged 3-peer invariant (`hat_checks=32`, `r_tagged_facts=18`, all passed).

---

## 4. Scope, Hygiene, and Non-Blocking Notes

- **Leak & formatting lint (`PROOF.md` & `verify.py`):**
  - `PROOF.md` (`130` lines, `18022` bytes): `0` internal pipeline leaks (`notes/`, `scratch/`, `RESULTS.md`, `watch/`, `AUDIT`, worker names, `#seq`, `Gate`, `pre-audit`, `internally audited`, `pending`, `candidate`, `residual`, `file://`, `/Users/`); balanced `$`/`$$` (`in_dd_at_eof=False`); valid relative link `[TARGET.md](TARGET.md)`; honest Section 5 (`L129–130`).
  - `verify.py` (`1098` lines, `41314` bytes): `0` pipeline leaks (only benign `ast_audit` self-audit function/comment).
- **Non-blocking housekeeping & polish notes:**
  - **Housekeeping (`TARGET.md:L52–54`):** `TARGET.md:L54` still carries the stale pre-solution bullet *"Screened open problem only; **no proof, counterexample, or resolution is claimed**."* directly underneath `## Candidate Resolution (2027-01-01)` (`L47–50`); remove/update this line when updating `TARGET.md` status.
  - **Nit N1 (`PROOF.md:L87, L104`):** Definition 3 defines $\widehat{P}(I)$ as the projection onto intensional relations of $\mathrm{lfp}(\Gamma_{\widehat{P}}, I)$, whereas `L87` denotes the full least fixpoint containing $I_3$ by $K := \widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}(I_3)$ (and `L104` writes $\widehat{P_{\mathrm{pol}} \cup P_{\mathrm{app}}}(I_2) = \bigcup_{m \ge 0} J_m$); harmless because $K$ is explicitly defined as the fixpoint containing $I_3$ and agrees with the intensional projection on all barred and intensional facts.
  - **Nit N2 (`PROOF.md:L119`):** In the parenthetical 3-peer remark (`w \notin \{p, q\}` with $\mathrm{ext}(w) = \emptyset$), the stated invariant is true, and noting that the induction strengthens with ($y \notin \{p, q\} \implies \forall y' \in \mathrm{dom}(\sigma'),\, \widehat{R}@r(\bar{u}, y') \in K$) for the $z_0 = w, y_0 = q$ case would make the remark self-contained.
  - **Nit N3 (`PROOF.md:L17`):** Writes `d-datalog^{ac}` (superscript) instead of the paper's `d-datalog_{ac}` (subscript).
  - **Nit N4 (`PROOF.md:L38`, `TARGET.md:L33`):** Plain-text quote omits italics on *if such exists* (all words and punctuation are exact).
  - **Nit N5 (`verify.py:L175–177`):** `check_rule_legal(..., "pol")` does not assert `hp == C(bp)` (head peer equals body peer for access-control rules), though `make_policy()` satisfies it (`hp == C("p")`).
