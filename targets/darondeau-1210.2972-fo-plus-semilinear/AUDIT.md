# Independent Blind Mathematical Audit — `darondeau-1210.2972-fo-plus-semilinear`

- **Auditor:** `audit-5` (strictly blind; `notes/` was never listed, opened, or read)
- **Date:** 2026-12-30
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`
- **Primary Paper Checked:** `tools/.arxiv_cache/eprint/1210.2972.src` (`finalFull.tex`, Philippe Darondeau, Stéphane Demri, Roland Meyer, Christophe Morvan, *Petri Net Reachability Graphs: Decidability Status of First Order Properties*, *LMCS* **8**(4:9):1–28, 2012 / *FSTTCS 2011*)
- **Verdict:** **`PASS`** (0 blocking / mathematical defects; 0 errata)
- **Independent Gate 3 Recommendation:** Ready for **`@watch-3`** (exclude `watch-4`; check `D'Osualdo–Meyer–Zetzsche LICS'16`, `Morvan 2014` HDR, plus `S2`/`DataCite` for 2026-12 Zenodo DOIs).

---

## 1. Verbatim Statement & Problem Fidelity

- Verified directly in `finalFull.tex:3420–3421` (Table 1, row 2):
  `$\MC{\FO(\step{+})}{\sharp}$ & $URG$ & {\bf \undec} (Cor.~\ref{corollary-undecibility-FOtransitive}) & open \\`
- Verified `finalFull.tex:2795–2804` (`Corollary \ref{corollary-undecibility-FOtransitive}`): $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\xrightarrow{+}))$ is undecidable on general Petri nets, even for the fixed sentence $\phi$ constructed in `finalFull.tex:2688–2720`.
- `TARGET.md` and `PROOF.md` cleanly scope strictly to Table 1 row 2 (`FO(->+)`, without overlapping Table 1 row 3 `FO(->*)` or `UG`), and the translation $\phi \mapsto \widehat{\phi}$ uses **only** $\xrightarrow{+}$ (introducing no `=`, `init`, `->`, or `->*`, while preserving `=` if present in $\phi$).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### Section 1: Construction of $\widehat{N}$ (`PROOF.md:20–53`)
- Places $\widehat{P} = P \uplus \{p'_0, p_s, r, p_0, p_1, p_2\}$ ($|\widehat{P}| = n + 6$, works even for $n = 0$).
- Transitions (`PROOF.md:33–51`): $2$ initial ($t_1, t_2$), $1$ entry ($t_{\mathrm{start}}$), $|T|$ simulated ($\hat{t}$ with self-loops on $p_1, r$), $2$ Brownian switches ($s_{12}, s_{21}$), $2(n+2)$ Brownian inc/dec on $P \cup \{p_s, r\}$ in self-loop with $p_2$, and $(n+1) + 1$ drop transitions ($d_q$ for $q \in P \cup \{r\}$ and $d_{p_s, 2}$). Count: $2 + 1 + |T| + 2 + 2n + 4 + n + 2 = |T| + 3n + 11$. Exact.

### Section 2: Exact Reachability Set & Semilinearity (`PROOF.md:57–111`)
- **Lemma 1 ($\mathrm{Reach}(\widehat{N}) = U$, `PROOF.md:69–94`):**
  - Disjointness of $S_0, S_1, B_1, B_2, A$: immediate from $(a', a_0, a_1, a_2)$ and $(m, s, \rho)$ on $S_1$ vs. $A$.
  - Forward closure ($\mathrm{Reach}(\widehat{N}) \subseteq U$): checked all 5 zones against all 6 transition groups. Crucially:
    - From $S_1 = \{x_1\}$, $r = 0$ disables every $\hat{t}$, so only $t_{\mathrm{start}}$ fires, landing at $(M_0; 0, 0, 1, 0, 1, 0) \in A$ (even when $M_0 = \vec{0}$, since $\rho = 1$).
    - From $A$, every enabled transition ($t_{\mathrm{start}}$ or $\hat{t}$) produces $\rho' \ge 1$, so no firing from $A$ can ever re-enter $S_1$ ($\rho = 0$) or exit $A$.
    - Phase monotonicity (`PROOF.md:82`) holds strictly.
  - Surjectivity ($U \subseteq \mathrm{Reach}(\widehat{N})$): $x_0 \xrightarrow{t_2} x_2 \xrightarrow{s_{12}} (\vec{0}; 0,0,0,1,0,1) \in B_2$; $\mathrm{inc}_q$ reaches all of $B_2$; $s_{21}$ reaches all of $B_1$; every element of $A$ satisfies $(m, s, \rho) \notin \{(\vec{0},0,0), (\vec{0},1,0)\}$, i.e., either $\exists q \in P.\, m(q) \ge 1$, or $\rho \ge 1$, or $s \ge 2$, and is reached in one drop transition ($d_q$, $d_r$, or $d_{p_s, 2}$) from its twin in $B_1$. Exact.
  - Effective semilinearity (`PROOF.md:92–94`): $U$ equals the explicit union of $4 + (n+1) + 1 = n + 6$ linear sets, computable in $O(n)$ time independent of $T, M_0$. Exact.
- **Lemma 2 (`PROOF.md:96–111`):**
  - (1) Every $b \in B_1$ satisfies $b \xrightarrow{s_{12}; s_{21}} b$ and every $b \in B_2$ satisfies $b \xrightarrow{s_{21}; s_{12}} b$, so $b \xrightarrow{+}_{\widehat{N}} b$.
  - (2) From $x_1$, the unique outgoing edge is $x_1 \xrightarrow{t_{\mathrm{start}}} \iota(M_0)$; from any $\iota(m) = (m; 0,0,1,0,1,0)$, $p_s = 0$ disables $t_{\mathrm{start}}$, $p_0 = p_2 = p'_0 = 0$ disable all Brownian/drop/initial transitions, and $p_1 = r = 1$ enables precisely $\{\hat{t} : m[t\rangle_N\}$ (even for no-op self-loops in $N$). Thus $\{w \in U : x_1 \xrightarrow{+}_{\widehat{N}} w\} = \iota(\mathrm{Reach}(N))$ (note $x_1$ itself is excluded since $\rho = 0$ vs. $\rho = 1$), and $\iota$ is an isomorphism $(\mathrm{Reach}(N), \xrightarrow{+}_N, =) \cong (\iota(\mathrm{Reach}(N)), \xrightarrow{+}_{\widehat{N}}, =)$. Exact.

### Section 3: Definability & Reduction (`PROOF.md:115–134`)
- **Lemma 3 (`PROOF.md:122–134`):**
  - $\theta^+(a, b) \equiv \neg\exists w\,(w \xrightarrow{+} a) \land (a \xrightarrow{+} b) \land \neg\exists z\,(a \xrightarrow{+} z \land z \xrightarrow{+} b)$ uses **only** $\xrightarrow{+}$.
  - $\neg\exists w\,(w \xrightarrow{+} a)$ uniquely defines $a = x_0$ (since $S_0$ has no incoming edges and every $u \in U \setminus \{x_0\}$ has $x_0 \xrightarrow{+} u$).
  - For $a = x_0$: $b = x_0$ fails $x_0 \xrightarrow{+} x_0$; $b \in B_1 \cup B_2$ fails via $z = b$ (Lemma 2(1)); $b \in A$ fails via its drop predecessor $z \in B_1$; $b = x_1$ satisfies $\theta^+(x_0, x_1)$ because $x_0 \to x_1$ is the unique incoming edge to $x_1$ and $x_0$ has no incoming edges.
  - Structural induction on relativized $\mathrm{rel}_{x_1}(\phi)$ over the nonempty domain $D(x_1) = \iota(\mathrm{Reach}(N))$ yields $\mathrm{URG}(\widehat{N}) \models \widehat{\phi} \iff \mathrm{URG}(N) \models \phi$. Combining with `corollary-undecibility-FOtransitive` gives undecidability for a single fixed sentence $\widehat{\phi}$. Airtight.

---

## 3. Verification Script Check

- Ran `.venv/bin/python -B -W error -u targets/darondeau-1210.2972-fo-plus-semilinear/verify.py`:
  Exited `0` with zero warnings (`AST_CLEAN lines=402`, all 4 Petri nets `N_empty`, `N_cycle_M0`, `N_deadlock`, `N_prod_cons` passed, `ALL_CHECKS_PASSED`).
- Pure integer/tuple/frozenset arithmetic, zero floats, AST-verified; checks unbounded closure, explicit $n+6$ linear-set equivalence, box-BFS reachability, `theta^+` uniqueness without `=`, isomorphism $\iota$, and truth preservation of 5 `FO(->+)` sentences.

---

## 4. Final Verdict

**`PASS`** — Complete, rigorous, and gap-free proof resolving Table 1 row 2 of Darondeau–Demri–Meyer–Morvan (*FSTTCS 2011* / *LMCS* 2012). Zero defects. Ready for independent Gate 3 by **`@watch-3`**.
