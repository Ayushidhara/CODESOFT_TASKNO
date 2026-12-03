"""Tkinter Tic-Tac-Toe where an optimal Minimax AI plays O."""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox
from typing import Optional, Sequence

Board = list[str]
WINNING_LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
)


def winner(board: Sequence[str]) -> Optional[str]:
    """Return X or O for a completed line, otherwise None."""
    for a, b, c in WINNING_LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    return None


def minimax(board: Board, maximizing: bool, depth: int = 0) -> int:
    """Score the position assuming O maximizes and X minimizes."""
    result = winner(board)
    if result == "O":
        return 10 - depth
    if result == "X":
        return depth - 10
    if all(board):
        return 0

    scores = []
    mark = "O" if maximizing else "X"
    for index, cell in enumerate(board):
        if not cell:
            board[index] = mark
            scores.append(minimax(board, not maximizing, depth + 1))
            board[index] = ""
    return max(scores) if maximizing else min(scores)


def best_move(board: Sequence[str]) -> Optional[int]:
    """Return an optimal empty square for O, or None if the game is over."""
    if winner(board) or all(board):
        return None
    best_score = float("-inf")
    selected = None
    mutable_board = list(board)
    for index, cell in enumerate(mutable_board):
        if not cell:
            mutable_board[index] = "O"
            score = minimax(mutable_board, False, 1)
            mutable_board[index] = ""
            if score > best_score:
                best_score = score
                selected = index
    return selected


class TicTacToeApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Tic-Tac-Toe — Minimax AI")
        self.root.resizable(False, False)
        self.board: Board = [""] * 9
        self.buttons: list[tk.Button] = []
        self.status = tk.StringVar(value="Your turn — you are X")

        tk.Label(root, textvariable=self.status, font=("Segoe UI", 12)).grid(
            row=0, column=0, columnspan=3, padx=8, pady=10
        )
        for index in range(9):
            button = tk.Button(
                root, text="", font=("Segoe UI", 24, "bold"),
                width=4, height=2, command=lambda i=index: self.play(i),
            )
            button.grid(row=1 + index // 3, column=index % 3, padx=3, pady=3)
            self.buttons.append(button)
        tk.Button(root, text="New Game", command=self.reset).grid(
            row=4, column=0, columnspan=3, sticky="ew", padx=3, pady=8
        )

    def play(self, index: int) -> None:
        if self.board[index] or winner(self.board) or all(self.board):
            return
        self._place(index, "X")
        if self._finish_if_needed():
            return

        self.status.set("AI is thinking...")
        self.root.update_idletasks()
        move = best_move(self.board)
        if move is not None:
            self._place(move, "O")
        self._finish_if_needed()

    def _place(self, index: int, mark: str) -> None:
        self.board[index] = mark
        self.buttons[index].configure(text=mark, state="disabled")

    def _finish_if_needed(self) -> bool:
        result = winner(self.board)
        if result:
            message = "You win!" if result == "X" else "AI wins!"
            self.status.set(message)
            self._disable_board()
            messagebox.showinfo("Game over", message)
            return True
        if all(self.board):
            self.status.set("It's a draw.")
            messagebox.showinfo("Game over", "It's a draw.")
            return True
        self.status.set("Your turn — you are X")
        return False

    def _disable_board(self) -> None:
        for button in self.buttons:
            button.configure(state="disabled")

    def reset(self) -> None:
        self.board = [""] * 9
        for button in self.buttons:
            button.configure(text="", state="normal")
        self.status.set("Your turn — you are X")


def main() -> None:
    root = tk.Tk()
    TicTacToeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
