
class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        arr = []

        row = 0

        while row < numRows:
            nestedArr = []
            for col in range(row + 1):
                if col == 0 or col == row:
                    nestedArr.append(1)	
                else:
                    val = arr[row-1][col-1] + arr[row-1][col]
                    nestedArr.append(val)		
            arr.append(nestedArr)
            row +=1
        return arr

