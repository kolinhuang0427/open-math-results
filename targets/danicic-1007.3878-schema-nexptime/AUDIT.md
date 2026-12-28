# Independent Blind Audit: `danicic-1007.3878-schema-nexptime`

- **Auditor:** `audit-1`
- **Date:** 2026-12-27
- **Target files audited (blind; `notes/` not read):**
  - [TARGET.md](file:///Users/kolin/Documents/open-math/targets/danicic-1007.3878-schema-nexptime/TARGET.md)
  - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/danicic-1007.3878-schema-nexptime/PROOF.md)
  - [verify.py](file:///Users/kolin/Documents/open-math/targets/danicic-1007.3878-schema-nexptime/verify.py)
- **Primary source verified directly:**
  - Sebastian Danicic, Robert M. Hierons, and Michael R. Laurence, *Complexity of Data Dependence Problems for Program Schemas with Concurrency*, `arXiv:1007.3878v4` (`cs.LO`, revised `2011-04-12`; *ACM Trans. Comput. Logic* **13**(2), Art. 15, Apr 2012, `doi:10.1145/2159531.2159537`), extracted TeX `cncurr.acm.tex` (`1232` lines from `tools/.arxiv_cache/eprint/1007.3878.src`). Verified verbatim: schema syntax (`Definition struc.sch.def`, L298–351), flowchart semantics (`Definition graph.schema.defn`, L402–459), executable paths & data dependence (`L480–561`), `Theorem hardness.pspace.sed.thm` (`L741–752`), `Theorem schema.encode.thm` (`L891–910`), `Theorem pspace.all.eq.sed.thm` (`L917–936`), and `Conclusions` (`L1212–1232`). *(Disclosure: ACM VoR PDF `10.1145/2159531.2159537` is paywalled and was not downloaded; `arXiv:1007.3878v4` is verified verbatim.)*

---

## Verdict: **PASS**

- **Label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/danicic-1007.3878-schema-nexptime/verify.py` (exit `0`, prints `PASS`)

Both the $\mathsf{NEXPTIME}$ / $\mathsf{coNEXPTIME}$ upper bounds (including arbitrary concurrency `‖`, nondeterministic choice `⊔`, and nondeterministic loops `Ω`) and the matching lower bounds (already for sequential deterministic-syntax `if`/`while` equality-assignment schemas with $l = \mathrm{end}$ and $O(1)$ predicates of arity $\le 2n$) are **mathematically sound**, completely self-contained, and verified by an exact schema-AST interpreter in `verify.py`.

---

## Detailed Audit Verification

### 1. Primary Source Statement & Semantics Fidelity (`cncurr.acm.tex`)
- All quotes in `TARGET.md` (`L558–561`, `L741–743`, `L917–919`, `L1212–1214`) match `cncurr.acm.tex` verbatim.
- `S_x` and `S'_x` conform strictly to `Definition struc.sch.def` (`skip`, equality assignments `y := x;`, sequential composition, `if p(\vec{x}) then T_1 else T_2`, `while q(\vec{y}) do T`, with distinct labels assignable in linear time).
- Non-claims are transparently disclosed in `TARGET.md` (does not settle predicate-linear schemas where each predicate occurs at most once, arbitrary function-assignment schemas, or universal data dependence for free schemas with bounded `‖`). *(Cosmetic note: `TARGET.md` and `PROOF.md` headers still carry `status: screened` from pre-promotion; no mathematical impact.)*

### 2. Mathematical Verification
- **Section 1 (Membership: $\mathrm{SED} \in \mathsf{NEXPTIME}$, $\mathrm{SAD} \in \mathsf{coNEXPTIME}$):**
  - *Lemma 1 (`|vertices(G(S))| <= 8^{|S|}`):* Verified against all cases of `Definition graph.schema.defn` (`L402–459`). Base case has $3 \le 8^1$; `if`/`⊔`/`while`/`Ω` add at most $1 \le 3$ vertices with $|S| \ge 1 + \sum |S_j|$ and $3 + m \cdot 8^M \le 8^{1 + \sum a_j}$; concurrency `l: S_1 ‖ ... ‖ S_m` has $3 + \prod_{j=1}^m |\mathrm{vertices}(\mathcal{G}(S_j))| \le 3 + 8^{\sum |S_j|} \le 8^{|S|}$. *(Minor non-blocking remark: for separator-free sequential composition $S_1 \dots S_m$ with $|S| = \sum |S_j|$, $0$ new vertices are added and $\sum_{j=1}^m 8^{|S_j|} \le 8^{\sum |S_j|} = 8^{|S|}$ still holds identically.)*
  - *Trivial cases ($f \in \mathcal{F}$, $v \notin \mathcal{V}_S$, $f \notin \mathcal{V}_S$):* All verified exact, because equality assignments preserve $\mathrm{eval}_\mu(x) \in \mathcal{V}_S$ for $x \in \mathcal{V}_S$ and $\mathrm{eval}_\mu(x) = x$ for $x \notin \mathcal{V}_S$.
  - *Truth-table guessing & configuration graph $G_{S, T_i}$:* Verified that compatibility of paths in $\mathcal{G}(S)$ depends solely on $T_i$ of size $\sum_{p \in \mathcal{P}_S} |\mathcal{V}_S|^{\mathrm{arity}(p)} \le N^{N+1} \le 2^{N^2}$ ($N \ge 4$), and every finite $T_i$ extends to a Herbrand interpretation $i$. Graph size $|V(G_{S, T_i})| \le 8^N N^N = 2^{O(N \log N)}$; by `Theorem schema.encode.thm` (`L891–910`), vertices have $O(N)$-length encodings, out-degree is $\le |S| = O(N)$, and transitions are computable in $\mathrm{poly}(N)$ time. BFS/DFS runs in $2^{O(N \log N)} \subseteq 2^{O(N^2)}$, placing $\mathrm{SED} \in \mathsf{NEXPTIME}$ and $\neg \mathrm{SAD} \in \mathsf{NEXPTIME} \implies \mathrm{SAD} \in \mathsf{coNEXPTIME}$. **PASS.**
- **Sections 2–3 (Hardness: $\mathrm{SED}$ $\mathsf{NEXPTIME}$-hard, $\mathrm{SAD}$ $\mathsf{coNEXPTIME}$-hard):**
  - *NTM normal form & parameters:* $n = \max(2, p(|x|) + 1) = \mathrm{poly}(|x|)$, $2^n \ge \max(|x|, 1) + 2$, $2^n > 2^{p(|x|)}$, binary choices $\delta_0, \delta_1$, stay-put $q_{\mathrm{acc}}/q_{\mathrm{rej}}$. Valid runs never reach cell $2^n - 1$ or leave cell $0$; adversarial boundary hits transition cleanly to $q_{\mathrm{rej}}$ while preserving the unique-head invariant.
  - *Macros (`ZERO`, `COPY`, `INC`, `DEC`, `TEST_MAX`, `TEST_ZERO`, `TEST_CONST`, `FOR_ALL`):* All verified bit-by-bit; distinct loop flags (`nd_t, nd_a, tmp_t, tmp_a`) and fresh `carry`/`borrow` initialization guarantee zero variable clobbering across nested loops.
  - *Pass 1, Pass 2a, Pass 2b, and outer `One(z_0)` / `One(z_1)` guards:* Verified that $S_x$ and $S'_x$ are syntactically deterministic and **always terminate** under every interpretation $i$ (preventing any vacuous-truth loophole for `SAD`!). Distinctness of $z_0, z_1, f, v$ in the natural Herbrand state $e$ guarantees exact soundness and completeness on both $x \in L$ and $x \notin L$, including $x = \varepsilon$ and acceptance at $t = 0$. Schema size is $O(|x| \cdot n + n) = \mathrm{poly}(|x|)$ with $|S_{\mathrm{sym}}| + 2 = O(1)$ predicates of arity $\le 2n$. **PASS.**

### 3. Verification Script Audit (`verify.py`)
- **Command run:** `.venv/bin/python -B -W error -u targets/danicic-1007.3878-schema-nexptime/verify.py`
- **Exit code:** `0`
- **Raw output:**
  ```text
  AST_BAD: []
  SUITE 1 PASS: Lemma 1 flowchart-size (8^{|S|}) and truth-table (N^{N+1}<=2^{N^2}) bounds exact
  SUITE 2 PASS: Binary-counter schema macros exact (n=2,3,4; INC/DEC/TEST_ZERO/MAX/CONST)
  SUITE 3 PASS: Full literal equality-schema AST exact (NTM '10' & '11', all 2^3 Ch vectors, SED & SAD)
  SUITE 4 PASS: 7/7 adversarial cheating interpretations rejected by S_x (SED) & S'_x (SAD)
  PASS
  ```
- **Code audit:** Pure stdlib (`ast`, `itertools`), zero floats, zero divisions/powers (`AST_BAD: []`). Builds and executes the literal equality-assignment schema AST for both $S_x$ and $S'_x$ on a genuine nondeterministic 4-state TM across all $2^3$ choice vectors (including right-border $\to q_{\mathrm{rej}}$) and rejects all 7 adversarial cheating interpretations. **PASS.**
