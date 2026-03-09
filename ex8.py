#############################################################
# FILE : ex8.py
# WRITER : Karin Malka
# EXERCISE : intro2cs2 ex 2024
# DESCRIPTION: Writing functions by using Backtracking:
# Functions: max_seen_cells, is_even, log_mult, is_power, reverse, play_hanoi,
# number_of_ones, compare_2d_lists, magic_list.
#############################################################


from typing import List, Tuple, Set, Optional


# We define the types of a partial picture and a constraint (for type checking).
Picture = List[List[int]]
Constraint = Tuple[int, int, int]


def max_seen_cells(picture: Picture, row: int, col: int) -> int:
    """This function that receives a partial image and a position on it,
    and returns the number of "visible" matches from the cell at this
    location if all unknown matches count as white."""

    if picture[row][col] == 0:
        return 0
    count = -3
    # Check visible cells downwards
    for row1 in range(row, len(picture)):
        if picture[row1][col] == 0:
            break
        else:
            count += 1
    # Check visible cells upwards
    for row1 in range(row, -1, -1):
        if picture[row1][col] == 0:
            break
        else:
            count += 1
    # Check visible cells to the right
    for col1 in range(col, len(picture[0])):
        if picture[row][col1] == 0:
            break
        else:
            count += 1
    # Check visible cells to the left
    for col1 in range(col, -1, -1):
        if picture[row][col1] == 0:
            break
        else:
            count += 1

    return count


def min_seen_cells(picture: Picture, row: int, col: int) -> int:
    """This function that receives a partial image and a position on it,
    and returns the number of "visible" matches from the cell at this
    position if all unknown cells are considered black"""

    if picture[row][col] == 0:
        return 0
    if picture[row][col] == -1:
        return 0
    count = -3
    # Check visible cells downwards
    for row1 in range(row, len(picture)):
        if picture[row1][col] == 0:
            break
        elif picture[row1][col] == -1:
            break
        else:
            count += 1
    # Check visible cells upwards
    for row1 in range(row, -1, -1):
        if picture[row1][col] == 0:
            break
        elif picture[row1][col] == -1:
            break
        else:
            count += 1
    # Check visible cells to the right
    for col1 in range(col, len(picture[0])):
        if picture[row][col1] == 0:
            break
        elif picture[row][col1] == -1:
            break
        else:
            count += 1
    # Check visible cells to the left
    for col1 in range(col, -1, -1):
        if picture[row][col1] == 0:
            break
        elif picture[row][col1] == -1:
            break
        else:
            count += 1

    return count


def check_constraints(picture: Picture, constraints_set: Set[Constraint]) -> int:
    """This function that receives a partial image and a set of constraints,
    and returns an integer between 0 and 2 indicating success
    in satisfying the constraints in the partial image"""
    flag = 1
    # Iterate through each constraint in the constraints_set
    for row, col, seen in constraints_set:
        minimum = min_seen_cells(picture, row, col)
        maximum = max_seen_cells(picture, row, col)
        # Check if the number of visible cells (seen) matches exactly
        if minimum == maximum == seen:
            continue
        # Check if the number of visible cells (seen) is within the range
        # [minimum, maximum]
        elif minimum <= seen <= maximum:
            flag = 2
        else:
            return 0
    return flag


def rows_and_columns(picture, col, row,  constraints_set):
    """This function ran over the columns and rows of the image"""
    # Check if the current column index is at the end of a row
    if col == len(picture[0])-1:
        # Move to the next row and reset column index to the beginning
        row += 1
        col = 0
    else:
        # Move to the next column within the same row
        col += 1
    return row, col


def helper_solve_puzzle(picture, constraints_set, row, col):
    """This is a helper to the function solve_puzzle"""
    flag = check_constraints(picture, constraints_set)
    # If all constraints are satisfied and we have reached the end of the
    # board,
    # return the solution
    if row == len(picture) and col == len(picture[0]):
        return picture
    if flag == 0:
        return None
    if flag == 1:
        return picture

    row1, col1 = rows_and_columns(picture, col, row, constraints_set)
    # Explore both possibilities (cell is black or white)
    if picture[row][col] == -1:
        picture[row][col] = 0

        # Recursively explore with the cell marked as black
        new_picture = helper_solve_puzzle(picture, constraints_set, row1, col1)
        if new_picture is not None:
            return new_picture

        picture[row][col] = 1
        # Recursively explore with the cell marked as white
        new_picture = helper_solve_puzzle(picture, constraints_set, row1, col1)
        if new_picture is not None:
            return new_picture
        # Reset the cell to unknown (-1) after exploration
        picture[row][col] = -1
    else:
        # Continue recursively with the current state if the cell is already
        # determined (0 or 1)
        return helper_solve_puzzle(picture, constraints_set, row1, col1)


