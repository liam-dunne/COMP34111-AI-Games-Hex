from src.AgentBase import AgentBase

class Agent(AgentBase): 
    def __init__(self, state): 
        self.state = state  

    def select(self):
        """Run PUCT formula on all empty tiles""" 
        return 

    def expand(self): 
        """Add selected tile as node to tree""" 
        return  

    def playout(self): 
        """Select moves based on a policy (can be random) 
        to play out the rest of the game from the chosen node 
        """ 
        return 

    def backpropagate(self): 
        """Update selected node and all parents with results 
        of playout - increment times visited, and times won 
        """ 
        return 

    def make_move(self): 
        """Most stuff goes here - 4 stages, time limit""" 
        return 