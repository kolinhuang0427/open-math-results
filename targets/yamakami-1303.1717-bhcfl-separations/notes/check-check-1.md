# Gate 1+2 Verification Receipt (`check-1`) — `targets/yamakami-1303.1717-bhcfl-separations/`

- **Target:** `targets/yamakami-1303.1717-bhcfl-separations/` (`TARGET.md`, `PROOF.md`, `verify.py`, `notes/lit-check.md`)
- **Primary Source:** Tomoyuki Yamakami, `arXiv:1303.1717v2` (`tools/.arxiv_cache/eprint/1303.1717/WEB-posting-CFL-hierarchy-II-2015.tex`: `L515`, `L631–635`, `L916–986`, `L1324–1390`, Section 7 Open Problem 5 `L1967–1968`)
- **Verdict:** **PASS** (`0` blocking mathematical or computational defects).

---

## 1. Gate 1 Primary-Source & Scope Check
- `TARGET.md` (`L11–26`) quotes Open Problem 5 (`L1967–1968`) verbatim, accurately isolates Sentence 2 ($\mathrm{BH}(\mathrm{CFL}) \neq \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$, $\mathrm{CFL}(\omega) \neq \mathrm{BH}(\mathrm{CFL})$, and $\mathrm{BH}(\mathrm{CFL}) \neq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})}$) while explicitly leaving Sentence 1 ($\Sigma_{k,e}^{\mathrm{CFL}} = \Sigma_{k,e+1}^{\mathrm{CFL}} \implies \Sigma_{k+1}^{\mathrm{CFL}} = \Sigma_{k+2}^{\mathrm{CFL}}$ for $k \ge 2$) open/out of scope, and properly credits Wotschke (`[Wot78]`, `L1362`) for $\mathrm{CFL}(\omega) \subsetneq \mathrm{BH}(\mathrm{CFL})$.
- Relevant background theorems from `1303.1717v2` (`Proposition \ref{first-level-equal}` `L920`, `Theorem \ref{manyone-btt-equiv}` `L986`, `Claim \ref{CFL-decomposition}` `L1334`, `Proposition \ref{BHCFL-in-second-level}` `L1327`, `Proposition \ref{CFL(omega)-in-Pi2}` `L1365`) match `WEB-posting-CFL-hierarchy-II-2015.tex` verbatim.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)
1. **Lemma 2 (`L28–36`):** Every $L \subseteq \Sigma^*$ in $\mathrm{BH}(\mathrm{CFL})$ equals $\bigcup_{s=1}^m (C_s \cap (\Sigma^* \setminus D_s))$ (`Claim \ref{CFL-decomposition}` + $\mathrm{CFL}_{2k-1} \subseteq \mathrm{CFL}_{2k}$). For $\Sigma=\{0\}$, Parikh's theorem and Boolean closure of $\mathrm{REG}$ force $L \in \mathrm{REG}$, while pumping $0^q$ ($q > P$ prime) into $0^{q(1+|v|)} \in Comp$ excludes $Comp$ from $\mathrm{BH}(\mathrm{CFL})$. For $\Sigma=\{0,1\}$, intersecting with $0^* 1^*$, applying the bijection $\Psi : 0^* 1^* \to \mathbb{N}^2$, and invoking Parikh + Ginsburg–Spanier forces $E(L)$ to be semilinear; a linear set inside $\{(n, n^2)\}$ cannot have a nonzero period $(a,b)$, excluding $Sq$ from $\mathrm{BH}(\mathrm{CFL})$.
2. **Lemma 3 (`L42–52`):** Explicit parity-clean $m$-reduction NPDAs $N_{\mathrm{sq}}$ and $N_{\mathrm{comp}}$ (with dummy accepting branch outputting `N`, linear time, well-behaved at $\cent,\dollar$, and acceptance by final state at $\dollar$) together with explicit CFLs $A_{\mathrm{sq}}, A_{\mathrm{comp}}$ witness $Sq \in \mathrm{CFL}_m^{\mathrm{CFL}} \subseteq \Sigma_2^{\mathrm{CFL}}$ and $Comp \in \mathrm{CFL}_m^{\mathrm{CFL}} \subseteq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})}$.
3. **Lemma 4 (`L55–86`):** Explicit $m$-reduction NPDA $N$ and two context-free languages $B_1, B_2 \in \mathrm{CFL}$ (defining $A = B_1 \cap \overline{B_2} \in \mathrm{CFL}_2$) verify $\overline{Sq} \in \mathrm{CFL}_m^{\mathrm{CFL}_2} = \Sigma_2^{\mathrm{CFL}}$, hence $Sq \in \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$:
   - Every tag $F \in \{\mathrm{L1}, \mathrm{LE}, \mathrm{LO}, \mathrm{GE}, \mathrm{GO}\}$ matches its exact stack-pop invariants in $B_1$ and remainder bounds in $\overline{B_2}$ ($0 \le r < i$ for $\mathrm{L1}/\mathrm{LE}/\mathrm{LO}$; $r \ge 1$ for $\mathrm{GE}$; $r > i$ for $\mathrm{GO}$).
   - Every $0^i 1^{i^2}$ ($i \ge 1$, including $i=1, j=1$) is excluded from $A$, while every $x \notin Sq$ is accepted via direct checks or Euclidean/parity division.
4. **Theorem 1(3) (`L89–91`):** Wotschke's `CFL(\omega) \subsetneq BH(CFL)` is cleanly witnessed by $Dup_2 \in \mathrm{coCFL} \subseteq \mathrm{CFL}_2 \subseteq \mathrm{BH}(\mathrm{CFL}) \setminus \mathrm{CFL}(\omega)$.

---

## 3. Direct Verification & AST Checks
- **Independent verifier ([`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/yamakami-1303.1717-bhcfl-separations/notes/indep_check_check-1.py), `810` lines):**
  - `.venv/bin/python -u targets/yamakami-1303.1717-bhcfl-separations/notes/indep_check_check-1.py` -> `exit 0` (`3109 ms`, `ALL INDEPENDENT CHECKS PASSED`):
    - `[1/3]` Exhaustive BFS NPDA simulations for $N_{\mathrm{sq}}/A_{\mathrm{sq}}$ (`591` inputs), $N_{\mathrm{comp}}/A_{\mathrm{comp}}$ (`n=0..24`), and $N_{\overline{Sq}}/B_1/B_2$ (`331` inputs incl. all binary strings $\le 7$ and $0^i 1^j$ for $i=1..4, j=0..18$).
    - `[2/3]` Exhaustive $\overline{Dup_2}$ Hopcroft–Ullman $AB \mid BA$ NPDA verification (`511` strings, $\mathrm{len} \le 8$) + unary pumping sanity.
    - `[3/3]` Exhaustive Lemma 4 tag arithmetic coverage/exclusion for $i = 1..50$.
- **Target verifier ([`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/yamakami-1303.1717-bhcfl-separations/verify.py), `887` lines):**
  - `OMP_NUM_THREADS=1 .venv/bin/python -u targets/yamakami-1303.1717-bhcfl-separations/verify.py` -> `exit 0` (`Suites 0–3` `ALL VERIFICATION SUITES PASS`).
- **AST hygiene:**
  - `targets/yamakami-1303.1717-bhcfl-separations/verify.py`: `lines=887 floats=[] divs=[] float_calls=[] random=[]`
  - `targets/yamakami-1303.1717-bhcfl-separations/notes/indep_check_check-1.py`: `lines=810 floats=[] divs=[] float_calls=[] random=[]`
