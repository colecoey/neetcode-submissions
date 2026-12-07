class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        res = len(students)
        count1 = 0
        count0 = 0

        for s in students:
            if s == 1:
                count1 += 1
            else:
                count0 += 1

        for s in sandwiches:
            if s == 1 and count1 != 0:
                count1 -= 1
            elif s == 0 and count0 != 0:
                count0 -= 1
            else:
                break
        return count1 + count0
