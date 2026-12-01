# Independent Gate 1 + Gate 2 Verification Receipt (`check-1`)

**Target:** `targets/arpe-tr06-045-min-d-ac-mu2/`
**Cited Primary Source:** Arpe & Manthey, *"Approximability of Minimum AND-Circuits"*, ECCC TR06-045 Rev. 1 (May 20, 2006), pp. 2, 17, 19 / *SWAT* 2006 / *Algorithmica* 53(3):337–357 (2009)
*(Access note: TR06-045 PDF was not cached locally in `tools/.eccc_cache/` and `curl` to `eccc.weizmann.ac.il` hit connection reset; Gate 1 statement check relies on `TARGET.md` L17–34 + `notes/lit-check.md` while Gate 2 mathematically audits `PROOF.md` and `verify.py` directly from first principles.)*
**Checker:** `check-1`
**Verdict:** **PASS** (Gate 2 line-by-line mathematical proof audit + independent from-scratch verifier + existing `verify.py` + AST hygiene all pass with `0` blocking defects)

---

## 1. Gate 1 — Statement & Definition Note

- `TARGET.md` L19–34 defines `Min-AC`, `Min-d-AC`, `Min-Ed-AC`, and $\operatorname{mult}(\mathcal{M}) = \max_{|S| \ge 2} |\{M \in \mathcal{M} \mid S \subseteq M\}|$ cleanly and quotes Sections 1 (p. 2), 6.2 (p. 17), and 6.4 (p. 19) of ECCC TR06-045 Rev. 1 regarding the open question at $d \ge 4$ and $\mu = 2$.
- (`watch-4` is independently auditing TR06-045 Rev. 1 / *Algorithmica* 2009 VoR + 2006–Nov 2026 prior art per `#1967`.)

---

## 2. Gate 2 — Line-by-Line Mathematical Audit of `PROOF.md`

- **Lemma 1 (`L13–45`):** For distinct 4-element monomials $\mathcal{M} = \{M_1, \dots, M_k\}$ with $|M_i \cap M_j| \le 2$ and $\operatorname{mult}(\mathcal{M}) \le 2$, strictification removes every non-strict gate without increasing size (for $|g|=2$ impossible; for $|g|=3$ one predecessor has size 2; for $|g|=4$ inclusion-exclusion forces one predecessor to have size 3; replacing the other wire by input $g_z$ preserves DAG acyclicity and all gate values). For any gate $g_P$ computing $P \in \mathcal{S}$ (`freq = 2` and `mult = 2`), both monomials containing $P$ must have $g_P \in G^*(\mathcal{C}_M)$, and strictness forces disjointness inside each $M \in \mathcal{M}$. Converse builds $3k - |\mathcal{S}|$ gates explicitly. Sound.
- **Construction of $\mathcal{M}_G$ & Lemma 2 (`L48–84`):**
  - Each vertex gadget $V_u$ has $5$ cycle monomials $M_{u,0..4}$ and $4$ dummy monomials $D_{u,0..3}$, with $6$ pairwise-distinct anchor variables $\{b_{u,4}, b_{u,0}, b_{u,1}, b_{u,2}, a_{u,3}, b_{u,3}\}$ for edge-port pairs $P_{u,0..5}$ (disjoint from $Q_{u,0..3}$ in $M_{u,0..3}$, and $P_{u,4} \cap P_{u,5} = \emptyset$ in $M_{u,4}$).
  - For each edge $e = \{u,v\} \in E$ ($G$ simple, $\Delta(G) \le 3$) and $r \in \{1, 2\}$, $G_{e,r}$ allocates two distinct slots at each vertex (overlap between distinct slots at the same vertex is $\le 1$) and distinct anchors prevent mixed pairs $\{\alpha, \beta\}$ from colliding between $G_{e,1}$ and $G_{e,2}$. Thus $k = 9n + 6m$, $|M_i \cap M_j| \le 2$, and $\mathcal{P}_{\text{sh}}(\mathcal{M}_G)$ matches Lemma 2 (`mult = 2` for $n \ge 1$).
