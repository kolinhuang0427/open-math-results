# Literature & Prior-Art Audit (`audit2-kintali-lit`) — `kintali-1011.3840-positive-balanced-nl`

- **Target:** `targets/kintali-1011.3840-positive-balanced-nl/` (`arXiv:1011.3840v1` / ECCC `TR10-158`, Shiva Kintali 2010, §8 Open Problems Bullet 6, p. 20: *"Is `1SLogCFL = 1LogCFL` ? i.e., is `POSITIVE BALANCED ST-CONNECTIVITY` `NL`-complete ?"*)
- **Verdict:** **CLEAR — NO PRIOR RESOLUTION FOUND (1975–2026).** None of the three main contributions in `PROOF.md` (`1SLogCFL = L` & `1SLogCFL = 1LogCFL <=> L = NL`; `1SGSLogCFL_walk = L`; `NL`-completeness of literal `<= n` `(Positive) Balanced ST-Connectivity` exposing the `<= n` vs. `Theta(n^2)` flaw in Theorems 4.6–4.7) appear in prior or citing literature.

---

## 1. Kintali & Shapira (`arXiv:1204.0816v1`, April 2012)

- **Source:** Shiva Kintali and Asaf Shapira, *"A Note on the Balanced ST-Connectivity"*, `arXiv:1204.0816v1` (`cs.CC`, `cs.DS`, submitted 2012-04-03), read in full from `tools/.arxiv_cache/eprint/1204.0816v1/balanced.tex` (208 lines). URL: `https://arxiv.org/abs/1204.0816v1`.
- **Exact Problem Box (`balanced.tex` L131–133):**
  > `BALANCED ST-CONNECTIVITY : Given a directed graph \mathcal{G}(V,E) and two distinguished nodes s and t, decide if there is balanced path between s and t.`
  *(Note: Unlike `1011.3840v1` §4.4, `1204.0816v1` silently omits `(of length at most n)` from the box definition.)*
