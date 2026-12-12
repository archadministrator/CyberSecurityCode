import chess
import chess.engine

from take_data import get_last_game
from analyze_pgn import parse_game

USERNAME = "huynopro613"
STOCKFISH_PATH = r"C:\stockfish\stockfish-windows-x86-64-universal.exe"
DEPTH = 10

def score_position(engine, fen, depth=DEPTH):
    board = chess.Board(fen)
    info = engine.analyse(board, chess.engine.Limit(depth=depth))

    score = info["score"].white()
    best_move = info["pv"][0]
    return score, board.san(best_move)

def format_score(score):
    if score.is_mate():
        return f"Checkmate after {score.mate()}"
    return f"{score.score() / 100:+.2f}"



if __name__ == "__main__":
    last_game = get_last_game(USERNAME)
    headers, moves = parse_game(last_game["pgn"])

    engine = chess.engine.SimpleEngine.popen_uci(STOCKFISH_PATH)
    try: 
        for m in moves:
            score, best = score_position(engine,  m["fen_before"])
            print(f"{m['number']:>2} {m['color']}: {m['san']:<6}    " 
                  f"| score for this move: {format_score(score):>8}    "
                  f"| best move from Stockfish {best}")
    finally: 
        engine.quit()
####