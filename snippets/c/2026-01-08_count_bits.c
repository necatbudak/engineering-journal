#include <stdio.h>

unsigned int popcount(unsigned int value) {
    unsigned int count = 0;
    while (value) {
        count += value & 1u;
        value >>= 1;
    }
    return count;
}

int main(void) {
    printf("%u\n", popcount(247u));
    return 0;
}
/* Reviewed 2026-01-08 */
