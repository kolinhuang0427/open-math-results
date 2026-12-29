# Blind Audit Report — `chen-0909.3696-ecds-rank-pred`

- **Auditor:** `audit-2` (independent blind Pro audit, R1 + R2)
- **Verdict:** **PASS (R2)** *(upgraded from R1 FAIL after all 5 blocking defects `B1–B5` and 4 minor nits `N1–N4` were cleanly closed)*
- **Verification Label:** `written proof, internally audited`
- **Blindness:** R1 was conducted strictly blind (no files under `notes/` read prior to forming R1 judgment); R2 verified the surgical delta on `TARGET.md`, `PROOF.md`, and `verify.py` directly.
- **Files Audited (R2 Final SHA-256):**
  - `TARGET.md`: `5319b7920d2b547ae0801d523116e0c4aacd9c7996724d7b005daa55c1857cda`
  - `PROOF.md`: `f0b991ecd67c94d983d514bbbed29a3d835b490dfbd0a6da13a509fa1a10420a`
  - `verify.py`: `b2754c18ec51db4e43da777ca14cbb8bd4b84666e2fe8a86b842a3c42e2276fc`
- **Primary Source Checked Directly:** V. Chen, E. Grigorescu, and R. de Wolf, *"Efficient and Error-Correcting Data Structures for Membership and Polynomial Evaluation"*, `arXiv:0909.3696v2 [cs.DS]` (2010-01-27, 18 pp.):
  - `0909.3696v2.pdf` SHA-256: `976f3b9bff11964c0b9e3cfa97103cbb9c5a24724cd919ad3b11c81971923edf`
  - `0909.3696v2.eprint` (`datastructure.tex`) SHA-256: `554b2322a9c5bbaae37622df7599d5200cfe6f329d6b0f7684588e5dcfbac29c`

---

## 1. R2 Delta Closure Summary

All five R1 blocking defects (`B1–B5`) and all four minor nits (`N1–N4`) have been verified closed on the R2 files (`PROOF.md` `f0b991ec`, `TARGET.md` `5319b792`, `verify.py` `b2754c18`):

