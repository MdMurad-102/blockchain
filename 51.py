import hashlib
import time
from typing import Counter 

class Block:
     def __init__(self,index,tx,perv_hash,miner,difficulty):
         self.timestamp = time.time()
         self.index = index
         self.miner = miner 
         self.nonce = 0
         self.previous_hash = perv_hash
         self.difficulty = difficulty
         self.transaction = tx
         self.hash = self.calculate_hash()
         
     def calculate_hash(self):
         data = (
            str(self.index)
            +str(self.transaction)
            +str(self.miner)
            +str(self.nonce)
            +str(self.previous_hash)
         )
         return hashlib.sha256(data.encode()).hexdigest()
    
     def mine_block(self):
         print("--"*50)
         print("\nMine Started")
         start = time.time()
         target = "0"*self.difficulty
         
         while not self.hash.startswith(target):
              self.nonce+=1
              self.hash = self.calculate_hash()
         print("Mine Done")
         print("Mining Time ",time.time()-start)
         
class BlockChain:
     def __init__(self,difficulty):
          self.difficulty = difficulty
          self.chain =[self.generate_genesis_block()]
          
     def generate_genesis_block(self):
         block = Block(0,"TX 0","0"*64,"sathoshi",3)
         block.mine_block()
         return block
     def add_block(self,tx,minner):
         prev_block = self.chain[-1]
         new_block=Block(
           len(self.chain),
           tx,
           prev_block.hash,
           minner,
           self.difficulty
         )
         new_block.mine_block()
         self.chain.append(new_block)
         
     def v_51_percentage_attack(self):
         total_blcok = len(self.chain)
         minor_count = Counter(block.miner for block in self.chain)
         print("Minnor Count ",minor_count)
         print("\n--- MINER CONTROL ANALYSIS ---")
         dected_attack = False
         for miner,count in minor_count.items():
             percentage = (count/total_blcok)*100
             print(f"Minner : {miner:} | Block Minned:{count} | Percenatge :{percentage:.2f}%")
             if percentage>=51:
                dected_attack = True
                dominent_minner = miner
                dominent_per = percentage
                
             if dected_attack:
                print(f"ALERT Attack Deteded True , Minner :{dominent_minner} , Share Percentage :{dominent_per}")
             else:
                print("NO 51 Percentage Attack find in The blockChain")
         return dected_attack
         
         
         
blockchain = BlockChain(3)
# print("--"*50)
print("Mining Block 1")
blockchain.add_block(["murad send 40 BTC","Tx D","Tx E"],"Minner_A")
# print("--"*50)
print("Mining Block 2")
blockchain.add_block(["khan send 35 BTC","TX Z","TX xx"],"minner B")
blockchain.add_block("Alice sent Bob 5 BTC", "Miner_A")
blockchain.add_block("Bob sent Charlie 2 BTC", "Miner_A")
blockchain.add_block("Charlie sent David 1 BTC", "Miner_A")
blockchain.add_block("David sent Eve 0.5 BTC", "Miner_A")
for block in blockchain.chain:
   print("--"*50)
   print(f"Block Index {block.index}")
   print(f"Block Minner {block.miner}")
   print(f"Block Nonce {block.nonce}")
   print(f"Block Hash {block.hash}")
   print(f"Prev Block Hash {block.previous_hash}")
   print(f"Transaction {block.transaction}")
   

blockchain.v_51_percentage_attack()
