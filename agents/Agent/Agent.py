from random import choice
from random import random 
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

    def _score(self, parent: MCTSNode, child: MCTSNode) -> float:
        """TEMPORARY stand-in until the PUCT function arrives.
        Must return: higher = better for the player choosing at `parent`."""

        if child.visits == 0:
            q = 0
        else:
            # child.value is from child.colour's point of view (the player to move AT the child).
            # The player choosing here is parent.colour, the opponent, so flip the sign.
            q = -child.value / child.visits
        return q + 1.0 / (1 + child.visits)
    
    def _ensure_board(self, node: MCTSNode):
        """Build a node's board on first use: parent's board plus the move that led here."""
        if node.board is None:
            board = copy.deepcopy(node.parent.board)
            x, y = node.parent_action
            board.set_tile_colour(x, y, node.parent.colour)  # the player to move at the parent places it
            node.board = board

    def _is_terminal(self, board: Board) -> bool:
        """True if someone has already won. Check Board.py: has_ended may take a colour."""
        return board.has_ended(Colour.RED) or board.has_ended(Colour.BLUE)

    def _get_priors(self, board: Board, moves, colour: Colour):
        """TEMPORARY stand-in until the heuristics arrive: uniform prior over moves."""
        return {m: 1 / len(moves) for m in moves}

    def select(self):
        """Run PUCT formula on all empty tiles""" 

        """Walk down from the root to a leaf (a node with no children yet).
        At each level, move to the child with the best score for the player
        choosing at that node. Stops at a node expand hasn't grown yet, or at
        a finished game (which never gets children)."""

        while node.children:
            node = max(
                node.children,
                key=lambda child: (self._score(node, child), random())  # random() breaks ties
            )
        return node


    def expand(self, node: MCTSNode) -> MCTSNode:
        """Add selected tile as node to tree""" 
    
        """Grow the tree at the leaf returned by select.

        Adds one child per legal move (boards are built later, only when needed),
        then returns one child for the playout. A finished game isn't expanded:
        the node itself is returned, and the playout just reports the winner.
        """
        self._ensure_board(node)

        # 1. Finished game: nothing to expand
        if self._is_terminal(node.board):
            return node

        # 2. Legal moves at this position
        moves = self._get_empty_tiles(node.board)

        # 3. Priors for the player about to move here (stand-in until heuristics arrive)
        priors = self._get_priors(node.board, moves, node.colour)

        # 4. One child per move; MCTSNode sets child.colour = opposite(node.colour)
        for move in moves:
            child = MCTSNode(board=None, parent=node, parent_action=move)
            child.prior = priors[move]
            node.children.append(child)

        # 5. Choose the child to play out from (best prior, random tie-break) and build its board
        child = max(node.children, key=lambda c: (c.prior, random()))
        self._ensure_board(child)
        return child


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
    



