import io 
import chess
import chess.pgn

from take_data import get_last_game

USERNAME = "huynopro613"

def parse_game(pgn):
    game = chess.pgn.read_game(io.StringIO(pgn))
    board = game.board()
    moves = []

    for number, move in enumerate(game.mainline_moves(), start=1):
        fen_before = board.fen()
        san = board.san(move)
        color = "White" if board.turn == chess.WHITE else "Black"

        board.push(move)

        moves.append({
            "number": number,
            "color": color,
            "san": san,
            "uci": move.uci(),
            "fen_before": fen_before,
            "fen_after": board.fen()
        })

    return game.headers, moves 



if __name__ == "__main__":
    pgn = get_last_game(USERNAME)["pgn"]
    print(parse_game(pgn)[0])



