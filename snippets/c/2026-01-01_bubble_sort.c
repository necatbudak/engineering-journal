#include <stdio.h>

void sort(int *values, size_t n) {
    for (size_t i = 0; i < n; i++) {
        for (size_t j = 0; j + 1 < n - i; j++) {
            if (values[j] > values[j + 1]) {
                int tmp = values[j];
                values[j] = values[j + 1];
                values[j + 1] = tmp;
            }
        }
    }
}

int main(void) {
    int values[] = {9, 2, 7, 4, 1};
    sort(values, 5);
    for (size_t i = 0; i < 5; i++) printf("%d ", values[i]);
    putchar('\n');
    return 0;
}
/* Reviewed 2026-01-01 */
