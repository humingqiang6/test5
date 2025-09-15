#include <cassert>
#include "utils.h"

int main() {
    assert(square(0) == 0);
    assert(square(1) == 1);
    assert(square(5) == 25);
    assert(square(-3) == 9);
    return 0;
}