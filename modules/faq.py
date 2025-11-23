FAQS = {
    "minimum balance": "Most banks require a minimum balance, but in this demo app there is no minimum balance restriction.",
    "interest rate": "Interest rates depend on the bank and product. In this app we assume 6-8% for FD and 10-12% for SIP.",
    "what can you do": "I can show your balance, help plan savings, calculate FD/SIP, adjust inflation, split bills and log support issues."
}

def answer_faq(message: str):
    msg = message.lower()
    for key, ans in FAQS.items():
        if key in msg:
            return ans
    return None
