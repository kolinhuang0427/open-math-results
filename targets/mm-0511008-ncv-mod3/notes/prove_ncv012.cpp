// Exact Z[i] meet-in-the-middle proof that NO 5-qubit NCV circuit
// with 6 cV/cV+ gates and 1 CNOT gate (plus arbitrary NOT gates,
// even up to arbitrary input-dependent phases e^{i theta(x)}) computes:
//   g4(a, b, c, d, t) = (a, a^b, a^b^c, a^b^c^d, t ^ e2(a, b, c, d))
// where wires are: a=0, b=1, c=2, d=3, t=4, and the single CNOT targets
// w0 in {1, 2, 3, 4} while the other 3 wires in {1, 2, 3, 4} each receive
// exactly 2 cV/cV+ gates (and wire 0 receives 0 gates, forcing out-mask m_0 = 0).
//
// Exact arithmetic: every cV/cV+ gate is scaled by 2:
//   2*V  = (1+i)I + (1-i)X,   2*V+ = (1-i)I + (1+i)X.
// On each MITM half (<= 4 gates), every Gaussian-integer entry (re, im) has
// |re|, |im| <= 2^4 = 16, so 0 < re^2 + im^2 <= 512 < P1 = 998244353.
// Hence z0 = re + im * I_MOD_P1 != 0 (mod P1) ALWAYS (zero false negatives!),
// and every hash collision is checked with exact int64_t cross-multiplication.
//
// Compile & run:
//   g++ -O3 -std=c++17 targets/mm-0511008-ncv-mod3/notes/prove_ncv012.cpp -o /tmp/prove_ncv012 && /tmp/prove_ncv012
#include <bits/stdc++.h>
using namespace std;

constexpr int64_t P1 = 998244353; // P1 === 1 (mod 4)
static int64_t modpow(int64_t a, int64_t e, int64_t m) {
    int64_t r = 1; a %= m;
    while (e > 0) { if (e & 1) r = (r * a) % m; a = (a * a) % m; e >>= 1; }
    return r;
}
static int64_t I_MOD_P1;

static inline int g4(int x) {
    int a = x & 1, b = (x >> 1) & 1, c = (x >> 2) & 1, d = (x >> 3) & 1, t = (x >> 4) & 1;
    int e2 = (a & b) ^ (a & c) ^ (a & d) ^ (b & c) ^ (b & d) ^ (c & d);
    return a | ((a ^ b) << 1) | ((a ^ b ^ c) << 2) | ((a ^ b ^ c ^ d) << 3) | ((t ^ e2) << 4);
}

struct Vec {
    uint32_t mask = 0;
    uint8_t n = 0;
    uint8_t idx[32];
    int32_t re[32];
    int32_t im[32];
};

static inline Vec apply_gate(const Vec& v, int kind, int c, int t, int pol) {
    int32_t acc_re[32], acc_im[32];
    uint32_t m = 0;
    int32_t ar = 1, ai = (kind == 1) ? 1 : -1;
    int32_t br = 1, bi = (kind == 1) ? -1 : 1;
    for (int j = 0; j < v.n; j++) {
        int k = v.idx[j];
        int32_t vr = v.re[j], vi = v.im[j];
        if (((k >> c) & 1) == pol) {
            if (kind == 0) {
                int nk = k ^ (1 << t);
                uint32_t nm = 1u << nk;
                if (!(m & nm)) { acc_re[nk] = vr; acc_im[nk] = vi; m |= nm; }
                else { acc_re[nk] += vr; acc_im[nk] += vi; }
            } else {
                int32_t r1 = ar * vr - ai * vi, i1 = ar * vi + ai * vr;
                uint32_t mk = 1u << k;
                if (!(m & mk)) { acc_re[k] = r1; acc_im[k] = i1; m |= mk; }
                else { acc_re[k] += r1; acc_im[k] += i1; }
                int nk = k ^ (1 << t);
                int32_t r2 = br * vr - bi * vi, i2 = br * vi + bi * vr;
                uint32_t mn = 1u << nk;
                if (!(m & mn)) { acc_re[nk] = r2; acc_im[nk] = i2; m |= mn; }
                else { acc_re[nk] += r2; acc_im[nk] += i2; }
            }
        } else {
            if (kind != 0) { vr <<= 1; vi <<= 1; }
            uint32_t mk = 1u << k;
            if (!(m & mk)) { acc_re[k] = vr; acc_im[k] = vi; m |= mk; }
            else { acc_re[k] += vr; acc_im[k] += vi; }
        }
    }
    Vec out;
    uint32_t tm = m;
    while (tm) {
        int k = __builtin_ctz(tm); tm &= tm - 1;
        if (acc_re[k] != 0 || acc_im[k] != 0) {
            out.mask |= (1u << k);
            out.idx[out.n] = k;
            out.re[out.n] = acc_re[k];
            out.im[out.n] = acc_im[k];
            out.n++;
        }
    }
    return out;
}

