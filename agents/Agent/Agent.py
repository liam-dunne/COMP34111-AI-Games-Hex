from random import choice
import copy

from src.AgentBase import AgentBase
from src.Board import Board
from src.Colour import Colour, opposite
from src.Move import Move
from agents.Agent.MCTSNode import MCTSNode

class Agent(AgentBase): 
    def __init__(self, colour: Colour):
        super().__init__(colour)

    def make_move(self, turn: int, board: Board, opp_move: Move | None) -> Move:
        """The game engine will call this method to request a move from the agent.
        If the agent is to make the first move, opp_move will be None.
        If the opponent has made a move, opp_move will contain the opponent's move.
        If the opponent has made a swap move, opp_move will contain a Move object with x=-1 and y=-1,
        the game engine will also change your colour to the opponent colour.

        Args:
            turn (int): The current turn
            board (Board): The current board state
            opp_move (Move | None): The opponent's last move

        Returns:
            Move: The agent's move
        """

        return

    def _get_empty_tiles(self, board: Board):
        # choose only from empty tiles, so the move is always legal
        empty = [
            (tile.x, tile.y)
            for row in board.tiles
            for tile in row
            if tile.colour is None
        ]
        return empty

    def select(self):
        """Run PUCT formula on all empty tiles""" 
        return 

    def expand(self): 
        """Add selected tile as node to tree""" 
        return  

    def playout(self, board, colour): 
        """Select moves randomly to play out the rest of the game from the chosen node
        colour needs to be the colour of the existing node
        """

        playout_board = copy.deepcopy(board)
        while not playout_board.has_ended:
            possible_moves = self._get_empty_tiles(playout_board)
            action = choice(possible_moves) # Random move
            playout_board = self.simulate_move(playout_board, action, colour)
            colour = opposite(colour)

        return playout_board._winner # The colour that won
    
    def simulate_move(self, board, action, colour):
        """Performs a valid move on the board"""
        x, y = action
        board.set_tile_colour(x, y, colour)
        return board
    
    def backpropagate(self, node : MCTSNode, winner : Colour): 
        """Update selected node and all parents with results 
        of playout - increment times visited, and times won 
        """ 
        node.visits += 1
        if winner == node.colour:
            node.value += 1
        else:
            node.value -= 1
        if node.parent:
            self.backpropagate(node.parent, winner)
    



