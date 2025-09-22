import random

def print_grid(grid, pre_filled):
    """Display the Sudoku grid with coordinates"""
    print("\n    A B C   D E F   G H I")
    print("  +-------+-------+-------+")
    for i, row in enumerate(grid):
        if i > 0 and i % 3 == 0:
            print("  +-------+-------+-------+")
        
        print(f"{i+1} |", end="")
        for j, num in enumerate(row):
            if j > 0 and j % 3 == 0:
                print(" |", end="")
            
            if pre_filled[i][j]:  # Pre-filled cells shown normally
                print(f" {num}", end="")
            elif grid[i][j] != 0:  # User-filled cells shown differently
                print(f" {num}", end="")
            else:  # Empty cells shown as dots
                print(" .", end="")
        print(" |")
    print("  +-------+-------+-------+")
    print()

def is_valid(board, row, col, num):
    """Check if placing num at (row, col) is valid"""
    # Check row for duplicates
    for i in range(9):
        if board[row][i] == num:
            return False
    
    # Check column for duplicates
    for i in range(9):
        if board[i][col] == num:
            return False
    
    # Check 3x3 subgrid for duplicates
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if board[i][j] == num:
                return False
    return True

def solve(board):
    """Solve Sudoku using backtracking"""
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                # Try numbers 1-9 in random order for variety
                numbers = list(range(1, 10))
                random.shuffle(numbers)
                for num in numbers:
                    if is_valid(board, row, col, num):
                        board[row][col] = num
                        if solve(board):
                            return True
                        board[row][col] = 0
                return False
    return True

def generate_sudoku(difficulty="medium"):
    """Generate a Sudoku puzzle with given difficulty"""
    grid = [[0] * 9 for _ in range(9)]
    pre_filled = [[False] * 9 for _ in range(9)]
    
    # Create a complete solution
    solve(grid)
    
    # Determine how many cells to remove based on difficulty
    difficulties = {
        "easy": 35,    # Remove 35 cells (46 given)
        "medium": 45,  # Remove 45 cells (36 given)
        "hard": 55     # Remove 55 cells (26 given)
    }
    cells_to_remove = difficulties.get(difficulty, 45)
    
    # Remove numbers to create the puzzle
    positions = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(positions)
    
    for i in range(cells_to_remove):
        row, col = positions[i]
        grid[row][col] = 0
    
    # Mark remaining cells as pre-filled
    for row in range(9):
        for col in range(9):
            if grid[row][col] != 0:
                pre_filled[row][col] = True
    
    return grid, pre_filled

def get_user_input(grid, pre_filled):
    """Get and validate user input"""
    while True:
        user_input = input("\nEnter move (e.g., 'A1 5' or 'a1 5'), 'hint', 'clear A1', or 'quit': ").strip()
        
        # Check for exit commands (case-insensitive)
        if user_input.lower() in ["exit", "quit", "q", "ex", "e"]:
            return "exit", None, None
        
        if user_input.lower() == "hint":
            return "hint", None, None
        
        # Handle clear command
        if user_input.lower().startswith("clear "):
            parts = user_input.split()
            if len(parts) == 2:
                position = parts[1].lower()
                if len(position) == 2 and position[0] in "abcdefghi" and position[1] in "123456789":
                    col = ord(position[0].upper()) - ord('A')
                    row = int(position[1]) - 1
                    if not pre_filled[row][col]:
                        return "clear", row, col
                    else:
                        print("Cannot clear a pre-filled cell!")
                        continue
            print("Invalid clear command. Use format: 'clear A1'")
            continue
        
        # Parse regular move input
        parts = user_input.lower().replace(",", "").split()
        
        if len(parts) != 2:
            print("Invalid input. Use format: 'A1 5' (column-row number)")
            continue
        
        position, number = parts[0], parts[1]
        
        # Validate position
        if len(position) != 2 or position[0] not in "abcdefghi" or position[1] not in "123456789":
            print("Invalid position. Use format like A1, B5, etc.")
            continue
        
        # Validate number
        try:
            number = int(number)
            if number < 1 or number > 9:
                print("Number must be between 1 and 9.")
                continue
        except ValueError:
            print("Invalid number. Please enter a number between 1 and 9.")
            continue
        
        # Convert to array indices (FIX: letter is column, number is row)
        col = ord(position[0].upper()) - ord('A')
        row = int(position[1]) - 1
        
        return "move", (row, col, number), None