- **Exact Theorem (`balanced.tex` L178–180):**
  > `Theorem 2.2 (thm:balanced-n2): Let G(V,E) be a directed graph with two distinguished vertices s,t \in V and let P be a balanced path from s to t. Then there exists a balanced path Q from s to t such that the length of Q is O(n^3).`
  *(Via Lemma 2.1 `lem:coeffbound` on cycle-length integer combinations $m_1 c_1 + \dots + m_r c_r = k$ giving $\sum |m'_i| \le O(nr)$; note L189 in the proof contains a typo writing `O(nr) = O(n^2)` while omitting the cycle-length factor $c_i \le n$.)*
- **Audit Answers (a)–(b):**
  - **(a) Does `1204.0816v1` prove `BALANCED ST-CONNECTIVITY` or `POSITIVE BALANCED ST-CONNECTIVITY` is in $\mathbf{L}$?** **No.** It proves *only* the $O(n^3)$ walk-length bound for unbounded `BALANCED ST-CONNECTIVITY`, and proves no space complexity upper bound at all.
  - **(b) Does `1204.0816v1` mention `1SLogCFL`, `1SGSLogCFL`, `L`, `NL`, Reingold, `POSITIVE BALANCED ST-CONNECTIVITY`, or the `(of length at most n)` discrepancy?** **No.** None of those terms, classes, or theorems appear anywhere in `balanced.tex`.

---

## 2. Kintali's PhD Dissertation (Georgia Tech, Dec 2011)

- **Source:** Shiva Prasad Kintali, *"Realizable Paths and the NL vs L Problem"*, PhD Thesis, Georgia Institute of Technology, December 2011. URL: `https://repository.gatech.edu/handle/1853/42770` (full text inspected via `Kintali_Shiva_201112_phd.pdf.txt`, 1,676 lines).
- **What is new relative to `1011.3840v1`:**
  - `Theorem 4.3.1` (L625–632): Defines `1DSTREAL` / `1DSTREAL(poly)` (deterministic $k=1$, outdegree $\le 1$) and proves `1DSTREAL` and `1DSTREAL(poly)` are equivalent and $\mathbf{L} = \mathbf{1LogDCFL}$. (Deterministic only — does *not* address symmetric `1SLogCFL` or `1SGSLogCFL`.)
  - `Theorem 5.0.6` / `Theorem 6.1.2` (L694–696, L750–792): Incorporates the $O(n^3)$ balanced-path upper bound (citing `[37]` *"On the Lengths of Realizable Paths"*, under preparation with Shapira) and deduces `Corollary 5.0.7` (L698–699): `1SGUSTREAL and 1SGUSTREAL(poly) are 1SGSLogCFL-complete`.
- **What remains unresolved in the thesis:**
  - Ch. V (L658–691) **still** writes `(of length at most n)` inside both `Balanced ST-Connectivity` and `Positive Balanced ST-Connectivity`, and still claims `Theorem 5.0.3` (`1SGSLogCFL`-complete), `Theorem 5.0.4` (`1SLogCFL`-complete), and `Corollary 9.0.2` (`Balanced ST-Connectivity \in DSPACE(log n log log n)`).
  - Ch. X (`New Research Directions`, L1342–1362) explicitly leaves open:
    - Bullet 1 (L1346): *"Is `SGSLogCFL \in L` ?"*
    - Bullet 5 (L1357–1358): *"In Chapter 6 we proved that `1SGUSTREAL = 1SGUSTREAL(poly)`. Is `1USTREAL = 1USTREAL(poly)` ? Is `1STREAL = 1STREAL(poly)` ?"* (Note: `Theorem 1` / Lemma 1 in `PROOF.md` also settles `1USTREAL = 1USTREAL(poly)` via $H^* \le n^2$!)
    - Bullet 6 (L1361–1362): *"Allender and Lange [6] proved that `SLogCFL = LogCFL`. Is `1SLogCFL = 1LogCFL` ? i.e., is Positive Balanced ST-Connectivity NL-complete ?"*

---

## 3. Allender & Lange (CCC 2010 / ToC 2014)

- **Sources:** Eric Allender and Klaus-Jörn Lange, *"Symmetry Coincides with Nondeterminism for Time-Bounded Auxiliary Pushdown Automata"*, Proc. 25th IEEE CCC (2010), pp. 172–180 (`DOI:10.1109/CCC.2010.24`), and full journal version in *Theory of Computing*, Vol. 10 (8), pp. 199–215, 2014 (`DOI:10.4086/toc.2014.v010a008`, PDF `https://theoryofcomputing.org/articles/v010a008/v010a008.pdf`, read in full across all 17 pages).
- **Exact Main Result:**
  - `Theorem 3.1` (p. 204): $\mathrm{NAuxPDA\text{-}TIME}(n^{O(1)}) = \mathrm{SymAuxPDA\text{-}TIME}(n^{O(1)})$ (i.e., $\mathbf{SLogCFL} = \mathbf{LogCFL} = \mathbf{SAC}^1$).
  - `Corollary 3.3` (p. 208): Stack height $O(\log^2 n)$; `Corollary 3.5` (p. 209): $\mathrm{NSpaceTime}(S, T) \subseteq \mathrm{SymSpaceTime}(S \log T, T^{O(1)})$ (noting on p. 209 that simulating $\mathbf{NL}$ in symmetric $O(\log n)$ space would imply $\mathbf{NL} = \mathbf{L}$ by Reingold's theorem).
- **Treatment of Kintali & $k=1$ Stack Symbol:**
  - Cites Kintali `[17]` (ECCC `17:158`, 2010; arXiv; OATD thesis) on p. 201 and p. 203 (*"We remark that symmetric AuxPDAs were also defined independently by Kintali, in connection with a study of various graph reachability problems [17]."*).
  - **Does NOT** mention $k = 1$ stack symbol, symmetric 1-counter AuxPDAs, `1SLogCFL`, `1SGSLogCFL`, `1LogCFL`, `BALANCED ST-CONNECTIVITY`, or `POSITIVE BALANCED ST-CONNECTIVITY`.
  - Footnote 1 (p. 199) explicitly notes regarding $\mathbf{SL} = \mathbf{L}$:
    > *"Observe that this holds true for the pure reachability problem only. The shortest path problem for undirected graphs is complete for nondeterministic logspace (NL)! (See, e. g., [31].)"* (where `[31]` is Tantau 2007).
  - Section 4 (`Remarks on reversibility`, pp. 210–211) studies `RevAuxPDA-TIME(n^{O(1)})` (between `ReachFewL = RUL` and `Log(DCFL)`) and leaves its exact power open.

---

## 4. Citing Papers & Corpus Searches (2010–2026)

1. **Semantic Scholar citations of Kintali 2010 (`arXiv:1011.3840`, `CorpusId:9000920`, `citationCount: 4`):**
   - Kintali & Shapira (`arXiv:1204.0816v1`, 2012) — $O(n^3)$ balanced walk bound only (see §1).
   - Allender & Lange (`CCC 2010` / `ToC 2014`, `10.4086/toc.2014.v010a008`) — $\mathbf{SLogCFL} = \mathbf{LogCFL}$ only (see §3).
   - Stefan Mengel, *"Arithmetic Branching Programs with Memory"*, MFCS 2013 (`arXiv:1303.1969`, `DOI:10.1007/978-3-642-40313-2_59`) — inspected `tools/.arxiv_cache/eprint/1303.1969/realizable.tex`: cites `Kintali10` only for general motivation of Boolean graph realizability and $\mathbf{LogCFL}$; no $k=1$ or symmetric results.
   - R. Surowka & K. Regan (2013), *"Languages in AC^1 defined by iterating finite transducers"* (`CorpusId:7317081`) — concerns $\mathbf{AC}^1$ / iterated finite transducers, not `1SLogCFL` or balanced connectivity.
2. **Semantic Scholar citations of Allender & Lange 2014 (`CorpusId:2369112`, `citationCount: 3`):**
   - Kintali (2010, `TR10-158` / `arXiv:1011.3840`).
   - E. Allender, A. Gál, I. Mertz, *"Dual VP Classes"*, *Computational Complexity* (2017, `DOI:10.1007/s00037-016-0146-7`) — algebraic VP duality / $\mathbf{ACC}^1$, $\mathbf{TC}^1$; not `1SLogCFL`.
   - K. Cheng, S.-T. Huang, R.-Y. Wu, *"High Precision Multiplicative-Error Approximation of #SAC^1 Functions in Logspace Uniform AC^1"* (`arXiv:2610.25623`, 2026) — inspected TeX in `tools/.arxiv_cache/eprint/2610.25623/`: cites `AllenderLange2014` only in passing regarding Venkateswaran's $\mathbf{BPLogCFL} \subseteq \mathbf{SC}^2$ claim.
3. **Full arXiv API query (`1991–2026`):**
   - `all:"1SLogCFL" OR all:"Balanced ST-Connectivity"` returns **2** results total: `1011.3840v1` and `1204.0816v1`.
   - `all:"1SGSLogCFL" OR all:"1LogCFL" OR all:"SGSLogCFL" OR all:"SymAuxPDA"` returns **1** result total: `1011.3840v1`.
   - `ti:"undirected" AND ti:"one-counter"` returns **0** results.
4. **Local novelty/watch indices (`tools/isitsolved_watch.py`):**
   - `1011.3840`, `1204.0816`, `1SLogCFL`: `counts={}`. (`Balanced ST-Connectivity` had only a spurious single-word match on `"Balanced"` in a bent-functions report `6d1862aef207`.)

---

## 5. Classic & Modern Literature on 1-Counter Automata & Undirected Reachability (1975–2026)

- **Deléage & Pierre (1986)** (*The rational index of the restricted Dyck language $D_1'^*$*): proved $2n^2 + 4n$ bound on shortest accepted word in $D_1'^*$ (directed/general, not symmetric; cited in `arXiv:1510.05460v5` L165).
- **Àlvarez & Greenlaw (2000)** (*"A Compendium of Problems Complete for Symmetric Logarithmic Space"*, *Comput. Complex.* 9(2):123–145, ECCC `TR96-039`): catalogs $\mathbf{SL}$-complete undirected connectivity variants; contains no 1-counter AuxPDA or balanced-walk problems.
- **Lange, McKenzie & Tapp (2000)** (*"Reversible space equals deterministic space"*, *J. Comput. Syst. Sci.* 60(2):354–367, `DOI:10.1006/jcss.1999.1672`): proves $\mathbf{RevSPACE}(S) = \mathbf{DSPACE}(S)$ for space-bounded TMs without a pushdown/counter; does not address symmetric/reversible 1-counter AuxPDAs.
- **Tantau (2007)** (*"Logspace optimization problems and their approximability properties"*, *Theory Comput. Syst.* 41(2):327–350, `DOI:10.1007/s00224-007-2011-1`; FCT 2005 / ECCC `TR05-093`) & **Jakoby–Tantau (2007)** / **Elberfeld–Jakoby–Tantau (2010)**: establishes that shortest-path / bounded-distance (`dist_H(s, t) <= d`) in undirected graphs is $\mathbf{NL}$-complete (in sharp contrast to Reingold 2008 $\mathbf{USTCON} \in \mathbf{L}$, explicitly noted in Allender–Lange 2014 Footnote 1). `PROOF.md` Theorem 3(b) builds *on top* of this standard undirected bounded-distance $\mathbf{NL}$-completeness via a new $B$-chain + $T_3$-triangle logspace reduction to prove literal `(length <= n)` `POSITIVE BALANCED ST-CONNECTIVITY` and `BALANCED ST-CONNECTIVITY` are $\mathbf{NL}$-complete.
- **Haase, Kreutzer, Ouaknine & Worrell (CONCUR 2009)** (*"Reachability in Succinct and Parametric One-Counter Automata"*): proves binary-encoded (succinct) one-counter reachability is $\mathbf{NP}$-complete, whereas unary one-counter reachability is $\mathbf{NL}$-complete (directed systems, not symmetric/undirected).
- **Etessami, Wojtczak & Yannakakis (2010)** & **Chistikov, Czerwiński, Hofman, Pilipczuk & Wehar (FoSSaCS 2016 / *LMCS* 2019, `arXiv:1510.05460v5`, `DOI:10.23638/LMCS-15(1:19)2019`)**: *"Shortest paths in one-counter systems"* (inspected `tools/.arxiv_cache/eprint/1510.05460/lmcs-master.tex` and `.bbl`). Proves an $O(n^2)$ shortest-path bound for *directed* one-counter automata with zero tests (and cites Etessami et al. 2010 for the $n^2$ peak counter-value bound in $(q, 1) \leadsto (q', 0)$ without zero tests). Does **not** cite Kintali (2010) or Kintali–Shapira (2012), does **not** consider symmetric/undirected one-counter systems, and does **not** apply Reingold's theorem or deduce $\mathbf{1SLogCFL} = \mathbf{L}$ (for directed one-counter systems, reachability on $V \times [0, n^2]$ remains $\mathbf{NL}$-complete).
- **Bounded-length balanced / zero-sum path $\mathbf{NL}$-completeness:** No prior result in 1975–2026 proves $\mathbf{NL}$-completeness of literal `(length <= n)` `(Positive) Balanced ST-Connectivity` or resolves the `<= n` vs. `Theta(n^2)` contradiction in Kintali's Theorems 4.6–4.7.
