import random

class GameLogic:
    """
    Handles standard game mechanics, scoring, and rules for Rock Paper Scissors.
    """
    def __init__(self):
        self.player_score = 0
        self.computer_score = 0
        self.choices = ["Rock", "Paper", "Scissors"]

    def reset_scores(self):
        """
        Resets both scores to zero.
        """
        self.player_score = 0
        self.computer_score = 0

    def get_computer_choice(self):
        """
        Randomly select a gesture for the computer.
        """
        return random.choice(self.choices)

    def determine_winner(self, player_choice, computer_choice):
        """
        Determines the winner of a single round.
        Returns:
            str: "Win", "Lose", "Draw", or an error message if choices are invalid.
        """
        if player_choice not in self.choices:
            return "Invalid Player Choice"
        
        if player_choice == computer_choice:
            return "Draw"
            
        # Win conditions for player
        if (
            (player_choice == "Rock" and computer_choice == "Scissors") or
            (player_choice == "Scissors" and computer_choice == "Paper") or
            (player_choice == "Paper" and computer_choice == "Rock")
        ):
            self.player_score += 1
            return "Win"
        else:
            self.computer_score += 1
            return "Lose"
