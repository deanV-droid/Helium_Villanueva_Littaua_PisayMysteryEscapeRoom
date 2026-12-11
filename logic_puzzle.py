from escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Logic Console", "15")
    def display_puzzle(self) -> None:
        print("\n----- LOGIC CONSOLE -----")
        print("A security code is multiplied by 3,")
        print("then increased by 12.")
        print("The result is 57.")
        print("What is the original security code?")
    def check_answer(self, user_answer: str) -> bool:
        if self.get_status( ) or self.is_locked_out():
                return False
        cleaned = str(user_answer).strip()
        try:
            numeric_answer = int(cleaned)
        except ValueError:
            self.record_attempt()
            return False
        if self.is_correct(str(numeric_answer)):
            self.mark_solved()
            return True
        self.record_attempt()
        return False