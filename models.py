from dataclasses import dataclass, asdict
from datetime import datetime
from typing import List, Dict, Optional


@dataclass
class User:
    username: str
    password: str           # plain text for now
    full_name: str
    email: str
    phone: str


@dataclass
class Transaction:
    username: str
    amount: float
    category: str
    t_type: str      # "Income" or "Expense"
    description: str
    date: str        # "YYYY-MM-DD"

    def to_dict(self):
        return asdict(self)


class FinanceManager:
    def __init__(self, storage):
        self.storage = storage
        self.users: Dict[str, User] = {}
        self.transactions: List[Transaction] = []
        self._load()

    # ---------- Load & Save ----------
    def _load(self):
        users_data = self.storage.load_users()
        tx_data = self.storage.load_transactions()

        # handle old data (where only username & password existed)
        self.users = {}
        for u in users_data:
            username = u.get("username", "")
            self.users[username] = User(
                username=username,
                password=u.get("password", ""),
                full_name=u.get("full_name", ""),
                email=u.get("email", ""),
                phone=u.get("phone", ""),
            )

        self.transactions = [Transaction(**t) for t in tx_data]

    def _save(self):
        self.storage.save_users([asdict(u) for u in self.users.values()])
        self.storage.save_transactions([t.to_dict() for t in self.transactions])

    # ---------- User Management ----------
    def register_user(
        self,
        username: str,
        password: str,
        full_name: str,
        email: str,
        phone: str,
    ) -> bool:
        if username in self.users:
            return False
        self.users[username] = User(
            username=username,
            password=password,
            full_name=full_name,
            email=email,
            phone=phone,
        )
        self._save()
        return True

    def authenticate_user(self, username: str, password: str) -> bool:
        user = self.users.get(username)
        if not user:
            return False
        return user.password == password

    def get_user(self, username: str) -> Optional[User]:
        return self.users.get(username)

    # ---------- Transactions ----------
    def add_transaction(
        self,
        username: str,
        amount: float,
        category: str,
        t_type: str,
        description: str,
        date: Optional[str] = None,
    ):
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        tx = Transaction(
            username=username,
            amount=amount,
            category=category,
            t_type=t_type,
            description=description,
            date=date,
        )
        self.transactions.append(tx)
        self._save()

    def get_user_transactions(
        self,
        username: str,
        year: Optional[int] = None,
        month: Optional[int] = None,
    ) -> List[Transaction]:
        txs = [t for t in self.transactions if t.username == username]

        if year is not None:
            txs = [t for t in txs if int(t.date[:4]) == year]

        if month is not None:
            txs = [t for t in txs if int(t.date[5:7]) == month]

        return txs

    # ---------- Summary ----------
    def get_summary(
        self,
        username: str,
        year: Optional[int] = None,
        month: Optional[int] = None,
    ) -> Dict:
        txs = self.get_user_transactions(username, year, month)
        total_income = sum(t.amount for t in txs if t.t_type == "Income")
        total_expense = sum(t.amount for t in txs if t.t_type == "Expense")
        balance = total_income - total_expense

        category_breakdown: Dict[str, float] = {}
        for t in txs:
            if t.t_type == "Expense":
                category_breakdown[t.category] = category_breakdown.get(
                    t.category, 0.0
                ) + t.amount

        return {
            "total_income": total_income,
            "total_expense": total_expense,
            "balance": balance,
            "category_breakdown": category_breakdown,
        }

    # ---------- Export Report ----------
    def export_report(
        self,
        username: str,
        filepath: str,
        year: Optional[int] = None,
        month: Optional[int] = None,
    ):
        txs = self.get_user_transactions(username, year, month)
        summary = self.get_summary(username, year, month)

        cb = summary["category_breakdown"]
        max_amt = max(cb.values()) if cb else 1

        def month_label():
            if month is None:
                return "All"
            return f"{month:02d}"

        user = self.get_user(username)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write("Personal Finance Report\n")
            f.write("=======================\n\n")
            if user:
                f.write(f"User: {user.full_name} ({user.username})\n")
                f.write(f"Email: {user.email}\n")
                f.write(f"Phone: {user.phone}\n")
            else:
                f.write(f"User: {username}\n")
            f.write(f"Year: {year if year is not None else 'All'}\n")
            f.write(f"Month: {month_label()}\n\n")

            f.write("Summary:\n")
            f.write(f"  Total Income : ₹{summary['total_income']:.2f}\n")
            f.write(f"  Total Expense: ₹{summary['total_expense']:.2f}\n")
            f.write(f"  Balance      : ₹{summary['balance']:.2f}\n\n")

            f.write("Category-wise Expense Breakdown:\n")
            for cat, amt in cb.items():
                bar_len = int((amt / max_amt) * 20)
                bar = "#" * bar_len
                f.write(f"  {cat:<12}: ₹{amt:8.2f} | {bar}\n")

            f.write("\nTransactions:\n")
            f.write("Date       | Type    | Category   | Amount    | Description\n")
            f.write("-----------+---------+------------+-----------+-------------------------\n")
            for t in txs:
                f.write(
                    f"{t.date} | {t.t_type:<7} | {t.category:<10} | ₹{t.amount:8.2f} | {t.description}\n"
                )
