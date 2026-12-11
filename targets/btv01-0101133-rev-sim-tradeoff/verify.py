"""Exact pure-stdlib verification suite for the improved reversible simulation
time-space tradeoff (improving Buhrman-Tromp-Vitanyi 2001, arXiv:quant-ph/0101133v2).

Strict arithmetic purity: uses only int, Fraction, itertools, collections,
dataclasses, and integer math.isqrt. Zero float, complex, '/', '**', pow(),
random, or third-party imports.
"""

from dataclasses import dataclass
from fractions import Fraction
import itertools
import math
from typing import Dict, List, Optional, Tuple


# ============================================================================
# 1. Explicit Cyclotomic Binary Extension Field GF(2^w), w = 2 * 3^a
#    Irreducible polynomial: P_a(X) = X^(2*3^a) + X^(3^a) + 1 over GF(2)
# ============================================================================

def int_pow(base: int, exp: int) -> int:
    """Exact integer exponentiation without '**' or pow()."""
    assert exp >= 0
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def ceil_log2(n: int) -> int:
    """Exact ceil(log2(n)) for integer n >= 1."""
    assert n >= 1
    return (n - 1).bit_length()


def gf_poly_mul_raw(a: int, b: int) -> int:
    res = 0
    while b:
        if b & 1:
            res ^= a
        a <<= 1
        b >>= 1
    return res


def gf_poly_mod(a: int, mod: int, deg_mod: int) -> int:
    while a.bit_length() > deg_mod:
        shift = a.bit_length() - 1 - deg_mod
        a ^= mod << shift
    return a


def gf_poly_gcd(a: int, b: int) -> int:
    while b:
        da = a.bit_length() - 1
        db = b.bit_length() - 1
        if da < db:
            a, b = b, a
            continue
        a ^= b << (da - db)
    return a


