# Adversarial Gate 3 Blind Audit — `targets/araujo-1404.1598-uniform-section-rank/`

- **Auditor:** `attack-2` (independent blind Pro audit; did **not** read `notes/check-check-2.md`)
- **Pass:** Pass-2 (**PASS**; Pass-1 was FAIL at `2026-12-01T14:35:00Z`)
- **Timestamp (UTC):** `2026-12-01T16:36:00Z`
- **Primary Source Verified Directly:**
  - João Araújo, Wolfram Bentz, J. D. Mitchell, and Csaba Schneider, *"The rank of the semigroup of transformations stabilising a partition of a finite set"*, `arXiv:1404.1598v1` (`tools/.arxiv_cache/eprint/1404.1598/main.tex`, audited verbatim at `L1–160`, `L265–375`, and `L905–1010`), published in *Math. Proc. Camb. Philos. Soc.* **159**(2):339–353 (2015), `doi:10.1017/S0305004115000389` (Cambridge Core VoR full text paywalled and properly disclosed).
- **Artifacts Audited:** `TARGET.md`, `PROOF.md` (`98` lines, Pass-2 patched), `verify.py` (`255` lines, Pass-2 patched), `notes/indep_check_check-2.py` (`320` lines), `notes/watch-5-prior-art.md`, `notes/novelty-gate2-watch-6.md`.
- **Verdict:** **PASS (Pass-2 — 0 blocking defects)** — All three Pass-1 blocking defects (`B1` `L29–33`, `B2` `L45–53, L61–65`, `B3` `L67–71`) and all four clarity/script nits have been completely fixed and verified line-by-line; both `verify.py` (`255`L, exit `0`, Suites 0–3 `PASS`) and `notes/indep_check_check-2.py` (`320`L, exit `0`, `[1/4]–[4/4]` `PASS`) pass fresh with clean zero-float/zero-div/zero-random ASTs. Ready for publication (carrying standard non-peer-review, paywalled *MPCPS* 2015 VoR PDF, and non-uniform `Problems 5.3–5.4` out-of-scope disclosures).

---

## 0. Pass-2 Verification Summary (`2026-12-01T16:36Z`)

- **B1 FIXED (`PROOF.md` L29–33):** Replaced the false "strict ideals" claim on $PT_2$ with the exact three-way partition $PT_2 = S_2 \sqcup D \sqcup M$ and verified closures: $D \cup M$ two-sided ideal $\implies |U \cap S_2| \ge 1$; $S_2 \cup M$ subsemigroup preserving $\{1, 2\} \implies |U \cap D| \ge 1$; $S_2 \cup D$ subsemigroup (first deletion after bijective units maps an element of $\{1, 2\}$ to absorbing $0$) $\implies |U \cap M| \ge 1$.
- **B2 FIXED (`PROOF.md` L45–53, L61–65):** Cleanly separated pairwise disjoint ambient layers $G_{n, k}, A_1, A_2$ ($k \ge 3$), $B \subseteq M_{n, k}$ from $U_0, U_{A1}, U_{A2}, U_B$, proved the two-factor invariant on $A_2$, and deduced $|U_{A2}| \ge 1$ by word-length induction on $a_2 \in A_2$.
- **B3 FIXED (`PROOF.md` L67–71):** Removed scratch-pad draft text and replaced Item 4 with a concise, self-contained two-factor + word-length induction directly on ambient layer $B$ applied to $b \in B$.
- **All Nits FIXED:** Juxtaposition $\phi_i \psi_{i\bar{f}}$ throughout (`L10, 15, 55, 59, 69, 96`), explicit $G_{n, k} \cong S(X \setminus S, \{P_i \setminus S : i \in [n]\}) \cong S_{k-1} \wr S_n$ bridge (`L17, 79, 81`), finite-group generation remark (`L55`), explicit $\{\mathrm{id}_n\} \times \cdots$ notation + 2-line $\langle S_{k-1}, d_1, m_{12}\rangle = PT_{k-1}$ proof + explicit conjugation formula (`L89–94`), and `verify.py` Suite 1 direct `set(t_xps) == set(c_e)` (`L76–93`) + Suite 2 full `p in U_B` check (`L177–178`).
- **Fresh Re-Run (`2026-12-01T16:35:37Z`):**
  - `.venv/bin/python -u targets/araujo-1404.1598-uniform-section-rank/verify.py`: `exit 0`, Suites 0–3 `ALL VERIFICATION SUITES PASS`; AST: `255` lines, `floats: []`, `divs: []`, `fcalls: []`, `imports: ['ast', 'itertools']`.
  - `.venv/bin/python -u targets/araujo-1404.1598-uniform-section-rank/notes/indep_check_check-2.py`: `exit 0`, `[1/4]–[4/4] ALL INDEPENDENT CHECKS PASSED`; AST: `320` lines, `floats: []`, `divs: []`, `fcalls: []`, `imports: ['collections', 'itertools']`.

