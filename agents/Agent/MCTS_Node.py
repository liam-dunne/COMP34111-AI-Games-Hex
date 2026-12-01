from src.Board import Board 

class MCTSNode(): 
    def _init_(self, state : Board, parent=None, parent_action=None): 
        self.state = state 
        self.parent = parent 
        self.parent_action = parent_action 
        self.children = [] 
        self.actions = [] 
        self.visits = 0 
        self.wins = 0 

    def get_actions(self): 
        return  

 