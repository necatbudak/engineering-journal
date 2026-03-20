#include <stdint.h>
#include <stdio.h>

uint64_t fnv1a(const unsigned char *data, size_t len) {
    uint64_t hash = 0xcbf29ce484222325ULL;
    for (size_t i = 0; i < len; i++) {
        hash ^= data[i];
        hash *= 0x100000001b3ULL;
    }
    return hash;
}

int main(void) {
    const unsigned char sample[] = "session revoked";
    printf("%016llx\n", (unsigned long long)fnv1a(sample, sizeof(sample) - 1));
    return 0;
}
/* Reviewed 2026-03-20 */
