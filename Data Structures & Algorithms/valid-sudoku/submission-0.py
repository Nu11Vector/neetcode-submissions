class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check rows
        for i in range(9):
            temp_row = ["1","2","3","4","5","6","7","8","9"]
            for j in range(9):
                if board[i][j] != ".":
                    if board[i][j] in temp_row:
                        temp_row.remove(board[i][j])
                    else:
                        return False

        # check columns
        for j in range(9):
            temp_col = ["1","2","3","4","5","6","7","8","9"]
            for i in range(9):
                if board[i][j] != ".":
                    if board[i][j] in temp_col:
                        temp_col.remove(board[i][j])
                    else:
                        return False

        # check 3x3 boxes (this is what your original code was missing)
        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                temp_box = ["1","2","3","4","5","6","7","8","9"]
                for i in range(3):
                    for j in range(3):
                        val = board[box_row + i][box_col + j]
                        if val != ".":
                            if val in temp_box:
                                temp_box.remove(val)
                            else:
                                return False

        return True

            
                
                
        