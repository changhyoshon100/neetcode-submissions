class Solution:
    def dividePlayers(self, skill: List[int]) -> int:
        half = sum(skill) // 2
        mp = defaultdict(int)
        skill.sort()

        l = 0
        val = 0
        r = len(skill) - 1
        res = 0
        sum_set = set()
        while l <= r:
            val += (skill[l] * skill[r])
            res += val
            sum_set.add(skill[l] + skill[r])
            l += 1
            r -= 1
            val = 0
        # print(sum_set, res)
        return res if len(sum_set) == 1 else -1
            