"""Days to wait for a warmer temperature, using a decreasing stack."""

def daily_temperatures(temps):
    answer = [0] * len(temps)
    stack = []  # indices with decreasing temperatures
    for i, temp in enumerate(temps):
        while stack and temps[stack[-1]] < temp:
            prev = stack.pop()
            answer[prev] = i - prev
        stack.append(i)
    return answer

# Each index is pushed and popped once, so this is O(n).