---

## Pass-1 Audit Record (`2026-12-01T14:35Z`, Superseded by Pass-2 PASS Above)

---

## 1. Line-by-Line Verification of Primary Source, Core Math, Scripts, & Novelty

1. **Primary-Source Fidelity (`main.tex` vs. `TARGET.md` & `PROOF.md`) — PASS:**
   - Verified verbatim against `tools/.arxiv_cache/eprint/1404.1598/main.tex`: right-action / left-to-right composition (`L102–106`), semigroup rank (`L78–81`), classical ranks $\mathrm{rank}(T_n) = 3$ ($n \ge 3$) and $\mathrm{rank}(PT_m) = 4$ ($m \ge 3$) (`L81–84`), `Theorem 2.3` (`\ref{wrth}`, `L294–297`, $\mathrm{rank}(S(Y, \mathcal{Q})) = 2$ for uniform partitions with $|Y| \ge 3$), `Theorem 2.5` (`\ref{th:SXP}`, `L313–342`, $C_2 \times C_2$ quotient of $S_{n_1} \wr S_{m_1}$ for $n_1, m_1 \ge 2$), definition of $T(X, \mathcal{P}, S) = C(e)$ (`L933–940`), regularity criterion (`L941–945`, specializing for uniform $\mathcal{P}$ to $k \in \{1, 2\}$ or $n = 1$), and **Problem 5.1** (`L954–956`) & **Problem 5.2** (`L961–963`). Non-uniform `Problems 5.3–5.4` (`L966–974`) are accurately scoped out.
2. **Lemma 1 (`PROOF.md` L3–17) — SOUND:**
   - Verified bijection $T(X, \mathcal{P}, S) \leftrightarrow T_n \times (T_k^{(0)})^n$, cardinality $n^n \cdot k^{(k-1)n}$, left-to-right wreath multiplication $(\bar{f}, \phi)(\bar{g}, \psi) = (\bar{f}\bar{g}, i \mapsto \phi_i \psi_{i\bar{f}})$, and group of units $G_{n, k} \cong S_{k-1} \wr S_n$.
3. **Section 2 Boundary Cases (`PROOF.md` L21–31) — CORE VALUES SOUND; `L29` PROOF HAS BLOCKING DEFECT `B1`:**
   - Case $k = 1$ ($T_n$: ranks $1, 2, 3$ for $n = 1, 2, \ge 3$) and $n = 1, k \in \{2, \ge 4\}$ ($PT_1$ rank $2$; $PT_{k-1}$ rank $4$ for $k - 1 \ge 3$) are correct.
   - For $n = 1, k = 3$, $\mathrm{rank}(PT_2) = 3$ is true, but the written proof at `L29` makes a false ideal claim (see **B1** below).
