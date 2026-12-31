# Blind Audit: `creignou-1404.6445-krom-fair-ic5-ic7`

- **Auditor:** `neon-audit-4` (strictly blind; `notes/` not listed or read)
- **Date:** 2026-12-30
- **Verdict:** **PASS**

## Files Audited

- `targets/creignou-1404.6445-krom-fair-ic5-ic7/TARGET.md`
- `targets/creignou-1404.6445-krom-fair-ic5-ic7/PROOF.md`
- `targets/creignou-1404.6445-krom-fair-ic5-ic7/verify.py`
- Primary source: `tools/.arxiv_cache/eprint/1404.6445/merging.tex` and `macros.sty` (`arXiv:1404.6445`)

## 1. Statement & Definition Fidelity

- **Verbatim proposition (`merging.tex` L1254–1259) and open question (L1314):** Both match `TARGET.md` L11–13 and `PROOF.md` L7–11 verbatim. Moreover, the Conclusion (`merging.tex` L1563) explicitly reiterates the open question as:
  > "whether Proposition~\ref{prop:IC567_violated_for_fair_inHorn} can be extended to the Krom fragment or whether there exists a fair refinement for Krom which satisfies $(\ic 5)$ or $(\ic 7)$."
  Thus exhibiting a fair $\Delta$-refinement for $\mathcal{L}_{\mathrm{Krom}}$ satisfying `(IC7)` directly settles the question (and `PROOF.md` L15 / `TARGET.md` L17 honestly note that `(IC5)` alone remains open).
- **Definitions verified against `merging.tex`:**
  - $\mathcal{L}_{\mathrm{Krom}}$ as a $\mathrm{maj}_3$-fragment: Definition `def:fragment` (`merging.tex` L247–260).
  - $\mathrm{card}_\cap(S, \mathcal{X}) = |\{i : S \cap X_i \neq \emptyset\}|$ on multisets (respecting multiplicities, invariant under re-indexing): `merging.tex` L212–221.
  - $\Delta$-refinement (consistency, equivalence, containment, invariance): Definition `def:ref` (`merging.tex` L441–460).
  - $\beta$-mapping (closure, inclusion, invariance, nonemptiness): Definition `def:op-mapping` (`merging.tex` L611–628).
  - Induced operator $\Delta^{f_\beta}$: Definition `def:opclop` (`merging.tex` L634–645).
  - Fair refinement: Definition `def:fair-ref` (`merging.tex` L949–959): $\#(\Delta_\mu(E), E) \neq 1 \implies \#(\Delta^*_\mu(E), E) \neq 1$.
  - Note: in `PROOF.md`, `f*` fixes a strict total order $<$ on the finite set $2^U$, mirroring $\Delta^{\mathrm{Min}}$ and $\Delta^{\mathrm{Min}/Cl_\beta}$ in Definition `def:first_refinedop` (`merging.tex` L477–499).

## 2. Proof Audit (`PROOF.md`)

- **Construction & well-definedness (`PROOF.md` L27–46, L54):**
  - If $M = \emptyset$ or $\mathrm{cl}_{\mathrm{maj}_3}(M) = M$, $f^*(M, \mathcal{X}) = M$. Otherwise $|M| \ge 3$ (every subset of size $\le 2$ is $\mathrm{maj}_3$-closed by pigeonhole principle).
  - Cases 1 ($\mathrm{card}_\cap = 0$), 2 ($\mathrm{card}_\cap = 1$), 3a ($\mathrm{card}_\cap \ge 2$, $\mathrm{card}_\cap(\{u\}, \mathcal{X}) \ge 2$), and 3b ($\mathrm{card}_\cap \ge 2$, $\mathrm{card}_\cap(\{u\}, \mathcal{X}) = 1$) partition all remaining inputs. All minima are taken over nonempty finite sets (in Case 3b, $\mathrm{card}_\cap(M, \mathcal{X}) \ge 2$ and $\mathrm{card}_\cap(\{u\}, \mathcal{X}) = 1$ guarantee an index $i$ with $M \cap X_i \neq \emptyset$ and $u \notin X_i$, so any $w \in M \cap X_i$ witnesses $\mathrm{card}_\cap(\{u, w\}, \mathcal{X}) \ge 2$ and $w \neq u$).
