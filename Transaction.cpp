class Transaction {
private:
int transactionID;
string type;
int quantityChanged;

public:
    Transaction(int id, string t, int qty) {
        transactionID = id;
        type = t;
        quantityChanged = qty;
    }
    
    void createTransaction() {
        cout << "Transaction ID: " << transactionID << endl;
        cout << "Type: " << type << endl;
        cout << "Quantity Changed: " << quantityChanged << endl;
    }
};
