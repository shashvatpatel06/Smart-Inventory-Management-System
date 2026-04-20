class Transaction:
    def __init__(self, transaction_id, t, qty):
        self.transactionID = transaction_id
        self.type = t
        self.quantityChanged = qty

    def createTransaction(self):
        print("Transaction ID:", self.transactionID)
        print("Type:", self.type)
        print("Quantity Changed:", self.quantityChanged)


# Main function
if __name__ == "__main__":
    t1 = Transaction(1, "Update", -3)
    t1.createTransaction()
