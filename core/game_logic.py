from player_io import *
from deck import *
def calculate_hand_value(hand: list[dict]) -> int:
    velue=0
    ranks={"2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9,"10":10,"J":10,"Q":10,"K":10,"A":1}
    for i in hand:    
        velue+=ranks[i["rank"]]
    return velue


def deal_two_each(deck: list[dict], player: dict, dealer: dict) -> None:
    
    card_1=deck.pop(0)
    card_2=deck.pop(0)
    card_3=deck.pop(0)
    card_4=deck.pop(0)
    hand1=[card_1,card_2]
    hand2=[card_3,card_4]
    print(calculate_hand_value(hand1))
    print(calculate_hand_value(hand2))
deal_two=deal_two_each(shuffle_list)
    


def dealer_play(deck: list[dict], dealer: dict) -> bool:
    hend1=[]
    while hend1 <17:
        deal_two
        if hend1 > 21:
            return False
        elif hend1 > 17 and hend1 <21:
            break
        return True
dealer_play1=dealer_play(shuffle_list)

def run_full_game(deck: list[dict], player: dict, dealer: dict) -> None:
    return None
        
        
    

    
    
    
  