| ID | R1 Issue | R2 Closure Verification | Status |
|---|---|---|---|
| **B1** | `TARGET.md` & `PROOF.md` cited Section 5 instead of **Section 4** of `0909.3696v2` | Corrected to `Section 4 ("Conclusion and future work")` in `TARGET.md:5,19` and `PROOF.md:3`; matches `datastructure.tex:1066` & `0909.3696v2.pdf` pp. 13–14 verbatim. | **CLOSED** |
| **B2** | $n < n_0(\varepsilon)$ branch stored the $n$-entry answer table, making $N$ depend on $\varepsilon$ (contradicting $N = O_{\lambda, \eta}((s\log(n+1))^{1+\eta})$) | `PROOF.md:85` now encodes the zero-padded sorted set $S$ ($M = s\lceil\log(n+1)\rceil$ bits) via Fact `fact:good code` ($\delta_0 = 1/4$, $N = \lceil (M+1)/R_0 \rceil = O(s\log(n+1))$ with an absolute constant independent of $\varepsilon, \lambda, \eta$), reading & uniquely decoding the full codeword in $t = N = O_\varepsilon(1)$ probes with zero error ($\lambda = 0$) for $\delta \le \tau \le 1/16 < 1/8$. Verified exact for $1 \le s \le n$ and $s' < s$. | **CLOSED** |
| **B3** | $s > \frac{\lambda}{8}n$ branch falsely claimed error $\le (n+1)^{-4}$ on every $i \in [n]$ under corruption and omitted Conditions 3–4 | `PROOF.md:86–90` now verifies all 4 conditions explicitly: Cond. 1 ($t = t_R \ell' = O_\eta(\log(n+1))$), Cond. 2 via Cell-Decoding Part (1) ($\le (n+1)^{-4} \le \varepsilon$), Cond. 3 via Markov ($\le \frac{\lambda}{2048}n\ell'$ RLDC-bad bits $\implies \le \frac{\lambda}{64}n < \lambda n$ bad cells, good cells fail w.p. $\le 2(n+1)^{-4} \le \varepsilon$ by Part (2)), and Cond. 4 ($G_R = [L] \implies G = [n]$). | **CLOSED** |
| **B4** | Cell-Decoding Lemma Part (2) added Part (1)'s *statement* instead of $\Pr[n_{\mathrm{err}} \ge \ell'/16]$, missing Step-3 $\perp$ | `PROOF.md:122–128` now states and proves $\Pr[n_{\mathrm{err}} \ge \ell'/16] \le (n+1)^{-4}$ explicitly in Part (1), and in Part (2) combines $n_\perp \le \ell'/16$ and $n_{\mathrm{err}} < \ell'/16$ to deduce $\Delta(\tilde{y}, E_0(y_m)) \le n_\perp + n_{\mathrm{err}} < \ell'/8$ (unique decoding to $y_m$), yielding $\Pr[\mathrm{DecodeCell}(w,m) \ne y_m] \le \Pr[n_\perp > \ell'/16] + \Pr[n_{\mathrm{err}} \ge \ell'/16] \le 2(n+1)^{-4}$. | **CLOSED** |
| **B5** | Decoder capped traversal at unknown actual height $h$, lacked syntactic checks on $D$/`ptr`/$r_u > r_{u+1}$/$k = s'$, and omitted conditioning step for adaptive union bound | `PROOF.md:130–160` defines decoder-known $h_{\max}(s) := \max(1, 1 + \lfloor \log_{t_B}((s+1)/2) \rfloor) \le b$ and $P_{\max}(s) := \lfloor 20s/(3B+5) \rfloor$, checks all syntactic invariants ($r_u > r_{u+1}$, $s' \in [1, s]$, $k \in [1, B]$, $r \in [0, k-1]$, single-node $k = s'$, $1 \le d_1 < \dots < d_r \le b$, $\mathrm{ptr}[c] \le P_{\max}(s)$, depth $\le h_{\max}(s)$) before dereferencing, and proves Conditions 2 & 4 rigorously via independent coin tapes $\omega_1, \dots, \omega_{T_{\max}}$ conditioned on $(\omega_1, \dots, \omega_{t-1})$. | **CLOSED** |
| **N1–N4** | Fact 10 rounding ($\ell_0 = \lceil(b+1)/R_0\rceil$), Step 2/4 cell counts, Non-Claim 4 consistency, `verify.py` coverage | All 4 resolved: `PROOF.md:107,151,180`, `TARGET.md:62`, and `verify.py` (added `7b+3 <= 2^{b-1}`, even & odd $B \in \{4,5,6,7\}$, `s'=0`, `h_max`, `P_max`, large-$s$ Markov, small-$n$ check). | **CLOSED** |

---

## 2. Primary-Source Fidelity (`arXiv:0909.3696v2`)

Verified directly against `0909.3696v2.pdf` (pp. 1–18) and `datastructure.tex` (1230 lines):
- **Verbatim open problem (Section 4, printed pp. 13–14, `datastructure.tex` L1076–1090):** Exact word-for-word match.
- **Model & black boxes:** Definition 1 (p. 3, plus Remark on p. 4 explicitly permitting adaptive decoders in Condition 1), Theorem 3 (`thm:bghsv`, p. 6), Fact 10 (`fact:good code`, p. 16), and Theorem 2 (`thm:poly eval`, p. 5) all match verbatim.
- **Paywalled VoR note:** The merged journal version (*SIAM J. Comput.* 42(1):84–111, 2013, `doi:10.1137/110834949`) is paywalled and was not read directly (disclosed in `TARGET.md` Non-Claims).

---

## 3. Mathematical Audit Summary (All Components Verified Sound)

- **Building Block 1 (Lemma 1 — Trie-Projection Static B-Tree, L27–79):** Local Node Routing Lemma (branching set $|D| \le k - 1$, Claims A–C, edge cases $k = 1, p = 0$), bit-packing ($(B-1)\lceil \log_2(b+1)\rceil \le 2b$, $B(B-1) < b$, $k, r \le B < 2^{\lfloor b/2 \rfloor}$), B-tree construction for both even and odd $B \ge 4$, space $< 20s' \le 20s$ words, height $h \le h_{\max}(s) \le b$, `(last_rank, last_key)` descent invariant, and $\le 7$ words per level — **100% sound**.
- **Building Block 2 (Theorem 1 — All Four Parameter Regimes, L81–171):**
  - $s = 0$: trivial $0$ output ($N = 0, t = 0$ or dummy $t = 1$).
  - $1 \le s \le n$, $n < n_0(\varepsilon)$: ECC-encoded padded sorted $S$, $N = O(s\log(n+1))$ independent of $\varepsilon, \lambda, \eta$, $t = O_\varepsilon(1)$, $\lambda = 0$, zero error for $\delta \le \tau \le 1/16$.
  - $n \ge n_0(\varepsilon)$, $s > \frac{\lambda}{8}n$: $n$-cell table in $E_0$ wrapped in single BGHSV RLDC; all four conditions verified via Cell-Decoding Lemma and Markov ($\le \frac{\lambda}{64}n$ bad cells).
  - $n \ge n_0(\varepsilon)$, $1 \le s \le \frac{\lambda}{8}n$: Grid $K = \lceil 4s/\lambda \rceil \in [5, n-1]$ + $20s$-word B-tree block ($L \le 8K\ell' = O_\lambda(s\log(n+1))$), Hoeffding tails $\exp(-\frac{90000}{2048}b), \exp(-\frac{310000}{65536}b) < e^{-4b} < (n+1)^{-4}$, adaptive conditioning union bound for Conditions 2 & 4 ($\frac{7b+3}{(n+1)^4} \le \frac{1}{(n+1)^3} \le \varepsilon$), and Condition 3 Markov bound ($\frac{25\lambda}{32}n < \lambda n$ excluded queries, remaining $\ge (1-\lambda)n$ good constant intervals fail w.p. $\le 4(n+1)^{-4} \le \varepsilon$).
  - **0 blocking defects remaining.**

---

## 4. Computational Verification

Command:
```bash
.venv/bin/python -B -W error -u targets/chen-0909.3696-ecds-rank-pred/verify.py
```
- **Exit code:** `0`
- **Raw stdout:**
  ```text
  PASS (sizing_hoeffding_grid=OK; btree_sets=29,queries=6227,max_words=28; e2e_grid(good_rank=3604/4096,good_pred=3604/4096))
  ```
- **Code & clean-room audit:** Pure exact integer and `Fraction` arithmetic (zero floats), testing `b = 16..10000`, `7b+3 <= 2^{b-1}`, Hoeffding rational exponents, main/large-$s$/small-$n$ parameter regimes, B-trees across both even and odd $B \in \{4, 5, 6, 7\}$ including `s' = 0`, `h_max`, `P_max`, and end-to-end adversarial grid placement (`3604/4096 >= 3/4`). Independently confirmed in R1 clean-room Python checks.

---

## 5. L15 Scope Summary & Gate 3 Advisory

- **L15 Scope Assessment (transparently framed in `PROOF.md` & `TARGET.md` Non-Claims):**
  - **Predecessor (`pred_{n,s}`) for small $s$ ($s = O(\log n)$, indeed all $s = (\log n)^{O(1)}$):** **Full resolution** of Section 4's *"near-optimal error-correcting data structures ... for related problems such as predecessor"* — achieves length $O_{\lambda, \eta}((s\log n)^{1+\eta})$ (matching `0909.3696v2` Theorem 2's own near-linear space benchmark) and **information-theoretically optimal** $O_{\varepsilon, \eta}(\log n)$ bit-probes (matching the $\lceil \log(n+1) \rceil$-bit output lower bound).
  - **Rank (`rank_{n,s}`) for small $s$ ($s = O(\log n)$):** Achieves $O_{\lambda, \eta}((s\log n)^{1+\eta})$ length and $O_{\varepsilon, \eta}(\log n)$ bit-probes, improving `0909.3696v2`'s trivial $O(\log^2 n)$ bound by a full $\log n$ factor (closing the quadratic $\log^2 n \to \log n$ gap in §4's prose), while transparently disclosing that reaching the $\Omega(\log s) = \Omega(\log\log n)$ output-size lower bound for `rank_{n,s}` remains open.
- **Gate 3 Novelty Advisory:** Gate 2 was performed by `watch-4` (`#1861`); Gate 3 must be assigned to a **disjoint watcher** (`watch-1`, `watch-2`, or `watch-3`), focusing on closing G2's `OA`/`S2` residuals and confirming if possible whether the paywalled *SICOMP* 2013 VoR (`10.1137/110834949`) retains the Section 4 rank/predecessor open problem.
