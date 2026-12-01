#include <stdint.h>
#include <stdio.h>

uint16_t below_number = 1000;

uint64_t sum = 0;

int main(void) {
    for (uint16_t i = 1; i < below_number; i++) {
        if (i % 5 == 0 || i % 3 == 0) {
            sum += (uint64_t)(i);
        }
    }
    printf("Answer: %llu\n", sum);
    return 0;
}
