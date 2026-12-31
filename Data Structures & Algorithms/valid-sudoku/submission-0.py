class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        row_sets = [set() for _ in range(9)]
        col_sets = [set() for _ in range(9)]
        box_sets = [set() for _ in range(9)]

        for row in range(len(board)):
            for col in range(len(board[0])):
                
                if board[row][col] == '.':
                    continue
                
                num = board[row][col]

                box = (row // 3) * 3 + col // 3

                if (num in row_sets[row]
                    or num in col_sets[col]
                    or num in box_sets[box]):
                    return False
                
                row_sets[row].add(num)
                col_sets[col].add(num)
                box_sets[box].add(num)
        
        return True