
class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        result = []

        def backtrack(start, current, remaining):
            if remaining == 0:
                result.append(current[:])
                return

            for i in range(start, len(candidates)):

                # Skip duplicates at the same recursion level
                if i > start and candidates[i] == candidates[i - 1]:
                    continue

                # No need to continue if current number exceeds remaining
                if candidates[i] > remaining:
                    break

                current.append(candidates[i])

                # i + 1 ensures each element is used only once
                backtrack(i + 1, current, remaining - candidates[i])

                current.pop()

        backtrack(0, [], target)

        return result
