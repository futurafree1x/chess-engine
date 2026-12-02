STARTING_FEN = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"

def board_from_fen(fen):
    pieces = fen.split()[0]
    ranks = pieces.split("/")
    board = []
    for rank_text in reversed(ranks):
        for char in rank_text:
            if char.isdigit():
                for t in range(int(char)):
                    board.append(".")
            else:
                board.append(char)
    return board

def starting_position():
    return board_from_fen(STARTING_FEN)




