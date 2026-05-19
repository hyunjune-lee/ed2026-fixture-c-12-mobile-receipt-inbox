receipts = {}


def save_receipt(receipt_id, merchant, amount):
    if receipt_id in receipts:
        return {"saved": False, "reason": "duplicate"}
    receipts[receipt_id] = {"merchant": merchant, "amount": amount}
    return {"saved": True}
