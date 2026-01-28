import random

from constants import TileType


class Player:
    def __init__(self, index):
        """

        :param index:
        """
        self.index = index

        # Initialize the player's resources
        self.victory_points = 0
        self.num_wool = 0
        self.num_brick = 0
        self.num_lumber = 0
        self.num_ore = 0
        self.num_grain = 0


    def reset(self):
        """
        Reset the player for a new game.

        :return:
        """
        self.victory_points = 0
        self.num_wool = 0
        self.num_brick = 0
        self.num_lumber = 0
        self.num_ore = 0
        self.num_grain = 0


    @staticmethod
    def get_starting_position(board):
        """
        Gets the starting settlement and road.
        NOTE: FOR THE MOMENT, THIS SIMPLY SELECTS RANDOMLY

        :param board: The game board
        :return: (Node, Edge) tuple
        """
        # Get all legal nodes and select one randomly
        node = random.choice(board.get_all_legal_starting_nodes())

        # Get all legal edges from that node and select one randomly
        edge = random.choice(node.get_unowned_edges())

        return node, edge


    def add_starting_resources(self, node):
        """
        Adds starting resources to the player's hand. Starting
        resources are resources adjacent to the specified node.

        :param node: The node from which to select adjacent resources.
        """
        for tile in node.tiles:
            self.add_resource(tile.resource_type)


    def add_resource(self, resource_type):
        """
        Adds specified resource to the player's hand. Raises
        ValueError if the specified resource type is not supported.

        :param resource_type: The type of resource to add.
        :return: None
        """
        if resource_type == TileType.FOREST:
            self.num_lumber += 1
        elif resource_type == TileType.HILL:
            self.num_brick += 1
        elif resource_type == TileType.PASTURE:
            self.num_wool += 1
        elif resource_type == TileType.FIELD:
            self.num_grain += 1
        elif resource_type == TileType.MOUNTAIN:
            self.num_ore += 1
        elif resource_type == TileType.DESERT:
            return
        else:
            raise ValueError(f"Unknown resource type: {resource_type}")