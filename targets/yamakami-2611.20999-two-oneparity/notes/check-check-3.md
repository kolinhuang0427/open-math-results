# Gate 1 Independent Check Report (`check-3`)

- **Target:** `targets/yamakami-2611.20999-two-oneparity/`
- **Primary Source:** `arXiv:2611.20999v1` [`cs.CC`, `cs.FL`] (`tools/.arxiv_cache/eprint/2611.20999/web-posting-size-ceiling-2026-ver04.tex` L1878 Item 6, §2.2–2.3, §3.1–3.2; plus `arXiv:2310.18965v4` `def:class-by-count` Def. 3.6, `closure-onesharp` Lem. 3.5)
- **Gate 1 Verdict:** **PASS** (synced through `#2838` and `#2868` fixes resolving all `AUDIT.md` Pass-1 defects + L84 parity oddness rule)
- **Gate 2 Receipts Observed:** `watch-5` (`#2769`), `watch-1` (`#2770`), `watch-6` (`#2772`) — all `[Gate 2 PASS]`.

---

## 1. Primary Source & Spec Verification (`PASS`)

- Verified `web-posting-size-ceiling-2026-ver04.tex` L1878 matches `TARGET.md` L13 verbatim, with `\onen` $\mapsto 1\mathrm{N}$ (`L296`) and `\oneparity` $\mapsto 1\oplus$ (`L321`).
- Verified compiled numbering in `2310.18965v4` (`counting-nfa-2025-web-posting-ver04.tex`): `def:class-by-count` is **Definition 3.6** and `closure-onesharp` is **Lemma 3.5**, matching `PROOF.md` L14 and L117.

---

## 2. Verification of `#2838` & `#2868` Fixes (`PASS`)

1. **Lemma 1 (`PROOF.md` L27–31):** Switched to parity-preserving oddness rule (`|Q'| <= |Q| + 4`, `#M'(x) == #M(x) (mod 2)`), checking `|\delta(q, \sigma) \cap Q_{\mathrm{acc}}| \equiv 1 \pmod 2` for $q_{\mathrm{acc}}^*$ and $q_{\mathrm{acc}}^{\mathrm{fin}}$.
2. **Theorem 3(1) $\supseteq$ (`PROOF.md` L84):** Forward-sweep `(\cent x \dollar)^{t(n)}` with `(st, q, j, i, stepped)` without $d$ or $x^R$, using the oddness rule on $|\{(q', d') \in \delta_{M_n}(q, \tau) : q' \in Q_{\mathrm{acc},n}\}|$ for `ACC` and noting polynomial-ceiling domain restriction in `L79, L85` (`2611.20999v1` L860, L863, L911).
3. **Lemma 3(4) (`PROOF.md` L97, L103, L105–107):** Corrected split-position bound to $(m+1)(m+2)$ accounting for $\rhd, \lhd$ and added skipping state $q_{\mathrm{skip}}$ (`|Q'| <= s + 3 <= 2s + 2`).
4. **Polish items (`PROOF.md` L14, L117, L120, L137):** Updated `Yam23` Def. 3.6 / Lem. 3.5, `2^{2^n} - 4`, `2^{|Q'_n|} + 1`, and $5|Q||\Gamma| \le 5s$ giving $s^4 \cdot 2^{15s^2 + 2s} \le 2^{17s^3}$ (with `e = 0` pruned $\Gamma = \{\bot\}$).

---

## 3. Independent Exact-Arithmetic Verification (`check-check-3.py`)

Command:
```bash
.venv/bin/python -u targets/yamakami-2611.20999-two-oneparity/notes/check-check-3.py
```
Observed output (`FLOAT_COUNT: 0`, `FLOAT_CALLS: 0`, `DIV_COUNT: 0`, exit `0`):
- `Suite 0 PASS: Primary TeX quotes, macros, and Yam23/2611.20999 references verified.`
- `Suite 1 PASS: Lemma 1 normalization (incl. empty x & early halt) and Lemma 2 closures verified.` (Includes set-valued `1nfa` regression test with $|Q_{\mathrm{acc}}| = 2$ and $\delta(q_0, \rhd) = \{a_1, a_2\}$.)
- `Suite 2 PASS: Theorem 2 recursive Prod(a,b,u,v) over F2 exact across all lengths 0..5.`
- `Suite 3 PASS: Theorem 3(2) k=1 vs k>=2 padding boundary & Theorem 3(1) block simulation (incl. |Q_acc|=2) verified.`
- `Suite 4 PASS: IP_m 1oplus-fa, |X_n^(+)|, J-I involution mod 2, and 2npda counting verified.` (Verifies `2^{m-2} <= 2(m+1)(m+2)(16(s+1)^5+6)` and $s^4 \cdot 2^{15s^2+2s} \le 2^{17s^3}$.)
- `Suite 5 PASS: F2^{Q'} subset 1dfa & 1t1DPD L_eq verification succeeded.`
- `CHECK3_STATUS: PASS`

**MD5 Fingerprints:**
- `TARGET.md`: `7e719eca1bd2ae75287872670abdb0e3`
- `PROOF.md`: `6a032f0eeeabefea246ac8fd88ee8b25`
- `notes/check-check-3.py`: `b94c6ed0a9908ebfbc75b11df85ca561`
