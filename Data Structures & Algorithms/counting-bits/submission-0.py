class Solution:
    def countBits(self, n: int) -> List[int]:
        output = [0]
        offset = 1
        for i in range(1, n+1):
            if offset * 2 == i:
                offset = offset*2
            output.append(1 + output[i-offset])

        return output