static inline Vec basis_vec(int k) {
    Vec v; v.mask = 1u << k; v.n = 1; v.idx[0] = k; v.re[0] = 1; v.im[0] = 0; return v;
}

static inline Vec xor_mask(const Vec& v, int xm) {
    if (xm == 0) return v;
    int32_t ar[32], ai[32];
    uint32_t m = 0;
    for (int j = 0; j < v.n; j++) {
        int nk = v.idx[j] ^ xm;
        ar[nk] = v.re[j]; ai[nk] = v.im[j]; m |= (1u << nk);
    }
    Vec out; out.mask = m;
    uint32_t tm = m;
    while (tm) {
        int k = __builtin_ctz(tm); tm &= tm - 1;
        out.idx[out.n] = k; out.re[out.n] = ar[k]; out.im[out.n] = ai[k]; out.n++;
    }
    return out;
}

static inline uint64_t vec_hash(const Vec& v, uint64_t seed) {
    uint64_t h = seed ^ (uint64_t)v.mask * 0x9e3779b97f4a7c15ULL;
    int64_t z0 = ((int64_t)v.re[0] + (int64_t)v.im[0] * I_MOD_P1) % P1;
    if (z0 < 0) z0 += P1;
    assert(z0 != 0);
    int64_t inv0 = modpow(z0, P1 - 2, P1);
    for (int j = 0; j < v.n; j++) {
        int64_t z = ((int64_t)v.re[j] + (int64_t)v.im[j] * I_MOD_P1) % P1;
        if (z < 0) z += P1;
        int64_t q = (z * inv0) % P1;
        h ^= (uint64_t)q + 0x9e3779b97f4a7c15ULL + (h << 6) + (h >> 2);
    }
    return h;
}

static inline bool vec_prop(const Vec& a, const Vec& b) {
    if (a.mask != b.mask || a.n != b.n) return false;
    int64_t ar0 = a.re[0], ai0 = a.im[0], br0 = b.re[0], bi0 = b.im[0];
    for (int j = 1; j < a.n; j++) {
        int64_t lr = (int64_t)a.re[j] * br0 - (int64_t)a.im[j] * bi0;
        int64_t li = (int64_t)a.re[j] * bi0 + (int64_t)a.im[j] * br0;
        int64_t rr = (int64_t)b.re[j] * ar0 - (int64_t)b.im[j] * ai0;
        int64_t ri = (int64_t)b.re[j] * ai0 + (int64_t)b.im[j] * ar0;
        if (lr != rr || li != ri) return false;
    }
    return true;
}

struct Gate { uint8_t kind, c, t, pol; };
struct State3 { Vec v[3]; Gate g[3]; };

static const int TEST_X[3] = {0, 3, 15};
static int TEST_Y[3];

static uint64_t hash3(const Vec v[3]) {
    uint64_t h = vec_hash(v[0], 0x1111ULL);
    h = vec_hash(v[1], h ^ 0x2222ULL);
    h = vec_hash(v[2], h ^ 0x3333ULL);
    return h;
}

static vector<Gate> gen_gates_for_target(int t, bool is_cnot) {
    vector<Gate> gs;
    for (int c = 0; c < 5; c++) if (c != t) {
        if (is_cnot) {
            for (int p = 0; p < 2; p++) gs.push_back({0, (uint8_t)c, (uint8_t)t, (uint8_t)p});
        } else {
            for (int k = 1; k <= 2; k++)
                for (int p = 0; p < 2; p++) gs.push_back({(uint8_t)k, (uint8_t)c, (uint8_t)t, (uint8_t)p});
        }
    }
    return gs;
}

