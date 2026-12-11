from abc import ABC, abstractmethod

class EscapePuzzle(ABC):
    max_attempts = 3 
    def __init__(self, puzzle_name: str, answer: str):
        self.puzzle_name = puzzle_name
        self.__answer = str(answer)
        self.__solved = False
        self.__attempts = 0
    def get_status(self) -> bool:
        return self.__solved
    def get_attempts(self) -> int:
        return self.__attempts
    def is_correct(self, user_answer: str) -> bool:
        return str(user_answer) == self.__answer
    def mark_solved(self) -> None:
        self.__solved = True
    def record_attempt(self) -> None:
        if not self.__solved and self.__attempts < self.max_attempts:
            self.__attempts = self.__attempts + 1
    def is_locked_out(self) -> bool:
        return (not self.__solved) and (self.__attempts >= self.max_attempts)

@abstractmethod
def display_puzzle(self) -> None:
    pass
def check_answer(self, user_answer: str) -> bool:
    pass