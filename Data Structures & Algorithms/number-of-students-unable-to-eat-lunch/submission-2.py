class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        count = {}

        for s in students:
            count[s] = 1 + count.get(s, 0)

        for s in sandwiches:
            if count.get(s) and count[s] != 0:
                count[s] -= 1
            else:
                break
        return sum(count.values())
