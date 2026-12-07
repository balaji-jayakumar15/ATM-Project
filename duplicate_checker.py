from db import fetch_one
from datetime import datetime


def is_duplicate_transaction(account_number, amount):
    """
    Returns True if the same withdrawal amount was
    made by the same account within the last 30 seconds.
    """

    transaction = fetch_one(
        """
        SELECT amount, transaction_time
        FROM transactions
        WHERE account_number=%s
        AND transaction_type='Withdraw'
        ORDER BY transaction_time DESC
        LIMIT 1
        """,
        (account_number,)
    )

    if transaction is None:
        return False

    last_amount = float(transaction["amount"])

    last_time = transaction["transaction_time"]

    current_time = datetime.now()

    seconds = (current_time - last_time).total_seconds()

    if last_amount == amount and seconds <= 30:
        return True

    return False