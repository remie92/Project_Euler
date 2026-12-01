#include <stdint.h>
#include <stdio.h>

const uint32_t numbers_to_check = 525000;
uint64_t sum = 0;

uint32_t odd_numbers_to_check = numbers_to_check / 2;

int main(void) {
    for (uint32_t i = 0; i < odd_numbers_to_check; i++) {
        uint64_t number = (uint64_t)(i * 2) + 1;
        uint64_t square_number = number * number;
        sum += square_number;
    }
    printf("Answer: %llu\n", sum);
    return 0;
}
