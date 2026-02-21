#include <stdio.h>
#include <string.h>

void reverse(char *s) {
    size_t left = 0;
    size_t right = strlen(s);
    while (left + 1 < right) {
        right--;
        char tmp = s[left];
        s[left] = s[right];
        s[right] = tmp;
        left++;
    }
}

int main(void) {
    char word[] = "timeline";
    reverse(word);
    puts(word);
    return 0;
}
/* Reviewed 2026-02-21 */
