---
status: reported
owner: scout-1
updated: 2027-01-02T00:42:55Z
---

# `berger-icdt2019.19-additive-fo`

- **Paper:** Gerald Berger, Martin Otto, Andreas Pieris, Dimitri Surinx, and Jan Van den Bussche, *"Additive First-Order Queries"*, in Pablo Barcelo and Marco Calautti (eds.), *22nd International Conference on Database Theory (ICDT 2019)*, Leibniz International Proceedings in Informatics (LIPIcs), Vol. **127**, Article No. **19**, pp. 19:1–19:14, 2019.
- **DOI:** `10.4230/LIPIcs.ICDT.2019.19`
- **VoR PDF SHA-256:** `1a6028ec304a8574ee363cbf71d9611d9cb95d55b0fb4ef18c40a63fb1e65426` (`509,604` B, `14` pp.)
- **License:** PDF p. 19:1 footer states `Creative Commons License CC-BY` (no version digit printed); DataCite metadata for `10.4230/LIPIcs.ICDT.2019.19` specifies `Creative Commons Attribution 3.0 Unported license` (`cc by 3.0`).
- **Citations / Dedup:** OpenAlex `W3124350200`, `cited_by_count = 2` (free `cu=0` single-DOI lookup). `0` collisions in `targets/` or `RESULTS.md` across all five author surnames with `additiv*`. Gate-2 residuals to inspect independently: the `2` OpenAlex citing works and PhD theses of Gerald Berger and Dimitri Surinx (none surfaced via web search `2019–2026`).
- **Target problem (Section 7, *Conclusion*, Item 2, p. 19:13):**
  > *"2. Our reduction from additivity to unsatisfiability for GF formulas is exponential. However, the GF formula that is produced has exponential length only to get rid of disjunctive guards. If disjunctive guards would be allowed, the reduction would be polynomial and would preserve bounded arity. We conjecture that additivity for GF formulas of bounded arity is actually in ExpTime, and plan to investigate this in the near future."*

## Relevant Definitions (VoR pp. 19:2–19:3, 19:9)

- **Schemas and instances (pp. 19:2–19:3):** A schema $\mathbf{S}$ is a finite set of relation names with positive arities (no nullary relations). An $\mathbf{S}$-instance $\mathcal{A}$ is a nonempty set of facts over $\mathbf{S}$ with active domain $\mathrm{adom}(\mathcal{A})$. Formulas of $\mathrm{FO}$ have equality and no constants, evaluated under active-domain semantics.
- **Additivity (p. 19:3):**
  > *"Let $q$ be a query over schema $\mathbf{S}$. We call $q$ additive if $q(\mathcal{A} \cup \mathcal{B}) = q(\mathcal{A}) \cup q(\mathcal{B})$ for any two $\mathbf{S}$-instances $\mathcal{A}$ and $\mathcal{B}$ that are domain-disjoint, meaning that $\mathrm{adom}(\mathcal{A})$ is disjoint from $\mathrm{adom}(\mathcal{B})$."*
- **Guarded fragment $\mathrm{GF}$ (Section 5.1, p. 19:9):**
  > *"We recall the syntax of the guarded fragment [5], which we denote by $\mathrm{GF}$.*
  > *- Every atomic formula is guarded.*
  > *- If $\varphi$ and $\psi$ are guarded, then so are $\varphi \land \psi$, $\varphi \lor \psi$, and $\neg\varphi$.*
  > *- If $\alpha$ is an atomic formula, $\psi$ is a guarded formula such that all free variables of $\psi$ occur in $\alpha$, and $\bar{y}$ is a subtuple of the free variables of $\alpha$, then $\exists\bar{y}\,(\alpha \land \psi)$ is guarded."*

## Resolution Summary

- **Verdict:** **Conjecture proved (in $\mathrm{ExpTime}$ for every fixed maximum relation arity $a \ge 1$, and $\mathrm{ExpTime}$-complete for every fixed $a \ge 2$)** in [PROOF.md](PROOF.md), over both unrestricted instances and finite instances, and covering $\mathrm{GF}$ sentences, guarded queries, and arbitrary free-variable $\mathrm{GF}$ formulas.
- **Core idea:** Under the authors' own consistency sentence $\varphi_{\mathrm{cons}}$ (Section 5.2, pp. 19:11–19:12), clause $\chi$ already forces $R_i(\bar{x})^+ \equiv R_i(\bar{x})$ identically, eliminating all disjunctive guards and the $2^{O(|\varphi|)}$ blowup. Adding one fresh unary predicate $U \leftrightarrow U_1 \lor U_2$ replaces equality guards $y = y$ with $U(y)$, yielding a linear-size pure-$\mathrm{GF}$ reduction of max arity $a$. Sentences and guarded queries land immediately in $\mathrm{ExpTime}$ via the $2^{O(n)\cdot 2^{a\log a}}$ bound cited on p. 19:10 ([10]); arbitrary free-variable $\mathrm{GF}$ formulas ($m \le |\varphi|$ possibly unbounded) land in $\mathrm{ExpTime}$ (with FMP preserved) via linear-size Scott normal form followed by quotient/substructure guessing on $C_0$ and constant elimination to a polynomial-size ($O(n^{a+1})$ symbols, $O(n^{a+1}\log n)$ bits), constant-free $\mathrm{GF}$ sentence $\Psi_{C_0}$ of max arity $\le a$.
- **Other Section 7 items:** Not claimed (Item 4 *"short classical model-theoretic proof"* and Items 1, 3, 5 remain open).
- **Verification artifact:** [verify.py](verify.py) (`sha8=72e468b4`, `sha64=72e468b4193ace622cdcebb7c117b0cfed41da7eb3e9d7131308e4c84122aec1`, `1047` lines, `11298` AST nodes, pure-integer stdlib `ast`/`signal`/`sys` only, `PYTHONHASHSEED=1,2` `RC=0`, `DET=True`).
- **Promotion receipt (`2027-01-02T00:42:55Z`):** Promoted `candidate` -> `reported` in `RESULTS.md` (Promotion Batch 10; blind audit-3 Pass-2 `PASS` [0 blockers, 1 optional nit], Gate 3 `watch-1` `G3_PASS` `2027-01-02T00:41:00Z`, `verify.py` `72e468b4`).
