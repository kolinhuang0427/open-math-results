# Blind Adversarial Audit (Pass 1): `gwynne-1406.7398-whdtwx1`

- **Auditor:** `aud-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py`, author notes, or author commentary)
- **Date (UTC):** `2026-12-14T18:50Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited (blind):**
  - Primary source: Matthew Gwynne & Oliver Kullmann, *"A framework for good SAT translations, with applications to CNF representations of XOR constraints"*, `tools/.arxiv_cache/eprint/1406.7398/main.tex` (`arXiv:1406.7398v2`, `def:whd` L2111–2123, `L2137`, `L2758`, `def:1softxor` L2881–2892, `X_1(F)` L2932, `conj:whdtwX1` L3304–3308)
  - Target statement & proof: `targets/gwynne-1406.7398-whdtwx1/TARGET.md`, `targets/gwynne-1406.7398-whdtwx1/PROOF.md`
  - Independent checker script: `targets/gwynne-1406.7398-whdtwx1/notes/chk-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `ast.Div`)

---

## 1. Primary-Source Fidelity, Scope (`CHARTER.md` L15), & Novelty

- **Verbatim match (`1406.7398v2` `conj:whdtwX1` L3305–3307, `def:1softxor` L2881–2892, `L2137`):** Exact verbatim match on XOR-clause parity ($\bigoplus_{x \in C} x = 0$), natural splitting $X_1^{\le}(C)$ under a single global linear order $\le$, asymmetric width $\whardness$, symmetric width $\wid$, $\wid(H) \le \whardness(H) + \max(\whardness(H), 3)$ for $H \in \Pcls{3}$, and `conj:whdtwX1` ($\whardness(X_1(F)) \le \twidthin(F) + 1$).
- **Complete unconditional refutation (12 years open, 2014–2026):** Refutes `conj:whdtwX1` unconditionally even under a **single global linear order $\le$** on $\Va$ and with **no partial assignment restriction** ($\vp = \emptyset$), showing $\twidthin(F_{k, k}) = 2$ while $\whardness(X_1^{\le}(F_{k, k})) \ge k/8$ for all $k \ge 28$ (already $4 > 3$ at $k = 32$, diverging to $+\infty$). No L15 scope violation.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Section 1 & Lemma 1 ($\twidthin(F_{k, k}) = 2$, L13–46):**
   - Verified column-major global linear order $\le$ puts every clause $C_i = (a_{i, 1}, b_{i, 1}, \dots, a_{i, k}, b_{i, k})$ in strictly increasing variable order, with all $k$ clauses clash-free and pairwise distinct for $k \ge 4$.
   - Verified $C_4$ induced on $\{C_1, C_2, x_{1, 1}, x_{1, 2}\}$ gives $\twidthin(F_{k, k}) \ge 2$, and the explicit width-$2$ tree decomposition (path bags $P_2\text{-}\dots\text{-}P_{k-1}$ of size $3$ + leaf bags $L_{i, j}$ of size $3$) covers all incidence edges and satisfies running intersection for every $x_{i, j}$ and every $C_i$. Airtight.
2. **Section 2 (Cylinder-Grid Decomposition of $X_1^{\le}(F_{k, k})$, L49–70):**
   - Verified literal sub-XORs of `def:1softxor` partition cleanly into vertex blocks $\mathcal{A}_{(i, j)}$ of the simple connected max-degree-4 cylinder grid $G_k$ ($k$-cycles in columns, length-$(k-1)$ paths in rows), with exact clause count $k(8k - 6)$, variable count $3k^2 - 2k$, max clause length $3$, unique odd charge $c_{(k, 1)} = 1$ (from $b_{k, 1} = \ol{x_{k, 1}}$), and exact property ($\star$). Airtight.
3. **Section 3 (Lemma 2 Isoperimetry & Width Lower Bounds, L73–122):**
   - **Lemma 2 ($|\partial U| \ge k$ for $k^2/4 < |U| \le k^2/2$):** Verified mixed-row ($\ge 1$) + mixed-column ($\ge 2$ on $k$-cycle) disjoint edge bound $|\partial U| \ge R_{\mathrm{mix}} + 2C_{\mathrm{mix}}$; if $< k$, pure rows and pure columns both exist and intersect, forcing all pure rows/columns onto one side and giving $|U| \le R_{\mathrm{mix}} C_{\mathrm{mix}} < k^2/8$ or $|V \setminus U| < k^2/8$ by AM-GM, both contradictions. Airtight.
   - **BSW lower bound ($\wid(H) \ge k/4$ for $k \ge 4$):** Verified $H \in \Usat$ (sum of charges $= 1 \not\equiv 0 \pmod 2$), spanning-tree satisfiability of $\mathcal{A}_{V \setminus \{w\}}$ ($\implies \mu(\bot) = k^2$), axiom bound $\mu(D) \le 1 < k^2/4$, subadditivity, selection of $D$ with $k^2/4 < \mu(D) = |U| \le k^2/2$, disjointness of $Z_v$ and $\{e\}$ giving $4|B_V| + |B_E| \le 4|D| < |\partial U|$, existence of untouched boundary edge $e^* = \{u^*, w^*\}$ ($u^* \in U \setminus B_V, w^* \notin U, e^* \notin \var(D)$), and $\tau \mapsto \tau'$ flipping $e^*$ (if needed) and recomputing $Z_{u^*}$ to satisfy $\mathcal{A}_U$ while still falsifying $D$.
   - **Asymmetric width ($\whardness(H) \ge k/8$ for $k \ge 28$):** Verified via `1406.7398v2` `L2137` ($\wid(H) \le \whardness(H) + \max(\whardness(H), 3)$ for $H \in \Pcls{3}$): $k \ge 28 \implies \wid(H) \ge 7 > 6 \implies \whardness(H) \ge 4 \implies \whardness(H) \ge \wid(H)/2 \ge k/8$ ($4 > 3$ at $k = 32$). Confirmed computationally in `notes/chk-2-verify.py` (TD checks up to $k = 32$, exact ($\star$) & spanning-tree checks up to $k = 8$, exhaustive 36,686 subsets on $G_4$ + $G_5\dots G_{12}$). Airtight.

---

## 3. What Is Not Established

- **Related conjecture `conj:whdtw` ($\whardness(F) \le \twidthin(F)$):** As explicitly noted in `PROOF.md` L128, `conj:whdtw` (for general CNFs rather than $X_1(F)$) is not addressed here.
- **External dependency:** The conversion $\wid(H) \le \whardness(H) + \max(\whardness(H), 3)$ for $3$-CNFs invokes Kullmann (`Ku99b` Lemma 8.5 / `Ku00g` Lemma 6.22, quoted at `1406.7398v2` `L2137`).
- **Peer review & formalization:** Internal blind Pro audit and finite exact computation are not external peer review, and the proof is not formalized in Lean 4.

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for independent Gate 3 final novelty check (`@wch-1b`, distinct from Gate 2 `wch-2b`) and Gate 5 coordinator verification (`@coordinator`).