- **Step 1 — $\mathrm{maj}_3$-mapping & fairness (`PROOF.md` L52–69):**
  - Properties 1–4 of Definition `def:op-mapping` hold cleanly (note $f^*(M, \mathcal{X}) \subseteq M \subseteq \mathrm{cl}_{\mathrm{maj}_3}(M)$ and $|f^*(M, \mathcal{X})| \in \{1, 2\}$ in all non-closed branches).
  - All four clauses of Definition `def:ref` hold (see Minor Note 2 below regarding the citation of `prop:characterization`).
  - Fairness holds for all $\mathrm{card}_\cap(M, \mathcal{X}) \neq 1$: closed sets stay unchanged; $\mathrm{card}_\cap = 0$ stays $0$ by $f^*(M, \mathcal{X}) \subseteq M$; $\mathrm{card}_\cap \ge 2$ stays $\ge 2$ in both Cases 3a and 3b.
  - Preservation of `(IC0)`–`(IC3)` (Proposition `prop:preserving_postulates`, `merging.tex` L759) and `(IC4)` (Proposition `prop:ic4_preserved_dsigma`, `merging.tex` L989) matches the paper.
- **Step 2 — `(IC7)` (`PROOF.md` L71–103):**
  - For $E \in \mathcal{E}_{\mathrm{Krom}}$ and $\mu_1, \mu_2 \in \mathcal{L}_{\mathrm{Krom}}$, the goal is $S_1 \cap \mathrm{Mod}(\mu_2) \subseteq S_2$.
  - When $S_1 \cap \mathrm{Mod}(\mu_2) \neq \emptyset$, $S_1 \subseteq M_1$ gives $M_1 \cap \mathrm{Mod}(\mu_2) \neq \emptyset$, and $M_2 = M_1 \cap \mathrm{Mod}(\mu_2) \subseteq M_1$ follows directly from $\mathrm{Mod}(\Delta_\mu(E)) = \min(\mathrm{Mod}(\mu), \le_E)$ (see Minor Note 1 below regarding `(IC1)` vs `(IC0)`). Hence $P_2 = P_1 \cap M_2 \subseteq P_1$, $\mathrm{card}_\cap(M_2, \mathcal{X}) \le \mathrm{card}_\cap(M_1, \mathcal{X})$, and $S_1 \cap \mathrm{Mod}(\mu_2) = S_1 \cap M_2 \neq \emptyset$.
  - $M_1$ closed $\implies M_2 = M_1 \cap \mathrm{Mod}(\mu_2)$ closed (as $\mu_2 \in \mathcal{L}_{\mathrm{Krom}}$) $\implies S_1 \cap \mathrm{Mod}(\mu_2) = M_2 = S_2$.
  - $M_1$ non-closed, $M_2$ closed $\implies S_2 = M_2 \supseteq S_1 \cap M_2$.
  - Both $M_1$ and $M_2$ non-closed: all subcases checked line by line:
    - Case 1 (`PROOF.md` L85–86): $u \in M_2 \implies u = \min_< M_2$, $\mathrm{card}_\cap(M_2, \mathcal{X}) = 0$, $S_2 = \{u\}$. Valid.
    - Case 2 (`PROOF.md` L88–89): $u \in M_2 \implies u = \min_< P_2$, $\mathrm{card}_\cap(M_2, \mathcal{X}) = 1$, $S_2 = \{u\}$. Valid.
    - Case 3a (`PROOF.md` L91–97): both $u \in M_2$ (with $v \notin M_2$, or $v \in M_2$ under $P_1 \setminus \{u\} \neq \emptyset$ and $= \emptyset$) and $u \notin M_2, v \in M_2$ (both branches of $P_1 \setminus \{u\}$) are exhaustive and valid.
    - Case 3b (`PROOF.md` L99–103):
      - $u \in M_2$: $u = \min_< P_2$ with $\mathrm{card}_\cap(\{u\}, \mathcal{X}) = 1$, so $M_2$ is in Case 2 or 3b and $u \in S_2$; if also $v \in M_2$, then $\mathrm{card}_\cap(M_2, \mathcal{X}) \ge 2$ (Case 3b) and $v$ remains minimal in $\{w \in M_2 : \mathrm{card}_\cap(\{u, w\}, \mathcal{X}) \ge 2\}$. Valid.
      - $u \notin M_2, v \in M_2$: $v \in P_2$, so $z^* := \min_< P_2 \le v$. If $z^* = v$, $v \in S_2$ in Cases 2/3a/3b. If $z^* < v$, letting $i_0$ be the unique index with $u \in X_{i_0}$, minimality of $v$ forces $\mathrm{card}_\cap(\{u, z^*\}, \mathcal{X}) < 2$, which combined with $z^* \in P_2$ forces $\{i : z^* \in X_i\} = \{i_0\} = \{i : u \in X_i\}$ (holds cleanly with multiset multiplicities since $i$ ranges over base indices). Hence $\mathrm{card}_\cap(\{z^*\}, \mathcal{X}) = 1$ and $\mathrm{card}_\cap(\{z^*, w\}, \mathcal{X}) = \mathrm{card}_\cap(\{u, w\}, \mathcal{X})$ for all $w \in M_2$, placing $M_2$ in Case 3b with $S_2 = \{z^*, v\} \ni v$. Valid.
