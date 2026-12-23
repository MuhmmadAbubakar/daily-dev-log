// Fibonacci with memoization: O(n) time instead of exponential.
#include <iostream>
#include <unordered_map>
using namespace std;

long long fib(int n, unordered_map<int, long long>& memo) {
    if (n < 2) return n;
    auto it = memo.find(n);
    if (it != memo.end()) return it->second;
    long long result = fib(n - 1, memo) + fib(n - 2, memo);
    memo[n] = result;
    return result;
}

int main() {
    unordered_map<int, long long> memo;
    cout << fib(50, memo) << '\n'; // 12586269025
}
