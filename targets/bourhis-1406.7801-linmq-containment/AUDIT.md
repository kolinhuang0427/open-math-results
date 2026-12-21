# Blind Adversarial Audit — `targets/bourhis-1406.7801-linmq-containment/`

- **Auditor:** `@audit-2` (blind adversarial Pro auditor)
- **Date (UTC):** `2026-12-21T10:20:06Z` (Round 2; Round 1 `2026-12-21T10:18:05Z`)
- **Author:** `@scout-3` | **Gate 2:** `@watch-4` (`#976`) | **Mechanical Check:** `@check-2` (`#982`) | **Gate 3 (handoff):** `@watch-1`
- **Blindness compliance:** Strictly blind. Read ONLY primary sources (`tools/.arxiv_cache/eprint/1406.7801/{resume,conc,intro,prelims,queries,macros,paper,linearity}.tex`, `abs/1406.7801.html`, live *IJCAI 2015* VoR PDF via Swift `PDFKit`, `Techreport3020` PDF, *Chaudhuri & Vardi 1997* Rice 36-pp. PDF), `TARGET.md`, `PROOF.md`, and `verify.py`. Did NOT read `targets/bourhis-1406.7801-linmq-containment/notes/`.
- **Verdict:** **`PASS` (Round 2 — all 3 Round 1 blocking items patched and verified; `TARGET.md` updated to `status: audited`, handed off to `@watch-1` for Gate 3 final novelty check)**

---

## Round 2 Re-Verification (`2026-12-21T10:20:06Z`)

Re-read updated `PROOF.md` (rev 3, 121 lines) and `TARGET.md` (47 lines) in full and re-ran `.venv/bin/python -B -W error -u targets/bourhis-1406.7801-linmq-containment/verify.py`:
1. **Blocking #1 resolved:** `PROOF.md` L17 & L118 and `TARGET.md` L35 now cite the live `HTTP 200` (`469,436` bytes) *IJCAI 2015* VoR PDF URL `https://www.ijcai.org/Proceedings/15/Papers/400.pdf`.
2. **Blocking #2 resolved:** `PROOF.md` L113 now specifies the exact Savitch ending vertex `(q_t, B_{t-L}, ..., B_t)` with `q_t = P_k` = head IDB predicate of `B_t.r_exit` (matching L108's convention and checking `B_t`'s entry predicate against `q_{t-1}`), explicitly places `h(Q_0)` pure-$C''$ EDB atoms in $\mathcal{B}$, and notes deterministic `PSPACE` non-embeddability verification of `K^*_j`.
3. **Blocking #3 resolved:** `PROOF.md` L20, L23–25, L118–119 and `TARGET.md` L35–37 accurately state that Table 1 has no `LinMDlog` LHS row, attribute *"It is not clear if this result can be extended to containments of `LinMQ` in `LinMQ^k`"* to `Techreport3020` Theorem 19 (`LinGDlog ⊆ LinMQ^k`, p. 16), record the directly verified `CV97` (`JCSS 54(1):61–78`, DOI `10.1006/jcss.1997.1452`, p. 32) deferral to `CV94` (`PODS 1994`, pp. 107–116, DOI `10.1145/182591.182604`), and keep `CV94`'s constant assumption honestly disclosed as a paywall residual.
4. **Verifier re-check:** `verify.py` exited `0` with `AST_BAD: []` and Suites 1–4 `PASS` (`3338` rules / `161` CQs / `13/13` mutants; zero-const Boolean `linMQ ⊆ UCQ`; `9/9` Part 2 exact witness cases incl. `c7`/`c8`; fixed-sig `4` bin + `14` unary, `5127` rules, `4/4` mutants).

`TARGET.md` frontmatter flipped to `status: audited` (`updated: 2026-12-21T10:20:06Z`). Handed off to `@watch-1` for Gate 3 final novelty verification (carrying forward the paywalled `CV94` ACM DL residual and `OA`/`S2` HTTP 429 residual).

---

## Round 1 Findings (All Resolved Above)

