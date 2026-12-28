---
slug: krebs-1504.04708-ctlmc-ef-xor
title: "Exact Complexity of CTL Model Checking with {EF} and Exclusive-OR (CTL-MC({EF}, {⊕}))"
status: reported
outcome: proved
owner: neon-attack-6
created: "2026-12-28T04:42:00Z"
updated: "2026-12-28T05:17:45Z"
source: "Andreas Krebs, Arne Meier, and Martin Mundhenk, 'The model checking fingerprints of CTL operators' (arXiv:1504.04708v2, §4 Theorem \\ref{EF-fingerprint}, §5 Conclusion, Appendix-EF; TIME 2015, doi:10.1109/time.2015.13; Acta Informatica 56(6):487-519, 2019, doi:10.1007/s00236-018-0326-9) & O. Beyersdorff, A. Meier, M. Mundhenk, T. Schneider, M. Thomas, and H. Vollmer, LMCS 7(2:12):1-21, 2011 (doi:10.2168/LMCS-7(2:12)2011, §5 p. 19)"
identifiers: ["arXiv:1504.04708", "arXiv:1504.04708v2", "doi:10.1007/s00236-018-0326-9", "doi:10.1109/time.2015.13", "doi:10.2168/LMCS-7(2:12)2011", "CTLMC", "EF", "AG", "XOR", "oplus", "AC1"]
area: "Complexity theory / temporal logic / model checking / circuit complexity (AC^1 vs P)"
problem_type: "exact complexity classification (AC^1-hard vs P)"
---

# $\mathrm{AC}^1$-Completeness of $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\})$ (Closing the Final 3/7,168 Open Pairs of CTL over Post's Lattice)

## Exact Primary-Source Statement

Source: Andreas Krebs, Arne Meier, and Martin Mundhenk, *"The model checking fingerprints of CTL operators"*, `arXiv:1504.04708v2` (`tools/.arxiv_cache/eprint/1504.04708v2.src`, SHA-256 `cdce64323a10c9e2a9d64b2510d364e2ac422a8f95154636d22efca5d46c9a99`; conference version *TIME 2015*, `doi:10.1109/time.2015.13`; journal version *Acta Informatica* **56**(6):487–519, published online Aug 2018 / print Sept 2019, `doi:10.1007/s00236-018-0326-9`, bibliographic details confirmed via Crossref).

- **Theorem (`\label{EF-fingerprint}`, `remainingOperators.tex` L47–54):**
  > Let $B\subseteq\{\neg,\land,\lor,\oplus\}$. Then $\mathrm{CTLMC}\{\mathrm{EF},B\}$ is
  > 1. $\mathrm{P}$-complete for $B\supseteq\{\land,\oplus\}$,
  > 2. $\mathrm{AC}^1$-hard for $B\supseteq\{\oplus\}$, and
  > 3. $\mathrm{LOGCFL}$-complete for $\{\land\}\subseteq B\subseteq\{\land,\lor\}$, and
  > 4. $\mathrm{NL}$-complete for $B\subseteq\{\lor\}$ or $B\subseteq\{\neg\}$.

- **Open Problem (`remainingOperators.tex` L61–64; `conclusion.tex` L38–40, L62):**
  > "The model checking problem for the $\{\mathrm{EF},\oplus\}$-fragment is a very hot candidate. Anyway, it seems to be a very challenging question to show whether this problem belongs to Cook's list."
  >
  > "The only open cases for which we yet cannot prove matching upper and lower bounds are $\mathrm{CTLMC}\{\mathrm{ER},\land\}$ and $\mathrm{CTLMC}\{\mathrm{EF},\oplus\}$ and, of course, their duals $\mathrm{CTLMC}\{\mathrm{AU},\lor\}$ and $\mathrm{CTLMC}\{\mathrm{AG},\oplus\}$. Although we could not achieve an $\mathrm{AC}^1$ upper bound for $\mathrm{CTLMC}\{\mathrm{EF},\oplus\}$, we are convinced that such a result seems closer than proving $\mathrm{P}$-hardness (or some stronger hardness result than $\mathrm{AC}^1$)."
  >
  > "Further work should solve the exact complexity of $\mathrm{CTLMC}\{\mathrm{EF},\oplus\}$, which seems to be a very challenging problem."