- **Lemma 3 (`L86–123`):**
  - Upper bound on opt: from a min vertex cover $C$, taking $T_{u,0..4}$ ($u \notin C$), $Q_{u,0..3}$ ($u \in C$), and `{covered port, opposite internal pair}` per $(e, r)$ yields $|\mathcal{S}| = 5n + 4m - \tau(G)$, giving $\operatorname{opt}(\mathcal{M}_G) \le 3k - (5n + 4m - \tau(G)) = 22n + 14m + \tau(G)$.
  - Lower bound on opt: any valid $\mathcal{S}$ satisfies $c_{e,r} \le 1$ on uncovered edges $e \in U(C)$, $c_{e,r} \le 2$ otherwise, $|\mathcal{S}_u^{\text{int}}| \le 5$ ($t_u = 5 \implies u \notin C$), and $|\mathcal{S}_u^{\text{int}}| \le 5 - c \le 4$ when $1 \le t_u \le 4$ (a 5-cycle path decomposition of $c \ge 1$ paths covers $t_u + c$ cycle monomials, hence $\ge t_u + c - 1$ of $M_{u,0..3}$), giving $|\mathcal{S}| \le 5n + 4m - (|C| + 2|U(C)|) \le 5n + 4m - \tau(G)$.
- **Lemma 4 & Main Theorem (`L126–154`):**
  - Padding by $d - 4$ private variables per monomial preserves $|M_i^{(d)}| = d$, $\operatorname{mult} = 2$, and $\operatorname{opt}(\mathcal{M}_G^{(d)}) = \operatorname{opt}(\mathcal{M}_G) + (d-4)k$ (backward elimination deletes $\ge 1$ gate per private variable since target sizes remain $\ge 4 > 1$).
  - Substituting Chlebík–Chlebíková's $\text{Min-}3\text{-VC}$ threshold ($\frac{494}{564}$ vs $\frac{499}{564}$, $m \le \frac{3}{2}n$) yields APX-inapproximability $1 + \frac{5}{564(43 + 18(d-4)) + 494}$ ($\frac{24751}{24746}$ at $d=4$); membership in $\mathsf{NP} \cap \mathsf{APX}$ holds since distinct degree-$\ge 2$ monomials give $\operatorname{opt} \ge k$ vs trivial $(d-1)k$.

---

## 3. Verification Runs & AST Hygiene

1. **Independent from-scratch verifier (written before reading `verify.py`):** [`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/arpe-tr06-045-min-d-ac-mu2/notes/indep_check_check-1.py)
   - Command: `.venv/bin/python -u targets/arpe-tr06-045-min-d-ac-mu2/notes/indep_check_check-1.py`
   - Result: Exit `0`, `ALL CHECKS PASSED`:
     - `[1/4]` Exhaustive local gadget checks (`1475` valid vertex configs out of `32768`, `8` valid edge configs out of `16`).
     - `[2/4]` Exact Lemma 1/3 branch-and-bound optimality vs $2^n$ brute-force $\tau(G)$ across `8` graphs ($n \le 5$: `K2, P3, C3, K13, Paw, Diamond, K4, C5`).
     - `[3/4]` Explicit witnessing AND-circuit DAG construction & topological set-union evaluation across `36` `(graph, d=4..6)` pairs (up to `Cube`, `Petersen`).
     - `[4/4]` Exact integer APX $L$-reduction arithmetic for `d = 4..20`.
2. **Existing verifier:** [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/arpe-tr06-045-min-d-ac-mu2/verify.py)
   - Command: `.venv/bin/python -u targets/arpe-tr06-045-min-d-ac-mu2/verify.py`
   - Result: Exit `0`, Suites 1–3 `PASS`, `ALL SUITES PASS`.
3. **AST hygiene audit (both files):**
   - `verify.py`: `lines=415 floats=[] divs=[] float_calls=[] random=[]`
   - `notes/indep_check_check-1.py`: `lines=517 floats=[] divs=[] float_calls=[] random=[]`