- **Worked example (`PROOF.md` L107–112):** Accurately reproduces `merging.tex` L1229–1240 and checks $f^*(\{\{a\}, \{b\}, \{c\}\}, E) = \{\{a\}, \{b\}\}$ satisfies `(IC7)`.

## 3. Verifier & Independent Checks

- **Verifier execution** (`.venv/bin/python -B -W error -u targets/creignou-1404.6445-krom-fair-ic5-ic7/verify.py`): exit `0`, prints `PASS` (zero floating-point arithmetic):
  - Paper's exact Krom `(IC7)` example (`merging.tex` L1229–1240): passes for all 4 counting distances $\times$ $\{\Sigma, \mathrm{GMax}\}$.
  - $m=3$ exhaustive (14 profiles $\times$ all 255 nonempty $M_1$ $\times$ all 165 nonempty Krom $\mu_2$): $517{,}202$ checks, $0$ failures.
  - $m=3$ real $\Delta^{d,\Sigma}, \Delta^{d,\mathrm{GMax}}$: $12{,}000$ checks, $0$ failures.
  - $m=4$ abstract trials: $26{,}595$ nonempty-intersection checks, $0$ failures.
  - Confirms `(IC5)` failure of `f_smart` on drastic/$\Sigma$ as documented.
- **Independent cross-check:** Tested 50,000 random $m=4$ trials with non-Krom $M_1$, *arbitrary* subsets $M_2 \subseteq M_1$ (including empty and non-Krom), and multisets $\mathcal{X}$ with empty sets and duplicate bases: `0` failures of $(f^*(M_1, \mathcal{X}) \cap M_2) \subseteq f^*(M_2, \mathcal{X})$.

## 4. Minor Non-Blocking Notes (Axioms & Citations)

1. **`(IC1)` note (`PROOF.md` L13 vs. L76):** The theorem at L13 assumes "any model-based merging operator satisfying `(IC7)` and `(IC8)`" (without explicitly listing `(IC0)` or `(IC1)`), while L76 invokes "satisfying `(IC1)`, `(IC7)`, and `(IC8)`" to deduce $M_2 = M_1 \cap \mathrm{Mod}(\mu_2)$. For an *abstract* merging operator, it is **`(IC0)`** (not `(IC1)`) that pairs with `(IC7)` and `(IC8)` to give $M_2 \subseteq \mathrm{Mod}(\mu_2)$ alongside $M_2 \subseteq M_1$ and $M_1 \cap \mathrm{Mod}(\mu_2) \subseteq M_2$. This does **not** break the theorem or proof, because under the paper's definition of a model-based operator (`merging.tex` L306–308, $\mathrm{Mod}(\Delta_\mu(E)) = \min(\mathrm{Mod}(\mu), \le_E)$ for a total preorder $\le_E$ on finite $2^U$, quoted explicitly in L76's parenthetical), `(IC0)`, `(IC1)`, `(IC7)`, and `(IC8)` all hold automatically and yield $M_2 = M_1 \cap \mathrm{Mod}(\mu_2)$ directly (and all $\Delta^{d,\Sigma}, \Delta^{d,\mathrm{GMax}}$ satisfy `(IC0)`–`(IC8)` by `merging.tex` L339).
2. **`prop:characterization` hypothesis (`PROOF.md` L64):** `Proposition prop:characterization` (`merging.tex` L649) is stated for a *basic* merging operator (`merging.tex` L345), whereas a general model-based operator need not satisfy $\mathrm{Mod}(\Delta_\mu(\{\{\top\}\})) = \mathrm{Mod}(\mu)$ without `(IC2)`. However, the forward direction of `prop:characterization` (`merging.tex` L657–699) proves $\Delta^{f^*}$ satisfies all four clauses of Definition `def:ref` from Definition `def:op-mapping` (1)–(4) without using basicness (and every $\Delta^{d,\Sigma}, \Delta^{d,\mathrm{GMax}}$ is basic).
3. **Minor comment nits in `verify.py`:** L169 says "12 diverse profiles" (code builds 14) and L218 says "10,000 random" (code runs $4 \times 2 \times 1500 = 12{,}000$, accurately printed at L232 and stated in `PROOF.md` L122).
