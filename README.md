# Intermediate Software Development Automated Teller Project

This project will be developed over the course of several assignments.  Each assignment will build on the work done in the previous assignment(s). Ultimately, an entire system will be created to manage bank transactions for clients who have one or more bank accounts.

# Author
### Saad Nidae / 0420161

## Project Main Component
 
- **Accounts and clients:** store balances, account status and client details.
- **Transactions:** process credit card payments and bank transfers.
- **Fees (Strategy pattern):** a transaction can use different fee rules, such as a percentage, or a base fee versus a percentage (whichever is higher).
- **Events (Observer pattern):** when a transaction is processed, it raises an event. Listeners can react to it. The `LoggingListener` prints the transaction details.
