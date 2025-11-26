from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict

app = FastAPI()

# Mock database for storing user data
MOCK_DATABASE = {
    'shoby': {'pin_number': '1234', 'bank_balance': 1000},
    'ali': {'pin_number': '5678', 'bank_balance': 500},
    'asad': {'pin_number': '9876', 'bank_balance': 2500},

    # Your user
    'shoaib': {'pin_number': '0000', 'bank_balance': 1500}
}

class User(BaseModel):
    name: str
    pin_number: str

class BankTransfer(BaseModel):
    sender_name: str
    recipient_name: str
    amount: int


@app.post("/authenticate")
def authenticate(user: User):
    if user.name in MOCK_DATABASE and MOCK_DATABASE[user.name]['pin_number'] == user.pin_number:
        return {
            "message": f"Welcome {user.name}! Authentication successful.",
            "bank_balance": MOCK_DATABASE[user.name]['bank_balance']
        }
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")


@app.post("/bank-transfer")
def bank_transfer(transfer: BankTransfer):

    # Check users exist
    if transfer.sender_name not in MOCK_DATABASE:
        raise HTTPException(status_code=404, detail="Sender not found")

    if transfer.recipient_name not in MOCK_DATABASE:
        raise HTTPException(status_code=404, detail="Recipient not found")

    # Check balance
    if MOCK_DATABASE[transfer.sender_name]['bank_balance'] < transfer.amount:
        raise HTTPException(status_code=400, detail="Insufficient funds")

    # Process transfer
    MOCK_DATABASE[transfer.sender_name]['bank_balance'] -= transfer.amount
    MOCK_DATABASE[transfer.recipient_name]['bank_balance'] += transfer.amount

    return {
        "message": f"{transfer.amount} transferred successfully!",
        "sender_new_balance": MOCK_DATABASE[transfer.sender_name]['bank_balance'],
        "recipient_new_balance": MOCK_DATABASE[transfer.recipient_name]['bank_balance']
    }


@app.get("/me/{name}")
def me(name: str):
    if name not in MOCK_DATABASE:
        raise HTTPException(status_code=404, detail="User not found")

    return {
        "name": name,
        "bank_balance": MOCK_DATABASE[name]['bank_balance']
    }
