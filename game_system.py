from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault

cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

escape_puzzles = [
    cipher_terminal,
    logic_console,
    final_vault,
]

ESCAPE_SUCCESS_MESSAGE = (
    "\nESCAPE SUCCESSFUL!\n"
    "You have unlocked the laboratory!\n"
    "----------------------------------"
)

def run_puzzle(puzzle) -> bool:
    puzzle.display_puzzle()
    user_answer = input("Enter your answer: ")
    is_valid = puzzle.check_answer(user_answer)
    if is_valid:
        print(f"\nCorrect! {puzzle.puzzle_name} unlocked.")
    attempts = puzzle.get_attempts()
    remaining_attempts = max(0, puzzle.max_attempts - attempts)
    print(f"Incorrect answer for {puzzle.puzzle_name}.")
    print(f"Incorrect attempts: {attempts}. Remaining attempts: {remaining_attempts}.")
    if puzzle.is_locked_out():
        print(
            f"SECURITY WARNING: {puzzle.puzzle_name} has reached {puzzle.max_attempts} incorrect attempts and is now SECURITY LOCKED!"
        )
    return False
def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle
    return None
def view_progress() -> None:
    print("\n----- ESCAPE PUZZLE PROGRESS -----")
    first_unsolved_found = False
    for index, puzzle in enumerate(escape_puzzles, start=1):
        if puzzle.get_status():
            status = "SOLVED"
        elif not first_unsolved_found:
            first_unsolved_found = True
            status = "SECURITY LOCKED" if puzzle.is_locked_out() else "AVAILABLE"
        else:
            status = "LOCKED"
        print(f"{index}. {puzzle.puzzle_name}: {status}")
def view_attempts() -> None:
    print("\n------ INCORRECT ATTEMPTS ------")
    total_attempts = 0
    for puzzle in escape_puzzles:
        attempts = puzzle.get_attempts()
        total_attempts = total_attempts + attempts
        print(f"{puzzle.puzzle_name}: {attempts} ")
    print(f"Total Incorrect Attempts: {total_attempts}")
def solve_current_puzzle() -> None:
    current = get_current_puzzle()
    if current is None:
        print(ESCAPE_SUCCESS_MESSAGE)
        return
    if current.is_locked_out():
        print(
            f"\nSECURITY LOCKED: {current.puzzle_name} cannot be attempted "
            "because maximum incorrect attempts were reached."
        )
        return
    solved_now = run_puzzle(current)
    if solved_now:
        next_puzzle = get_current_puzzle()
        if next_puzzle is None:
            print(ESCAPE_SUCCESS_MESSAGE)
        else:
            print(f"Next puzzle available: {next_puzzle.puzzle_name}.")
    else:
        print("Returning to main menu...")