# Gate 1+2 Independent Verification Report — `targets/brzozowski-1008.1666-transient-4var/` (`check-1`)

**Verdict:** **PASS** (`0` blockers, `0` nits).

---

## 1. Gate 1 — Primary Source & Settlement Alignment

Checked `targets/brzozowski-1008.1666-transient-4var/TARGET.md` and `PROOF.md` directly against `tools/.arxiv_cache/eprint/1008.1666/2010_DCFS_BrzozowskiLiYe.tex` (`L1–786`):

- **Transients, transient digraph $D_f(\mathbf{x})$, and cost (`L226–279, L377–387, L409–410`):**
  - Proper transient vector $\mathbf{x} \in \mathbf{T}^n$ (`L409–410`) has $l(\mathbf{x}_i) \ge 2$ ($\Delta(\mathbf{x}_i) \ge 1$) for all $i \in [n]$; characteristic vector $\tilde{\mathbf{x}}$ (`L561–570`) truncates each component to length $2$ (even length / odd $\Delta$) or length $3$ (odd length / even $\Delta$).
  - `Definition 1` (`L275–279`) and `Definition 2` (`L377–381`) define $\mathbf{f}(\mathbf{x}) = \overleftrightarrow{\lambda(P)}$ and $c_f(\mathbf{x}) = \Delta(\mathbf{x}) - \Delta(\mathbf{f}(\mathbf{x}))$.
- **Walk bijection & parity lemma (`L523–557, L651–654`):**
  - `Theorem 1` (`thm:pathwalks`, `L533–539`) establishes a cost-preserving bijection between paths $P$ in $D_f(\mathbf{x})$ and walks $W$ in the Boolean $n$-cube $C^n$ starting at $\alpha(\mathbf{x})$ with exactly $\Delta(\mathbf{x}_i)$ flips in coordinate $i$.
  - `Lemma 1` (`lem:off1`, `L651–654`) proves all walks from $u$ to $v$ have equal cost parity $\pmod 2$.
- **Convenience definition & Open Problem (`L578–582, L776–778`):**
  - `Definition 4` (`L578–582`): $f : \{0,1\}^n \to \{0,1\}$ depending on all $n$ variables is convenient iff $c_f(\mathbf{x}) = c_f(\tilde{\mathbf{x}})$ for every proper $\mathbf{x} \in \mathbf{T}^n$.
  - `Section 8 Conclusions` (`L777`) verbatim: *"All 3-variable functions are convenient, but there exist inconvenient 5-variable functions. It remains open whether there is an inconvenient 4-variable function."*
  - `Proposition 1` (`prop:complete`, `L608–617`) claims that if an optimal walk $W$ for $\tilde{\mathbf{x}}$ is complete, then any optimal walk for $\mathbf{x}$ has cost $c_W$; the proof in `L616` only inserts even excursions along live edges, establishing $c_f(\mathbf{x}) \le c_W$ rather than equality.
  - Paywall disclosure: *IJFCS* **23**(1):21–35 (2012, `doi:10.1142/S0129054112400023`) VoR PDF is paywalled; primary check verified against `arXiv:1008.1666v1` (`2010_DCFS_BrzozowskiLiYe.tex`), matching *DCFS 2010* / *EPTCS* **31** (`doi:10.4204/EPTCS.31.5`).

---

## 2. Gate 2 — Mathematical Audit of `PROOF.md` (`L1–89`)

- **Minimal weight-$3$ witness `0x0181` (`L22–54`):**
  - $f_*(x_1, x_2, x_3, x_4) = x_2'x_3'x_4' + x_1'x_2x_3x_4$ has support $\{0000, 1000, 0111\}$ (`0x0181`) and depends on all $4$ coordinates.
  - For $\tilde{\mathbf{x}} = \langle 0000; 1, 1, 2, 2 \rangle$ and $\mathbf{x} = \langle 0000; 3, 1, 2, 2 \rangle$, parity forces odd cost; $W_0$ gives $c_{f_*}(\tilde{\mathbf{x}}) = 1$ and $c_{f_*}(\mathbf{x}) \le 3$. Any cost-$1$ walk for $\mathbf{x}$ forces $k_2 < 8$, a dead final edge $w^7 \to w^8 = 1100$, zero $x_1$-steps in $x_2=0$, and hence $0111 \to 1111 \to 0111$ in $x_2=1$, leaving $3$ flips (`x_1, x_3, x_4`) from $0111$ to $1100$ whose remaining two intermediate steps lie entirely in $f_*^{-1}(0)$, producing $\ge 2$ dead edges — contradiction. Thus $c_{f_*}(\mathbf{x}) = 3$.
