class Solution:
    def dividePlayers(self, skill: List[int]) -> int:
        numOfTeam = len(skill) / 2
        remain = len(skill) % 2

        if remain != 0: return -1
        target = sum(skill) / numOfTeam

        skill.sort()
        hashMap = defaultdict(int)
        l = 0
        r = len(skill) - 1
        res = 0
        while l <= r:
            if skill[l] + skill[r] == target:
                res += (skill[l] * skill[r])
            else:
                return -1
            r -= 1
            l += 1
        return res
        