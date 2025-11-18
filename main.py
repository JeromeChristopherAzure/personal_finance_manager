from finance.storage import JSONStorage
from finance.models import FinanceManager
from finance.ui import App


def main():
    storage = JSONStorage(
        users_path="data/users.json",
        tx_path="data/transactions.json",
    )
    fm = FinanceManager(storage)
    app = App(fm)
    app.mainloop()


if __name__ == "__main__":
    main()
