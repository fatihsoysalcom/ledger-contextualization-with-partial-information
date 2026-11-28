import json
from collections import defaultdict

class Ledger:
    def __init__(self):
        self.transactions = []
        self.process_map = {}

    def add_transaction(self, tx_id, amount, process_id=None):
        self.transactions.append({
            'tx_id': tx_id,
            'amount': amount,
            'process_id': process_id  # This can be None initially
        })
        if process_id:
            self.process_map[tx_id] = process_id

    def analyze_transactions(self):
        analysis = defaultdict(list)
        unattributed_count = 0

        for tx in self.transactions:
            tx_id = tx['tx_id']
            process_id = tx.get('process_id')

            if process_id:
                # If process_id is known, attribute it directly
                analysis[process_id].append(tx_id)
            else:
                # If process_id is unknown, check for partial context
                # In a real-world scenario, this would involve more sophisticated logic
                # For this example, we simulate a 'partial' attribution if a tx_id matches a known pattern
                # or if it's linked to a transaction that *does* have a process_id.
                # The article's core idea is moving from 'unknown' to 'partial' rather than guessing.
                # Here, we'll simply count them as 'unattributed' for simplicity, implying a need for further investigation.
                # A more advanced implementation might look for related transactions or metadata.
                unattributed_count += 1
                # The concept is that the ledger *knows* it doesn't know fully, not that it guesses.
                # It would flag these for review, rather than assigning a guessed process.

        return {
            'attributed_processes': dict(analysis),
            'unattributed_transactions': unattributed_count
        }

# --- Example Usage ---

ledger = Ledger()

# Transactions with known processes
ledger.add_transaction('tx_001', 100, 'process_A')
ledger.add_transaction('tx_002', 200, 'process_B')
ledger.add_transaction('tx_003', 150, 'process_A')

# Transaction with an unknown process (initially)
# In a real system, this might be a new transaction where the process hasn't been linked yet.
ledger.add_transaction('tx_004', 50)

# Another transaction with a known process
ledger.add_transaction('tx_005', 300, 'process_C')

# Simulate a scenario where 'tx_004' might be later linked or identified as 'partial'
# For this example, we'll just show it as 'unattributed' which implies it's not fully known.
# The key is that the ledger doesn't *guess* 'process_X' for tx_004, it flags it as unknown.

analysis_results = ledger.analyze_transactions()

print("Ledger Analysis:")
print(json.dumps(analysis_results, indent=2))

# The output shows 'tx_004' is not attributed to any specific process, 
# which is the 'partial' state – it's known to be a transaction, but its process context is not fully resolved.
# This is more honest than guessing a process.