def solve_puzzle(constraints_set: Set[Constraint], n: int, m: int) -> Optional[Picture]:
    """this function that receives a set of constraints and a table size
    (number of rows and number of columns) representing a board
    game, and returns an image describing one solution of the board, if any"""
    # Initialize a list of lists of a suitable partial image for the solution
    possible_solution = [[-1 for _ in range(m)] for _ in range(n)]
    # Apply the constraints to the initial partial image
    for row, col, seen in constraints_set:
        if 0 <= row < n and 0 <= col < m:
            # If the constraint indicates 0 visible cells, mark the cell as
            # black (0).
            if seen == 0:
                possible_solution[row][col] = 0
            # If the constraint indicates more than 0 visible cells, mark the
            # cell as white (1).
            elif seen > 0:
                possible_solution[row][col] = 1
    return helper_solve_puzzle(possible_solution, constraints_set, 0, 0)


def helper_how_many_solutions(picture, constraints_set, row, col):
    """This is a helper to the function solve_puzzle how_many_solutions"""
    # Check if the current state violates any constraints
    flag = check_constraints(picture, constraints_set)
    # If no constraints are violated, we have a valid solution
    if flag == 0:
        return 0
    # If all constraints are satisfied, we have reached the end of the board,
    # we found a solution
    if flag == 1 and row == len(picture):
        return 1
    counter = 0
    # Determine the next row and column indices to process
    row1, col1 = rows_and_columns(picture, col, row, constraints_set)
    # Explore both possible states (cell is black or white)
    if picture[row][col] == -1:
        picture[row][col] = 0
        # Recursively explore with the cell marked as black
        new_picture = helper_how_many_solutions(picture, constraints_set, row1, col1)
        if new_picture != 0:
            counter += new_picture

        picture[row][col] = 1
        # Recursively explore with the cell marked as white
        new_picture = helper_how_many_solutions(picture, constraints_set, row1, col1)
        if new_picture != 0:
            counter += new_picture
        picture[row][col] = -1
        return counter
    else:
        return helper_how_many_solutions(picture, constraints_set,
                                         row1, col1)


def how_many_solutions(constraints_set: Set[Constraint], n: int, m: int) -> int:
    """This function that receives a set of constraints and a table size
    (number of rows and number of columns) that display a table game,
    and returns the number of solutions for this board"""
    # Initialize a possible solution board with -1 indicating unknown cells.
    possible_solution = [[-1 for _ in range(m)] for _ in range(n)]
    # Apply the constraints to the possible solution board.
    for row, col, seen in constraints_set:
        if 0 <= row < n and 0 <= col < m:
            # If the constraint indicates 0 visible cells, mark the cell as
            # black (0).
            if seen == 0:
                possible_solution[row][col] = 0
            # If the constraint indicates more than 0 visible cells, mark the
            # cell as white (1).
            elif seen > 0:
                possible_solution[row][col] = 1
    # Use a helper function to recursively determine the number of solutions.
    return helper_how_many_solutions(possible_solution, constraints_set, 0, 0)


def helper_generate_puzzle(picture):
    """This function return constraints_set that matches the given image"""
    constraints_set = set()
    for row in range(len(picture)):
        for col in range(len(picture[0])):

            counter = min_seen_cells(picture, row, col)
            constraints_set.add((row, col, counter))

    return constraints_set


def generate_puzzle(picture: Picture) -> Set[Constraint]:
    """The function finds a game board for which the given image is the only
    solution. We would like to find an "economical" game board - in the sense
    that all the numbers written on it are necessary. A function that
    receives an image and returns a set of constraints that meet certain
    conditions"""

    constraints_set = helper_generate_puzzle(picture)
    copy_constraints_set = constraints_set.copy()
    for constraint in constraints_set:
        copy_constraints_set.remove(constraint)
        counter = how_many_solutions(copy_constraints_set, len(picture),
                                     len(picture[0]))
        if counter == 1:
            continue
        if counter > 1:
            copy_constraints_set.add(constraint)
    return copy_constraints_set


