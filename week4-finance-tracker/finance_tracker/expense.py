from datetime import datetime

class Expense:
    def __init__(self, amount, category, description):
        self.date=datetime.now().strftime('%Y-%m-%d')
        self.amount=amount
        self.category=category
        self.description=description
