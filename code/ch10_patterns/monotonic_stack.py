"""Pattern 5: monotonic stack. Worked problem: Daily Temperatures."""


def daily_temperatures(temps):
    """For each day, return the wait until a warmer day, or 0 if none."""
    answer = [0] * len(temps)
    stack = []                      # indices of days still waiting
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            answer[j] = i - j
        stack.append(i)
    return answer
