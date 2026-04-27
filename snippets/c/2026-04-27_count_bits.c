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
    printf("%u\n", popcount(116u));
    return 0;
}
/* Reviewed 2026-04-27 */
