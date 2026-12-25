// Search insert position in a sorted array.
// Binary search where the left bound ends is the insert index,
// whether or not the target was found.
// Time: O(log n). Space: O(1).
#include <iostream>
#include <vector>

int searchInsert(const std::vector<int>& nums, int target) {
    int lo = 0;
    int hi = static_cast<int>(nums.size()) - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (nums[mid] == target) return mid;
        if (nums[mid] < target) lo = mid + 1;
        else hi = mid - 1;
    }
    return lo;
}

int main() {
    std::vector<int> nums = {1, 3, 5, 6};
    std::cout << searchInsert(nums, 5) << "\n";  // 2
    std::cout << searchInsert(nums, 2) << "\n";  // 1
    std::cout << searchInsert(nums, 7) << "\n";  // 4
    return 0;
}
