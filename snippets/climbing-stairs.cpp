// Climbing stairs: ways(n) = ways(n-1) + ways(n-2).
// Keep only the last two values, so memory stays O(1).
#include <iostream>

int climbStairs(int n) {
    int prev = 1, curr = 1;
    for (int i = 2; i <= n; ++i) {
        int next = prev + curr;
        prev = curr;
        curr = next;
    }
    return curr;
}

int main() {
    std::cout << climbStairs(5) << std::endl;  // 8
    return 0;
}
