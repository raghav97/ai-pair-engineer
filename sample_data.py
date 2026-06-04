SAMPLE_CODE = """
def process_payment(user_id, amount):
    user = get_user(user_id)
    if user:
        if user.balance > amount:
            user.balance -= amount
            save_user(user)
            send_email(user.email, "Success")
            return "ok"
        return "insufficient funds"
    return "not found"
"""