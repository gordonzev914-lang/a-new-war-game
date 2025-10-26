
list_sute=("A","J","Q","K")
dict_list=({"2":2},{"3":3},{"4":4},{"5":5},{"6":6},{"7":7},{"8":8},{"9":9},{"10":10},{"j":11},{"q":12},{"k":13},{"a":14})
def create_card(rank,sute):
    
    dict_list=({"2":2},{"3":3},{"4":4},{"5":5},{"6":6},{"7":7},{"8":8},{"9":9},{"10":10},{"j":11},{"q":12},{"k":13},{"a":14})
    new_card={}
    for i in dict_list:
        for j in dict_list:
            if j==rank:
                for s in list_sute:
                    if s==sute:
                        return new_card["rank":rank,"sute":sute,"value",dict_list[j]]
            

                




def compare_cards(card_p1:dict,card_p2:dict):
    The_winner1={}
    The_winner2={}
    p1_card=card_p1["value"]
    p2_card=card_p2["value"]
    if p1_card>p2_card:
        return The_winner1["value":p1_card]
    elif p2_card>p1_card:
        return The_winner2["value":p2_card]
    else:
        return "war"
            

def create_deck():
    list_of_cards=[]
    for sute in list_sute:
        for i in dict_list:



