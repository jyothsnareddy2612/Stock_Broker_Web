mock_funds = {
    "user1": {"funds": 1000.0},
    "user2": {"funds": 500.0},
}


def get_funds(user_id: str) -> dict[str, object]:
    user = mock_funds.get(user_id)
    if user is None:
        user = {"funds": 0.0}
        mock_funds[user_id] = user
    return {"user_id": user_id, "funds": user["funds"]}


def add_funds(user_id: str, amount: float) -> dict[str, object]:
    user = mock_funds.get(user_id)
    if user is None:
        user = {"funds": 0.0}
        mock_funds[user_id] = user
    user["funds"] += amount
    return {"user_id": user_id, "funds": user["funds"], "message": "Funds added successfully"}


def validate_order(user_id: str, order_amount: float) -> dict[str, object]:
    user = mock_funds.get(user_id)
    if user is None:
        return {"is_valid": False, "message": "User not found"}
    if user["funds"] < order_amount:
        return {"is_valid": False, "message": "Insufficient funds"}
    return {"is_valid": True, "message": "Order is valid"}