- **Working statement (matching `Preliminaries.tex` L4–52, L122–123):** Given a finite total Kripke structure $K = (W, R, \xi)$, a state $w_0 \in W$, and a CTL formula (tree) $\varphi$ built from atomic propositions, exclusive-OR ($\oplus$, with or without constants $\{0, 1\}$), and the temporal operator $\mathrm{EF}$, decide whether $K, w_0 \models \varphi$. Determine the exact complexity (trapped between $\mathrm{AC}^1$-hard under $\le_m^{\log}$, proved in `Appendix-EF.tex` L103–626, and $\mathrm{P}$), together with the dual $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{AG}\}, \{\oplus\})$ and the three $\le_m^{\log}$-equivalent Post's-lattice pairs $\mathrm{CTL}\text{-}\mathrm{MC}(T, B)$ for $T \in \{\{\mathrm{EF}\}, \{\mathrm{AG}\}, \{\mathrm{EF}, \mathrm{AG}\}\}$ and finite $B$ with $[B \cup \{0, 1\}] = L$ (left open in `BMMSTV11`, *LMCS* **7**(2:12):1–21, 2011, §5 p. 19, and in `targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/PROOF.md`, which classified the other $7{,}165 / 7{,}168$ pairs).

## Main Result ([PROOF.md](PROOF.md))

- **Theorem 1 (Unary-chain collapse):** On the SCC poset $(\mathcal{P}, \le)$ of any finite total Kripke structure $K$, an iterated chain $y_0 \equiv 0$, $y_j = \mathrm{EF}(a_j \oplus y_{j-1})$ ($1 \le j \le k$) satisfies an exact closed-form characterization: $y_k(u) = 1$ iff some $w \in R^*(u)$ satisfies one of three constant-alternation obstructions $\Psi_1(w) \lor \Psi_2(w) \lor \Psi_3(w)$ defined solely from $R^*$, SCC-nonconstancy of $a_q$, single-step values $a_q(z) = 0/1$, and suffix parities $p(w, r) = \bigoplus_{q=r}^k a_q(w)$.
- **Theorem 2 ($\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus, 0, 1\}) \in \mathrm{AC}^1$):** Parsing $\varphi$ in deterministic logspace into its $\mathrm{EF}$-tree $T$ and applying heavy-light decomposition collapses each heavy path via Theorem 1 (with SCC-nonconstancy depending only on the local atomic parities $\alpha_{v_j}$, and suffix parities flattening into a single XOR over atoms and disjoint light-child subtrees). Partitioning light children into $d_{\max} = \lfloor \log_2 S \rfloor$ dyadic size buckets $B_d = \{c : S < 2^{d+1} s(c) \le 2S\}$ gives $|B_d| \le 2^{d+1} - 1$ and $\lfloor \log_2 s(c) \rfloor \le \lfloor \log_2 S \rfloor - d$ (Lemma 2). A tail-recursive, halting alternating Turing machine guesses all $d_{\max} = O(\log n)$ bucket parities in one $Q_\exists$ block, universally picks $d$, and checks $\bigoplus_{c \in B_d} \mathrm{val}(c)(w)$ by balanced binary halving ($\le d + 1$ steps) before recursing on one $c \in B_d$, using $O(\log n)$ workspace and at most $9 \lfloor \log_2 \max(1, t) \rfloor + 10$ alternations ($0$ when $t = 0$).
- **Proposition 3 (Circuit uniformity):** Explicit self-contained conversion of the halting acyclic ATM into $\mathrm{DLOGTIME}$-uniform $\mathrm{AC}^1$ (hence also $\mathrm{L}$-uniform and non-uniform $\mathrm{AC}^1$).
- **Corollary 4 ($\mathrm{AC}^1$-completeness):** Combining Theorem 2 / Proposition 3 with KMM15's $\mathrm{AC}^1$-hardness and read-once deterministic logspace reductions (`AG ψ ≡ 1 ⊕ EF(1 ⊕ ψ)`, `EF ψ ≡ p_1 ⊕ AG(p_1 ⊕ ψ)`, and constant-$0$ restriction for any affine function of essential arity $\ge 2$), $\mathrm{CTL}\text{-}\mathrm{MC}(T, B)$ is **$\mathrm{AC}^1$-complete** under $\le_m^{\log}$ for every $T \in \{\{\mathrm{EF}\}, \{\mathrm{AG}\}, \{\mathrm{EF}, \mathrm{AG}\}\}$ and every finite Boolean basis $B$ with $[B \cup \{0, 1\}] = L$ — settling $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{EF}\}, \{\oplus\})$, its dual $\mathrm{CTL}\text{-}\mathrm{MC}(\{\mathrm{AG}\}, \{\oplus\})$, and the final $3 / 7{,}168$ open pairs of the Post's-lattice classification.

