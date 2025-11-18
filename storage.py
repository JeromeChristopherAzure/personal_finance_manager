import json
import os
from typing import List, Dict


class JSONStorage:
    def __init__(self, users_path: str, tx_path: str):
        self.users_path = users_path
        self.tx_path = tx_path

        # Ensure data folder exists
        os.makedirs(os.path.dirname(self.users_path), exist_ok=True)

        # Create files if not exist
        if not os.path.exists(self.users_path):
            with open(self.users_path, "w", encoding="utf-8") as f:
                json.dump([], f)

        if not os.path.exists(self.tx_path):
            with open(self.tx_path, "w", encoding="utf-8") as f:
                json.dump([], f)

    def load_users(self) -> List[Dict]:
        with open(self.users_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def save_users(self, users: List[Dict]):
        with open(self.users_path, "w", encoding="utf-8") as f:
            json.dump(users, f, indent=2)

    def load_transactions(self) -> List[Dict]:
        with open(self.tx_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def save_transactions(self, txs: List[Dict]):
        with open(self.tx_path, "w", encoding="utf-8") as f:
            json.dump(txs, f, indent=2)
