class Solution:
    def numDecodings(self, s: str) -> int:
        dp = [0] * (len(s))

        first = int(s[0])

        if first > 0:
            dp[0] = 1
        
        for i in range(1, len(s)):
            single = int(s[i])
            double = int(s[i-1:i+1])
            if single > 0:
                dp[i] += dp[i-1]
            if 10 <= double and double <= 26:
                if i >= 2:
                    dp[i] += dp[i-2]
                else:
                    dp[i] += 1
        return dp[-1]