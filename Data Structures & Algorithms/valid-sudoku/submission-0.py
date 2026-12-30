from collections import defaultdict
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        for i in range(9):
            seenRow = set()
            for j in range(9):
                if board[i][j] in seenRow:
                    return False
                if board[i][j] != '.':
                    seenRow.add(board[i][j])
        
        
        for i in range(9):
            seenCol = set()
            for j in range(9):
                if board[j][i] in seenCol:
                    return False
                if board[j][i] != '.':
                    seenCol.add(board[j][i])
        
        seenBox = defaultdict(set)
        for i in range(9):  
            for j in range(9):
                key = (i // 3, j // 3)
                if board[i][j] in seenBox[key]:
                    return False
                if board[i][j] != '.':
                    seenBox[key].add(board[i][j])
        return True
        


        