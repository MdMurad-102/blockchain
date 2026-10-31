
import hashlib
import time


class Block:

    def __init__(self, index, transaction, previous_block_hash, miner, difficulty=2):
        self.timestamp = time.time()
        self.transaction = transaction
        self.previous_block_hash = previous_block_hash
        self.nonce = 0
        self.miner = miner
        self.index = index
        self.difficulty = difficulty
        self.hash = self.calculate_hash()

    def calculate_hash(self):

        data = (
            str(self.timestamp)
            + str(self.transaction)
            + str(self.nonce)
            + str(self.miner)
            + str(self.previous_block_hash)
            + str(self.index)
        )

        return hashlib.sha256(data.encode()).hexdigest()

    def mine_block(self):

        print("Mining Started")
        start_time = time.time()

        target = "0" * self.difficulty

        while not self.hash.startswith(target):
            self.nonce += 1
            self.hash = self.calculate_hash()

        print("Mining Completed!")
        print("Mining Time:", time.time() - start_time)


class Blockchain:

    def __init__(self, difficulty=2):
        self.difficulty = difficulty
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        block = Block(0, "Tx 0", "0" * 64, "satoshi", self.difficulty)
        block.mine_block()
        return block

    def add_block(self, tx, miner):

        prev_block = self.chain[-1]

        new_block = Block(
            len(self.chain),
            tx,
            prev_block.hash,
            miner,
            self.difficulty
        )

        new_block.mine_block()
        self.chain.append(new_block)


my_blockchain = Blockchain(3)

print("\nMining Block 1...")
my_blockchain.add_block("Murad send Bob 5 BTC", "khan")

print("\nMining Block 2...")
my_blockchain.add_block("Bob sent Charlie 2 BTC", "murad")


for block in my_blockchain.chain:

    print(f"Index      : {block.index}")
    print(f"Data       : {block.transaction}")
    print(f"Miner      : {block.miner}")
    print(f"Difficulty : {block.difficulty}")
    print(f"Nonce      : {block.nonce}")
    print(f"Hash       : {block.hash}")
    print(f"Prev Hash  : {block.previous_block_hash}")
    print("-" * 50)