def get_hint(grid, solution):
    """Find an empty cell and provide a hint"""
    empty_cells = [(r, c) for r in range(9) for c in range(9) if grid[r][c] == 0]
    if empty_cells:
        row, col = random.choice(empty_cells)
        # Create a complete solution to get the correct number
        temp_grid = [row[:] for row in grid]
        solve(temp_grid)
        col_letter = chr(col + ord('A'))
        return f"Try placing {temp_grid[row][col]} at {col_letter}{row+1}"
    return "No hints available - puzzle is complete!"

def main():
    print("=" * 40)
    print("       SUDOKU PUZZLE GAME")
    print("=" * 40)
    
    # Let user choose difficulty
    print("\nSelect difficulty:")
    print("1. Easy (46 given numbers)")
    print("2. Medium (36 given numbers)")
    print("3. Hard (26 given numbers)")
    
    choice = input("Enter choice (1-3): ").strip()
    difficulty_map = {"1": "easy", "2": "medium", "3": "hard"}
    difficulty = difficulty_map.get(choice, "medium")
    
    print(f"\nStarting {difficulty.upper()} puzzle...")
    sudoku_grid, pre_filled = generate_sudoku(difficulty)
    
    # Keep a solution for hints
    solution = [row[:] for row in sudoku_grid]
    solve(solution)
    
    print("\nInstructions:")
    print("- Enter moves as 'column-row number' (e.g., 'A1 5' or 'a1 5')")
    print("- Type 'hint' for a suggestion")
    print("- Type 'clear A1' to clear a cell")
    print("- Type 'q', 'quit', or 'exit' to quit")
    
    print_grid(sudoku_grid, pre_filled)
    moves_made = 0
    
    while True:
        action, data, _ = get_user_input(sudoku_grid, pre_filled)
        
        if action == "exit":
            print("\nThanks for playing! Goodbye!")
            break
        
        elif action == "hint":
            hint = get_hint(sudoku_grid, solution)
            print(f"\n💡 Hint: {hint}")
            continue
        
        elif action == "clear":
            row, col = data
            if sudoku_grid[row][col] != 0:
                sudoku_grid[row][col] = 0
                print(f"Cleared {chr(col + ord('A'))}{row+1}")
                print_grid(sudoku_grid, pre_filled)
            else:
                print("Cell is already empty!")
            continue
        
        elif action == "move":
            row, col, num = data
            
            # Check if cell is pre-filled
            if pre_filled[row][col]:
                print(f"❌ Cell {chr(col + ord('A'))}{row+1} is pre-filled with {sudoku_grid[row][col]}. Try a different cell.")
                continue
            
            # Validate the move
            temp_value = sudoku_grid[row][col]
            sudoku_grid[row][col] = 0  # Temporarily clear to check validity
            
            if not is_valid(sudoku_grid, row, col, num):
                sudoku_grid[row][col] = temp_value  # Restore previous value
                print(f"❌ Invalid move! {num} can't go in {chr(col + ord('A'))}{row+1} (conflicts with existing numbers).")
                continue
            
            # Update the grid
            sudoku_grid[row][col] = num
            moves_made += 1
            print(f"✓ Placed {num} at {chr(col + ord('A'))}{row+1}")
            print_grid(sudoku_grid, pre_filled)
            
            # Check if puzzle is solved
            if all(sudoku_grid[row][col] != 0 for row in range(9) for col in range(9)):
                print("\n" + "🎉" * 20)
                print(f"CONGRATULATIONS! You solved the {difficulty.upper()} Sudoku in {moves_made} moves!")
                print("🎉" * 20)
                break

if __name__ == "__main__":
    main()
