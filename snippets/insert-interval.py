# Insert Interval: add intervals that end before the new one,
# merge every overlapping interval, then add the rest.

def insert(intervals, new_interval):
    result = []
    start, end = new_interval
    i = 0
    while i < len(intervals) and intervals[i][1] < start:
        result.append(intervals[i])
        i += 1
    while i < len(intervals) and intervals[i][0] <= end:
        start = min(start, intervals[i][0])
        end = max(end, intervals[i][1])
        i += 1
    result.append([start, end])
    result.extend(intervals[i:])
    return result


if __name__ == "__main__":
    print(insert([[1, 3], [6, 9]], [2, 5]))  # [[1, 5], [6, 9]]
