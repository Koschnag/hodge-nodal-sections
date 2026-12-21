// Direct point counts for the Dwork quotient torus over F_p and F_(p^2).
// The two histograms store triples of nonzero elements with sum zero or one,
// classified by the discrete logarithm of their product. No PARI routines.
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>

using Integer = std::int64_t;

class Field {
public:
    const int p, q;
    std::vector<int> logarithm;
    Field(int prime, int degree) : p(prime), q(degree == 1 ? p : p*p), logarithm(q, -1) {
        nonsquare = 2;
        while (is_square(nonsquare)) ++nonsquare;
        for (int g = 1; g < q; ++g) {
            int value = 1, order = 0;
            do {
                value = multiply(value,g);
                ++order;
            } while (value != 1);
            if (order != q-1) continue;
            value = 1;
            for (int j=0; j<q-1; ++j) {
                logarithm[value]=j;
                value=multiply(value,g);
            }
            return;
        }
        throw std::runtime_error("missing primitive element");
    }
    int subtract(int x,int y) const {
        return (x%p-y%p+p)%p + p*((x/p-y/p+p)%p);
    }
private:
    int nonsquare{};
    bool is_square(int n) const {
        for (int i=1;i<p;++i) if ((i*i)%p==n) return true;
        return false;
    }
    int multiply(int x,int y) const {
        const int a=x%p,b=x/p,c=y%p,d=y/p;
        return (a*c+nonsquare*b*d)%p + p*((a*d+b*c)%p);
    }
};

Integer count_trace(int p,int degree) {
    Field field(p,degree);
    const int q=field.q,n=q-1;
    const auto &log=field.logarithm;
    std::vector<Integer> zero(n),one(n);
    for (int x=1;x<q;++x) {
        const int neg=field.subtract(0,x), complement=field.subtract(1,x);
        for (int y=1;y<q;++y) {
            const int z0=field.subtract(neg,y),z1=field.subtract(complement,y);
            const int pair=log[x]+log[y];
            if (z0) ++zero[(pair+log[z0])%n];
            if (z1) ++one[(pair+log[z1])%n];
        }
    }
    auto row = [&](int sum,int residue) {
        if (!sum) return zero[residue];
        return one[(residue+3*n-3*log[sum])%n];
    };
    Integer count=0;
    for (int s=0;s<q;++s) {
        const int complement=field.subtract(10%p,s);
        for (int b=0;b<n;++b)
            count+=row(s,b)*row(complement,(n-b)%n);
    }
    // The four selected primes give n<=5328, hence n^5 < 2^63-1.
    Integer fifth=n;
    for (int i=1;i<5;++i) fifth*=n;
    if ((fifth+1)%q!=0) throw std::runtime_error("non-integral toric correction");
    const Integer trace=count-(fifth+1)/q;
    std::cout << p << " " << degree << " " << count << " " << trace << "\n";
    return trace;
}

int main() {
    for (int p : {17,31,59,73}) {
        const Integer a=count_trace(p,1),b=count_trace(p,2);
        const Integer s=Integer(p)*p;
        if ((a*a-b)%2) return EXIT_FAILURE;
        // rank five, determinant +p^10 at these split primes.
        const Integer c=(a*a-b)/2;
        const Integer numerator=2*(s*s+s*a+c);
        std::cout << "minus " << p << " " << numerator << "/" << s*s << "\n";
        if (!numerator) return EXIT_FAILURE;
    }
}
