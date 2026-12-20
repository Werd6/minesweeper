import random
import tkinter as tk

rows = 10
cols = 17


def initialize_game_state():
    """Initialize or reset game state variables."""
    global vals, disp, popups, first_click
    vals = [[0 if random.random() < 0.8 else 1 for _ in range(cols)] for _ in range(rows)]
    disp = [[0 for _ in range(cols)] for _ in range(rows)]
    popups = [[None for _ in range(cols)] for _ in range(rows)]
    first_click = True


initialize_game_state()


def count_adjacent_ones(row, col):
    """Counts the number of adjacent cells (including diagonals) that have a value of 1 in vals."""
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]
    count = 0
    for dr, dc in directions:
        adj_row, adj_col = row + dr, col + dc
        if 0 <= adj_row < rows and 0 <= adj_col < cols:
            if vals[adj_row][adj_col] == 1:
                count += 1
    return count


def make_safe_area(row, col):
    """Sets the clicked cell and its neighbors to safe (vals=0)."""
    directions = [(0, 0), (-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]
    for dr, dc in directions:
        adj_row, adj_col = row + dr, col + dc
        if 0 <= adj_row < rows and 0 <= adj_col < cols:
            vals[adj_row][adj_col] = 0


def check_win():
    """Checks if all cells are either bombs or revealed."""
    for row in range(rows):
        for col in range(cols):
            if disp[row][col] == 0 and vals[row][col] == 0:
                return False
    win_game()
    return True


def win_game():
    """Displays a 'You Win!' message and closes the program when the tab is closed."""
    win_popup = tk.Toplevel()
    win_popup.geometry('300x150')
    win_popup.title('You Win!')
    label = tk.Label(win_popup, text='YOU WIN!', font=('Helvetica', 24, 'bold'), fg='green')
    label.pack(expand=True)
    win_popup.protocol('WM_DELETE_WINDOW', root.destroy)


def reset_game():
    """Resets the game by destroying all existing cells, reinitializing the state, and recreating the grid."""
    for row in range(rows):
        for col in range(cols):
            if popups[row][col] is not None:
                popups[row][col].destroy()
                popups[row][col] = None
    initialize_game_state()
    generate_grid()


def show_game_over():
    """Displays a 'Game Over' message and resets the game when the window is closed."""
    game_over_popup = tk.Toplevel()
    game_over_popup.geometry('300x150')
    game_over_popup.title('Game Over')
    label = tk.Label(game_over_popup, text='GAME OVER', font=('Helvetica', 24, 'bold'), fg='red')
    label.pack(expand=True)
    game_over_popup.protocol('WM_DELETE_WINDOW', lambda: (game_over_popup.destroy(), reset_game()))


def handle_click(row, col):
    """Handles the click event on a popup."""
    global first_click
    if first_click:
        make_safe_area(row, col)
        first_click = False
    if vals[row][col] == 1:
        show_game_over()
        return
    if vals[row][col] == 0 and disp[row][col] == 0:
        disp[row][col] = 1
        adjacent_ones = count_adjacent_ones(row, col)
        if adjacent_ones > 0:
            popups[row][col].label.config(text=str(adjacent_ones))
        else:
            popups[row][col].destroy()
            popups[row][col] = None
        if popups[row][col] is not None:
            popups[row][col].config(bg='light green')
    check_win()


def on_popup_close(row, col):
    """Triggered when a pop-up is closed manually, resets the game."""
    reset_game()


def create_popup(row, col, x_offset=85, y_offset=85):
    popup = tk.Toplevel()
    popup.geometry(f'80x80+{x_offset * col}+{y_offset * row}')
    popup.title(f'Popup {row},{col}')
    popup.wm_attributes('-topmost', True)
    popup.config(bg='grey')
    label = tk.Label(popup, text='', font=('Helvetica', 14))
    label.pack(pady=10)
    popup.label = label
    popup.bind('<Button-1>', lambda e: handle_click(row, col))
    popup.protocol('WM_DELETE_WINDOW', lambda: on_popup_close(row, col))
    popups[row][col] = popup


def generate_grid():
    """Creates the grid of pop-up windows."""
    for row in range(rows):
        for col in range(cols):
            root.after(1 * (row * cols + col) * 1, create_popup, row, col)


root = tk.Tk()
root.title('Grid of Pop-ups')
generate_grid()
root.mainloop()