static inline int inv_kind(int k) { return k == 0 ? 0 : (3 - k); }

int main() {
    I_MOD_P1 = modpow(3, (P1 - 1) / 4, P1);
    assert((I_MOD_P1 * I_MOD_P1) % P1 == P1 - 1);
    for (int i = 0; i < 3; i++) TEST_Y[i] = g4(TEST_X[i]);

    // Positive control: C* implements g4 with exact phase +1 on all 32 inputs,
    // and satisfies the MITM equation X^xm L |x> = (M')^{-1}(R')^{-1} |g4(x) ^ xm> for xm = 26.
    {
        Gate cstar[8] = {
            {1,0,4,1}, {1,1,4,1}, {1,2,4,1}, {1,3,4,1},
            {0,0,1,1}, {0,1,2,1}, {0,2,3,1}, {2,3,4,1}
        };
        for (int x = 0; x < 32; x++) {
            Vec v = basis_vec(x);
            for (int i = 0; i < 8; i++) v = apply_gate(v, cstar[i].kind, cstar[i].c, cstar[i].t, cstar[i].pol);
            assert(v.n == 1 && v.idx[0] == g4(x) && v.re[0] == 32 && v.im[0] == 0);
        }
        int xm = 26;
        for (int i = 0; i < 3; i++) {
            Vec vl = basis_vec(TEST_X[i]);
            for (int q = 0; q < 4; q++) vl = apply_gate(vl, cstar[q].kind, cstar[q].c, cstar[q].t, cstar[q].pol);
            vl = xor_mask(vl, xm);
            Vec vr = basis_vec(g4(TEST_X[i]) ^ xm);
            for (int q = 7; q >= 4; q--) {
                int pol = cstar[q].pol ^ ((xm >> cstar[q].c) & 1);
                vr = apply_gate(vr, inv_kind(cstar[q].kind), cstar[q].c, cstar[q].t, pol);
            }
            assert(vec_prop(vl, vr));
            assert(vec_hash(vl, 0x1234ULL) == vec_hash(vr, 0x1234ULL));
        }
        cout << "PASS: Positive control (C* exact + MITM xm=26 identity)." << endl;
    }

    // Exhaustive search over all 4 * 630 = 2520 target sequences (w0 in {1,2,3,4},
    // 1 CNOT on w0, 2 cV/cV+ on each of the other 3 wires in {1,2,3,4}, 0 gates on wire 0).
    // Pushing X^m (m_0 = 0, 16 masks) through R, M gives:
    //   X^m L |x> proportional to (M')^{-1} (R')^{-1} |g4(x)>.
    const uint32_t HMASK = (1u << 18) - 1;
    vector<uint32_t> ht_i(HMASK + 1, UINT32_MAX), ht_next;
    vector<pair<uint64_t, uint32_t>> tab;
    int64_t total_seqs = 0, total_hits = 0, total_fp = 0;

    for (int w0 = 1; w0 <= 4; w0++) {
        vector<int> ws;
        for (int i = 1; i <= 4; i++) if (i != w0) ws.push_back(i);
        vector<int> base = {w0, ws[0], ws[0], ws[1], ws[1], ws[2], ws[2]};
        sort(base.begin(), base.end());
        do {
            vector<bool> isc(7, false);
            for (int i = 0; i < 7; i++) if (base[i] == w0) isc[i] = true;

            auto gl0 = gen_gates_for_target(base[0], isc[0]);
            auto gl1 = gen_gates_for_target(base[1], isc[1]);
            auto gl2 = gen_gates_for_target(base[2], isc[2]);
            vector<State3> Ls;
            Ls.reserve(gl0.size() * gl1.size() * gl2.size());
            for (auto& g0 : gl0) {
                Vec v0[3]; for (int i = 0; i < 3; i++) v0[i] = apply_gate(basis_vec(TEST_X[i]), g0.kind, g0.c, g0.t, g0.pol);
                for (auto& g1 : gl1) {
                    Vec v1[3]; for (int i = 0; i < 3; i++) v1[i] = apply_gate(v0[i], g1.kind, g1.c, g1.t, g1.pol);
                    for (auto& g2 : gl2) {
                        State3 s;
                        for (int i = 0; i < 3; i++) s.v[i] = apply_gate(v1[i], g2.kind, g2.c, g2.t, g2.pol);
                        s.g[0] = g0; s.g[1] = g1; s.g[2] = g2;
                        Ls.push_back(s);
                    }
                }
            }

            tab.clear();
            tab.reserve(Ls.size() * 16);
            fill(ht_i.begin(), ht_i.end(), UINT32_MAX);
            ht_next.clear();
            for (uint32_t li = 0; li < Ls.size(); li++) {
                for (int xm = 0; xm < 32; xm += 2) {
                    Vec vx[3];
                    for (int i = 0; i < 3; i++) vx[i] = xor_mask(Ls[li].v[i], xm);
                    uint64_t h = hash3(vx);
                    uint32_t slot = h & HMASK;
                    uint32_t id = tab.size();
                    tab.push_back({h, (li << 5) | xm});
                    ht_next.push_back(ht_i[slot]);
                    ht_i[slot] = id;
                }
            }

            auto gr0 = gen_gates_for_target(base[6], isc[6]);
            auto gr1 = gen_gates_for_target(base[5], isc[5]);
            auto gr2 = gen_gates_for_target(base[4], isc[4]);
            auto gm  = gen_gates_for_target(base[3], isc[3]);
            for (auto& r0 : gr0) {
                Vec v0[3]; for (int i = 0; i < 3; i++) v0[i] = apply_gate(basis_vec(TEST_Y[i]), inv_kind(r0.kind), r0.c, r0.t, r0.pol);
                for (auto& r1 : gr1) {
                    Vec v1[3]; for (int i = 0; i < 3; i++) v1[i] = apply_gate(v0[i], inv_kind(r1.kind), r1.c, r1.t, r1.pol);
                    for (auto& r2 : gr2) {
                        Vec v2[3]; for (int i = 0; i < 3; i++) v2[i] = apply_gate(v1[i], inv_kind(r2.kind), r2.c, r2.t, r2.pol);
                        for (auto& gmid : gm) {
                            Vec vr[3];
                            for (int i = 0; i < 3; i++) vr[i] = apply_gate(v2[i], inv_kind(gmid.kind), gmid.c, gmid.t, gmid.pol);
                            uint64_t h = hash3(vr);
                            uint32_t id = ht_i[h & HMASK];
                            while (id != UINT32_MAX) {
                                if (tab[id].first == h) {
                                    uint32_t li = tab[id].second >> 5;
                                    int xm = tab[id].second & 31;
                                    bool ok = true;
                                    for (int i = 0; i < 3; i++) {
                                        if (!vec_prop(xor_mask(Ls[li].v[i], xm), vr[i])) { ok = false; break; }
                                    }
                                    if (ok) {
                                        Gate full[7] = {Ls[li].g[0], Ls[li].g[1], Ls[li].g[2], gmid, r2, r1, r0};
                                        bool fullok = true;
                                        for (int x = 0; x < 32; x++) {
                                            Vec v = basis_vec(x);
                                            for (int q = 0; q < 7; q++) v = apply_gate(v, full[q].kind, full[q].c, full[q].t, full[q].pol);
                                            if (v.n != 1 || v.idx[0] != (g4(x) ^ xm)) { fullok = false; break; }
                                        }
                                        if (fullok) { total_hits++; cout << "HIT!! w0=" << w0 << " xm=" << xm << endl; }
                                        else total_fp++;
                                    }
                                }
                                id = ht_next[id];
                            }
                        }
                    }
                }
            }
            total_seqs++;
        } while (next_permutation(base.begin(), base.end()));
        cout << "Done w0=" << w0 << ": seqs=" << total_seqs << " hits=" << total_hits << " partial_fp=" << total_fp << endl;
    }
    assert(total_seqs == 2520 && total_hits == 0);
    cout << "PASS: FINAL seqs=" << total_seqs << " hits=" << total_hits << " partial_fp=" << total_fp << endl;
    return 0;
}
