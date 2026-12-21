// Supplement Z. Exact conic jets and four full-column-rank tests over F_17.
// C++17 and FLINT 3. This program does not need saved jet or matrix files.
#include <flint/nmod_poly.h>
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <stdexcept>
#include <utility>
#include <vector>

namespace {
using std::array;
using std::vector;
constexpr int prime = 17, order = 28000;
long prec = 1;

void require(bool ok, const char* message) {
    if (!ok) throw std::runtime_error(message);
}

// Truncated series. Addition preserves the current precision, which only grows.
struct Series {
    nmod_poly_t p;

    Series(int value = 0) {
        nmod_poly_init(p, prime);
        if (value % prime) nmod_poly_set_coeff_ui(p, 0, (value % prime + prime) % prime);
    }
    Series(const Series& a) : Series() { nmod_poly_set(p, a.p); }
    Series(Series&& a) noexcept : Series() { nmod_poly_swap(p, a.p); }
    ~Series() { nmod_poly_clear(p); }
    Series& operator=(Series a) {
        nmod_poly_swap(p, a.p);
        return *this;
    }
    int at(long k) const { return nmod_poly_get_coeff_ui(p, k); }
    Series inv() const {
        require(at(0), "division by a nonunit");
        Series z;
        nmod_poly_inv_series(z.p, p, prec);
        return z;
    }
    bool zero() const { return nmod_poly_is_zero(p); }
};

Series operator+(const Series& x, const Series& y) {
    Series z;
    nmod_poly_add(z.p, x.p, y.p);
    return z;
}

Series operator-(const Series& x, const Series& y) {
    Series z;
    nmod_poly_sub(z.p, x.p, y.p);
    return z;
}

Series operator*(const Series& x, const Series& y) {
    Series z;
    nmod_poly_mullow(z.p, x.p, y.p, prec);
    return z;
}

Series operator*(int x, const Series& y) {
    Series z;
    nmod_poly_scalar_mul_nmod(z.p, y.p, (x % prime + prime) % prime);
    return z;
}

Series cube(const Series& x) { return x*x*x; }
Series sixth(const Series& x) { Series y = cube(x); return y*y; }
using Tuple = array<Series, 7>;
using Matrix = array<array<Series, 8>, 7>;

// Seven evaluations at distinct squares. The last column is minus the residual.
Matrix linearize(const Series& d, const Tuple& v) {
    const auto& [a, e, c, g, f, i, h] = v;
    Matrix m;
    for (int k = 0; k < 7; ++k) {
        int x = k*k;
        Series w[6] = {a+(k+x), a+(x-k), e+k*d+x*c, e-k*d+x*c, g+x*f, i+x*h};
        Series deriv[6], sum = 0, prod = 1;
        for (int j = 0; j < 6; ++j) {
            Series q2 = w[j]*w[j], q3 = q2*w[j], z = 1;
            sum = sum+q3*q3;
            prod = prod*w[j];
            for (int l = 0; l < 6; ++l) if (l != j) z = z*w[l];
            deriv[j] = 6*(q2*q3)-10*z;
        }
        m[k] = {deriv[0]+deriv[1], deriv[2]+deriv[3], x*(deriv[2]+deriv[3]),
                deriv[4], x*deriv[4], deriv[5], x*deriv[5], 10*prod-sum};
    }
    return m;
}

Tuple solve(Matrix m) {
    Tuple ans;
    for (int j = 0; j < 7; ++j) {
        int p = j;
        while (p < 7 && !m[p][j].at(0)) ++p;
        require(p < 7, "singular marked Jacobian");
        std::swap(m[p], m[j]);
        Series scale = m[j][j].inv();
        for (int k = j+1; k <= 7; ++k) m[j][k] = m[j][k]*scale;
        for (int i = j+1; i < 7; ++i)
            for (int k = j+1; k <= 7; ++k) m[i][k] = m[i][k]-m[i][j]*m[j][k];
    }
    for (int j = 6; j >= 0; --j) {
        ans[j] = m[j][7];
        for (int k = j+1; k < 7; ++k) ans[j] = ans[j]-m[j][k]*ans[k];
    }
    return ans;
}

std::pair<Series, Series> branch() {
    Series d = 2, t;
    Tuple v = {9, 2, 1, 12, 3, 15, 6};
    for (const auto& row : linearize(d, v)) require(row[7].zero(), "initial conic");
    nmod_poly_set_coeff_ui(t.p, 1, 1);
    while (prec < order) {
        prec = std::min(2*prec, long(order));
        Series D = sixth(d);
        d = d-(D*(D-t)+1)*d*(6*(D*(2*D-t))).inv();
        Tuple delta = solve(linearize(d, v));
        for (int j = 0; j < 7; ++j) v[j] = v[j]+delta[j];
    }
    Series D = sixth(d);
    require(d.at(0) == 2 && (D+D.inv()-t).zero(), "base equation");
    const auto& [a, e, c, g, f, i, h] = v;
    // Recheck the sextic at all field inputs directly, independently of the Jacobian.
    for (int k = 0; k < prime; ++k) {
        Series u = a+k*k, w = e+(k*k)*c, z = k*d, x = g+(k*k)*f, y = i+(k*k)*h;
        Series lhs = sixth(u+k)+sixth(u-k)+sixth(w+z)+sixth(w-z)+sixth(x)+sixth(y);
        Series rhs = 10*(u*u-k*k)*(w*w-z*z)*x*y;
        require((lhs-rhs).zero(), "full conic equation");
    }
    Series q = (g*h-f*i)*(a*c-e).inv();
    require(q.at(0) == 16, "Plucker quotient");
    std::printf("Conic and base equations verified to order %d.\n", order);
    return {d, q};
}

int inverse(int x) {
    for (int i = 1; i < prime; ++i) if (i*x % prime == 1) return i;
    throw std::runtime_error("zero pivot");
}

using Byte = std::uint8_t;
void add_multiple(Byte* dst, const Byte* src, int factor, int size) {
    for (int i = 0; i < size; ++i) {
        // The intermediate is at most 272. Use 16 = -1 modulo 17.
        std::uint16_t v = dst[i]+factor*src[i];
        std::uint16_t reduced = (v & 15)+17-(v >> 4);
        dst[i] = reduced >= 17 ? reduced-17 : reduced;
    }
}

// One row per generator f, representing f, t f, ... up to its shift count.
// A pivot of largest active count can eliminate every nonzero constant
// without crossing a degree bound. See Supplement Z for the induction.
int deficiency(const vector<Series>& powers, const Series& d, int r, int sign,
               int a, int b, int expected, bool duplicate = false) {
    int center = a/2;
    Series d3 = cube(d), id3 = d3.inv(), D = d3*d3, iD = id3*id3;
    Series plus = d3+id3, minus = d3-id3, alternating = D-iD;
    vector<int> count, offset;
    vector<vector<Byte>> mat;
    int columns = 0;
    for (int j = 0; j <= b; ++j) {
        int eps = (j%2) ? -sign : sign;
        int phase = (r+3*j-center+6*a)%6;
        require(phase == 0 || phase == 3, "character");
        int height = (center-phase)/6+1-(phase == 0 && eps < 0);
        if (!height) continue;
        Series f = phase == 3 ? (eps > 0 ? plus : minus)*powers[j]
                              : (eps > 0 ? powers[j] : alternating*powers[j]);
        mat.emplace_back(order);
        for (int k = 0; k < order; ++k) mat.back()[k] = f.at(k);
        count.push_back(height);
        offset.push_back(0);
        columns += height;
    }
    if (duplicate) mat[1] = mat[0];
    require(columns == expected && columns <= order, "column count");
    int rank = 0, rows = int(count.size());
    for (int k = 0; k < order && rank < columns; ++k) {
        int p = -1;
        for (int j = 0; j < rows; ++j)
            if (count[j] && mat[j][offset[j]] && (p < 0 || count[p] < count[j])) p = j;
        if (p < 0) {
            for (int j = 0; j < rows; ++j) if (count[j]) ++offset[j];
            continue;
        }
        const Byte* src = mat[p].data()+offset[p];
        int inv = inverse(src[0]);
        for (int j = 0; j < rows; ++j) if (j != p && count[j]) {
            Byte* dst = mat[j].data()+offset[j];
            if (dst[0]) add_multiple(dst, src, 17-inv*dst[0]%17, order-k);
            require(dst[0] == 0, "elimination");
            ++offset[j];
        }
        --count[p];
        ++rank;
    }
    std::printf("%s r=%d sign=%+d rank=%d columns=%d\n",
                duplicate ? "Control" : "Test", r, sign, rank, columns);
    std::fflush(stdout);
    return columns-rank;
}
}  // namespace

int main() {
    for (int s = 1; s <= 16; ++s) for (int x = 0; x <= 16; ++x)
        for (int y = 0; y <= 16; ++y) {
            Byte a = x, b = y;
            add_multiple(&a, &b, s, 1);
            require(a == (x+s*y)%17, "residue arithmetic");
        }
    auto [d, q] = branch();
    vector<Series> powers{1};
    for (int j = 1; j <= 328; ++j) powers.emplace_back(powers.back()*q);
    require(deficiency(powers, d, 0, 1, 18, 6, 11, true) == 1, "negative control");
    // Run in the reverse character order from the exploratory calculation.
    const int sizes[2][2] = {{27636, 27472}, {27471, 27636}};
    for (int r : {3, 0}) for (int sign : {1, -1}) {
        int cols = sizes[r/3][(sign+1)/2];
        require(deficiency(powers, d, r, sign, 1002, 328, cols) == 0, "dependent columns");
    }
    std::puts("Four conic character spaces verified.");
}