- **Cost-drop witness `0x0189` & `Proposition 1` equality refutation `0x01ad` (`L58–73`):**
  - Checked explicitly that `0x0189` drops $2 \to 0$ on $\langle 0001; 2, 2, 1, 1 \rangle \mapsto \langle 0001; 2, 2, 1, 3 \rangle$, and `0x01ad` satisfies completeness on all $256$ minimal vectors yet drops $2 \to 0$ on $\langle 0010; 1, 1, 2, 1 \rangle \mapsto \langle 0010; 3, 1, 2, 1 \rangle$ (with explicit live edges and flips verified).
- **Complete $65,536$-function NPN classification (`L77–89`):**
  - NPN equivalence preserves convenience and partitions $2^{16} = 65,536$ functions into $222$ classes: $14$ degenerate ($942$ functions), $16$ inconvenient ($7,424$ functions), and $192$ convenient ($57,170$ functions).
  - For the $191$ unconditional classes, completeness of an optimal walk for every minimal vector $\tilde{\mathbf{x}} \in \{0,1\}^4 \times \{1,2\}^4$ gives $c_f(\mathbf{x}) \le c_f(\tilde{\mathbf{x}})$ by even live-edge excursion insertion (`L616`), while shortest paths in the $256$-state $(v, \mathrm{used\_coords})$ parity automaton from $(\alpha, \emptyset)$ to $(\omega, \{1,2,3,4\})$ lower-bound every proper walk (since $m_i \ge 1$ forces every coordinate to flip at least once, and $\omega_i = \alpha_i$ forces even coordinates to flip $\ge 2$ times), giving $c_f(\mathbf{x}) \ge c_f(\tilde{\mathbf{x}})$.
  - For the sole special class `0x0357`, $254$ minimal vectors match directly, while $\langle 0000; 1,1,1,1 \rangle$ and $\langle 1111; 1,1,1,1 \rangle$ have $c_f(\tilde{\mathbf{x}}) = 3$ matching the $256$-state lower bound $3$, and every strict prolongation $\mathbf{x} \neq \tilde{\mathbf{x}}$ prolongs one of $(3,1,1,1), (1,3,1,1), (1,1,3,1), (1,1,1,3) \in \{1,3\}^4$, each of which admits a complete cost-$3$ walk.

---

## 3. Blind Independent Verification (`notes/indep_check_check-1.py`) & Author Verifier (`verify.py`)

### 3.1 Blind Independent Verifier (`notes/indep_check_check-1.py`, 417 lines)
Written and executed strictly before reading `verify.py`:
- Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/brzozowski-1008.1666-transient-4var/notes/indep_check_check-1.py`
- Output:
  - `[1/4] Direct D_f(x) vs cube DP + explicit walks (0x0181/0x0189/0x01ad) PASS: checks=96`
  - `[2/4] NPN 65,536 partition PASS: total_classes=222, deg=14 (942), nondeg=208 (64594)`
  - `[3/4] Exhaustive 208-class audit PASS: 191 unconditional, 1 special (0x0357, 254+2 cover), 16 inconvenient (7,424 funcs), 11 Proposition-1 refuters`
  - `[4/4] Exact 16-class representatives & orbit sizes (7,424 + 57,170 + 942 = 65,536) PASS`
  - `ALL INDEPENDENT CHECKS PASSED`
- Resources & AST: `10.83 real` (`7.42 user`, `0.32 sys`), `19,480,576` B max RSS (`~18.6 MiB`), `exit 0`; AST purity: `{'floats': [], 'divs': [], 'random': []}`.

### 3.2 Author Verifier (`verify.py`, 554 lines)
Read in full (`L1–554`) and executed after `indep_check_check-1.py` passed:
- Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/brzozowski-1008.1666-transient-4var/verify.py`
- Output:
  - `[Suite 0] AST audit PASS (lines=554, floats=0, divs=0, floordivs=0, mods=0)`
  - `[Suite 1] Direct digraph D_f(x) and explicit walk witnesses PASS`
  - `[Suite 2] All 65,536 4-var functions (222 NPN classes) classified: deg=14(942), conv=192(57170), inconv=16(7424), prop1_refuters=11 PASS`
  - `[Suite 3] All 256 3-var functions (14 NPN classes, 218 non-deg) verified convenient PASS`
  - `ALL VERIFICATION SUITES PASS: BRZOZOWSKI_1008_1666_TRANSIENT_4VAR_PASS (~6614 Mi-ns)`
- Resources & AST: `7.04 real` (`4.71 user`, `0.19 sys`), `24,805,376` B max RSS (`~23.7 MiB`), `exit 0`; AST purity: `{'floats': [], 'divs': [], 'random': []}`; `0` `__pycache__` directories.
