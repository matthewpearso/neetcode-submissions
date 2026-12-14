

#    [3, 5]
# [2, 3]

# [1, 2]    [4, 5]
#     [2, 3]

# [1, 2] [3, 5]
#     [2, 3]


class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        for i in range(len(intervals)):
            # if new end not overlapping with start of current interval, append the new and add the remaining since they're valid and return
            if newInterval[1] < intervals[i][0]:
                res.append(newInterval)
                return res + intervals[i:]
            # if new start is not overlapping with end of current interval, append the current and continue
            elif newInterval[0] > intervals[i][1]:
                res.append(intervals[i])
            # else something is overlapping, merge
            else:
                newInterval = [min(newInterval[0], intervals[i][0]), max(newInterval[1], intervals[i][1])]
            
        res.append(newInterval)

        return res


            
            





                