def is_irreducible_gf2(poly: int, deg: int) -> bool:
    """Exact Rabin irreducibility test over GF(2)."""
    if deg <= 0 or (poly >> deg) != 1:
        return False
    n = deg
    primes: List[int] = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            primes.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        primes.append(n)

    def x_pow_2k_mod(k: int) -> int:
        cur = 2  # X
        for _ in range(k):
            cur = gf_poly_mod(gf_poly_mul_raw(cur, cur), poly, deg)
        return cur

    if x_pow_2k_mod(deg) != 2:
        return False
    for p in primes:
        val = x_pow_2k_mod(deg // p) ^ 2
        if gf_poly_gcd(val, poly) != 1:
            return False
    return True


class GF2w:
    """Explicit binary field GF(2^w) = GF(2)[X] / (X^(2h) + X^h + 1), h = 3^a."""

    def __init__(self, a: int):
        self.a = a
        self.h = int_pow(3, a)
        self.w = 2 * self.h
        self.mod = (1 << self.w) ^ (1 << self.h) ^ 1
        self.size = 1 << self.w

    def add(self, x: int, y: int) -> int:
        return x ^ y

    def mul(self, x: int, y: int) -> int:
        """Standard shift-and-XOR multiplication modulo P_a(X)."""
        res = 0
        a = x
        b = y
        top = 1 << self.w
        while b:
            if b & 1:
                res ^= a
            a <<= 1
            if a & top:
                a ^= self.mod
            b >>= 1
        return res

    def mul_toffoli_zero_scratch(self, x: int, y: int, z: int) -> int:
        """Exact zero-scratch Toffoli multiply-accumulate z ^= x * y using
        X^(2h) = X^h + 1 and X^(3h) = 1 in GF(2)[X] / (X^(2h) + X^h + 1).
        """
        h = self.h
        w = self.w
        three_h = 3 * h
        out = z
        for i in range(w):
            if ((x >> i) & 1) == 0:
                continue
            for j in range(w):
                if ((y >> j) & 1) == 0:
                    continue
                k = i + j
                if k < w:
                    out ^= 1 << k
                elif k < three_h:
                    out ^= 1 << (k - w)
                    out ^= 1 << (k - h)
                else:
                    out ^= 1 << (k - three_h)
        return out

    def sq(self, x: int) -> int:
        return self.mul(x, x)

    def inv(self, x: int) -> int:
        """Exact inverse x^(2^w - 2) = prod_{k=1}^{w-1} x^(2^k)."""
        assert x != 0
        res = 1
        cur = self.sq(x)
        for _ in range(self.w - 1):
            res = self.mul(res, cur)
            cur = self.sq(cur)
        return res

    def subspace_vanishing(self, dim: int, y: int) -> Tuple[int, int]:
        """Compute (L_U(y), c_U) for U = span{1, X, ..., X^(dim-1)}."""
        assert 0 <= dim < self.w
        ly = y
        cu = 1
        basis = [1 << j for j in range(dim)]
        for i in range(dim):
            ei = basis[i]
            ly = self.add(self.sq(ly), self.mul(ei, ly))
            cu = self.mul(cu, ei)
            for j in range(i + 1, dim):
                bj = basis[j]
                basis[j] = self.add(self.sq(bj), self.mul(ei, bj))
        return ly, cu

    def chi(self, u_dim: int, a: int, y: int) -> int:
        """Degree-(2^u_dim - 1) indicator chi_a(y) via linearized polynomial L_U."""
        assert 0 <= a < (1 << u_dim)
        if y == a:
            return 1
        if y < (1 << u_dim):
            return 0
        ly, cu = self.subspace_vanishing(u_dim, y)
        denom = self.mul(cu, self.add(y, a))
        return self.mul(ly, self.inv(denom))

    def chi_direct(self, u_dim: int, a: int, y: int) -> int:
        """Direct product definition prod_{a' in U minus {a}} (y + a')/(a + a')."""
        num = 1
        den = 1
        for ap in range(1 << u_dim):
            if ap == a:
                continue
            num = self.mul(num, self.add(y, ap))
            den = self.mul(den, self.add(a, ap))
        return self.mul(num, self.inv(den))


# ============================================================================
# 2. Explicit Reversible Register Machine (for verifying step-by-step bijectivity)
# ============================================================================

class RevRegisterMachine:
    """Explicit reversible register machine over GF(2^w)^r register-vectors.
    Every instruction is an explicitly invertible bijection logged on `tape_log`.
    Supported bijective primitives:
      - ('XOR_VEC', dst, vec_const): R[dst] ^= vec_const          (self-inverse)
      - ('SCALE_VEC', dst, alpha):   R[dst] <- alpha * R[dst]     (inverse: alpha^-1)
    """

    def __init__(self, F: GF2w, num_regs: int, r: int, init_regs: List[List[int]]):
        assert len(init_regs) == num_regs
        for rv in init_regs:
            assert len(rv) == r
        self.F = F
        self.num_regs = num_regs
        self.r = r
        self.regs: List[List[int]] = [list(rv) for rv in init_regs]
        self.log: List[Tuple] = []

    def xor_vec(self, dst: int, vec_const: Tuple[int, ...]) -> None:
        assert len(vec_const) == self.r
        rv = self.regs[dst]
        for t in range(self.r):
            rv[t] ^= vec_const[t]
        self.log.append(("XOR_VEC", dst, vec_const))

    def scale_vec(self, dst: int, alpha: int) -> None:
        assert alpha != 0
        rv = self.regs[dst]
        for t in range(self.r):
            rv[t] = self.F.mul(alpha, rv[t])
        self.log.append(("SCALE_VEC", dst, alpha))

    def apply_inverse_log(self, start_idx: int = 0) -> None:
        """Execute the exact inverse of every logged primitive from the end back to start_idx."""
        for op in reversed(self.log[start_idx:]):
            kind = op[0]
            if kind == "XOR_VEC":
                _, dst, vec_const = op
                rv = self.regs[dst]
                for t in range(self.r):
                    rv[t] ^= vec_const[t]
            elif kind == "SCALE_VEC":
                _, dst, alpha = op
                inv_a = self.F.inv(alpha)
                rv = self.regs[dst]
                for t in range(self.r):
                    rv[t] = self.F.mul(inv_a, rv[t])
            else:
                raise AssertionError(f"Unknown op {kind}")


# ============================================================================
# 3. Direct Reversible Cook-Mertz Tree Evaluator (Lemma 3)
# ============================================================================

class ReversibleCookMertzTreeEval:
    """Exact catalytic reversible tree evaluator over GF(2^w).
    Evaluates any tree of fan-in <= d, node bit-length ell, packing u_dim bits
    per GF(2^w) element, using ONLY (d + 1) register-vectors R_0..R_d.
    """

    def __init__(self, d: int, ell: int, u_dim: Optional[int] = None):
        self.d = d
        self.ell = ell
        if u_dim is None:
            self.u_dim = max(1, ceil_log2(d * ell))
        else:
            self.u_dim = u_dim
        self.r = (ell + self.u_dim - 1) // self.u_dim
        self.D = d * self.r * ((1 << self.u_dim) - 1)
        self.v_dim = ceil_log2(self.D + 1)
        a = 0
        while 2 * int_pow(3, a) < self.v_dim + 1:
            a += 1
        self.F = GF2w(a)
        self.beta = 1 << self.v_dim
        l_beta, c_v = self.F.subspace_vanishing(self.v_dim, self.beta)
        self.lagrange_scale = self.F.mul(l_beta, self.F.inv(c_v))
        self.eval_calls = 0
        # Exact precomputed tables for small fields (w <= 6, size <= 64) populated directly
        # from GF2w.mul, GF2w.inv, and GF2w.chi for fast verification.
        if self.F.size <= 64:
            sz = self.F.size
            self._mul_tbl: Optional[List[List[int]]] = [
                [self.F.mul(x, y) for y in range(sz)] for x in range(sz)
            ]
            self._inv_tbl: Optional[List[int]] = [0] + [self.F.inv(x) for x in range(1, sz)]
            self._chi_tbl: Optional[List[List[int]]] = [
                [self.F.chi(self.u_dim, a_val, y) for a_val in range(1 << self.u_dim)]
                for y in range(sz)
            ]
        else:
            self._mul_tbl = None
            self._inv_tbl = None
            self._chi_tbl = None

    def pack(self, bits: int) -> Tuple[int, ...]:
        mask = (1 << self.u_dim) - 1
        return tuple((bits >> (t * self.u_dim)) & mask for t in range(self.r))

    def unpack(self, vec: Tuple[int, ...]) -> int:
        val = 0
        for t in range(self.r):
            val |= vec[t] << (t * self.u_dim)
        return val

    def eval_node_reversible(
        self,
        mach: RevRegisterMachine,
        tree_children,
        leaf_value,
        node_func,
        node_id,
        target_idx: int,
        dom_inputs,
    ) -> None:
        """Catalytic reversible evaluation:
          R[target_idx] <- R[target_idx] XOR pack(val(node_id)),
          R[i] unchanged for all i != target_idx.
        `dom_inputs(node_id)` yields the valid Boolean child-value tuples in the
        domain of `node_func(node_id, child_vals)` (all of which pack into U^r).
        """
        self.eval_calls += 1
        children = tree_children(node_id)
        if not children:
            val_bits = leaf_value(node_id)
            mach.xor_vec(target_idx, self.pack(val_bits))
            return

        k_v = len(children)
        assert k_v <= self.d
        slots = [idx for idx in range(self.d + 1) if idx != target_idx][:k_v]

        F = self.F
        mul_tbl = self._mul_tbl
        inv_tbl = self._inv_tbl
        chi_tbl = self._chi_tbl
        M = 1 << self.v_dim

        # Materialize packed domain entries (x_packed_list, out_packed) for this node once per call
        dom_packed: List[Tuple[Tuple[Tuple[int, ...], ...], Tuple[int, ...]]] = []
        for x_tuple in dom_inputs(node_id):
            out_bits = node_func(node_id, x_tuple)
            if out_bits == 0:
                continue
            dom_packed.append((tuple(self.pack(xv) for xv in x_tuple), self.pack(out_bits)))

        for j in range(M):
            alpha = self.beta ^ j
            inv_alpha = inv_tbl[alpha] if inv_tbl is not None else F.inv(alpha)
            lam = mul_tbl[self.lagrange_scale][inv_alpha] if mul_tbl is not None else F.mul(self.lagrange_scale, inv_alpha)

            # Phase 1: R[slots[c]] <- alpha * tau_c + pack(val(child_c))
            for c in range(k_v):
                mach.scale_vec(slots[c], alpha)
                self.eval_node_reversible(
                    mach, tree_children, leaf_value, node_func,
                    children[c], slots[c], dom_inputs,
                )

            # Phase 2: Evaluate lam * F_tilde(R[slots[0]], ..., R[slots[k_v-1]])
            # and XOR into R[target_idx] (leaving R[slots[*]] completely untouched).
            delta_acc = [0] * self.r
            chi_cache: List[List[List[int]]] = []
            for c in range(k_v):
                rc_cache: List[List[int]] = []
                for t in range(self.r):
                    y_ct = mach.regs[slots[c]][t]
                    if chi_tbl is not None:
                        rc_cache.append(chi_tbl[y_ct])
                    else:
                        rc_cache.append([F.chi(self.u_dim, a_val, y_ct) for a_val in range(1 << self.u_dim)])
                chi_cache.append(rc_cache)

            for x_packed, p_out in dom_packed:
                wgt = 1
                if mul_tbl is not None:
                    for c in range(k_v):
                        px = x_packed[c]
                        cc = chi_cache[c]
                        for t in range(self.r):
                            wgt = mul_tbl[wgt][cc[t][px[t]]]
                            if wgt == 0:
                                break
                        if wgt == 0:
                            break
                    if wgt == 0:
                        continue
                    scaled_wgt = mul_tbl[lam][wgt]
                    row_sw = mul_tbl[scaled_wgt]
                    for t in range(self.r):
                        pt = p_out[t]
                        if pt != 0:
                            delta_acc[t] ^= row_sw[pt]
                else:
                    for c in range(k_v):
                        px = x_packed[c]
                        cc = chi_cache[c]
                        for t in range(self.r):
                            wgt = F.mul(wgt, cc[t][px[t]])
                            if wgt == 0:
                                break
                        if wgt == 0:
                            break
                    if wgt == 0:
                        continue
                    scaled_wgt = F.mul(lam, wgt)
                    for t in range(self.r):
                        pt = p_out[t]
                        if pt != 0:
                            delta_acc[t] ^= F.mul(scaled_wgt, pt)

            mach.xor_vec(target_idx, tuple(delta_acc))

            # Phase 3: Restore R[slots[c]] back to tau_c cleanly (exact reverse of Phase 1)
            for c in range(k_v - 1, -1, -1):
                self.eval_node_reversible(
                    mach, tree_children, leaf_value, node_func,
                    children[c], slots[c], dom_inputs,
                )
                mach.scale_vec(slots[c], inv_alpha)


# ============================================================================
# 4. Deterministic Multitape TM + 3-Window Block Graph (Lemma 4)
# ============================================================================

@dataclass(frozen=True)
class TMConfig:
    state: int
    heads: Tuple[int, ...]
    tapes: Tuple[Tuple[int, ...], ...]


class MultitapeTM:
    """p-tape deterministic (possibly irreversible) TM over {0..alpha-1},
    states {0..num_states-1}, halt_state = num_states - 1 (self-loops once halted).
    """

    def __init__(
        self,
        p: int,
        alpha: int,
        num_states: int,
        transitions: Dict[Tuple[int, Tuple[int, ...]], Tuple[int, Tuple[int, ...], Tuple[int, ...]]],
    ):
        self.p = p
        self.alpha = alpha
        self.num_states = num_states
        self.halt_state = num_states - 1
        self.transitions = transitions

    def step(self, cfg: TMConfig, S: int) -> TMConfig:
        if cfg.state == self.halt_state:
            return cfg
        syms = tuple(cfg.tapes[h][cfg.heads[h]] for h in range(self.p))
        ns, writes, moves = self.transitions[(cfg.state, syms)]
        new_tapes = []
        new_heads = []
        for h in range(self.p):
            t = list(cfg.tapes[h])
            t[cfg.heads[h]] = writes[h]
            nh = cfg.heads[h] + moves[h]
            assert 0 <= nh < S, f"Head out of bounds on tape {h}: {nh}"
            new_tapes.append(tuple(t))
            new_heads.append(nh)
        return TMConfig(ns, tuple(new_heads), tuple(new_tapes))

    def run(self, cfg: TMConfig, m: int, S: int) -> TMConfig:
        cur = cfg
        for _ in range(m):
            cur = self.step(cur, S)
        return cur


class ThreeWindowBlockGraph:
    """3-window block computation graph G_{M, C_s} for simulating m steps of a
    p-tape TM from an arbitrary read-only starting configuration C_s of space S.
    """

    def __init__(self, tm: MultitapeTM, S: int, m: int, b: int):
        assert 1 <= b <= m
        self.tm = tm
        self.p = tm.p
        self.S = S
        self.m = m
        self.b = b
        self.B = (m + b - 1) // b
        self.d = 3 * self.p + 1
        self.bot = tm.alpha
        self.sym_bits = (tm.alpha + 1).bit_length()
        self.state_bits = max(1, (tm.num_states - 1).bit_length())
        self.off_bits = (b - 1).bit_length()
        self.shift_bits = 2
        self.ell = (
            1
            + self.state_bits
            + self.p * (self.off_bits + self.shift_bits)
            + 3 * self.p * b * self.sym_bits
        )

    def encode_ok(
        self,
        state: int,
        offs: Tuple[int, ...],
        shifts: Tuple[int, ...],
        blocks: Tuple[Tuple[int, ...], ...],
    ) -> int:
        val = 1
        pos = 1
        val |= state << pos
        pos += self.state_bits
        for h in range(self.p):
            val |= offs[h] << pos
            pos += self.off_bits
            val |= (shifts[h] + 1) << pos
            pos += self.shift_bits
        for blk in blocks:
            for sym in blk:
                val |= sym << pos
                pos += self.sym_bits
        return val

    def decode_ok(self, val: int):
        if (val & 1) == 0:
            return None
        pos = 1
        state = (val >> pos) & ((1 << self.state_bits) - 1)
        pos += self.state_bits
        if state >= self.tm.num_states:
            return None
        offs = []
        shifts = []
        for _ in range(self.p):
            off = (val >> pos) & ((1 << self.off_bits) - 1)
            pos += self.off_bits
            sh = ((val >> pos) & ((1 << self.shift_bits) - 1)) - 1
            pos += self.shift_bits
            if off >= self.b or sh not in (-1, 0, 1):
                return None
            offs.append(off)
            shifts.append(sh)
        blocks = []
        smask = (1 << self.sym_bits) - 1
        for _ in range(3 * self.p):
            blk = []
            for _ in range(self.b):
                sym = (val >> pos) & smask
                pos += self.sym_bits
                if sym > self.bot:
                    return None
                blk.append(sym)
            blocks.append(tuple(blk))
        return (state, tuple(offs), tuple(shifts), tuple(blocks))

    def encode_src(self, blk: Tuple[int, ...]) -> int:
        val = 1
        pos = 1
        for sym in blk:
            val |= sym << pos
            pos += self.sym_bits
        return val

    def decode_src(self, val: int) -> Optional[Tuple[int, ...]]:
        if (val & 1) == 0:
            return None
        pos = 1
        smask = (1 << self.sym_bits) - 1
        blk = []
        for _ in range(self.b):
            sym = (val >> pos) & smask
            pos += self.sym_bits
            if sym > self.bot:
                return None
            blk.append(sym)
        return tuple(blk)

    def block_positions(self, shifts_seq: Tuple[Tuple[int, ...], ...]) -> List[Optional[Tuple[int, ...]]]:
        r_pos: List[Optional[Tuple[int, ...]]] = [None] * (self.B + 1)
        r_pos[1] = tuple(0 for _ in range(self.p))
        for i in range(2, self.B + 1):
            prev = r_pos[i - 1]
            assert prev is not None
            sh = shifts_seq[i - 2]
            r_pos[i] = tuple(prev[h] + sh[h] for h in range(self.p))
        return r_pos

    def predecessors(self, shifts_seq: Tuple[Tuple[int, ...], ...], i: int) -> List[Tuple]:
        r_pos = self.block_positions(shifts_seq)
        ri = r_pos[i]
        assert ri is not None
        children: List[Tuple] = []
        if i > 1:
            children.append(("NODE", i - 1))
        for h in range(self.p):
            for delta in (-1, 0, 1):
                rho = ri[h] + delta
                provider = 0
                for j in range(i - 1, 0, -1):
                    rj = r_pos[j]
                    assert rj is not None
                    if abs(rho - rj[h]) <= 1:
                        provider = j
                        break
                if provider == 0:
                    children.append(("SRC", h, rho))
                else:
                    children.append(("NODE", provider))
        return children

    def eval_src(self, C_s: TMConfig, h: int, rho: int) -> int:
        base = C_s.heads[h] + rho * self.b
        blk = []
        for xi in range(self.b):
            pos = base + xi
            if 0 <= pos < self.S:
                blk.append(C_s.tapes[h][pos])
            else:
                blk.append(self.bot)
        return self.encode_src(tuple(blk))

    def eval_F_node(
        self,
        C_s: TMConfig,
        shifts_seq: Tuple[Tuple[int, ...], ...],
        i: int,
        child_vals: Tuple[int, ...],
    ) -> int:
        r_pos = self.block_positions(shifts_seq)
        ri = r_pos[i]
        assert ri is not None
        idx = 0
        if i > 1:
            pred_prev = self.decode_ok(child_vals[0])
            if pred_prev is None:
                return 0
            cur_state = pred_prev[0]
            cur_offs = pred_prev[1]
            idx = 1
        else:
            cur_state = C_s.state
            cur_offs = tuple(0 for _ in range(self.p))

        win_tapes: List[List[int]] = []
        win_heads: List[int] = []
        for h in range(self.p):
            tape_h: List[int] = []
            for delta in (-1, 0, 1):
                rho = ri[h] + delta
                provider = 0
                for j in range(i - 1, 0, -1):
                    rj = r_pos[j]
                    assert rj is not None
                    if abs(rho - rj[h]) <= 1:
                        provider = j
                        break
                cval = child_vals[idx]
                idx += 1
                if provider == 0:
                    blk = self.decode_src(cval)
                    if blk is None:
                        return 0
                else:
                    dec = self.decode_ok(cval)
                    if dec is None:
                        return 0
                    rp = r_pos[provider]
                    assert rp is not None
                    d_prime = rho - rp[h]
                    assert d_prime in (-1, 0, 1)
                    blk = dec[3][3 * h + (d_prime + 1)]
                tape_h.extend(blk)
            win_tapes.append(tape_h)
            win_heads.append(self.b + cur_offs[h])

        s_i = min(self.b, self.m - (i - 1) * self.b)
        for _ in range(s_i):
            if cur_state == self.tm.halt_state:
                break
            syms = tuple(win_tapes[h][win_heads[h]] for h in range(self.p))
            if any(sym == self.bot for sym in syms):
                return 0
            ns, writes, moves = self.tm.transitions[(cur_state, syms)]
            for h in range(self.p):
                win_tapes[h][win_heads[h]] = writes[h]
                win_heads[h] += moves[h]
            cur_state = ns

        new_offs = []
        actual_shifts = []
        for h in range(self.p):
            yh = win_heads[h]
            sh = (yh // self.b) - 1
            off = yh % self.b
            if sh not in (-1, 0, 1):
                return 0
            actual_shifts.append(sh)
            new_offs.append(off)
            if i < self.B and sh != shifts_seq[i - 1][h]:
                return 0

        out_blocks = []
        for h in range(self.p):
            for delta in range(3):
                out_blocks.append(tuple(win_tapes[h][delta * self.b : (delta + 1) * self.b]))
        out_shifts = tuple(actual_shifts) if i == self.B else tuple(0 for _ in range(self.p))
        return self.encode_ok(cur_state, tuple(new_offs), out_shifts, tuple(out_blocks))

    def eval_tree(self, C_s: TMConfig, shifts_seq: Tuple[Tuple[int, ...], ...], node_i: int) -> int:
        children = self.predecessors(shifts_seq, node_i)
        local_cache: Dict[Tuple, int] = {}
        cvals = []
        for ch in children:
            if ch not in local_cache:
                if ch[0] == "SRC":
                    local_cache[ch] = self.eval_src(C_s, ch[1], ch[2])
                else:
                    local_cache[ch] = self.eval_tree(C_s, shifts_seq, ch[1])
            cvals.append(local_cache[ch])
        return self.eval_F_node(C_s, shifts_seq, node_i, tuple(cvals))

    def bridge_reconstruct(self, C_s: TMConfig) -> Tuple[TMConfig, int]:
        """Enumerates all 3^(p*(B-1)) candidate shift graphs G', verifies unique
        non-FAIL root, and reconstructs delta^m(C_s) via last-provider queries.
        Returns (reconstructed_config, num_valid_graphs).
        """
        valid_count = 0
        rec_cfg: Optional[TMConfig] = None
        for flat in itertools.product((-1, 0, 1), repeat=self.p * (self.B - 1)):
            sh_seq = tuple(
                flat[t * self.p : (t + 1) * self.p]
                for t in range(self.B - 1)
            )
            root_val = self.eval_tree(C_s, sh_seq, self.B)
            if (root_val & 1) == 1:
                valid_count += 1
                r_pos = self.block_positions(sh_seq)
                rB = r_pos[self.B]
                assert rB is not None
                dec_root = self.decode_ok(root_val)
                assert dec_root is not None
                rec_state = dec_root[0]
                rec_heads = tuple(
                    C_s.heads[h] + (rB[h] + dec_root[2][h]) * self.b + dec_root[1][h]
                    for h in range(self.p)
                )
                rec_tapes = []
                for h in range(self.p):
                    t_arr = list(C_s.tapes[h])
                    for rho in range(-self.B, self.B + 1):
                        last_i = 0
                        for j in range(self.B, 0, -1):
                            rj = r_pos[j]
                            assert rj is not None
                            if abs(rho - rj[h]) <= 1:
                                last_i = j
                                break
                        if last_i > 0:
                            val_i = self.eval_tree(C_s, sh_seq, last_i)
                            dec_i = self.decode_ok(val_i)
                            assert dec_i is not None
                            rl = r_pos[last_i]
                            assert rl is not None
                            d_prime = rho - rl[h]
                            blk = dec_i[3][3 * h + (d_prime + 1)]
                            base = C_s.heads[h] + rho * self.b
                            for xi in range(self.b):
                                pos = base + xi
                                if 0 <= pos < self.S:
                                    t_arr[pos] = blk[xi]
                    rec_tapes.append(tuple(t_arr))
                rec_cfg = TMConfig(rec_state, rec_heads, tuple(rec_tapes))
        assert rec_cfg is not None
        return rec_cfg, valid_count


# ============================================================================
# 5. Reversible Outer Bennett Pebbling (Binary & r-ary) + Reversible Bridge
# ============================================================================

def cfg_to_int(cfg: TMConfig, tm: MultitapeTM, S: int) -> int:
    """Bijective integer encoding of a TMConfig for bitwise XOR pebble slots."""
    sym_bits = max(1, (tm.alpha - 1).bit_length())
    head_bits = max(1, (S - 1).bit_length())
    state_bits = max(1, (tm.num_states - 1).bit_length())
    val = cfg.state
    pos = state_bits
    for h in range(tm.p):
        val |= cfg.heads[h] << pos
        pos += head_bits
    for h in range(tm.p):
        for sym in cfg.tapes[h]:
            val |= sym << pos
            pos += sym_bits
    return val


def int_to_cfg(val: int, tm: MultitapeTM, S: int) -> TMConfig:
    sym_bits = max(1, (tm.alpha - 1).bit_length())
    head_bits = max(1, (S - 1).bit_length())
    state_bits = max(1, (tm.num_states - 1).bit_length())
    state = val & ((1 << state_bits) - 1)
    pos = state_bits
    hmask = (1 << head_bits) - 1
    heads = []
    for _ in range(tm.p):
        heads.append((val >> pos) & hmask)
        pos += head_bits
    smask = (1 << sym_bits) - 1
    tapes = []
    for _ in range(tm.p):
        tape = []
        for _ in range(S):
            tape.append((val >> pos) & smask)
            pos += sym_bits
        tapes.append(tuple(tape))
    return TMConfig(state, tuple(heads), tuple(tapes))


class ReversibleBennettSimulator:
    """Exact reversible simulator implementing BTV01 binary pebbling (r=2) and
    general r-ary Bennett pebbling with ThreeWindowBlockGraph as bridge().
    Logs every reversible XOR step and verifies clean uncomputation.
    """

    def __init__(self, tm: MultitapeTM, S: int, m: int, b: int):
        self.tm = tm
        self.S = S
        self.m = m
        self.bridge_impl = ThreeWindowBlockGraph(tm, S, m, b)
        self.bridge_calls = 0
        self.max_nonzero_pebbles = 0
        self.op_log: List[Tuple[int, int]] = []  # (target_pebble_slot, xor_mask)

    def _update_max_pebbles(self, pebbles: List[int]) -> None:
        # Exclude slot 0 (permanent input configuration C_0)
        nz = sum(1 for v in pebbles[1:] if v != 0)
        if nz > self.max_nonzero_pebbles:
            self.max_nonzero_pebbles = nz

    def bridge(self, pebbles: List[int], s_slot: int, t_slot: int) -> None:
        """Reversible involution: pebbles[t_slot] ^= encode(delta^m(decode(pebbles[s_slot])))."""
        assert s_slot != t_slot
        C_s = int_to_cfg(pebbles[s_slot], self.tm, self.S)
        C_next, valid_cnt = self.bridge_impl.bridge_reconstruct(C_s)
        assert valid_cnt == 1
        mask = cfg_to_int(C_next, self.tm, self.S)
        pebbles[t_slot] ^= mask
        self.op_log.append((t_slot, mask))
        self.bridge_calls += 1
        self._update_max_pebbles(pebbles)

    def pebble_r_ary(
        self,
        pebbles: List[int],
        s_slot: int,
        t_slot: int,
        r: int,
        depth: int,
        free_start: int,
    ) -> None:
        """r-ary reversible Bennett pebbling: bridges r^depth segments of length m
        from s_slot into t_slot using (r-1)*depth free slots starting at free_start.
        Exact involution: calling it twice restores every slot identically.
        """
        if depth == 0:
            self.bridge(pebbles, s_slot, t_slot)
            return
        # Allocate r-1 intermediate pebble slots at this level
        mids = [free_start + idx for idx in range(r - 1)]
        next_free = free_start + (r - 1)
        # Forward stages 1..r-1: compute midpoints into mids[0..r-2]
        prev = s_slot
        for idx in range(r - 1):
            self.pebble_r_ary(pebbles, prev, mids[idx], r, depth - 1, next_free)
            prev = mids[idx]
        # Final stage r: XOR endpoint into t_slot
        self.pebble_r_ary(pebbles, prev, t_slot, r, depth - 1, next_free)
        # Uncompute stages r-1..1 in reverse: restore mids[r-2..0] to 0
        for idx in range(r - 2, -1, -1):
            prev_slot = s_slot if idx == 0 else mids[idx - 1]
            self.pebble_r_ary(pebbles, prev_slot, mids[idx], r, depth - 1, next_free)


# ============================================================================
# 6. Single-Tape Crossing-Sequence Bridge Verification (Theorem 2 / Cor. 2)
# ============================================================================

def verify_hu_candidate(
    tm: MultitapeTM,
    S: int,
    C_s: TMConfig,
    m: int,
    w: int,
    r_off: int,
    sigma: Tuple[Tuple[int, int], ...],
) -> Tuple[bool, Optional[TMConfig]]:
    """Exact Lemma 5 verifier Verify(C_s, r_off, sigma) plus O(w)-space block replay.
    Returns (True, reconstructed_TMConfig) if accepted, else (False, None).
    Checks st == tm.halt_state BEFORE stepping while inside I_k(r_off) so valid
    transitions that simultaneously cross a block boundary and enter q_halt are
    accepted, and increments tot on every inner step so local loops abort at tot > m.
    """
    assert tm.p == 1
    P = C_s.heads[0]
    k0 = (-r_off) // w
    entry_start = -k0 * w - r_off
    assert 0 <= entry_start < w

    visits_by_block: Dict[int, List[Tuple[int, int, Optional[int], Optional[int]]]] = {}
    cur_k = k0
    if not sigma:
        visits_by_block[k0] = [(entry_start, C_s.state, None, None)]
    else:
        visits_by_block.setdefault(cur_k, []).append(
            (entry_start, C_s.state, sigma[0][0], sigma[0][1])
        )
        for idx_c, (d_move, st_after) in enumerate(sigma):
            cur_k += d_move
            entry_local = 0 if d_move == 1 else (w - 1)
            if idx_c + 1 < len(sigma):
                exp_d: Optional[int] = sigma[idx_c + 1][0]
                exp_st: Optional[int] = sigma[idx_c + 1][1]
            else:
                exp_d = None
                exp_st = None
            visits_by_block.setdefault(cur_k, []).append((entry_local, st_after, exp_d, exp_st))

    # Pass 1: Verify all non-final visits across all visited blocks in increasing k order
    tot = 0
    for blk_k in sorted(visits_by_block.keys()):
        base = P + blk_k * w + r_off
        local_tape = [
            C_s.tapes[0][base + xi] if 0 <= base + xi < S else tm.alpha
            for xi in range(w)
        ]
        for entry_pos, entry_st, exp_d, exp_st in visits_by_block[blk_k]:
            if exp_d is None:
                continue
            pos = entry_pos
            st = entry_st
            while 0 <= pos < w:
                if st == tm.halt_state:
                    return False, None
                sym = local_tape[pos]
                if sym == tm.alpha:
                    return False, None
                key = (st, (sym,))
                if key not in tm.transitions:
                    return False, None
                ns, writes, moves = tm.transitions[key]
                local_tape[pos] = writes[0]
                pos += moves[0]
                st = ns
                tot += 1
                if tot > m:
                    return False, None
            actual_d = 1 if pos == w else (-1 if pos == -1 else 0)
            if actual_d != exp_d or st != exp_st:
                return False, None

    rem_steps = m - tot
    if rem_steps < 0:
        return False, None

    # Pass 2: Replay every visited block independently in O(w) space, including final visit
    rec_tape = list(C_s.tapes[0])
    final_state = -1
    final_head = -1
    for blk_k in sorted(visits_by_block.keys()):
        base = P + blk_k * w + r_off
        local_tape = [
            C_s.tapes[0][base + xi] if 0 <= base + xi < S else tm.alpha
            for xi in range(w)
        ]
        for entry_pos, entry_st, exp_d, exp_st in visits_by_block[blk_k]:
            pos = entry_pos
            st = entry_st
            if exp_d is not None:
                while 0 <= pos < w:
                    sym = local_tape[pos]
                    ns, writes, moves = tm.transitions[(st, (sym,))]
                    local_tape[pos] = writes[0]
                    pos += moves[0]
                    st = ns
            else:
                if local_tape[pos] == tm.alpha:
                    return False, None
                for _ in range(rem_steps):
                    if st == tm.halt_state:
                        break
                    sym = local_tape[pos]
                    if sym == tm.alpha:
                        return False, None
                    key = (st, (sym,))
                    if key not in tm.transitions:
                        return False, None
                    ns, writes, moves = tm.transitions[key]
                    local_tape[pos] = writes[0]
                    pos += moves[0]
                    st = ns
                    if not (0 <= pos < w):
                        return False, None
                    if local_tape[pos] == tm.alpha:
                        return False, None
                final_state = st
                final_head = base + pos
        for xi in range(w):
            gpos = base + xi
            if 0 <= gpos < S:
                rec_tape[gpos] = local_tape[xi]

    return True, TMConfig(final_state, (final_head,), (tuple(rec_tape),))


def verify_single_tape_crossing_bridge(tm: MultitapeTM, S: int, C_s: TMConfig, m: int) -> None:
    """Verifies the Hopcroft-Ullman crossing-sequence decomposition on a 1-tape TM:
      1. Computes exact crossing counts at every cell boundary in [P - m, P + m].
      2. Verifies existence of an offset r* in [0, w-1] (w = isqrt(m)) with total
         crossings across boundaries {P + k*w + r*} at most m // w <= isqrt(m) + 2.
      3. Verifies via verify_hu_candidate that replaying each width-w block
         independently from (r*, sigma) and read-only C_s reproduces delta^m(C_s)
         bit-for-bit (exhaustive uniqueness over all (r, sigma') is checked by
         verify_single_tape_crossing_uniqueness on small m).
    """
    assert tm.p == 1
    w = max(1, math.isqrt(m))
    P = C_s.heads[0]

    # Run true simulation and record boundary crossings
    # Boundary b_idx lies between cell b_idx - 1 and cell b_idx
    cross_counts: Dict[int, int] = {}
    cur = C_s
    trace_moves: List[Tuple[int, int, int]] = []  # (old_head, new_head, new_state)
    for _ in range(m):
        nxt = tm.step(cur, S)
        oh = cur.heads[0]
        nh = nxt.heads[0]
        if nh == oh + 1:
            cross_counts[nh] = cross_counts.get(nh, 0) + 1
            trace_moves.append((oh, nh, nxt.state))
        elif nh == oh - 1:
            cross_counts[oh] = cross_counts.get(oh, 0) + 1
            trace_moves.append((oh, nh, nxt.state))
        else:
            trace_moves.append((oh, nh, nxt.state))
        cur = nxt
    true_end = cur

    # Find best offset r* in [0, w-1] for boundaries {P + k*w + r*}
    best_r = -1
    best_total = m + 1
    for r_off in range(w):
        tot = 0
        for b_idx, cnt in cross_counts.items():
            if (b_idx - P) % w == r_off:
                tot += cnt
        if tot < best_total:
            best_total = tot
            best_r = r_off
    # Pigeonhole bound: best_total <= L_max = floor(m / w) <= isqrt(m) + 2
    l_max = m // w
    assert best_total <= l_max <= math.isqrt(m) + 2, f"Pigeonhole violated: {best_total} > {l_max}"

    # Extract chronological crossing sequence sigma = [(dir_R_or_L, state_after_cross)]
    def cell_block(c: int) -> int:
        return (c - P - best_r) // w

    sigma: List[Tuple[int, int]] = []  # (dir in {+1, -1}, state)
    for oh, nh, ns in trace_moves:
        bo = cell_block(oh)
        bn = cell_block(nh)
        if bn != bo:
            assert bn - bo in (-1, 1)
            sigma.append((bn - bo, ns))
    assert len(sigma) == best_total

    ok, rec_cfg = verify_hu_candidate(tm, S, C_s, m, w, best_r, tuple(sigma))
    assert ok and rec_cfg == true_end, f"HU crossing replay mismatch:\n{rec_cfg}\n!=\n{true_end}"


def verify_single_tape_crossing_uniqueness(
    tm: MultitapeTM, S: int, C_s: TMConfig, m: int
) -> List[Tuple[int, Tuple[Tuple[int, int], ...]]]:
    """Exhaustively enumerates ALL offsets r in [0, w-1] and ALL candidate crossing
    sequences sigma' in ({-1, +1} x Q)^L for 0 <= L <= L_max = m // w:
      - Asserts AT MOST ONE sigma' is accepted for each fixed r.
      - Asserts EVERY accepted (r, sigma') reconstructs delta^m(C_s) bit-for-bit.
      - Asserts AT LEAST ONE pair (r, sigma') is accepted across r in [0, w-1].
    Returns the list of all accepted (r, sigma') pairs.
    """
    assert tm.p == 1
    w = max(1, math.isqrt(m))
    l_max = m // w
    assert l_max <= math.isqrt(m) + 2
    true_end = tm.run(C_s, m, S)

    cross_syms = [(-1, q) for q in range(tm.num_states)] + [(1, q) for q in range(tm.num_states)]
    accepted_all: List[Tuple[int, Tuple[Tuple[int, int], ...]]] = []
    for r_off in range(w):
        accepted_r: List[Tuple[Tuple[int, int], ...]] = []
        for length in range(l_max + 1):
            for sigma_cand in itertools.product(cross_syms, repeat=length):
                ok, rec_cfg = verify_hu_candidate(tm, S, C_s, m, w, r_off, sigma_cand)
                if ok:
                    assert rec_cfg == true_end, (
                        f"Accepted (r={r_off}, sigma={sigma_cand}) gave wrong config!"
                    )
                    accepted_r.append(sigma_cand)
        assert len(accepted_r) <= 1, (
            f"Uniqueness violated at m={m}, r={r_off}: accepted {accepted_r}"
        )
        for sig in accepted_r:
            accepted_all.append((r_off, sig))
    assert len(accepted_all) >= 1, f"Existence violated at m={m}: no (r, sigma) accepted!"
    return accepted_all


# ============================================================================
# 7. Test Suite Execution
# ============================================================================

def test_1_cyclotomic_fields() -> None:
    # (a) Lifting-the-exponent congruence & primitive root order for k = 1..20
    for k in range(1, 21):
        mod_k = int_pow(3, k)
        mod_k1 = mod_k * 3
        exp = 2 * int_pow(3, k - 1)
        # Compute 2^exp mod 3^(k+1) by exact squaring
        def mod_pow2(e: int, mod_n: int) -> int:
            res = 1
            b = 2 % mod_n
            while e > 0:
                if e & 1:
                    res = (res * b) % mod_n
                b = (b * b) % mod_n
                e >>= 1
            return res

        val = mod_pow2(exp, mod_k1)
        assert (val - 1) % mod_k == 0
        c_k = ((val - 1) // mod_k) % 3
        assert c_k != 0, f"3 divides c_k at k={k}"
        # Verify order is exactly 2 * 3^(k-1): neither half nor third power is 1 mod 3^k
        assert mod_pow2(exp // 2, mod_k) != 1
        if k >= 2:
            assert mod_pow2(exp // 3, mod_k) != 1

    # (b) Rabin irreducibility + zero-scratch Toffoli multiply + reversible in-place scaling
    for a in range(4):  # w = 2, 6, 18, 54
        F = GF2w(a)
        assert is_irreducible_gf2(F.mod, F.w), f"P_{a} not irreducible"
        if a <= 1:
            # Exhaustive check on GF(2^2) and GF(2^6)
            for x in range(F.size):
                if x != 0:
                    inv_x = F.inv(x)
                    assert F.mul(x, inv_x) == 1
                for y in range(F.size):
                    prod = F.mul(x, y)
                    assert F.mul_toffoli_zero_scratch(x, y, 0) == prod
                    assert F.mul_toffoli_zero_scratch(x, y, 5 % F.size) == (prod ^ (5 % F.size))
            # Check reversible in-place scaling: (y, 0) -> (y, alpha*y) -> (0, alpha*y) -> (alpha*y, 0)
            for alpha in range(1, F.size):
                inv_a = F.inv(alpha)
                for y in range(F.size):
                    reg_y, reg_z = y, 0
                    reg_z = F.mul_toffoli_zero_scratch(alpha, reg_y, reg_z)
                    reg_y = F.mul_toffoli_zero_scratch(inv_a, reg_z, reg_y)
                    reg_y, reg_z = reg_z, reg_y
                    assert reg_z == 0 and reg_y == F.mul(alpha, y)
        else:
            # Structured + boundary elements on GF(2^18) and GF(2^54)
            samples = [
                0, 1, 2, 3, (1 << (F.h - 1)) ^ 1, (1 << F.h) ^ 3,
                (1 << (F.w - 1)) ^ (1 << F.h) ^ 5, (1 << F.w) - 1,
            ]
            for x in samples:
                if x != 0:
                    assert F.mul(x, F.inv(x)) == 1
                for y in samples:
                    assert F.mul_toffoli_zero_scratch(x, y, 0) == F.mul(x, y)
    print("PASS Test 1: Cyclotomic fields GF(2^(2*3^a)), irreducibility, zero-scratch Toffoli mul, in-place scaling")


def test_2_subspace_interpolation() -> None:
    # Exhaustive check of chi_a == chi_direct on GF(2^6) for u_dim = 1..4
    F6 = GF2w(1)
    for u_dim in range(1, 5):
        for a in range(1 << u_dim):
            for y in range(F6.size):
                assert F6.chi(u_dim, a, y) == F6.chi_direct(u_dim, a, y)

    # Basis check of affine-subspace Lagrange weights on ALL monomials z^0..z^(2^v - 1)
    # Testing on the basis {1, z, z^2, ..., z^(2^v - 1)} proves the identity for ALL polynomials of degree <= 2^v - 1!
    for F, max_v in [(GF2w(1), 5), (GF2w(2), 8)]:
        for v_dim in range(1, max_v + 1):
            beta = 1 << v_dim
            l_beta, c_v = F.subspace_vanishing(v_dim, beta)
            assert l_beta != 0 and c_v != 0
            scale = F.mul(l_beta, F.inv(c_v))
            M = 1 << v_dim
            # Precompute alpha and lam_alpha
            alphas = [F.add(beta, x) for x in range(M)]
            lams = [F.mul(scale, F.inv(al)) for al in alphas]
            pows = [1] * M
            for deg in range(M):
                acc = 0
                for idx in range(M):
                    acc = F.add(acc, F.mul(lams[idx], pows[idx]))
                expected = 1 if deg == 0 else 0
                assert acc == expected, f"Lagrange failed for w={F.w}, v={v_dim}, deg={deg}"
                for idx in range(M):
                    pows[idx] = F.mul(pows[idx], alphas[idx])
    print("PASS Test 2: Linearized subspace chi_a(y) and affine-subspace Lagrange interpolation on full monomial bases")


def test_3_reversible_cook_mertz_tree_eval() -> None:
    # Full end-to-end catalytic reversible Cook-Mertz evaluation on:
    # (a) Complete binary tree of height h=2 (7 nodes), fan-in d=2, bit-length ell=3, u_dim=2 (multi-bit packing!)
    # (b) Complete binary tree of height h=3 (15 nodes), fan-in d=2, bit-length ell=2, u_dim=1
    configs = [
        (2, 2, 3, 2, [0b101, 0b011, 0b110, 0b010]),
        (3, 2, 2, 1, [0b11, 0b01, 0b10, 0b00, 0b10, 0b11, 0b01, 0b10]),
    ]
    for height, d, ell, u_dim, leaves in configs:
        rcm = ReversibleCookMertzTreeEval(d=d, ell=ell, u_dim=u_dim)
        num_internal = (1 << height) - 1

        def tree_children(nid: int) -> List[int]:
            if nid >= num_internal:
                return []
            return [2 * nid + 1, 2 * nid + 2]

        def leaf_value(nid: int) -> int:
            return leaves[nid - num_internal]

        mask = (1 << ell) - 1

        def node_func(nid: int, cvals: Tuple[int, ...]) -> int:
            a_v, b_v = cvals
            # Nonlinear irreversible per-node gate function depending on nid
            return ((a_v * (nid + 3) + b_v * (nid + 5) + (a_v & b_v) + 1) ^ (a_v >> 1)) & mask

        all_dom = list(itertools.product(range(1 << ell), repeat=d))

        def dom_inputs(nid: int):
            return all_dom

        # Reference bottom-up evaluation
        def plain_eval(nid: int) -> int:
            ch = tree_children(nid)
            if not ch:
                return leaf_value(nid)
            return node_func(nid, tuple(plain_eval(c) for c in ch))

        expected_root = plain_eval(0)

        # Initialize catalytic registers R_0..R_d with NONZERO arbitrary garbage!
        init_garbage = [
            [((reg_i * 19 + t * 7 + 5) % rcm.F.size) for t in range(rcm.r)]
            for reg_i in range(d + 1)
        ]
        mach = RevRegisterMachine(rcm.F, d + 1, rcm.r, init_garbage)
        target = 1  # non-zero target slot to test general register permutation
        rcm.eval_node_reversible(mach, tree_children, leaf_value, node_func, 0, target, dom_inputs)

        # Verify catalytic invariant on ALL d+1 register-vectors
        expected_target = [
            init_garbage[target][t] ^ rcm.pack(expected_root)[t]
            for t in range(rcm.r)
        ]
        for reg_i in range(d + 1):
            if reg_i == target:
                assert mach.regs[reg_i] == expected_target, "Target register mismatch"
            else:
                assert mach.regs[reg_i] == init_garbage[reg_i], f"Catalytic register {reg_i} corrupted!"

        # Verify EXACT step-by-step reversibility by inverting the entire primitive log!
        mach.apply_inverse_log(0)
        assert mach.regs == init_garbage, "Inverse log did not restore exact initial catalytic state!"

    print("PASS Test 3: Full catalytic reversible Cook-Mertz TreeEval (nonzero garbage + exact log inversion)")


def make_test_1tape_tm() -> MultitapeTM:
    # Irreversible 1-tape TM over alphabet {0, 1, 2} (2 = sentinel walls):
    # State 0: move right, flip 0<->1; on wall 2 turn left into state 1.
    # State 1: move left, ERASE all 0/1 -> 0 (many-to-one irreversible!), on wall 2 halt (state 2).
    trans = {
        (0, (0,)): (0, (1,), (1,)),
        (0, (1,)): (0, (0,), (1,)),
        (0, (2,)): (1, (2,), (-1,)),
        (1, (0,)): (1, (0,), (-1,)),
        (1, (1,)): (1, (0,), (-1,)),
        (1, (2,)): (2, (2,), (0,)),
    }
    return MultitapeTM(p=1, alpha=3, num_states=3, transitions=trans)


def make_test_2tape_tm() -> MultitapeTM:
    # Irreversible 2-tape TM over {0, 1}, states {0, 1, 2 (halt)}:
    # State 0: reads (a, b), writes (a & b, a ^ b) [irreversible since (0,0) and (0,1) collapse on tape 0],
    # moves tape 0 right, tape 1 stays if a==0 else right; switches to state 1 if a==1 and b==1.
    # State 1: moves tape 0 left, tape 1 left (if not at 0? kept inside bounds by input design), writes (0, a | b).
    trans: Dict[Tuple[int, Tuple[int, ...]], Tuple[int, Tuple[int, ...], Tuple[int, ...]]] = {}
    for a in (0, 1):
        for b in (0, 1):
            ns0 = 1 if (a == 1 and b == 1) else 0
            trans[(0, (a, b))] = (ns0, (a & b, a ^ b), (1, 1 if a == 1 else 0))
            ns1 = 0 if (a == 0 and b == 0) else 1
            trans[(1, (a, b))] = (ns1, (0, a | b), (-1, -1 if b == 1 else 0))
    return MultitapeTM(p=2, alpha=2, num_states=3, transitions=trans)


def test_4_three_window_and_full_rcmw() -> None:
    # (a) 1-tape irreversible TM across varied (m, b), including S < 2m and early halting
    tm1 = make_test_1tape_tm()
    S1 = 8
    C1 = TMConfig(state=0, heads=(1,), tapes=((2, 1, 0, 1, 1, 0, 2, 0),))
    for m, b in [(5, 2), (8, 2), (10, 3), (14, 3), (16, 4)]:
        g = ThreeWindowBlockGraph(tm1, S1, m, b)
        rec, cnt = g.bridge_reconstruct(C1)
        assert cnt == 1, f"1-tape expected unique valid graph, got {cnt}"
        assert rec == tm1.run(C1, m, S1)

    # (b) 2-tape irreversible TM starting from intermediate head positions!
    tm2 = make_test_2tape_tm()
    S2 = 10
    C2 = TMConfig(
        state=0,
        heads=(3, 4),
        tapes=((0, 1, 0, 1, 1, 0, 1, 0, 0, 1), (1, 0, 1, 0, 1, 1, 0, 1, 0, 0)),
    )
    for m, b in [(3, 2), (4, 2), (5, 2)]:
        g2 = ThreeWindowBlockGraph(tm2, S2, m, b)
        rec2, cnt2 = g2.bridge_reconstruct(C2)
        assert cnt2 == 1, f"2-tape expected unique valid graph, got {cnt2}"
        assert rec2 == tm2.run(C2, m, S2)

    # (c) End-to-end REAL catalytic Cook-Mertz R-CMW on an irreversible 1-tape TM!
    # Irreversible 1-tape TM (alpha=2, 1 active state 0 + halt state 1), m=2, b=1 (B=2):
    # State 0 erases BOTH 0 and 1 to 0 and moves right (strictly 2-to-1 irreversible!).
    tm_mini = MultitapeTM(
        p=1,
        alpha=2,
        num_states=2,
        transitions={
            (0, (0,)): (0, (0,), (1,)),
            (0, (1,)): (0, (0,), (1,)),
        },
    )
    S_mini = 5
    C_mini = TMConfig(state=0, heads=(1,), tapes=((1, 1, 0, 1, 0),))
    g_mini = ThreeWindowBlockGraph(tm_mini, S_mini, m=2, b=1)
    true_end = tm_mini.run(C_mini, 2, S_mini)
    valid_via_rcm = 0

    # Enumerate ALL 3^(B-1) = 3 candidate shift graphs G' and evaluate EVERY ONE
    # via the ACTUAL catalytic reversible Cook-Mertz machine over GF(2^w)!
    # Deduplicate identical predecessor nodes in G' so node 2 has fan-in k_v <= 2
    # (one edge from NODE 1, plus at most one SRC leaf if sh != 0).
    for sh in (-1, 0, 1):
        sh_seq = ((sh,),)

        def dedup_children(nid) -> List[Tuple]:
            if nid[0] == "SRC":
                return []
            raw = g_mini.predecessors(sh_seq, nid[1])
            seen: List[Tuple] = []
            for ch in raw:
                if ch not in seen:
                    seen.append(ch)
            return seen

        def t_leaf(nid) -> int:
            return g_mini.eval_src(C_mini, nid[1], nid[2])

        def t_func(nid, dedup_cvals: Tuple[int, ...]) -> int:
            raw = g_mini.predecessors(sh_seq, nid[1])
            dch = dedup_children(nid)
            cmap = {dch[idx]: dedup_cvals[idx] for idx in range(len(dch))}
            full_cvals = tuple(cmap[ch] for ch in raw)
            return g_mini.eval_F_node(C_mini, sh_seq, nid[1], full_cvals)

        # Exact catalytic R-CMW parameters: d=3, ell=10 (off_bits=0 for b=1), u_dim=1
        # -> r=10, D=30, v_dim=5, M=32, w=6 (GF(2^6)).
        rcm = ReversibleCookMertzTreeEval(d=3, ell=g_mini.ell, u_dim=1)

        src_dom = [g_mini.encode_src((sym,)) for sym in (0, 1, g_mini.bot)]
        n1_dom_set = {0}
        for cvals in itertools.product(src_dom, repeat=3):
            n1_dom_set.add(g_mini.eval_F_node(C_mini, sh_seq, 1, cvals))
        n1_dom = sorted(n1_dom_set)

        def dom_fn(nid):
            dch = dedup_children(nid)
            per_ch = [src_dom if c[0] == "SRC" else n1_dom for c in dch]
            return itertools.product(*per_ch)

        garbage = [
            [(idx * 13 + t * 5 + 3) % rcm.F.size for t in range(rcm.r)]
            for idx in range(rcm.d + 1)
        ]
        mach = RevRegisterMachine(rcm.F, rcm.d + 1, rcm.r, garbage)
        rcm.eval_node_reversible(mach, dedup_children, t_leaf, t_func, ("NODE", 2), 0, dom_fn)
        root_vec = tuple(mach.regs[0][t] ^ garbage[0][t] for t in range(rcm.r))
        root_val = rcm.unpack(root_vec)

        for reg_i in range(1, rcm.d + 1):
            assert mach.regs[reg_i] == garbage[reg_i]
        mach.apply_inverse_log(0)
        assert mach.regs == garbage

        assert root_val == g_mini.eval_tree(C_mini, sh_seq, 2)
        if (root_val & 1) == 1:
            valid_via_rcm += 1
            dec_r = g_mini.decode_ok(root_val)
            assert dec_r is not None
            assert dec_r[0] == true_end.state
            rec_head = C_mini.heads[0] + (sh + dec_r[2][0]) * 1 + dec_r[1][0]
            assert rec_head == true_end.heads[0]

    assert valid_via_rcm == 1

    # (d) Exhaustively verify zero-history paired-guard reversible backward scan for prev(h, i, rho)
    #     and i* (forward computation AND exact reverse uncomputation) over all 3^4 shift sequences (B=5)
    B_scan = 5
    for shifts in itertools.product((-1, 0, 1), repeat=B_scan - 1):
        r_true = [0] * (B_scan + 1)
        for idx in range(2, B_scan + 1):
            r_true[idx] = r_true[idx - 1] + shifts[idx - 2]
        for i_node in range(1, B_scan + 1):
            for delta in (-1, 0, 1):
                rho = r_true[i_node] + delta
                # Reference prev(i_node, rho)
                ref_prev = 0
                for j in range(i_node - 1, 0, -1):
                    if abs(rho - r_true[j]) <= 1:
                        ref_prev = j
                        break
                ref_off = (rho - r_true[ref_prev]) if ref_prev > 0 else 0
                # Forward reversible scan with paired guard
                r_cur = 0
                for t in range(1, i_node):
                    r_cur += shifts[t - 1]
                best = 0
                off_prev = 0
                for j in range(i_node - 1, 0, -1):
                    r_cur -= shifts[j - 1]
                    cond_enter = (best == 0) and (abs(rho - r_cur) <= 1)
                    if cond_enter:
                        best ^= j
                        off_prev ^= (rho - r_cur) + 2
                    cond_exit = best == j
                    assert cond_enter == cond_exit, "Paired guard mismatch in forward scan!"
                assert r_cur == 0, "r_cur did not auto-zero!"
                assert best == ref_prev
                assert (off_prev - 2 if best > 0 else 0) == ref_off
                # Exact reverse scan uncomputes (best, off_prev) back to (0, 0)
                for j in range(1, i_node):
                    cond_exit = best == j
                    if cond_exit:
                        best ^= j
                        off_prev ^= (rho - r_cur) + 2
                    cond_enter = (best == 0) and (abs(rho - r_cur) <= 1)
                    assert cond_enter == cond_exit, "Paired guard mismatch in reverse scan!"
                    r_cur += shifts[j - 1]
                for t in range(i_node - 1, 0, -1):
                    r_cur -= shifts[t - 1]
                assert best == 0 and off_prev == 0 and r_cur == 0

    print("PASS Test 4: 3-window block graph uniqueness (1-tape & 2-tape), reversible backward scan, + full catalytic R-CMW")


def test_5_outer_bennett_pebbling_clean_simulation() -> None:
    # Test full reversible simulation (compute -> copy output -> uncompute) on ALL 2^4 = 16 inputs
    # for an irreversible 1-tape TM (which erases its entire tape to 0 after flipping!) and a 2-tape TM.
    tm1 = make_test_1tape_tm()
    S1 = 6  # wall at 0, 4 input bits at 1..4, wall at 5
    for r, depth, m, b in [(2, 2, 3, 2), (2, 3, 2, 1), (3, 2, 2, 1)]:
        L = int_pow(r, depth)
        T = L * m
        expected_calls = int_pow(2 * r - 1, depth)
        expected_pebbles = (r - 1) * depth + 1
        for x_bits in range(16):
            inp = tuple((x_bits >> i) & 1 for i in range(4))
            C0 = TMConfig(state=0, heads=(1,), tapes=((2,) + inp + (2,),))
            true_final = tm1.run(C0, T, S1)

            num_slots = expected_pebbles + 1  # slot 0 = C0, slot 1 = final target, slots 2.. = free
            pebbles = [0] * num_slots
            pebbles[0] = cfg_to_int(C0, tm1, S1)
            sim = ReversibleBennettSimulator(tm1, S1, m, b)

            # 1. Forward Bennett pebbling into slot 1
            sim.pebble_r_ary(pebbles, 0, 1, r, depth, 2)
            assert sim.bridge_calls == expected_calls
            assert sim.max_nonzero_pebbles == expected_pebbles
            assert all(pebbles[j] == 0 for j in range(2, num_slots)), "Intermediate pebbles not cleaned!"
            assert int_to_cfg(pebbles[1], tm1, S1) == true_final

            # 2. Reversible copy of final configuration/output onto blank output register
            output_reg = 0 ^ pebbles[1]

            # 3. Clean uncomputation of slot 1 back to 0 (involution!)
            sim.pebble_r_ary(pebbles, 0, 1, r, depth, 2)
            assert all(pebbles[j] == 0 for j in range(1, num_slots)), "Final cleanup left garbage!"
            assert pebbles[0] == cfg_to_int(C0, tm1, S1), "Input corrupted!"
            assert int_to_cfg(output_reg, tm1, S1) == true_final

    # Also test 2-tape TM with binary Bennett pebbling (k=2, L=4, m=2, T=8)
    tm2 = make_test_2tape_tm()
    S2 = 12
    C0_2 = TMConfig(
        state=0,
        heads=(4, 5),
        tapes=((0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0), (1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0)),
    )
    sim2 = ReversibleBennettSimulator(tm2, S2, m=2, b=2)
    pebbles2 = [0] * 4
    pebbles2[0] = cfg_to_int(C0_2, tm2, S2)
    sim2.pebble_r_ary(pebbles2, 0, 1, 2, 2, 2)
    assert sim2.bridge_calls == 9
    assert int_to_cfg(pebbles2[1], tm2, S2) == tm2.run(C0_2, 8, S2)
    sim2.pebble_r_ary(pebbles2, 0, 1, 2, 2, 2)
    assert pebbles2[1:] == [0, 0, 0]
    print("PASS Test 5: Outer binary & r-ary Bennett pebbling + R-CMW bridge clean reversible simulation")


def test_6_single_tape_crossing_bridge() -> None:
    # (a) Exact L_max = m // isqrt(m) <= isqrt(m) + 2 bound and tightness at m = a^2 + 2a
    for m in range(1, 501):
        a = math.isqrt(m)
        w = max(1, a)
        assert m // w <= a + 2, f"L_max bound violated at m={m}"
    for a in range(1, 21):
        m_tight = a * a + 2 * a
        assert m_tight // math.isqrt(m_tight) == a + 2

    # (b) Replay verification on standard 1-tape irreversible TM across varied inputs and m
    tm1 = make_test_1tape_tm()
    S = 16
    for x_bits in (0b101101001101, 0b010101010101, 0b111111111111, 0b000000000000):
        inp = tuple((x_bits >> i) & 1 for i in range(14))
        C0 = TMConfig(state=0, heads=(1,), tapes=((2,) + inp + (2,),))
        for m in (4, 9, 15, 25, 32):
            verify_single_tape_crossing_bridge(tm1, S, C0, m)
        # Also test starting from an intermediate head position in the middle of the tape
        C_mid = tm1.run(C0, 7, S)
        for m in (5, 12, 20):
            verify_single_tape_crossing_bridge(tm1, S, C_mid, m)

    # (c) Exhaustive small-m uniqueness over ALL offsets r in [0, w-1] and ALL candidate
    #     crossing sequences sigma' of length 0..L_max
    inp_u = tuple((0b101101001101 >> i) & 1 for i in range(14))
    C0_u = TMConfig(state=0, heads=(1,), tapes=((2,) + inp_u + (2,),))
    Cmid_u = tm1.run(C0_u, 7, S)
    for m_small in (1, 2, 3, 4, 5, 6, 7, 8, 9):
        verify_single_tape_crossing_uniqueness(tm1, S, C0_u, m_small)
        verify_single_tape_crossing_uniqueness(tm1, S, Cmid_u, m_small)

    # (d) Halting-on-boundary-crossing regression test:
    #     1-tape TM starting at P=1 bounces across boundary 1 four times (steps 1..4),
    #     then on step 5 simultaneously crosses boundary 2 (cell 1 -> cell 2) AND enters q_halt=2.
    #     At m=5 (w=2, L_max=2), r=0 has 4 crossings (>2), while r=1 has unique valid
    #     sigma* = ((+1, q_halt),) whose single non-final visit exits directly into q_halt.
    tm_hb = MultitapeTM(
        p=1,
        alpha=3,
        num_states=3,  # halt_state = 2
        transitions={
            (0, (0,)): (0, (1,), (-1,)),  # step 1: cell 1 (0)->1, head 1->0, st 0
            (0, (1,)): (1, (2,), (1,)),   # step 2: cell 0 (1)->2, head 0->1, st 1
            (1, (1,)): (1, (2,), (-1,)),  # step 3: cell 1 (1)->2, head 1->0, st 1
            (1, (2,)): (0, (0,), (1,)),   # step 4: cell 0 (2)->0, head 0->1, st 0
            (0, (2,)): (2, (2,), (1,)),   # step 5: cell 1 (2)->2, head 1->2, st 2 (q_halt!)
            (1, (0,)): (2, (0,), (0,)),
        },
    )
    C_hb = TMConfig(state=0, heads=(1,), tapes=((1, 0, 0, 0),))
    end_hb_5 = tm_hb.run(C_hb, 5, 4)
    assert end_hb_5 == TMConfig(state=2, heads=(2,), tapes=((0, 2, 0, 0),))
    acc_5 = verify_single_tape_crossing_uniqueness(tm_hb, 4, C_hb, 5)
    assert acc_5 == [(1, ((1, 2),))], f"Expected unique halt-on-boundary pair, got {acc_5}"
    # Also test m=6 (rem=1 idle step after crossing into q_halt; rejects spurious post-halt crossings)
    acc_6 = verify_single_tape_crossing_uniqueness(tm_hb, 4, C_hb, 6)
    assert acc_6 == [(1, ((1, 2),))], f"Expected unique halt-on-boundary pair at m=6, got {acc_6}"

    # (e) Local-loop termination check: bogus crossing sequence on an oscillating TM aborts via tot > m
    tm_loop = MultitapeTM(
        p=1,
        alpha=2,
        num_states=2,
        transitions={
            (0, (0,)): (0, (1,), (0,)),
            (0, (1,)): (0, (0,), (0,)),
        },
    )
    C_loop = TMConfig(state=0, heads=(0,), tapes=((0, 0, 0, 0),))
    ok_bogus, cfg_bogus = verify_hu_candidate(tm_loop, 4, C_loop, 5, 2, 0, ((1, 0),))
    assert not ok_bogus and cfg_bogus is None
    ok_empty, cfg_empty = verify_hu_candidate(tm_loop, 4, C_loop, 5, 2, 0, ())
    assert ok_empty and cfg_empty == tm_loop.run(C_loop, 5, 4)

    print("PASS Test 6: Single-tape Hopcroft-Ullman crossing bridge (L_max, exhaustive uniqueness, halt-on-boundary, loop abort)")


def test_7_exact_parameter_and_tradeoff_bounds() -> None:
    # (a) Verify Lemma 3 universal bit-packing bound: (d+1)*r*w < 18 * d * (ell + ceil(log2(d*ell)))
    #     for all d*ell >= 4, plus exact degree/field inequalities 2^v >= D + 1, v <= 2*u + 1, w < 9*u.
    for d in (1, 2, 4, 7, 10, 100, 10000):
        for ell in (1, 2, 3, 5, 10, 50, 200, 1000, 5000):
            if d * ell < 4:
                continue
            u_dim = ceil_log2(d * ell)
            r = (ell + u_dim - 1) // u_dim
            D = d * r * ((1 << u_dim) - 1)
            v_dim = ceil_log2(D + 1)
            a = 0
            while 2 * int_pow(3, a) < v_dim + 1:
                a += 1
            w = 2 * int_pow(3, a)
            assert (1 << v_dim) >= D + 1
            assert v_dim <= 2 * u_dim + 1
            assert w >= v_dim + 1 and w > u_dim
            assert w < 3 * (v_dim + 1) and w <= 9 * u_dim
            assert (d + 1) * r * w < 18 * d * (ell + u_dim), f"Universal bound failed for d={d}, ell={ell}"

    # (b) Verify exact quantitative separation at T = S^2, k = isqrt(log2 S) (breaking Williams 2000 Thm 4.1)
    #     and at T2 = S^2 * 2^isqrt(log2 S), k2 = 2 * isqrt(log2 S).
    #     Exact threshold for 2^k > 2*log2(S) - k at k = isqrt(log2 S) is log2(S) >= 49 (k >= 7).
    for logS in (49, 64, 100, 256, 1024):
        S = 1 << logS
        T = S * S
        k = math.isqrt(logS)
        m = (T + (1 << k) - 1) >> k
        assert Fraction(k, logS) == Fraction(1, math.isqrt(logS))
        E_new = math.isqrt(m * ceil_log2(m)) + 1
        E_wil25 = math.isqrt(T * ceil_log2(T))
        assert E_new < S, f"Failed E_new < S at logS={logS}"
        assert E_new < E_wil25
        if logS >= 256:
            assert E_new * 10 < S
        if logS >= 1024:
            assert E_new * 1000 < S

        # Superquadratic test: T2 = S^2 * 2^s where s = isqrt(logS), k2 = 2*s
        s = math.isqrt(logS)
        T2 = T << s
        k2 = 2 * s
        m2 = (T2 + (1 << k2) - 1) >> k2
        E_new2 = math.isqrt(m2 * ceil_log2(m2)) + 1
        E_wil25_2 = math.isqrt(T2 * ceil_log2(T2))
        log_T2_over_S = logS + s
        assert k2 < log_T2_over_S                  # strictly sub-Bennett space
        assert E_new2 < S                          # strictly subexponential in S
        assert E_wil25_2 > S * log_T2_over_S       # direct Williams 2025 + LMT exceeds Bennett's space!

    print("PASS Test 7: Exact integer parameter bounds and strict dominance over all 5 baselines")


if __name__ == "__main__":
    test_1_cyclotomic_fields()
    test_2_subspace_interpolation()
    test_3_reversible_cook_mertz_tree_eval()
    test_4_three_window_and_full_rcmw()
    test_5_outer_bennett_pebbling_clean_simulation()
    test_6_single_tape_crossing_bridge()
    test_7_exact_parameter_and_tradeoff_bounds()
    print("ALL 7 TESTS PASSED")