4. **Section 3.1 Lower Bound (`PROOF.md` L39–72) — CORE STRATEGY SOUND; `L55–59` & `L65` HAVE BLOCKING DEFECTS `B2` & `B3`:**
   - Disjointness of the four ambient layers $G_{n, k}$, $A_1$, $A_2$ ($k \ge 3$), and $B$ inside $M_{n, k}$ is verified.
   - Item 1 ($U_0$): $M_{n, k} \setminus G_{n, k}$ is a two-sided ideal, forcing $\langle U_0 \rangle = G_{n, k}$ (using finite-group coincidence of semigroup and group generation); $|U_0| \ge 1$ for $(2, 2)$, $\ge 2$ for $k = 2, n \ge 3$ ($S_n$), and $\ge 2$ for $k \ge 3, n \ge 2$ ($S_{k-1} \wr S_n \twoheadrightarrow C_2 \times C_2$ via `Theorem 2.5`).
   - Item 2 ($U_{A1}$): $\bar{g}\bar{h} \in S_n \implies \bar{g}, \bar{h} \in S_n$, and non-deletions with $\bar{g} \in S_n$ preserve $X \setminus S$, so $a_1$ requires $|U_{A1}| \ge 1$. Sound.
   - Item 3 ($U_{A2}$): Underlying two-factor invariant on the ambient layer $A_2$ is sound, but `L55–59` conflates $U_{A2} \subseteq U$ with $A_2$ (see **B2** below).
   - Item 4 ($U_B$): Underlying two-factor invariant on the ambient layer $B$ ($\delta_i \eta_{i\bar{g}} \in S_{k-1}$ on finite $[k]_0$ forces $\delta_i, \eta_{i\bar{g}} \in S_{k-1}$; if $|\mathrm{Im}(\bar{g})| = n - 1$ then $(\bar{g}, \delta) \in B$, else $\bar{g} \in S_n$ is surjective so $\eta_j \in S_{k-1}$ for all $j$ and $|\mathrm{Im}(\bar{h})| = n - 1$, giving $(\bar{h}, \eta) \in B$) is sound, but `L65` leaves unedited scratchpad text (see **B3** below).
5. **Section 3.2 Upper Bound (`PROOF.md` L75–94) — SOUND:**
   - Verified $G_{n, k} \cong S(X \setminus S, \{P_i \setminus S\}) \cong S_{k-1} \wr S_n$ has $|X \setminus S| = (k - 1) n \ge 4 \ge 3$ for $k \ge 3, n \ge 2$, so `Theorem 2.3` (`\ref{wrth}`) gives 2-generation.
   - Verified $S_n \times \{\mathrm{id}_k^n\}$ with $b$ generates $T_n \times \{\mathrm{id}_k^n\}$ (including $n = 2$: $\bar{b} \cdot (1\,2) = (2, 2)$); verified $\langle S_{k-1}, d_1, m_{12} \rangle = PT_{k-1}$ for $k \ge 3$ ($\langle S_{k-1}, m_{12} \rangle = T_{k-1}$, $S_{k-1}$-conjugates of $d_1$ give arbitrary subset deletions $\prod_{j \in D} d_j$, and $(\prod_{j \in D} d_j) \tilde{\phi} = \phi$); verified conjugation $(\pi^{-1}, \mathrm{id}_k^n)(\mathrm{id}_n, (\phi_1, \mathrm{id}_k, \dots, \mathrm{id}_k))(\pi, \mathrm{id}_k^n)$ with $1\pi = i$ places $\phi_1$ in coordinate $i$; and verified $(\mathrm{id}_n, \phi)(\bar{f}, \mathrm{id}_k^n) = (\bar{f}, \phi)$.
6. **Direct Script Execution & AST Audit — PASS:**
   - Ran `.venv/bin/python -u targets/araujo-1404.1598-uniform-section-rank/verify.py`: `exit 0`, Suites 0–3 `ALL VERIFICATION SUITES PASS`. Independent AST check: `254` lines, `floats: []`, `divs: []`, `fcalls: []`, `imports: ['ast', 'itertools']`.
   - Ran `.venv/bin/python -u targets/araujo-1404.1598-uniform-section-rank/notes/indep_check_check-2.py`: `exit 0`, `[1/4]–[4/4]` `ALL INDEPENDENT CHECKS PASSED`. Independent AST check: `320` lines, `floats: []`, `divs: []`, `fcalls: []`, `imports: ['collections', 'itertools']`.
7. **Prior-Art & Novelty Check — PASS:**
   - Verified `notes/watch-5-prior-art.md` (`38` S2 + `26` OC citers, Crossref VoR match, Lu 2026 near-misses ruled out) and `notes/novelty-gate2-watch-6.md`, corroborated by independent web search (`0` prior resolutions of `1404.1598` Problems 5.1–5.2 through Nov 2026).

---

## 2. Blocking Defects to Fix in `PROOF.md`

