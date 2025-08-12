"""
Distributed File System Simulator
Author: Sai Teja
"""

import os
import random
import json

class DistributedFileSystem:
    def __init__(self, replica_count=3):
        self.files = {}  # filename -> list of block_ids
        self.blocks = {}  # block_id -> data
        self.nodes = {}  # node_id -> list of block_ids
        self.replica_count = replica_count
        self.node_count = 5
        self._init_nodes()

    def _init_nodes(self):
        for i in range(1, self.node_count + 1):
            self.nodes[f'Node-{i}'] = []

    def write_file(self, filename, content):
        blocks = [content[i:i+5] for i in range(0, len(content), 5)]
        block_ids = []
        for idx, block in enumerate(blocks):
            block_id = f'{filename}_block{idx}'
            self.blocks[block_id] = block
            block_ids.append(block_id)
            self._distribute_block(block_id)
        self.files[filename] = block_ids
        print(f"File '{filename}' written successfully.")

    def _distribute_block(self, block_id):
        replicas = random.sample(list(self.nodes.keys()), self.replica_count)
        for node in replicas:
            self.nodes[node].append(block_id)

    def read_file(self, filename):
        if filename not in self.files:
            return f"File '{filename}' not found."
        result = ''
        for block_id in self.files[filename]:
            result += self.blocks[block_id]
        return result

    def show_distribution(self):
        print("Block Distribution Across Nodes:")
        for node, blocks in self.nodes.items():
            print(f"{node}: {blocks}")

# Example usage
if __name__ == "__main__":
    dfs = DistributedFileSystem()
    dfs.write_file("demo.txt", "This is a distributed file system simulation.")
    print("Reading file:", dfs.read_file("demo.txt"))
    dfs.show_distribution()
