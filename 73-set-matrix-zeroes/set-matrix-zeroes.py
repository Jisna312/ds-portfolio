class Solution(object):
    def setZeroes(self, matrix):
        m,n = len(matrix), len(matrix[0])
        row_zero = False
        column_zero = False
        for i in range(n):
            if matrix[0][i]==0:
                row_zero = True
                break
        for j in range(m):
            if matrix[j][0]==0:
                column_zero =True
                break
        for i in range(1,n):
            for j in range(1,m):
                if matrix[j][i]==0:
                    matrix[0][i] = 0
                    matrix[j][0] =0
        #Adding zeroes
        for i in range(1,n):
            for j in range(1,m):
                if matrix[0][i]==0 or matrix[j][0]==0:
                    matrix[j][i] = 0
        if row_zero:
            for i in range(n):
                matrix[0][i]=0
        if column_zero:
            for j in range(m):
                matrix[j][0]=0
                    

        