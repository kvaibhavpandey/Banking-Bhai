from modules import account, savings, investments, inflation, bills, faq, support

def detect_intent(message: str) -> str:
    text = message.lower()

    if any(x in text for x in ["balance", "how much money", "money left"]):
        return "balance"

    if any(x in text for x in ["add money", "deposit"]):
        return "deposit"

    if any(x in text for x in ["withdraw", "take out"]):
        return "withdraw"

    if any(x in text for x in ["saving goal", "save for", "target"]):
        return "savings_goal"

    if "fd" in text or "fixed deposit" in text:
        return "fd"

    if "sip" in text:
        return "sip"

    if "inflation" in text or "future cost" in text:
        return "inflation"

    if "split" in text or "bill" in text:
        return "bill_split"

    if any(x in text for x in ["help", "what can you do", "features"]):
        return "help"

    if any(x in text for x in ["support", "human", "agent"]):
        return "support"

    # FAQ check
    if faq.answer_faq(text):
        return "faq"

    return "unknown"


def handle_message(message: str, context: dict) -> str:
    intent = detect_intent(message)
    text = message.lower()

    if intent == "balance":
        bal = account.get_balance()
        return f"Your current balance is ₹{bal:.2f}."

    elif intent == "deposit":
        # naive: try to parse last number in message
        amount = _extract_amount(text)
        if amount is None:
            return "How much would you like to deposit? For example: 'deposit 500'."
        new_bal = account.deposit(amount)
        return f"I've added ₹{amount:.2f}. Your new balance is ₹{new_bal:.2f}."

    elif intent == "withdraw":
        amount = _extract_amount(text)
        if amount is None:
            return "How much would you like to withdraw? For example: 'withdraw 300'."
        new_bal, err = account.withdraw(amount)
        if err:
            return err + f" Your current balance is ₹{account.get_balance():.2f}."
        return f"I've withdrawn ₹{amount:.2f}. Your new balance is ₹{new_bal:.2f}."

    elif intent == "savings_goal":
        # Example: "I want to save 60000 in 12 months"
        target = _extract_amount(text)
        months = _extract_last_integer(text)
        if not target or not months:
            return "Tell me like: 'I want to save 60000 in 12 months'."
        per_month = savings.calculate_savings_goal(target, months)
        return f"To reach ₹{target:.2f} in {months} months, save about ₹{per_month:.2f} per month."

    elif intent == "fd":
        # default demo numbers; user can refine
        target = _extract_amount(text) or 10000
        years = _extract_last_integer(text) or 1
        fd_amount = investments.calculate_fd(target, 7.0, years)
        return f"If you invest ₹{target:.2f} in an FD at 7% for {years} year(s), you may get about ₹{fd_amount:.2f}."

    elif intent == "sip":
        monthly = _extract_amount(text) or 2000
        years = _extract_last_integer(text) or 5
        sip_amount = investments.calculate_sip(monthly, 12.0, years)
        return f"Investing ₹{monthly:.2f} per month for {years} years at 12% return could grow to approximately ₹{sip_amount:.2f}."

    elif intent == "inflation":
        base = _extract_amount(text) or 10000
        years = _extract_last_integer(text) or 5
        future = inflation.inflation_adjustment(base, 6.0, years)
        return f"If inflation is ~6%, an item costing ₹{base:.2f} today may cost around ₹{future:.2f} after {years} years."

    elif intent == "bill_split":
        amount = _extract_amount(text)
        people = _extract_last_integer(text)
        if not amount or not people:
            return "Try 'Split a bill of 1200 among 4 people'."
        each = bills.split_bill(amount, people)
        return f"Each person should pay approximately ₹{each:.2f}."

    elif intent == "faq":
        ans = faq.answer_faq(text)
        return ans

    elif intent == "support":
        ticket_id = support.create_ticket("Vaibhav", message)
        return f"I've created a support ticket for you. Your ticket id is #{ticket_id}. A human agent can review it later."

    elif intent == "help":
        return (
            "I'm your Banking Bhai assistant.\n\n"
            "- Check balance (e.g., 'What's my balance?')\n"
            "- Add or withdraw money\n"
            "- Plan savings goals\n"
            "- Calculate FD/SIP\n"
            "- Adjust for inflation\n"
            "- Split bills\n"
            "- Ask FAQs like 'minimum balance', 'interest rate'\n"
            "- Create human support tickets\n"
        )

    # Fallback: ALWAYS REPLY
    return (
        "I may not fully understand that. I'm mainly a banking assistant.\n"
        "You can ask me things like: 'check balance', 'plan savings', 'FD on 10000 for 2 years', "
        "'split 1200 among 3 people', or 'what can you do?'."
    )


def _extract_amount(text: str):
    import re
    nums = re.findall(r"\d+\.?\d*", text)
    if not nums:
        return None
    return float(nums[0])

def _extract_last_integer(text: str):
    import re
    nums = re.findall(r"\d+", text)
    if not nums:
        return None
    return int(nums[-1])
