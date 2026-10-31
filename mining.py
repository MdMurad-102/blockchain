import hashlib
import time 

class Block:
    def __init__(self,transactions,previous_block_hash,miner):
        self.timestamp = time.time()
        self.transaction = transactions
        self.previous_block_hash = previous_block_hash
        self.nonce = 0 
        self.miner = miner
        self.hash = self.calculate_hash()
        
    def calculate_hash(self):
        data = (
           str(self.timestamp)
           +str(self.transaction)
           +str(self.miner)
           +str(self.previous_block_hash)
           +str(self.nonce)
        )
        return hashlib.sha256(data.encode()).hexdigest()
        
    def mine_block(self,difficulty):
        print("Block Minig Started--")
        start_time = time.time()
        target = "0"*difficulty
        
        while not self.hash.startswith(target):
              self.nonce+=1 
              self.hash = self.calculate_hash()
              
        end_time = time.time()
        print("Blocked Mining Complete")
        print("Block Minner ",self.miner)
        print("Block Hash ",self.hash)
        print("Block Nonce ",self.nonce)
        print("Mining Time ",end_time-start_time)

print("Mining Genesis Block")

genesis_hash = "0"*64
miner = "murad"
tx=[
  "Murad pay 5 BTC"
]

block = Block(tx,genesis_hash,miner)
difficulty = 4
block.mine_block(difficulty)



        