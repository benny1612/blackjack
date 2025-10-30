from core.game_logic import*
from core.deck import *
from core.player_io import *
if __name__ == "__main__":
    build_standard_deck()
    shuffle_by_suit()
    player = {"hand": [ ] }
    dealer = {"hand": [ ] }
deck=None
    
run_full_game(deck,player,dealer)