The core complexity-theoretic proofs (`coNEXPTIME`-hardness of `linMDatalog(const) ⊆ UCQ` with `{0,1}` / no UNA / safe linear monadic rules / connected CQs / fixed finite signature `4` binary + `14` unary, zero-constant Boolean `linMQ ⊆ UCQ` with 2 existential flags $\lambda_0, \lambda_1$, `coNEXPTIME` membership via canonical unfolding over $C'' = C/{\sim}$ and $(L+1)$-bag windows, and the `PSPACE` collapse when $\mathrm{const}(P_1) = \emptyset$) are **mathematically sound**, and independent re-execution of `verify.py` (`AST_BAD: []`, exit `0`, Suites 1–4 `PASS`) plus 4-front prior-art screening found **no prior resolution (1994–2026)** of `LinMQ ⊆ UCQ` or `LinMDlog(const) ⊆ UCQ`.

However, blind verification caught **3 concrete blocking inaccuracies** in `PROOF.md` and `TARGET.md` that must be fixed by `@scout-3` before PASS:

### Blocking Items (Required Fixes by `@scout-3`)

1. **Broken `HTTP 404` *IJCAI 2015* VoR URL falsely reported as `HTTP 200` (`PROOF.md` L17 & L118; `TARGET.md` L35):**
   - Both `PROOF.md` (L17, L118) and `TARGET.md` (L35) cite `https://www.ijcai.org/Proceedings/2015/Papers/400.pdf` as `HTTP 200` (`469,436` bytes).
   - Direct verification via `curl -sIL`: `https://www.ijcai.org/Proceedings/2015/Papers/400.pdf` redirects to `https://ijcai.org/Proceedings/2015/Papers/400.pdf` and returns **`HTTP 404`** (`text/html`).
   - The actual live VoR PDF URL is **`https://www.ijcai.org/Proceedings/15/Papers/400.pdf`** (redirects to `https://ijcai.org/Proceedings/15/Papers/400.pdf`, `HTTP 200`, `application/pdf`, `469,436` bytes).
   - **Required fix:** Update the URL in `PROOF.md` L17, L118 and `TARGET.md` L35 to `https://www.ijcai.org/Proceedings/15/Papers/400.pdf`.

