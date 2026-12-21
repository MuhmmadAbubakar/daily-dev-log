// Binary search on a sorted vector.
// Returns the index of target, or -1 when it is not present.
// Time: O(log n). Space: O(1).
#include <vector>

int binarySearch(const std::vector<int>& nums, int target) {
  int left = 0;
  int right = static_cast<int>(nums.size()) - 1;
  while (left <= right) {
    int mid = left + (right - left) / 2;
    if (nums[mid] == target) return mid;
    if (nums[mid] < target) left = mid + 1;
    else right = mid - 1;
  }
  return -1;
}
