# Gate 1 + Gate 2 Independent Check (`check-2`): `targets/yamakami-1202.4883-1cequallin-1plin-dissect/`

**Verdict: PASS** (`0` blocking defects)

---

## 1. Gate 1 Verification (Target Fidelity & Local Novelty Tools)

- **Primary Sources:**
  - `tools/.arxiv_cache/eprint/1202.4883/REG-dissect-WEB-posting-ver3.tex` (`L302, L373-374` for $\mathrm{REG}$-dissectibility; `Section 6` `L625` verbatim quote: *"Slightly apart from $\cfl$, two other language families $\onecequallin$ and $\oneplin$, introduced in \cite{TYL10}, are, at this moment, unknown to be $\reg$-dissectible."*).
  - `tools/.arxiv_cache/eprint/cs_0310046/web-posting-TYL-2009.tex` (`L573-626` for rational 1GPFA/1PFA & $\mathrm{gSL}_= = \mathrm{SL}_=$, `Theorem 1plin-rstcl-complete` `L1556` for $\mathrm{1\text{-}PLIN} = \mathrm{SL}_>$, `Theorem cequallin-slrateq` `L2025` for $\mathrm{1\text{-}C_=LIN} = \mathrm{SL}_=$).
- **Local Novelty Check:**
  - `.venv/bin/python tools/novelty_grep.py "1202.4883" "dissect" "1-PLIN" "1-C=LIN" "1-C_{=}LIN"` and `isitsolved_watch.py query "1202.4883"` (`counts={}`) found zero prior solutions for `1-C_=LIN` / `1-PLIN`.
  - Checked `tools/.arxiv_cache/eprint/2609.08571/bucher-arxiv.tex` (`Maslic-Shallit`, Sep 2026) and `targets/yamakami-1202.4883-cocfl-dissect-and-bucher/TARGET.md`: confirms `2609.08571v1` resolves only `coCFL` and Bucher's `i(CFL, CFL)` problem (`L193-202`) and does not touch `1-C_=LIN` or `1-PLIN`.

---

## 2. Gate 2 Proof Audit (`PROOF.md` `L1-141`)

- **Lemma 1 (`L35-55`):** Exact characterization $\mathrm{SOS}(w) = 0 \iff \exists n \ge 1, U \subseteq \{1,\dots,n!\}$ with $|U|=n-1$, $B_t = B_1 = n!$, $m = n!$, and every block length in $w \in D$ is a positive multiple of $n!$. Infiniteness follows from $n - 1 \le n!$, and finiteness of $\{w \in D : B_1 < N\}$ is immediate. (Note: the middle squared term in `E_end` is redundant given `m = B_1`, `B_t = B_1`, and `F'_m - B_1 = B_1^2`, which is harmless.)
- **Lemma 2 (`L61-90`):** Polynomial pullback $1\mathrm{GPFA}$ $N_5$ (`830` states after zero-variable pruning; `2,693` unpruned) and binary lift $N_{\mathrm{bin}}$ (`4,975` states; `16,153` unpruned) compute $\mathrm{SOS}(w)$ on $\phi(\mathcal{F})$ and $1$ on $\{0, 1\}^* \setminus \phi(\mathcal{F})$, proving $p_{N_{\mathrm{bin}}}(y) \in \mathbb{Z}_{\ge 0}$ everywhere and $D_{\mathrm{bin}} = \{y : p_{N_{\mathrm{bin}}}(y) = 0\}$.
- **Lemma 3 (`L96-114`):** Explicit Turakainen normalization transforms $1 - 2 p_{N_{\mathrm{bin}}}(y)$ via zero-row/column-sum $A(\sigma)$ into a strictly positive rational $1\mathrm{PFA}$ $\tilde{N}$ with cut point $1/2$, proving $D_{\mathrm{bin}} \in \mathrm{SL}_> = \mathrm{1\text{-}PLIN}$ alongside $D_{\mathrm{bin}} \in \mathrm{gSL}_= = \mathrm{SL}_= = \mathrm{1\text{-}C_=LIN}$.
- **Lemma 4 & Main Theorem (`L120-141`):** Finite Power Lemma ($\tau^{ke} = \tau^e$ for $e = q!$) implies every $q$-state DFA collapses all $y \in D_{\mathrm{bin}}$ with $n \ge q$ onto the single state $g^e(s_0)$, leaving at most finitely many exceptions ($n < q$). Hence no regular language dissects $D_{\mathrm{bin}}$.

---

## 3. Computational & AST Verification

1. **Independent From-Scratch Script (`notes/indep_check_check-2.py`, written and run before inspecting `verify.py`):**
   - Command: `/usr/bin/time -l .venv/bin/python -u targets/yamakami-1202.4883-1cequallin-1plin-dissect/notes/indep_check_check-2.py`
   - Result: `exit 0` (`29.99s` real, `67,682,304` bytes = `67.7 MB` max RSS)
   - Output: `[1/4]–[4/4]` (`d5=2693, d_bin=16153`; exhaustive `0..11` binary + single-field perturbations; full `16,157`-state sparse-plus-rank-1 integer Turakainen simulation confirming exact cut-point `1/2` & stochastic mass conservation; Finite Power Lemma `q=1..4` & DFA collapse up to `n=4`), `ALL INDEPENDENT CHECKS PASSED`.
   - AST Check: `floats=[] divs=[] float_calls=[] random=[]`.

2. **Target `verify.py` (`L1-622`):**
   - Command: `/usr/bin/time -l .venv/bin/python -u targets/yamakami-1202.4883-1cequallin-1plin-dissect/verify.py`
   - Result: `exit 0` (`23.01s` real, `27,836,416` bytes = `27.8 MB` max RSS)
   - Output: `Suite 0`..`Suite 4` `PASS` (`830`-dim $\Sigma_5$, `4975`-dim binary 1GPFA, `Fraction` Turakainen check, Finite Power Lemma + 5 DFAs), `ALL VERIFICATION SUITES PASS`.
   - AST Check: `floats=[] divs=[] float_calls=[] random=[]`.
