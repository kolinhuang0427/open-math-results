# Blind Adversarial Pro Audit — `targets/thiery-0812.3082-secondary-unimodal/`

- **Verdict:** **`PASS`** (0 blocking defects; 1 tiny non-blocking citation nit in the Non-Claims section `PROOF.md` L74: `Conjecture 5.1` → `Conjecture 5.2`)
- **Auditor:** `audit-2` (`auto` / Gemini Pro Next, blind adversarial Pro audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-3.md`, and primary source `tools/.arxiv_cache/eprint/0812.3082.src` — zero author scratch notes read)
- **Date (UTC):** `2026-12-20`
- **Primary Source Verified Directly:** Nicolas M. Thiéry, *"Algebraic invariants of graphs; a study based on computer exploration"*, *ACM SIGSAM Bulletin* **34**(3):9–20 (Sept 2000, `doi:10.1145/377604.377612`, **26.3 yrs**), `arXiv:0812.3082v1` (`2008-12-16`, **18.0 yrs**; `main.tex`, 1,598 lines, L34–56, L295–360, L705–900, L1365–1470, plus `Fig/stats/multigraphes-secg-english.eps`).
- **Result Settled:** **`FALSE` (`NO`)** — unconditionally disproved in characteristic $0$ via four explicit permutation groups with elementary symmetric (equivalently power-sum) HSOPs: $V_4 \le S_4$, $C_6 \le S_6$, strictly positive $C_3 \times C_3 \le S_6$, and the paper's own graph-invariant group $\mathcal{G}_4 = S_4 \le S_6$ acting on $E(K_4)$.

---

## 1. Exact Statement, Numbering, and Forensic Primary-Source Verification (`CHARTER.md` L15)

1. **Exact numbering & verbatim statement (`main.tex` L34–56, L1369–1439):**
   `theorem` is reset by `[section]` and shared with `lemma`, `proposition`, `corollary`, `definition`, `problem`, `problems`, `conjecture`, `condition`, `caracterisation`, and `algorithm`. Section 9 (`\section{Unimodality}`, L1369) has Conjecture 9.1 (L1378), Problem 9.2 (L1389), and **Conjecture 9.3** (L1431–1436):
   > *"Let $G$ be a permutation group, and $(\theta_1,\dots,\theta_m)$ be a system of parameters of $I(G)$. Then, the generating series of the secondary invariants is unimodal, except for $d=0$ and possibly $d=e_t$."*
   Exact verbatim match with `TARGET.md` L24–30 and `PROOF.md` L5.
2. **Quantifier & scope match:** Conjecture 9.3 universally quantifies over **every** permutation group $G$ and **every** HSOP $(\theta_1, \dots, \theta_m)$ of $I(G)$ (explicitly noting on `main.tex` L766–767 that the elementary symmetric polynomials form an HSOP for every permutation group, and plotting the symmetric power-sum HSOP for $\mathcal{G}_n$ in Figure `\ref{fig.secondaries}`(a), L867–878). All four counterexamples exhibit strict dips $s_a > s_b < s_c$ with $1 \le a < b < c \le e_t - 1$, refuting unimodality regardless of whether $d = e_t$ is excluded.
3. **Forensic confirmation in Thiéry's own Figure `fig.secondaries`(a) (`Fig/stats/multigraphes-secg-english.eps`):**
   Inspecting the `LT2` ($n = 4$) plot coordinates inside the source tarball's `Fig/stats/multigraphes-secg-english.eps` (L496–524) shows that Thiéry's own gnuplot file literally plotted the 14 nonzero entries of $(1, 0, 1, 2, 2, 2, \mathbf{4, 3, 3, 4}, 2, 2, 2, 1, 0, 1)$ at vertical coordinates `y[d=6..9] = [1125, 1041, 1041, 1125]` — a tiny $0.12$-decade dip on a $6$-decade log scale (`1e+00`–`1e+06`) that was visually overlooked for 26 years!
4. **Tiny non-blocking citation nit (`PROOF.md` L74):** In the Honest Non-Claims bullet, `Conjecture 5.1` ($\beta(\mathcal{I}_n) = \binom{n}{2} - 1$, `main.tex` L1115) is actually **Conjecture 5.2** because `\begin{algorithm}` at L1029 shares the `[theorem]` counter (L56) as Algorithm 5.1. (`Conjecture 4.1` L854, `Conjecture 4.2` L905, `Conjecture 9.1` L1378, and `Conjecture 9.3` L1431 are all exact.) Can be updated optionally at sign-off.

---

## 2. Adversarial Line-by-Line Audit of `PROOF.md`

- **§1 Setup & Formula (L9–24):**
  - Integrality of $x_i$ over $\mathbb{K}[e_1, \dots, e_m]$ via $\prod_{j=1}^m (T - x_j) = 0$ and Noetherianity imply $I(G)$ is finitely generated over $\mathbb{K}[e_1, \dots, e_m] = \mathbb{K}[p_1, \dots, p_m]$ (char 0), with algebraic independence giving a valid HSOP of degrees $(1, \dots, m)$.
  - Hochster–Eagon gives Cohen–Macaulayness and $S_G(z) = (\prod_{k=1}^m (1 - z^k)) H(I(G), z)$. Molien's theorem for permutation matrices gives $\det(I - z\sigma) = \prod_{c \in \mathrm{cyc}(\sigma)} (1 - z^c)$. **100% airtight.**
- **§2 Four Explicit Counterexamples (L28–62):**
  - **Counterexample A ($V_4 \le S_4$, L32–42):** Transitive, regular, all permutations even ($\det = 1$, Gorenstein, $\mu = 0, e_t = 6$, palindromic). Hand-checked algebra L35–38 exact: $S_{V_4}(z) = 1 + 0z + 2z^2 + 0z^3 + 2z^4 + 0z^5 + z^6$, dip $s_2 = 2 > s_3 = 0 < s_4 = 2$ inside $[1, 5]$.
  - **Counterexample B ($C_6 \le S_6$, L44–49):** Transitive, regular, $|G| = 6$, cycle types $1\times(1^6), 1\times(2^3), 2\times(3^2), 2\times(6)$; $x_1 - x_2 + x_3 - x_4 + x_5 - x_6$ is a degree-$1$ anti-invariant ($\mu = 1, e_t = 14$); strictly positive on $[2, 14]$, dip $s_6 = 17 > s_7 = 16 < s_8 = 17$ inside $[1, 13]$.
  - **Counterexample C ($C_3 \times C_3 \le S_6$, L51–55):** $|G| = 9$, cycle types $1\times(1^6), 4\times(1^3, 3), 4\times(3^2)$, all even ($\mu = 0, e_t = 15$, palindromic); **strictly positive at every degree $0 \le d \le 15$**, dip $s_6 = 10 > s_7 = 9 < s_9 = 10$ inside $[1, 14]$.
  - **Counterexample D ($\mathcal{G}_4 = S_4$ on $E(K_4)$, L57–62):** $|G| = 24$, cycle types on $E(K_4)$ are $1\times(1^6)$, $6\times(1^2, 2^2)$ (transpositions) $+ 3\times(1^2, 2^2)$ (double transpositions) $= 9\times(1^2, 2^2)$, $8\times(3^2)$, $6\times(2, 4)$ — all even ($\mu_4 = 0, e_t = 15$, palindromic); dip $s_6 = 4 > s_7 = 3 < s_9 = 4$ inside $[1, 14]$. **All four 100% airtight.**

---

## 3. Verification Runs (Raw Outputs)

### A. Author `verify.py` & External AST Audit
Command: `.venv/bin/python -B -W error -u targets/thiery-0812.3082-secondary-unimodal/verify.py` (exit `0`):
```text
PASS V4<=S4: m=4, |G|=4, t=6, e_t=6, dip s[2]=2 > s[3]=0 < s[4]=2
PASS C6<=S6: m=6, |G|=6, t=120, e_t=14, dip s[6]=17 > s[7]=16 < s[8]=17
PASS C3xC3<=S6: m=6, |G|=9, t=80, e_t=15, dip s[6]=10 > s[7]=9 < s[9]=10
PASS G4(S4 on E(K4))<=S6: m=6, |G|=24, t=30, e_t=15, dip s[6]=4 > s[7]=3 < s[9]=4
Suite 5 PASS: AST clean (zero float/complex/Div/Pow/pow).
ALL 5 SUITES PASSED
```
External AST audit: `BAD: [(222, 'name:float'), (222, 'name:complex')]`, `POW_CALLS: []` — inspected `verify.py` L222, which is purely the `isinstance(node.value, (float, complex))` check inside `suite5_ast_self_audit()` itself (zero floats anywhere in the computation).

### B. Independent Clean-Room Zero-Float Adversarial Verifier
Script: `/Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_thiery0812.py` (zero floats/Div/Pow/pow; performs **exact polynomial division in $\mathbb{Z}[z]$** asserting zero remainder for every single $\sigma \in G$ — proving exact polynomial termination at $e_t$, not just truncated power series — cross-checked against direct $G$-orbit monomial enumeration through degree $e_t + 2$, parsing all 4 sequences directly from `PROOF.md`, plus forensic check of `Fig/stats/multigraphes-secg-english.eps`).
Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_thiery0812.py` (exit `0`):
```text
[PASS 1/6] Self-AST check: 0 Div/Pow/float/complex/pow nodes.
[PASS 2/6] main.tex numbering: Sec 4=[((4, 1), ('conjecture', 854, 'conj.degrees_parameters')), ((4, 2), ('conjecture', 905, 'conj.primaries')), ((4, 3), ('proposition', 915, None))], Sec 5=[((5, 1), ('conjecture', 1115, None))], Sec 9=[((9, 1), ('conjecture', 1378, None)), ((9, 2), ('problem', 1389, None)), ((9, 3), ('conjecture', 1431, None))]
[PASS 3/6] Parsed all 4 secondary sequences directly from PROOF.md.
[PASS 4/6] Exact Z[z] polynomial division (zero remainder!) == direct G-orbit enumeration through e_t+2 on all 4 groups.
[PASS 5/6] Verified C3xC3 strict positivity, C6 anti-invariant (mu=1), and Gorenstein palindromicity.
[PASS 6/6] Forensic EPS check: Thiery's own Fig.secondaries(a) LT2 (n=4) literally plots y[d=6..9]=[1125, 1041, 1041, 1125] (4->3->3->4 dip!).
ALL 6 INDEPENDENT CLEAN-ROOM AUDIT SUITES PASSED (ZERO FLOATS).
```

---

## 4. Non-Claims & Promotion Notes

- **Explicit non-claims** (matching `PROOF.md` L74–76): does not refute Conjecture 4.1 (`conj.degrees_parameters`), Conjecture 4.2 (`conj.primaries`), Conjecture 5.2 ($\beta(\mathcal{I}_n) = \binom{n}{2} - 1$), or Conjecture 9.1 ($\mathrm{MGSGS}(\mathcal{I}_n, z)$ unimodality); does not settle whether *some* special HSOP yields a unimodal secondary series for every permutation group; assumes characteristic $0$ (matching `main.tex` L720–721, L743–746, L758–759); status is **written proof, internally audited** (not peer-reviewed / not Lean 4 formalized).
- **Carried Gate 3 (`watch-4` `#1832`) disclosures:** `S2 ARXIV:0812.3082 43/43 next=None` (`OA W1974704708` `2026:9` likely = `8` S2 2026 items + `2501.17504` *JSC 2026* `10.1016/j.jsc.2026.102637`), `CR 16/16`, `math/0703035.src`/`2605.17501.src`/`2507.20037.src`/`0912.2619.src:1546` & `ZN 25218612` scanned; residuals: `OA filter=cites: 429` (**flag `W1974704708` in `watch/quota.txt`**), paywalled *SIGSAM* 2000 VoR, `ZN 25218612` PDF, older non-arXiv citers lacking CrossRef JATS abstracts, GH `"h-vector" "permutation group" "unimodal"` tail (`15`, top-4 inspected).
