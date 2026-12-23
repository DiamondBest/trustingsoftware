#include <cstdio>

 constexpr int somma(int n) {
    int s = 0;
    for (int i = 1; i <= n; ++i) s += i;
    return s;
}

int main() {
    constexpr int r = somma(10);
    std::printf("%d\n", r);
    return 0;
}
/*
int main() {
    int a = 5;
    std::printf("%d\n", a);
    return 0;
}*/