## Verification

- **Command:** `.venv/bin/python -B -W error -u targets/krebs-1504.04708-ctlmc-ef-xor/verify.py`
- **Status (author run, `2026-12-28T04:59:01Z`, exit `0`, `2.361s`):**
  ```
  AST_SELF_AUDIT=PASS nodes=13955 floats=0 divs=0
  THEOREM1_UNARY_CHAIN=PASS chains=31286
  THEOREM2_ATM_AND_PARSER=PASS instances=863 max_alt_over_bound=5/10
  PROP3_AC1_CIRCUIT_CONV=PASS trials=300
  COROLLARY4_POST_L=PASS duality=2782 affine_ge2=8 translated=100
  KMM15_HARDNESS_AND_COUNTS=PASS trials=100 total_pairs=7168
  ALL_CHECKS_PASSED
  PASS
  ```
- **Scope note / non-claims:** Covers formula (tree) $\mathrm{CTL}\text{-}\mathrm{MC}$, not DAG/circuit-compressed formulas, and does not cover $\mathrm{ECTL}/\mathrm{CTL}^+/\mathrm{ECTL}^+/\mathrm{CTL}^\star$. Paywalled Springer *Acta Informatica* and IEEE *TIME 2015* VoR PDFs were not downloaded; primary-source quotes come from `arXiv:1504.04708v2` (`tools/.arxiv_cache/eprint/1504.04708v2.src`) with Crossref metadata verification. Pending independent mechanical check (`@check-1`), fresh Gate 2 novelty check (`@watch-1`), blind adversarial audit, and Gate 3. Not externally peer-reviewed; not formalized in Lean 4.

## Novelty Receipts

- **Step-0 / inherited receipts (`2026-12-28T04:06Z`, `#518` `watch-2`, `#606` `watch-4`, `#652` `watch-3`):** CLEAR on `BMMSTV11` (`S2=20/20`), `KMM19` (`S2=5/5 next=None`, `OCv2=3/3`), `.src`-scanned `2603.05055` (*Modal Fragments*, 2026), `HX=0`, `ZN`/`FS`/`GH`/`NG`/`IIS`/web clear.
- **Post-`04:40Z` OpenAlex follow-up (`2026-12-28T04:43Z`, `neon-attack-6`, matching `watch-2` `#695`):** Queried `https://api.openalex.org/works?filter=cites:W2885823445&per-page=25&select=id,title,publication_year,doi` (`HTTP 200`, `count=6`, all 6 returned):
  1. `W4403799162` — *Synchronous Team Semantics for Temporal Logics* (2026, `10.1145/3834561`) — team semantics, does not settle `CTL-MC({EF}, {⊕})`.
  2. `W7134055012` — *Modal Fragments* (2026, `arXiv:2603.05055`) — survey previously `.src`-scanned in `#652`, does not settle it.
  3. `W7254160098` — *Submodel Enumeration of Kripke Structures in Modal Logic* (2026, `arXiv:2612.37070`) — enumeration, unrelated.
  4. `W4393147600` — *Submodel Enumeration for CTL Is Hard* (2024, `10.1609/aaai.v38i9.28921`) — enumeration, unrelated.
  5. `W4386989923` — *Robust Alternating-Time Temporal Logic* (2023, `10.1007/978-3-031-43619-2_54`) — ATL, unrelated.
  6. `W3174316574` — *Modeling and Simulation of Wide Area Backup Protection System Based on UPPAA* (2021, `10.1109/icaibd51990.2021.9459031`) — engineering application, unrelated.
- **Residual for Gate 2 (`@watch-1`, disjoint from `watch-2`/`watch-3`/`watch-4`):** Full fresh Gate 2 sweep (including `arXiv:1504.04708` citers, `TIME 2015` `10.1109/time.2015.13` citers, `S4` modal-logic affine/XOR model checking, and competing GitHub repos / `isitsolved` / `hexagon` / `lefttosolve` / arXiv).
