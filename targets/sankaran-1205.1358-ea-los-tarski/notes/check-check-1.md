# Independent Check Report (`check-1`) — `sankaran-1205.1358-ea-los-tarski`

- **Checker:** `check-1` (Flash independent check lane)
- **UTC:** `2026-12-20T20:04Z`
- **Verdict:** **PASS** (primary-source match, CHARTER.md L15 compliance, clean-room exact check, line-by-line adversarial proof audit, and author `verify.py` audit all PASS; minor non-blocking nits noted in §5)

## 1. Primary-Source Statement Match & CHARTER.md L15

Independently extracted and inspected `arXiv:1205.1358v3` (`tools/.arxiv_cache/abs/1205.1358.html` and `tools/.arxiv_cache/eprint/1205.1358/Wollic12-techreport-v2.2.tex`):
- **Metadata match:** Sankaran, Adsul, Madan, Kamath, Chakraborty, *"Preservation under Substructures modulo Bounded Cores"*, `arXiv:1205.1358v3` (v1: 7 May 2012, v2: 12 May 2012, v3: 12 Jul 2012), `cs.LO`/`math.LO`. Matches `TARGET.md`.
- **Verbatim statement (`Wollic12-techreport-v2.2.tex` L1533–1541):** Matches `TARGET.md` L21–25 character-for-character (item 1: `Full $\exists^*\forall$ fragment (in particular, the 'with-equality' case)`).
- **Conventions & cross-refs:** `1205.1358` uses nonempty finite purely relational structures (`L1351`, `L1370`) and Lemma `lemma:los-tarski-holds-for-EA` (`L1348–1355`) gives the tight $2^{|\tau|}$ bound at $k = 1$. Matches `TARGET.md` & `PROOF.md`.
- **CHARTER.md L15 compliance:** **PASS.** Completely proves Łoś–Tarski preservation in the finite for ALL finite purely relational vocabularies $\tau$ (arbitrary arities, including $0$-ary and empty $\tau$), ALL $k \ge 0$, and ALL $\exists^k \forall$ sentences with unrestricted equality, with explicit finite bound $n(k, \tau)$. Non-claims (items 2–4, optimality of $n(k, \tau)$) accurately disclosed.

## 2. Clean-Room Exact Verification (Written Before Reading `verify.py`)

Wrote `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_sankaran.py` (exact integer/Boolean, zero floats) executing Steps 1–4 directly from `PROOF.md`:
- **CHECK 1 (Bounds):** Verified $n(0, []) = 1$, $n(0, [1,2]) = 4$, $n(1, [1]) = 26$ ($u_0=2, S_1=8, u_1=10$), $n(2, []) = 9$, and tower-safe finiteness for $k=2, \mathrm{ar}=2$.
- **CHECK 2 (90/90 random structures):** Covering `0/1/2/3`-ary relations and empty vocabulary $\tau = \emptyset$ for $k = 1, 2, 3$ (exercising `j_star in {0, 1, 2}`, `A = empty`, `A' = empty`, `y in A'`, repeated witnesses): verified Claim 1 (bit-length-safe when `exp > 60`), Claim 2, pigeonhole layer $j$, `M` induced substructure of `M_bar`, injectivity of `h_y` (equality preservation & reflection), and exact preservation/reflection of ALL relations in $\tau$ on ALL tuples over `A u F u {y}` mapped into `M_k`!
- **CHECK 3 (Targeted edge cases):** Repeated witnesses, `y in A'`, rare/common boundary.
- Result: `CLEAN-ROOM SANKARAN CHECK: PASS` (exit code 0).

## 3. Manual Adversarial Proof Review (`PROOF.md`)

Attempted ruthlessly to break every step:
- **Relativization equivalence (`L18–19`):** Holds for all nonempty finite $M$ (and empty-structure remark at `L16` properly assumes $\phi$ has a finite model).
- **Claim 1 (`L54–58`):** Exact induction on $j = 0..k$; every element of $U_{j-1}$ forms a singleton class (size $1 \le k$, hence rare, so $U_{j-1} \subseteq U_j$).
- **`M_k` construction & Claim 2 (`L60–70`):** Nonempty, $|M_k| \le u_k + (k+1)S_k = n(k, \tau)$; refinement $\sim_{k-1} \preceq \sim_{j-1}$ holds strictly because $U_{j-1} \subseteq U_{k-1}$ and $(U_{j-1} \cup \{\star\})^r \subseteq (U_{k-1} \cup \{\star\})^r$; every common $\sim_{j-1}$-class either contains a common $\sim_{k-1}$-class (contributing $k+1$ elements) or consists entirely of rare $\sim_{k-1}$-classes (fully included in $U_k \subseteq M_k$, size $\ge k+1$).
- **Pigeonhole & witness split (`L72–84`):** $k+1$ disjoint layers $U_j \setminus U_{j-1}$ vs $\le k$ distinct witnesses $\implies$ empty layer $j$; verified boundary cases $j=0$ ($A = \emptyset$) and $I_C = \emptyset$ ($F = \emptyset, \bar{M} = M$).
- **Extension $\bar{M}$ (`L86–105`):** Rules 1–4 cleanly partition $\bar{M}^r$; $M \subseteq \bar{M}$ by Rule 1; Rule 4 never touches any $(A \cup F \cup \{y\})$ because there is only ONE universal variable $y$ (clearly explaining why this proof stops at $\exists^*\forall$ and does not contradict $\exists\forall^4$ failure).
- **Subcases 1 & 2 (`L106–132`):** Checked $y \in A \cup F$, $y \in U_j \setminus A$ ($g(y) = y \notin A \cup A'$), $y \in A' \subseteq M \setminus U_j$ ($g(y) \ne y$, no collision since $z_m \in F$ is distinct from $y \in B$), repeated witnesses ($z_{i_1} = z_{i_2} \iff a_{i_1} = a_{i_2}$), injectivity of $f_y$, and 0-ary predicates. Airtight.

## 4. Author `verify.py` Audit & Run

- Ran `.venv/bin/python -B -W error -u targets/sankaran-1205.1358-ea-los-tarski/verify.py`: exit code `0`, prints `PASS` (Checks 1–4 OK).
- Zero floats, exact integer/bit-length checks (`check_claim1_bounds`), genuine execution of Steps 1–4 + full atomic embedding check (`L279–295`).

## 5. Minor Non-Blocking Nits

1. `PROOF.md` Remark 1 (`L138`, non-target extension to vocabularies with constants): initializing $U_{-1} := \{c^M : c \in C_\tau\}$ also needs $A := \{a_i : i \in I_R\} \cup U_{-1}$ so constants not chosen as witnesses remain in the domain of $f, f_y$. (Does not affect the purely relational target theorem.)
2. `verify.py` L397/L411/L439/L488 contain harmless tautological clauses (`or True`, `or (x0 >= 0)`, `or not E or E`) inside sample `psi` formulas; non-blocking because `verify.py` L279–295 directly asserts the full atomic isomorphic embedding on all relations of $\tau$ for every $y \in \bar{M}$.
