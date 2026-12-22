class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        for i in range(len(board)):
            seen = set()
            for j in range(len(board[i])):
                if board[i][j] == '.':
                    continue
                if board[i][j] in seen:
                    return False
                seen.add(board[i][j])
        
        for i in range(len(board)):
            seen = set()
            for j in range(len(board[i])):
                if board[j][i] == '.':
                    continue
                if board[j][i] in seen:
                    return False
                seen.add(board[j][i])
        
        for s in range(9):
            seen = set()
            for i in range(3):
                for j in range(3):
                    r = (s // 3) * 3 + i
                    c = (s % 3) * 3 + j

                    if board[r][c] == '.':
                        continue
                    if board[r][c] in seen:
                        return False
                    seen.add(board[r][c])
        
        return True