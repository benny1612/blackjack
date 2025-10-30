import random
def create_card(rank:str, suite:str) -> dict:
    dict={"rank":rank,"suite":suite}
    return dict    


def build_standard_deck() -> list[dict]:
    deck_list=[]
    
    
    ranks={"2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9,"10":10,"J":10,"Q":10,"K":10,"A":1}
    suits=["H","C","D","S"]
    for i in ranks :
        for j in suits:
            deck_list.append(create_card(i,j))
    return deck_list
standard_deck=build_standard_deck()







    
# def shuffle_by_suit(deck: list[dict], swaps: int = 5000) -> list[dict]:
#     index1=random.randrange(0,len(standard_deck))
#     index2=random.randrange(0,len(standard_deck))
    
#     while index1 == index2:
#         index1=random.randrange(0,len(standard_deck))
#         index2=random.randrange(0,len(standard_deck))

#     while swaps>0:
#         rank1 = standard_deck[index1]["suite"]
#         if rank1 =="H":
#             if index2 % 5 !=0:
#                 continue
#         elif rank1 =="C":
#            if index2 % 3 !=0:
#                continue
#         elif rank1 == "D":
#             if index2 % 2 !=0:
#                 continue
#             elif rank1 =="S":
#                 if index2 % 7 !=0:
#                     continue
#                 swaps-=1
#     return standard_deck
                
    
        
def shuffle_by_suit(deck: list[dict], swaps: int = 5000) -> list[dict]:
    for i in range(swaps):
        random.shuffle(deck)
    return deck

shuffle_list=shuffle_by_suit(standard_deck)


        
         
         
         
        


    
