from tic_tac_toe_player import HumanComputerPlayer, RandomComputerPlayer
import time

class TicTacToe:
    def __init__(self):
        self.board = [" " for _ in range(9)]
        self.current_winner = None

    def print_board(self):
        for row in [self.board[i*3:(i+1)*3] for i in range(3)]:
            print("|" + "|".join(row) + "|")

    @staticmethod
    def print_board_nums():
        number_board = [(str(i) for i in range(j*3, (j+1)*3)) for j in range(3)]
        for row in number_board:
            print("|" + "|".join(row) + "|")

    def available_moves(self):
        # return [i in i, spot in enumerate(self.board) if spot == " "]
        moves = []
        for (i,spot) in enumerate(self.board):
            if spot == " ":
                moves.append(i)
        return moves

    def empty_squres(self):
        return " " in self.board

    def num_empty_squares(self):
        return self.board.count(" ")

    def make_move(self,square,letter):
        if self.board[square] == " ":
            self.board[square] = letter
            if self.winner(square,letter):
                self.current_winner = letter
            return True
        return False

    def winner(self,square,letter):
        row_in = square // 3
        row = self.board[row_in*3 : (row_in + 1)*3]
        if all([spot == letter for spot in row]):
            return True
        col_in = square % 3
        col = [self.board[col_in+i*3] for i in range(3)]
        if all([spot == letter for spot in col]):
            return True

        if square % 2 == 0:
            diagonal1 = [self.board[i] for i in [0, 4, 8 ]]
            if all([spot == letter for spot in diagonal1]):
                return True
            diagonal2 = [self.board[i] for i in [2, 4, 6 ]]
            if all([spot == letter for spot in diagonal2]):
                return True
        return False


def play(game, x_player, o_player,print_game=True):
    if print_game:
        game.print_board_nums()

    letter = "X"

    while game.empty_squres():
        if letter == "O":
            square = o_player.get_move(game)
        else:
            square = x_player.get_move(game)

        if game.make_move(square,letter):
            if print_game:
                print(letter + f"make a move to squre {square}")
                game.print_board()
                print(" ")

            if game.current_winner:
                if print_game:
                    print(letter + " wins ")
                return letter

            letter = "O" if letter =="X" else "X"
        time.sleep(0.8)
            #if letter == "X":
                #letter = "O"
            #else:
                #letter = "X"
    if print_game:
        print("It's a tie")

if __name__== "__main__":
    x_player = HumanComputerPlayer("X")
    o_player = RandomComputerPlayer("O")
    t = TicTacToe()
    play(t, x_player, o_player,print_game=True)