### B1 — False "Strict Ideals" Claim and Garbled Proof for $n = 1, k = 3$ (`PROOF.md` L29)
- **Location:** `PROOF.md` L29.
- **Quoted text:**
  > *"If $k = 3$: $PT_2$ has size $9$, group of units $S_2$ (rank $1$), plus the strict ideals of deletions ($|\phi^{-1}(0)| \ge 2$) and merges ($\phi^{-1}(0) = \{0\}$, $|\mathrm{Im}(\phi)| < 3$). Any generating set $U$ must contain a generator of $S_2$, an element mapping a non-zero element to $0$ (a deletion: maps $\phi$ fixing $S_2$ preserve $\{1, 2\}$), and a non-unit mapping $\{1, 2\}$ into $\{1, 2\}$ (a merge: $0$ is absorbing so deletions cannot generate merges)."*
- **Why this is blocking:**
  1. **Literally false algebraic statement:** Neither deletions nor merges is a two-sided ideal of $PT_2$ under left-to-right composition:
     - Deletions fail to be a left ideal: for merge $m = (0, 1, 1)$ and deletion $d' = (0, 1, 0)$, $m \cdot d' = (0, 1, 1)$ is a **merge**, not a deletion (deletions form only a *right* ideal of $PT_2$).
     - Merges are neither a left nor a right ideal: for $m = (0, 1, 1)$ and $d = (0, 0, 2)$, both $m \cdot d = (0, 0, 0)$ and $d \cdot m = (0, 0, 1)$ are **deletions**, not merges.
  2. **Garbled/incomplete justification:** *"maps $\phi$ fixing $S_2$ preserve $\{1, 2\}$"* is nonsensical ($S_2$ is a group, not a set fixed by $\phi$), and *"$0$ is absorbing so deletions cannot generate merges"* omits mixing units with deletions.
- **Exact fix:** Partition $PT_2$ into three pairwise disjoint subsets: units $S_2$, deletions $D = \{\phi : \phi^{-1}(0) \supsetneq \{0\}\}$, and merges $M = \{\phi : \phi^{-1}(0) = \{0\},\; \phi \notin S_2\}$. State the three exact subsemigroup/ideal closures:
  - $PT_2 \setminus S_2 = D \cup M$ is a two-sided ideal $\implies |U \cap S_2| \ge 1$;
  - $S_2 \cup M = \{\phi : \phi^{-1}(0) = \{0\}\}$ (maps preserving $\{1, 2\}$) is a subsemigroup $\implies |U \cap D| \ge 1$;
  - $S_2 \cup D$ is a subsemigroup (any product containing a deletion has a first deletion, before which units permute $\{1, 2\}$ bijectively, so some element of $\{1, 2\}$ maps to $0$ and remains at $0$ thereafter since $0$ is fixed by all of $PT_2$) $\implies |U \cap M| \ge 1$.

### B2 — Set/Type Conflation of $U_{A2} \subseteq U$ with Ambient Layer $A_2 \subseteq M_{n, k}$ (`PROOF.md` L41–47, L55–59)
- **Location:** `PROOF.md` L44 and L55–59.
- **Quoted text:**
  > `L44`: "$U_{A2} := \{(\bar{f}, \phi) \in U : \dots\}$"
  > `L55–59`: *"for any $x = (\bar{g}, \delta)$ and $y = (\bar{h}, \eta)$ in $M_{n, k}$ with $xy \in U_{A2}$, one has $x \in U_{A2}$ or ($x \in G_{n, k}$ and $y \in U_{A2}$)... hence $x \in G_{n, k} \cup U_{A2}$... hence $y \in U_{A2}$. By induction on word length, every word $w = u^{(1)} \cdots u^{(r)} \in U^+$ with $w \in U_{A2}$ (in particular $w = a_2$) uses at least one factor in $U_{A2}$..."*
- **Why this is blocking:** Since $U_{A2}$ is defined as a subset of the arbitrary generating set $U$, claiming "$x \in G_{n, k} \cup U_{A2}$" for arbitrary $x \in M_{n, k}$ is false (factors $x \in A_2 \setminus U$ are not in $U_{A2}$), and writing "$w = a_2 \in U_{A2}$" assumes $a_2 \in U$, begging the lower bound.
- **Exact fix:** Explicitly define the four pairwise disjoint ambient layers $G_{n, k}, A_1, A_2, B \subseteq M_{n, k}$ first, define $U_0 := U \cap G_{n, k}$, $U_{A1} := U \cap A_1$, $U_{A2} := U \cap A_2$, $U_B := U \cap B$, and prove the two-factor invariant of Item 3 on the ambient layer $A_2$ ($x y \in A_2 \implies x \in A_2$ or ($x \in G_{n, k}$ and $y \in A_2$)). Then induction on word length for $w = u^{(1)} \cdots u^{(r)} \in A_2$ (with $u^{(t)} \in U$) yields that the first factor outside $G_{n, k}$ lies in $U \cap A_2 = U_{A2}$; applying this to $a_2 \in A_2$ gives $|U_{A2}| \ge 1$.

