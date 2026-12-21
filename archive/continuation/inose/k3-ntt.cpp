#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>

constexpr int p = 19;

struct Field {
    int degree;
    int order = 1;
    std::array<int, 4> modulus{};
    std::vector<int> powers;
    std::vector<int> index;

    explicit Field(int n) : degree(n) {
        for (int i = 0; i < n; ++i) order *= p;
        if (n == 2 || n == 3) modulus[0] = 17;
        if (n == 4) {
            modulus[0] = 8;
            modulus[1] = 1;
        }
        for (int candidate = 2; candidate < order; ++candidate) {
            powers.assign(order - 1, 0);
            index.assign(order, -1);
            int x = 1;
            int k = 0;
            while (index[x] < 0 && k < order - 1) {
                index[x] = k;
                powers[k++] = x;
                x = polynomial_product(x, candidate);
                if (x == 0) throw std::logic_error("field zero divisors");
            }
            if (k == order - 1 && x == 1) return;
        }
        throw std::logic_error("no primitive element");
    }

    int polynomial_product(int a, int b) const {
        std::array<int, 4> x{}, y{};
        std::array<int, 7> z{};
        for (int i = 0; i < degree; ++i) {
            x[i] = a % p;
            y[i] = b % p;
            a /= p;
            b /= p;
        }
        for (int i = 0; i < degree; ++i)
            for (int j = 0; j < degree; ++j) z[i+j] += x[i] * y[j];
        for (int k = 2*degree-2; k >= degree; --k) {
            int coeff = z[k] % p;
            for (int j = 0; j < degree; ++j)
                z[k-degree+j] -= coeff * modulus[j];
        }
        int result = 0;
        for (int k = degree-1; k >= 0; --k)
            result = p*result + (z[k]%p+p)%p;
        return result;
    }

    int add(int a, int b) const {
        int result = 0;
        int place = 1;
        for (int i = 0; i < degree; ++i) {
            result += ((a%p+b%p)%p)*place;
            a /= p;
            b /= p;
            place *= p;
        }
        return result;
    }

    int multiply(int a, int b) const {
        if (a == 0 || b == 0) return 0;
        return powers[(index[a]+index[b])%(order-1)];
    }

    int negate(int a) const { return multiply(p-1, a); }

    int inverse(int a) const {
        if (!a) throw std::logic_error("zero inverse");
        return powers[(order-1-index[a])%(order-1)];
    }

    int character(int a) const {
        if (!a) return 0;
        return index[a]%2 ? -1 : 1;
    }
};

int power_mod(int a, int e, int mod) {
    std::int64_t result = 1;
    std::int64_t base = a;
    for (; e; e /= 2) {
        if (e%2) result = result * base % mod;
        base = base * base % mod;
    }
    return result;
}

bool prime(int n) {
    if (n < 2) return false;
    for (int k = 2; k*k <= n; ++k)
        if (n%k == 0) return false;
    return true;
}

void transform(std::vector<int>& values, int root, int mod) {
    std::array<std::array<int,p>,p> matrix{};
    for (int i = 0; i < p; ++i)
        for (int j = 0; j < p; ++j)
            matrix[i][j] = power_mod(root, i*j, mod);
    for (int stride = 1; stride < int(values.size()); stride *= p) {
        for (int base = 0; base < int(values.size()); base += p*stride) {
            for (int offset = 0; offset < stride; ++offset) {
                std::array<int,p> input{};
                for (int j = 0; j < p; ++j)
                    input[j] = values[base+offset+j*stride];
                for (int i = 0; i < p; ++i) {
                    std::int64_t total = 0;
                    for (int j = 0; j < p; ++j)
                        total += std::int64_t(matrix[i][j])*input[j];
                    values[base+offset+i*stride] = total%mod;
                }
            }
        }
    }
}

std::vector<int> character_sums(const Field& f) {
    int mod = p*((2*f.order)/p+1)+1;
    while (!prime(mod)) mod += p;
    int root = 1;
    for (int b = 2; root == 1; ++b) root = power_mod(b,(mod-1)/p,mod);
    std::vector<int> A(f.order), B(f.order);
    for (int d = 0; d < f.order; ++d) {
        B[d] = (f.character(d)+mod)%mod;
        if (d == 0) continue;
        int b = f.add(d, 10);
        int nd = f.negate(f.multiply(d, f.multiply(b, b)));
        A[nd] = (A[nd]+f.character(d)+mod)%mod;
    }
    transform(A, root, mod);
    transform(B, root, mod);
    for (int i = 0; i < f.order; ++i)
        A[i] = std::int64_t(A[i])*B[i]%mod;
    transform(A, power_mod(root, mod-2, mod), mod);
    int normalized = power_mod(f.order, mod-2, mod);
    std::vector<int> trace(f.order);
    trace[0] = -1;
    for (int c = 1; c < f.order; ++c) {
        int x = std::int64_t(A[f.multiply(4,c)])*normalized%mod;
        if (x > mod/2) x -= mod;
        trace[c] = 1+x;
    }
    return trace;
}

void validate(const Field& f, const std::vector<int>& trace) {
    std::vector<int> sample;
    for (int c = 0; c < std::min(f.order, 38); ++c) sample.push_back(c);
    if (f.order > 38)
        for (int i = 1; i < 10; ++i) sample.push_back((f.order-1)*i/10);
    for (int c : sample) {
        int sum = 0;
        for (int x = 0; x < f.order; ++x) {
            int b = f.add(f.multiply(10,x),c);
            int cube = f.multiply(x, f.multiply(x,x));
            sum += f.character(f.add(f.multiply(b,b), f.multiply(4,cube)));
        }
        if (sum != trace[c]) throw std::logic_error("independent direct sum mismatch");
    }
}

int main() {
    // All nondegenerate choices of z0 in the prime field are printed.
    const int alpha = 2;
    for (int n = 1; n <= 4; ++n) {
        const Field f(n);
        auto trace = character_sums(f);
        validate(f, trace);
        for (int z = 1; z < p; ++z) {
            int A = f.add(z, f.inverse(z));
            int numerator = f.add(1, f.negate(f.multiply(alpha,z)));
            int denom = f.add(z, f.negate(alpha));
            if (!A || !numerator || !denom) continue;
            int L = f.multiply(numerator, f.inverse(denom));
            if (L == 1 || L == p-1) continue;
            int inverse_L = f.inverse(L);
            std::int64_t sum = 0;
            int c_zero = 0;
            int c_nodal = 0;
            int cstar = f.multiply(1000%p,f.inverse(27%p));
            for (int s = 1; s < f.order; ++s) {
                int inv_s = f.inverse(s);
                int x = f.add(s,inv_s);
                int y = f.add(f.multiply(f.multiply(s,s),inverse_L),
                              f.multiply(f.multiply(inv_s,inv_s),L));
                int c = f.multiply(A,f.add(x,f.negate(y)));
                c_zero += c == 0;
                c_nodal += c == cstar;
                sum += trace[c];
            }
            std::cout << n << ' ' << z << ' ' << A << ' ' << L << ' '
                      << sum << ' ' << c_zero << ' ' << c_nodal << '\n';
        }
    }
}
