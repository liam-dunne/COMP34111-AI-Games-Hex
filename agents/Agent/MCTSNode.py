from src.Board import Board 
from src.Colour import Colour, opposite

class MCTSNode(): 
    def __init__(self, board : Board, parent=None, parent_action=None): 
        self.board = board 
        self.parent = parent 
        self.parent_action = parent_action
        self.colour = opposite(parent.colour) if parent else Colour.RED # This is the colour that will play next
        self.children = [] 
        self.actions = [] 
        self.visits = 0 
        self.value = 0 # Wins - Losses

    def get_actions(self): 
        return  

 