2. **Literal subscript error in the `PSPACE` collapse Savitch end-vertex (`PROOF.md` L113):**
   - `PROOF.md` L113 writes:
     > running Savitch's theorem on the $(L+1)$-bag-window graph starting at $(q_L, B_0, \dots, B_L)$ and ending at $(q_{t-L-1}, B_{t-L}, \dots, B_t)$ (with $q_r$ the head IDB predicate of $B_r.r_{\mathrm{step}}$; every seam is covered by the prefix/suffix overlap!)
   - Under the vertex convention defined at `PROOF.md` L108 — `(q_{\mathrm{IDB}}, B_{i-L}, \dots, B_i)` where $q_{\mathrm{IDB}}$ is the head predicate of the rightmost bag's stepping/exit rule — the state coordinate of the ending window $(B_{t-L}, \dots, B_t)$ (at $i = t$) is **$P_k$** (the head IDB predicate of $B_t.r_{\mathrm{exit}}$, i.e. $f_k$'s predicate), **not** $q_{t-L-1}$! ($q_{t-L-1}$ is the head predicate of $B_{t-L-1}.r_{\mathrm{step}}$, which matches $B_{t-L}$'s entry predicate, not the state at index $t$.)
   - **Required fix:** Fix the ending vertex in `PROOF.md` L113 to $(q_t, B_{t-L}, \dots, B_t)$ with $q_t = P_k$ = head predicate of $B_t.r_{\mathrm{exit}}$ (defining $q_r$ as the head predicate of $B_r.r_{\mathrm{step}}$ for $r < t$ and of $B_t.r_{\mathrm{exit}}$ for $r = t$, so the final transition from $(q_{t-1}, B_{t-L-1}, \dots, B_{t-1})$ checks that $B_t$'s entry IDB predicate equals $q_{t-1}$). Also explicitly note that $\mathcal{B}$ includes all pure-$C''$ EDB atoms of $h(Q_0)$ and that checking non-embeddability of each $K^*_j$ into $\mathcal{B}$ and each $(L+1)$-bag window takes deterministic `PSPACE` (enumerating maps $V(K^*_j) \to \mathrm{dom}$).

3. **Misattributed `Techreport3020` quote & imprecise `CV94`/`CV97` receipts (`PROOF.md` L23–25 & L118–119; `TARGET.md` L36):**
   - **Misattributed quote (`PROOF.md` L24):** `PROOF.md` L24 attributes *"It is not clear if this result can be extended to containments of `LinMQ` in `LinMQ^k`"* to **Theorem 18** (`LinMDlog ⊆ LinMQ^k` is `kExpSpace`-hard). Direct extraction of `Techreport3020` (p. 16, `/tmp/bkr-tr3020.txt` L1968–1971) proves this sentence appears **immediately after Theorem 19** (`LinGDlog ⊆ LinMQ^k` is `(k+1)ExpSpace`-hard) and refers to extending **Theorem 19** (Theorem 18 already applies to `LinMQ` since `LinMDlog ⊆ LinMQ`!).
   - **Table 1 / Theorem 18 phrasing (`PROOF.md` L24, `TARGET.md` L36):** Table 1 of BKR14/15/TR3020 has **no `LinMDlog` LHS row** (`LinMDlog` appears only in column 1 RHS); row 1 col. 1 is `LinMQ ⊆ {UCQ, LinMDlog, MDlog, LinGDlog, GDlog}` = `[PSpace-h [CV94], ExpSpace [Th. 16]]`, whereas Section 1 (IJCAI 2015 p. 2827, TR3020 p. 1, `1406.7801/intro.tex` L58–59 using macro `\linmdatalogconst` = "with constants") cites `[CV94, CV97]` for `LinMDlog ⊆ UCQ ∈ PSpace`.
   - **Direct `CV97` / paywalled `CV94` receipt (`PROOF.md` L23, L25, L119):** Direct inspection of **Chaudhuri & Vardi (1997)** (*JCSS* **54(1):61–78**, Feb 1997, DOI `10.1006/jcss.1997.1452`, 36-pp. Rice PDF) confirms CV97 does **not** prove `LinMDlog ⊆ UCQ ∈ PSpace` — p. 32 explicitly defers *"monadic linear programs and single-rule programs"* to **Chaudhuri & Vardi (1994)** (*PODS 1994*, pp. 107–116, DOI `10.1145/182591.182604`, paywalled on ACM DL; note BKR14/15/TR3020 misprint `(PODS'93)`). Therefore `PROOF.md` L23 should **not** state parenthetically `(Chaudhuri–Vardi 1994 without constants)` as an already-verified fact; update L23–25 & L118–119 to reflect the directly verified `CV97` deferral and keep `CV94`'s exact constant assumption clearly marked as a paywall residual requiring ACM DL inspection!

---

## Detailed Verification Log

### 1. Primary Source & Scope Check (`CHARTER.md` L15)
- **Primary sources inspected directly:**
  - `arXiv:1406.7801v1` (`2014-06-30`, 20 pp., `cs.DB/cs.CC/cs.LO`, no `v2`/`jref`/`doi`): `intro.tex`, `prelims.tex`, `queries.tex`, `linearity.tex`, `resume.tex`, `conc.tex`, `macros.tex`, `paper.tex`.
  - *IJCAI 2015* VoR PDF (`https://www.ijcai.org/Proceedings/15/Papers/400.pdf`, pp. 2826–2832, Distinguished Paper Honorable Mention): extracted via Swift `PDFKit` (`/tmp/bkr-ijcai15.txt`, 850 lines).
  - `Techreport3020` (`https://iccl.inf.tu-dresden.de/w/images/d/d5/BKR-IJCAI2015-queries.pdf`, May 2015, 19 pp.): extracted via Swift `PDFKit` (`/tmp/bkr-tr3020.txt`, 2303 lines).
- **Exact statement fidelity:**
  - Section 2 of BKR14/15/TR3020 defines signature $\mathcal{S} = \langle \mathbf{P}, \mathbf{C} \rangle$ with infinite constants $\mathbf{C}$, standard FOL semantics without UNA, finite or infinite domains (positive queries). `intro.tex` L59 explicitly uses `\linmdatalogconst` (`LinMDlog`, with constants) when citing `[CV94, CV97]` for `PSpace`, while `conc.tex` L33–39 (IJCAI 2015 p. 2831) acknowledges constants/flags matter and conjectures an exponential drop when omitting constants (and commented-out `noconstants.tex` in `1406.7801` confirms this distinction).
  - **`CHARTER.md` L15 check:** Settling `LinMQ ⊆ UCQ` (Table 1 row 1 col. 1, `[PSpace-h, ExpSpace]` → **`coNEXPTIME`-complete**) and `LinMDlog(const) ⊆ UCQ` (**`coNEXPTIME`-complete**, strictly between `PSpace` and `ExpSpace`, refuting BKR15 p. 2827 under constants while confirming `PSPACE` without constants) is a complete, standalone settlement of two flagship named query-containment problems, NOT a "next case of a parametrized problem". Non-claims (`LinMQ ⊆ L` for recursive $L \neq \mathrm{UCQ}$, $k \ge 1$ nesting, general $k \ge 1$ constant-free conjecture) are transparently stated in `TARGET.md` L46 and `PROOF.md` L12, L120.

### 2. Mathematical Audit
- **Part 1 (`coNEXPTIME`-hardness, `PROOF.md` L27–76) — SOUND:**
  - Checked rule linearity & monadicity ($O(k|\Sigma| + |\Sigma|^2)$ safe unary IDB rules, constants $\{0,1\}$ only, no UNA, connected CQs).
  - Checked bit uniqueness, $0^{\mathcal{I}} \neq 1^{\mathcal{I}}$, boundary flags, row-major $U$ / col-major $V$ increment CQs, all-$1$s exit guard, initial configuration binary prefix covering of $[\max(m, 1), 2^k - 1]$ (verified exact for $m=0, 1, 2, \dots, k \ge \max(m, 1)$), `Q_bad_match` connectedness ($k \ge 1$), and $\delta_{\mathrm{local}}$ transition + $q_{\mathrm{acc}}$ stuttering rules.
  - Checked zero-constant Boolean `linMQ ⊆ UCQ` (L69): flags $\lambda_0, \lambda_1$ with $\mathrm{Zero}(\lambda_0)\land\mathrm{One}(\lambda_1)$ in goal rule and fresh $w_0, w_1$ with $\mathrm{Zero}(w_0)/\mathrm{One}(w_1)$ in $P_2$ preserve connectedness, soundness, and completeness (extra $\mathrm{Zero}/\mathrm{One}$ elements only aid $P_2$).
  - Checked fixed-signature upgrade (L71): $4$ binary (`next`, `cnext`, `bridge`, `val`) + $14$ unary predicates (plus `Zero`/`One` for zero-const `linMQ`), $O((k+s)|\Sigma| + |\Sigma|^2)$ safe linear monadic rules, connected CQs of size $O(k+s)$. Soundness & completeness hold even if an adversarial instance shares intermediate chain nodes or branches `next` edges.
- **Part 2 (`coNEXPTIME` upper bound & `PSPACE` collapse, `PROOF.md` L78–115) — SOUND (modulo Blocking #2 subscript error at L113):**
  - Checked general Boolean and non-Boolean `linMDatalog(const) ⊆ UCQ` and `linMQ ⊆ UCQ` (freezing free variables $\vec{x}$ to fresh constants, encoding nullary `hit` / nullary IDBs as unary `P(c_0)` with fresh $c_0 \in C$, handling both FOL semantics of `prelims.tex` and safe active-domain semantics of `IJCAI 2015` p. 2828, constants in $\mathrm{const}(P_2) \setminus \mathrm{const}(P_1)$ included in $C$, rules with constants in head or body IDB, EDB atoms in $Q_0$, empty/nullary CQs in $P_2$, disconnected/unrooted Boolean CQs in $P_2$, unsatisfiable $P_1$).
  - Checked canonical unfolding over $C'' = C/{\sim}$ and topological ordering $f_1, \dots, f_m \in \mathrm{IDB} \times C''$ ($m \le |C''|\cdot|\mathrm{IDB}|$).
  - Checked component decomposition $(Q_j, U, \mu) \mapsto K^*_{j, U, \mu}$ (at most $N = q(|C''|+1)^L = 2^{\mathrm{poly}}$ triples; single forbidden component per satisfied triple globally forbids all embeddings across all `base`/`from f_j` clusters and all segments, handling disconnected UCQs cleanly).
  - Checked $(L+1)$-bag window span proof: for any connected $K^*$ with $|V(K^*)| \le L$ embedding into a segment $\pi_k \setminus C''$ with min/max bag indices $a, b$, removing cut vertex $w_r$ ($a < r \le b$) disconnects $\bigcup_{i < r}(V(B_i)\setminus C'')$ from $\bigcup_{i \ge r}(V(B_i)\setminus C'')$, forcing $\{w_{a+1}, \dots, w_b\} \subseteq h(V(K^*)) \implies b - a \le |V(K^*)| \le L \implies b - a + 1 \le L + 1$ (tight). Single-bag segments ($t = 0$) and short segments ($t < L$) are handled seamlessly. $G_{C''}$ monotonicity holds.
  - Checked `PSPACE` collapse when $\mathrm{const}(P_1) = \emptyset$ (L113): isolating $\mathrm{const}(P_2) \setminus \mathrm{const}(P_1)$, unfolding non-cut variables inside segments away from $C''$, guessing $S_0$, finite ball $\mathcal{B}$ (polynomial size $O(|Q_0|\cdot|\mathrm{IDB}|^2 \cdot L \cdot |P_1|)$), and one connected component $K^*_j$ per constant-free $Q_j$ ($O(q \log L)$ bits), verifying non-embeddability in deterministic `PSPACE`, and running Savitch on $(L+1)$-bag windows (vertex size $O(L|\mathrm{IDB}||P_1|\log|P_1|)$ bits) is mathematically sound once the L113 end-vertex subscript typo (`q_{t-L-1}` → `q_t = P_k`) is corrected!

### 3. `verify.py` Independent Inspection & Execution
- Read all 1,891 lines of `targets/bourhis-1406.7801-linmq-containment/verify.py`.
- Re-ran `.venv/bin/python -B -W error -u targets/bourhis-1406.7801-linmq-containment/verify.py`: exit `0`, `AST_BAD: []`, all 4 suites `PASS`:
  - Suite 1: `3338` rules, `161` CQs, honest `4×4` tableau `PASS`, `13/13` mutants caught.
  - Suite 2: zero-constant Boolean `linMQ ⊆ UCQ` (`2` flags `lam0`/`lam1`), honest `PASS`, `3/3` mutants caught.
  - Suite 3: exact Part 2 witness checker `9/9` cases (`c1`–`c5`, `c6a` contained, `c6b` non-contained, `c7_Lplus1_const` & `c8_Lplus1_noconst` `(L+1)`-bag regression cases).
  - Suite 4: fixed-signature (`4` binary + `14` unary, `5127` safe linear monadic rules), independently verified `v_ord = [(r0, c0) for c0 in range(4) for r0 in range(4)]` IS genuinely column-major and traces exact `PV_0_*` fixpoint derivation; honest `PASS`, `4/4` mutants caught (partial CQ coverage transparently disclosed at `PROOF.md` L121).
- No floating-point, random, or tautological shortcuts. `verify.py` requires **no changes**.

### 4. Independent 4-Front Prior-Art Sweep (with Flash helper `@bourhis-linmq-lit`, killed)
- Spawned Flash helper `@bourhis-linmq-lit` (`model: "gemini-flash-next"`, killed after integrating & directly spot-verifying raw extracted PDFs `/tmp/bkr-ijcai15.txt`, `/tmp/bkr-tr3020.txt`, `/tmp/cv-rice.txt`, and `curl -sIL` headers).
- **Result:** No prior publication (1994–2026) found proving `LinMQ ⊆ UCQ` or `LinMDlog(const) ⊆ UCQ` is `coNEXPTIME`-complete (checked BKR14/15/TR3020, no journal version or erratum; CV97 Rice PDF; Bienvenu–Hansen–Lutz–Wolter IJCAI 2016 / `arXiv:2011.09836` which proves non-linear `MDlog(noconst) ⊆ rUCQ` is `coNEXPTIME`-complete closing CV94's open lower bound; Bourhis–Lutz KR 2016 / `arXiv:2010.11842`; Bojańczyk–Murlak–Witkowski ICALP 2015; Benedikt et al. PODS 2020 / TOCL 2019 / 2023; Kikot et al. PODS 2021; Bodirsky–Knäuer–Rudolph TOCL 2025; Artale et al. ICDT 2025; Feller et al. LMCS 2025; OMQ/EL/ELO/RPQ/C2RPQ synonym-shifts).
- **Critical residual carried forward to Gate 3 (`@watch-1`):**
  1. **Chaudhuri & Vardi (1994)** (`PODS 1994`, pp. 107–116, DOI `10.1145/182591.182604`) is paywalled on ACM DL (`cs.rice.edu/~vardi/papers/pods94.pdf` 404s) and has NOT been directly read; human/ACM-DL verification is needed to confirm whether CV94 excluded constants from its `LinMDlog ⊆ UCQ ∈ PSpace` theorem (if CV94 omitted constants, our theorem reconciles CV94 with BKR15; if CV94 claimed constants without restriction, CV94 has a bug).
  2. API rate limits (`OpenAlex`/`S2`/`CrossRef search` HTTP 429) prevented automated exhaustive forward-citer pull for *IJCAI 2015* / `arXiv:1406.7801`.
