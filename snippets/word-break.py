# Word break DP: dp[i] means s[:i] can be split into dictionary words.
# For each end position, try every start where dp[start] is true.

def word_break(s, words):
    word_set = set(words)
    dp = [False] * (len(s) + 1)
    dp[0] = True
    for end in range(1, len(s) + 1):
        for start in range(end):
            if dp[start] and s[start:end] in word_set:
                dp[end] = True
                break
    return dp[len(s)]

if __name__ == '__main__':
    print(word_break('leetcode', ['leet', 'code']))  # True
