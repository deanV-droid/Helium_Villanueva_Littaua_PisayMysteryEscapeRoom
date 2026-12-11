from escape_puzzle import EscapePuzzle

class CodeVault(EscapePuzzle):
    def __init__(self):
        super().__init__("Final Security Lock", "5152")
    def display_puzzle(self) -> None:
        print("\n------ FINAL SECURITY LOCK ------")
        print("Combine the following clues to find the security code:")
        print("1. Number of letters in the decoded message from puzzle 1")
        print("2. Original security code from Puzzle 2.")
        print("3. Number of puzzles before this vault.")
        print("Enter the final four-digit code.")
    def check_answer(self, user_answer: str) -> bool:
        if self.get_status( ) or self.is_locked_out():
            return False
        cleaned = str(user_answer).strip()
        if len(cleaned) != 4 or not cleaned.isdigit():
            self.record_attempt()
            return False
        if self.is_correct(cleaned):
            self.mark_solved()
            return True
        self.record_attempt()
        return False
    