### B3 — Unedited Draft Scratch-Pad Reasoning in Section 3.1 Item 4 (`PROOF.md` L61–69)
- **Location:** `PROOF.md` L61–69 (specifically `L65`).
- **Quoted text:**
  > *"— wait: if $(\bar{g}, \delta)$ is itself a product of shorter words in $U$, the exact same argument applies inductively! Wait: **check the induction invariant directly!**"*
- **Why this is blocking:** Unedited scratch-pad monologue (`"— wait: ... Wait: check the induction invariant directly!"`) and a mid-proof restart (starting with $b = (\bar{g}, \delta)(\bar{h}, \eta)$ before switching to general elements of $B$) cannot remain in a publication-ready `PROOF.md`.
- **Exact fix:** Replace `L61–69` with a clean, self-contained 5-line proof directly on the ambient layer $B := \{(\bar{f}, \phi) \in M_{n, k} : |\mathrm{Im}(\bar{f})| = n - 1 \text{ and } \forall i \in [n],\, \phi_i \in S_{k-1}\}$: prove $(\bar{g}, \delta)(\bar{h}, \eta) \in B \implies (\bar{g}, \delta) \in B \text{ or } (\bar{h}, \eta) \in B$, deduce by induction on word length that every word over $U$ in $B$ uses a factor in $U \cap B = U_B$, and apply to $b \in B$.

---

## 3. Non-Blocking Clarity Nits (Recommended in Same Revision)

1. **Composition notation (`PROOF.md` L10, L15, L49, L53, L63, L66, L92):** Replace $\phi_i \circ \psi_{i\bar{f}}$ with juxtaposition $\phi_i \psi_{i\bar{f}}$ (matching `main.tex` L102–106) so left-to-right composition is not visually confused with standard right-to-left $\circ$.
2. **Finite-group generation & `Theorem 2.3` bridge (`PROOF.md` L49–51, L77–79):** Briefly note that semigroup and group generation coincide for finite $G_{n, k}$ (since $g^{-1} = g^{\mathrm{ord}(g) - 1}$ and $\mathrm{id} = g^{\mathrm{ord}(g)}$), and state the explicit isomorphism $G_{n, k} \cong S(X \setminus S, \{P_i \setminus S\}) \cong S_{k-1} \wr S_n$ (`|X \setminus S| = (k - 1)n \ge 4 \ge 3`) when invoking `Theorem 2.3` (`\ref{wrth}`).
3. **Upper-bound notation & self-containment (`PROOF.md` L87, L89–90):** Write $\{\mathrm{id}_n\} \times (S_{k-1} \times \{\mathrm{id}_k\}^{n-1})$ and $\{\mathrm{id}_n\} \times (T_k^{(0)} \times \{\mathrm{id}_k\}^{n-1})$ (instead of omitting $\{\mathrm{id}_n\} \times$), explicitly exhibit the conjugation $(\pi^{-1}, \mathrm{id}_k^n)(\mathrm{id}_n, (\phi_1, \mathrm{id}_k, \dots, \mathrm{id}_k))(\pi, \mathrm{id}_k^n)$ with $1\pi = i$, and include the 2-line proof that $\langle S_{k-1}, d_1, m_{12} \rangle = PT_{k-1}$ for $k \ge 3$.
4. **Script cleanup (`verify.py` L77–86, L171–177):** Optional: remove unused `S_set`/`blocks` in Suite 1 (or directly assert `T(X, P, S) == C(e)` as in `notes/indep_check_check-2.py`), and check `p in U_B` rather than only `p == b_tgt` in Suite 2. (Not blocking since both `verify.py` and `notes/indep_check_check-2.py` already pass cleanly.)
5. **Publication disclosures to preserve:** Not externally peer-reviewed; Cambridge Core VoR full text (`doi:10.1017/S0305004115000389`) paywalled (audited verbatim against `arXiv:1404.1598v1` + Crossref VoR metadata); non-uniform `Problems 5.3–5.4` out of scope.
