class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        passes = 0

        while(students):
            
            if (students[0] == sandwiches[0]):
                # if students wants the sandwich, remove both form list
                students.remove(students[0])
                sandwiches.remove(sandwiches[0])
                # reset passes
                passes = 0
            else:
                # if student does not want sandwich, move them to the end
                students.append(students[0])
                students.remove(students[0])
                # increase passes
                passes += 1
            if passes == len(students): 
                break
        return passes