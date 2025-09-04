#include <stdio.h>

int mcd(int a, int b) {
    if (b == 0)
        return a;
    return mcd(b, a % b);
}

int main() {
    int x, y;
    printf("Ingrese dos numeros: ");
    scanf("%d %d", &x, &y);
    printf("El MCD de %d y %d es %d\n", x, y, mcd(x, y));
    return 0;
}

