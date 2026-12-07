class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        res = n = len(students)
        q = deque(students)

        for sandwich in sandwiches:
            i = 0
            while i < n and q[0] != sandwich:
                student = q.popleft()
                q.append(student)
                i += 1

            if q[0] == sandwich:
                q.popleft()
                res -= 1
            else:
                break
                
        return res