
import hashlib

def sha256(tx):
    return hashlib.sha256(tx.encode()).hexdigest()


class Merkle:

    def __init__(self, transactions):

        if not transactions:
            raise ValueError("Transaction can not be empty")

        self.transactions = transactions

        self.leves = [
            sha256(transaction)
            for transaction in transactions
        ]

        self.levels = []
        self.build_tree()

    def build_tree(self):

        current = self.leves[:]
        self.levels.append(current)

        while len(current) > 1:

            next_level = []

            if len(current) % 2 != 0:
                current.append(current[-1])

            for i in range(0, len(current), 2):

                left = current[i]
                right = current[i + 1]

                parent = sha256(left + right)
                next_level.append(parent)

            current = next_level
            self.levels.append(current)

    def get_merkle_root(self):
        return self.levels[-1][0]

    def generate_proof(self, t_index):

        proof = []
        index = t_index

        for level in self.levels[:-1]:

            if len(level) % 2 != 0:
                level = level + [level[-1]]

            if index % 2 == 0:
                sibling_idx = index + 1
                side = 'right'
            else:
                sibling_idx = index - 1
                side = 'left'

            sibling_hash = level[sibling_idx]

            proof.append((sibling_hash, side))
            index //= 2

        return proof

    def display_tree(self):

        print("\nMERKLE TREE")

        for level_num, level in enumerate(self.levels):

            print(f"\nLevel {level_num}:")

            for node in level:
                print(node)

    @staticmethod
    def verify_proof(tx, proof, merkle_root):

        current_hash = sha256(tx)

        for sibling_hash, side in proof:

            if side == 'left':
                current_hash = sha256(sibling_hash + current_hash)
            else:
                current_hash = sha256(current_hash + sibling_hash)

        return current_hash == merkle_root


tx = [
    "Transaction A",
    "Transaction B",
    "Transaction C",
    "Transaction D",
    "Tx E"
]

merkle = Merkle(tx)

merkle.display_tree()

root = merkle.get_merkle_root()
print("Merkle root is :",root)

index = 2
tx_1 = tx[index]
proof = merkle.generate_proof(index)

print("\nMerkle Proof")
for sibling_hash, side in proof:
    print(f"{side}:{sibling_hash}")

print("\n Orginal Verifaction")
result = Merkle.verify_proof(tx_1,proof,root)
print("Transaction ",tx_1)
print("Reslut ",result)
