# ============================================================
#   HSBC BANKING ASSISTANT CHATBOT
#   Assignment: Chatbot & Semantic Analysis
#   Domain: Banking Assistant
#   Bank: HSBC — The World's Local Bank
#   Techniques: Intent Detection, Semantic Error Checking,
#               Ambiguity Resolution (Rule-Based / if-else)
# ============================================================

import re


# ─────────────────────────────────────────
# STEP 1: INTENT DETECTION
# 20 intents covered
# ─────────────────────────────────────────

def detect_intent(message):
    """
    Detects intent from user message using keyword/pattern matching.

    All 20 Intents:
        1.  check_balance       → view account balance
        2.  transfer            → send money to another account
        3.  withdraw            → take out cash
        4.  deposit             → add money to account
        5.  loan                → loan/mortgage inquiry
        6.  block_card          → freeze/block debit or credit card
        7.  unblock_card        → unfreeze a blocked card
        8.  open_account        → open new bank account
        9.  close_account       → close existing account
        10. statement           → transaction history
        11. change_pin          → change ATM/card PIN
        12. exchange_rate       → currency exchange rates
        13. international_transfer → send money abroad (SWIFT/IBAN)
        14. cheque_book         → request a cheque book
        15. fixed_deposit       → fixed deposit / term deposit
        16. credit_card_bill    → pay credit card bill
        17. account_details     → get account number / IBAN / SWIFT
        18. complaint           → register a complaint
        19. greeting            → hello / hi
        20. help                → show menu / options
        --  unknown             → nothing matched
    """

    msg = message.lower()

    # 1. Greeting
    if re.search(r'\b(hi|hello|hey|assalam|salam|good morning|good afternoon|good evening|greetings)\b', msg):
        return "greeting"

    # 2. Help
    if re.search(r'\b(help|assist|support|what can you do|options|menu|services|features)\b', msg):
        return "help"

    # 3. Check Balance
    if re.search(r'\b(check|see|view|show|get|tell|what.?s|how much)\b', msg) and \
       re.search(r'\b(balance|account|funds|money|amount)\b', msg):
        return "check_balance"
    if re.search(r'\b(balance|mera balance|account balance)\b', msg):
        return "check_balance"

    # 4. International Transfer (before normal transfer to catch it first)
    if re.search(r'\b(international|abroad|overseas|foreign|swift|iban|wire|remittance|send.*abroad|overseas transfer)\b', msg):
        return "international_transfer"

    # 5. Transfer
    if re.search(r'\b(transfer|send|move|pay|remit)\b', msg) and \
       re.search(r'\b(money|funds|amount|rs|rupees|dollar|\d)\b', msg):
        return "transfer"
    if re.search(r'\b(transfer|send money)\b', msg):
        return "transfer"

    # 6. Withdraw
    if re.search(r'\b(withdraw|withdrawal|take out|cash out|draw|get cash)\b', msg):
        return "withdraw"

    # 7. Deposit
    if re.search(r'\b(deposit|add money|put money|credit my account|add funds|pay in)\b', msg):
        return "deposit"

    # 8. Loan
    if re.search(r'\b(loan|borrow|lending|mortgage|home loan|car loan|auto loan|personal loan|business loan|finance|installment|emi)\b', msg):
        return "loan"

    # 9. Unblock Card (before block to catch it first)
    if re.search(r'\b(unblock|unfreeze|activate|reactivate|enable|unlock)\b', msg) and \
       re.search(r'\b(card|debit|credit|atm)\b', msg):
        return "unblock_card"

    # 10. Block Card
    if re.search(r'\b(block|freeze|cancel|disable|stop|lock|suspend)\b', msg) and \
       re.search(r'\b(card|debit|credit|atm|visa|mastercard)\b', msg):
        return "block_card"
    if re.search(r'\b(block|freeze|lock)\b', msg):
        return "block_card"

    # 11. Close Account
    if re.search(r'\b(close|terminate|shut|delete|remove)\b', msg) and \
       re.search(r'\b(account|banking)\b', msg):
        return "close_account"

    # 12. Open Account
    if re.search(r'\b(open|create|start|new|apply for)\b', msg) and \
       re.search(r'\b(account|saving|current|checking|banking)\b', msg):
        return "open_account"

    # 13. Statement
    if re.search(r'\b(statement|history|transactions?|record|activity|mini statement|last.*transaction|recent.*transaction)\b', msg):
        return "statement"

    # 14. Change PIN
    if re.search(r'\b(change|reset|update|forgot|lost|new)\b', msg) and \
       re.search(r'\b(pin|password|passcode|atm pin)\b', msg):
        return "change_pin"

    # 15. Exchange Rate
    if re.search(r'\b(exchange rate|currency|convert|usd|dollar|euro|pound|eur|gbp|pkr|forex|rate of)\b', msg):
        return "exchange_rate"

    # 16. Cheque Book
    if re.search(r'\b(cheque|checkbook|check book|chequebook|new cheque)\b', msg):
        return "cheque_book"

    # 17. Fixed Deposit
    if re.search(r'\b(fixed deposit|fd|term deposit|time deposit|saving scheme|profit rate|investment)\b', msg):
        return "fixed_deposit"

    # 18. Credit Card Bill
    if re.search(r'\b(credit card bill|pay bill|outstanding|due amount|minimum payment|card payment|credit card payment)\b', msg):
        return "credit_card_bill"

    # 19. Account Details
    if re.search(r'\b(account number|iban|swift code|sort code|routing|account detail|my account info|branch code)\b', msg):
        return "account_details"

    # 20. Complaint
    if re.search(r'\b(complaint|complain|issue|problem|wrong|error|dispute|fraud|unauthorized|scam|not working|report)\b', msg):
        return "complaint"

    return "unknown"


# ─────────────────────────────────────────
# STEP 2: EXTRACT ENTITIES
# ─────────────────────────────────────────

def extract_amount(message):
    """Finds numeric amount in message. Returns float or None."""
    match = re.search(r'[\$£€Rs\.]?\s*(\d[\d,]*\.?\d*)', message)
    if match:
        return float(match.group(1).replace(',', ''))
    return None


def extract_account_number(message):
    """Finds 5–12 digit account/IBAN number. Returns string or None."""
    match = re.search(r'\b(\d{5,12})\b', message)
    if match:
        return match.group(1)
    return None


def extract_currency(message):
    """Finds currency mention in message."""
    match = re.search(r'\b(usd|dollar|euro|eur|pound|gbp|pkr|rupee|cad|aud|aed|sar)\b', message.lower())
    if match:
        return match.group(1).upper()
    return None


# ─────────────────────────────────────────
# STEP 3: SEMANTIC ERROR DETECTION
# ─────────────────────────────────────────

def check_semantic_errors(message, intent):
    """
    Checks for logical/semantic errors in the request.

    Error types:
        missing_field   → required info not provided
        invalid_value   → logically wrong value (negative, zero)
        limit_exceeded  → exceeds allowed transaction limit
        invalid_format  → wrong format (e.g. wrong IBAN length)
        duplicate_action→ trying to do something already done
    """

    errors = []
    amount  = extract_amount(message)
    account = extract_account_number(message)

    # Global: negative numbers
    if re.search(r'(-\s*\d|minus\s+\d|negative\s+\d)', message.lower()):
        errors.append("[SEMANTIC ERROR] invalid_value: Negative amounts are not valid in any banking transaction.")

    # ── Transfer ──
    if intent == "transfer":
        if amount is None:
            errors.append("[SEMANTIC ERROR] missing_field: Transfer amount not specified.")
        elif amount <= 0:
            errors.append("[SEMANTIC ERROR] invalid_value: Transfer amount must be greater than zero.")
        elif amount > 1_000_000:
            errors.append("[SEMANTIC ERROR] limit_exceeded: HSBC single transfer limit is PKR 1,000,000. Use branch for higher amounts.")
        if account is None:
            errors.append("[SEMANTIC ERROR] missing_field: Recipient account number not found.")

    # ── International Transfer ──
    elif intent == "international_transfer":
        if amount is None:
            errors.append("[SEMANTIC ERROR] missing_field: Transfer amount not specified.")
        if account is None and not re.search(r'\b(iban|swift|account)\b', message.lower()):
            errors.append("[SEMANTIC ERROR] missing_field: Recipient IBAN or SWIFT code not provided.")
        if amount and amount > 5_000_000:
            errors.append("[SEMANTIC ERROR] limit_exceeded: International transfer limit is PKR 5,000,000 per transaction.")

    # ── Withdraw ──
    elif intent == "withdraw":
        if amount is None:
            errors.append("[SEMANTIC ERROR] missing_field: Withdrawal amount not mentioned.")
        elif amount <= 0:
            errors.append("[SEMANTIC ERROR] invalid_value: Withdrawal amount must be positive.")
        elif amount > 100_000:
            errors.append("[SEMANTIC ERROR] limit_exceeded: HSBC daily ATM withdrawal limit is PKR 100,000.")

    # ── Deposit ──
    elif intent == "deposit":
        if amount is None:
            errors.append("[SEMANTIC ERROR] missing_field: Deposit amount not specified.")
        elif amount <= 0:
            errors.append("[SEMANTIC ERROR] invalid_value: Deposit amount must be greater than zero.")
        elif amount > 10_000_000:
            errors.append("[SEMANTIC ERROR] limit_exceeded: Cash deposit limit is PKR 10,000,000. Please visit a branch for higher amounts.")

    # ── Loan ──
    elif intent == "loan":
        if amount is None and not re.search(r'\b(how much|rate|type|options|info|details|eligible|criteria)\b', message.lower()):
            errors.append("[SEMANTIC ERROR] missing_field: Loan amount or type not specified (request is too vague).")
        if amount and amount > 50_000_000:
            errors.append("[SEMANTIC ERROR] limit_exceeded: Max personal loan limit is PKR 50,000,000.")

    # ── Fixed Deposit ──
    elif intent == "fixed_deposit":
        if amount is None:
            errors.append("[SEMANTIC ERROR] missing_field: Fixed deposit amount not mentioned.")
        elif amount < 10_000:
            errors.append("[SEMANTIC ERROR] invalid_value: Minimum fixed deposit amount at HSBC is PKR 10,000.")

    # ── Credit Card Bill ──
    elif intent == "credit_card_bill":
        if amount is None:
            errors.append("[SEMANTIC ERROR] missing_field: Payment amount not specified. Please mention how much you want to pay.")

    return errors


# ─────────────────────────────────────────
# STEP 4: AMBIGUITY RESOLUTION
# ─────────────────────────────────────────

def check_ambiguity(message, intent):
    """
    Flags unclear or ambiguous requests that need clarification.

    Ambiguity types:
        pronoun_reference  → unclear pronouns (it, this, that)
        missing_type       → type not specified (debit/credit card?)
        vague_quantifier   → vague amounts (some, few, lot)
        too_short          → message too short
        multiple_intents   → request mixes two actions
        missing_timeframe  → statement with no time period
        missing_currency   → exchange rate with no currency
    """

    ambiguities = []
    msg = message.lower()

    # Pronoun reference
    pronoun = re.search(r'\b(it|this|that|them|there|the thing)\b', msg)
    if pronoun:
        if not re.search(r'\b(balance|card|account|transfer|money|funds|loan|deposit|statement)\b', msg):
            ambiguities.append(
                f"[AMBIGUITY] pronoun_reference: The word '{pronoun.group()}' "
                f"is unclear — what exactly are you referring to?"
            )

    # Block/Unblock card — type not specified
    if intent in ("block_card", "unblock_card"):
        if not re.search(r'\b(debit|credit|atm|visa|mastercard|platinum|gold)\b', msg):
            ambiguities.append(
                "[AMBIGUITY] missing_type: Card type not specified. "
                "Please confirm — debit card or credit card?"
            )

    # Transfer / Withdraw — account type vague
    if intent in ("transfer", "withdraw", "deposit"):
        if re.search(r'\b(account)\b', msg) and \
           not re.search(r'\b(saving|current|checking|salary|business)\b', msg):
            ambiguities.append(
                "[AMBIGUITY] missing_type: Account type not specified. "
                "Which account — savings, current, or salary?"
            )

    # Vague quantifiers
    if re.search(r'\b(some|few|little|lot|several|many|much|enough|certain amount)\b', msg):
        ambiguities.append(
            "[AMBIGUITY] vague_quantifier: Vague quantity detected. "
            "Please provide the exact amount in PKR or another currency."
        )

    # Statement — no time period
    if intent == "statement":
        if not re.search(r'\b(today|yesterday|week|month|year|last|recent|\d+ days|january|february|march|april|may|june|july|august|september|october|november|december)\b', msg):
            ambiguities.append(
                "[AMBIGUITY] missing_timeframe: No time period mentioned. "
                "Please specify — last 7 days, last month, or a specific date range?"
            )

    # Exchange rate — no currency specified
    if intent == "exchange_rate":
        if not re.search(r'\b(usd|dollar|euro|eur|pound|gbp|pkr|cad|aud|aed|sar|yen|jpy|cny|yuan)\b', msg):
            ambiguities.append(
                "[AMBIGUITY] missing_currency: Currency not specified. "
                "Which currency rate do you need? (e.g., USD, EUR, GBP)"
            )

    # International transfer — destination country missing
    if intent == "international_transfer":
        if not re.search(r'\b(usa|uk|uae|dubai|saudi|canada|australia|germany|france|china|india|england|america|europe)\b', msg):
            ambiguities.append(
                "[AMBIGUITY] missing_destination: Destination country not mentioned. "
                "Please specify where you are sending money to."
            )

    # Too short
    if len(message.strip().split()) < 3 and intent == "unknown":
        ambiguities.append(
            "[AMBIGUITY] too_short: Message is too short to process. "
            "Please describe your request in more detail."
        )

    # Multiple intents
    if re.search(r'\b(transfer|send)\b', msg) and re.search(r'\b(withdraw|cash)\b', msg):
        ambiguities.append(
            "[AMBIGUITY] multiple_intents: Your message seems to mention both a transfer and a withdrawal. "
            "Please send one request at a time."
        )

    return ambiguities


# ─────────────────────────────────────────
# STEP 5: GENERATE BOT RESPONSE
# ─────────────────────────────────────────

def generate_response(message, intent, errors, ambiguities):
    """
    Builds the chatbot reply based on:
        1. Hard errors   → reject and explain
        2. Ambiguity     → ask for clarification
        3. Warnings      → ask for missing info
        4. Clean intent  → full response
    """

    amount   = extract_amount(message)
    account  = extract_account_number(message)
    currency = extract_currency(message)

    hard_errors = [e for e in errors if "invalid_value" in e or "limit_exceeded" in e]
    warnings    = [e for e in errors if "missing_field" in e]

    # ── Hard Errors ──
    if hard_errors:
        if "limit_exceeded" in hard_errors[0]:
            return ("⚠  Transaction Limit Exceeded.\n"
                    "This amount exceeds HSBC's allowed limit.\n"
                    "Please visit your nearest HSBC branch or call\n"
                    "HSBC Premier Line: 0800-HSBC (4722) for assistance.")
        if "invalid_value" in hard_errors[0]:
            return ("❌ Invalid Amount Detected.\n"
                    "Please enter a valid positive number.\n"
                    "Example: 'Transfer Rs 5000 to account 123456789'")

    # ── Ambiguity ──
    if ambiguities:
        if intent == "block_card":
            return ("I can block your card immediately.\n"
                    "Please confirm — which card do you want to block?\n"
                    "  A) Debit Card\n"
                    "  B) Credit Card (Visa / Mastercard)")
        if intent == "unblock_card":
            return ("To unblock your card, please confirm:\n"
                    "  A) Debit Card\n"
                    "  B) Credit Card\n"
                    "Also provide your registered mobile number for OTP verification.")
        if intent == "statement":
            return ("Please specify the time period for your statement:\n"
                    "  A) Last 7 days\n"
                    "  B) Last 30 days\n"
                    "  C) Last 3 months\n"
                    "  D) Custom date range")
        if intent == "exchange_rate":
            return ("Which currency exchange rate do you need?\n"
                    "  Popular rates: USD | EUR | GBP | AED | SAR | CAD\n"
                    "Example: 'What is the USD to PKR exchange rate today?'")
        if intent == "international_transfer":
            return ("For international transfers I need:\n"
                    "  1. Destination country\n"
                    "  2. Recipient IBAN / Account number\n"
                    "  3. SWIFT / BIC code of recipient bank\n"
                    "  4. Amount and currency\n"
                    "Example: 'Transfer $500 to IBAN GB29NWBK60161331926819 in UK'")
        if "vague_quantifier" in ambiguities[0]:
            return "Please specify the exact amount in numbers. Example: 'Rs 5000' or '$200'."
        if "pronoun_reference" in ambiguities[0]:
            return "Could you clarify what you are referring to? Please be more specific."
        if "multiple_intents" in ambiguities[0]:
            return "It looks like you mentioned two actions. Please send one request at a time."
        return "I need more information to help you. " + ambiguities[0].split(": ", 1)[-1]

    # ── Missing Fields (Warnings) ──
    if intent == "transfer" and warnings:
        if amount is None and account is None:
            return ("To process a transfer, I need:\n"
                    "  1. Amount       (e.g., Rs 5000)\n"
                    "  2. Account No.  (e.g., 1234567890)\n"
                    "Example: 'Transfer Rs 5000 to account 1234567890'")
        if amount is None:
            return f"How much would you like to transfer to account {account}?"
        if account is None:
            return f"Please provide the recipient HSBC account number for the Rs {amount:,.0f} transfer."

    if intent == "withdraw" and warnings:
        return ("Please specify:\n"
                "  1. Withdrawal amount  (e.g., Rs 10,000)\n"
                "  2. Account type       (Savings / Current)\n"
                "Example: 'Withdraw Rs 10,000 from my savings account'")

    if intent == "deposit" and warnings:
        return ("Please specify:\n"
                "  1. Deposit amount   (e.g., Rs 20,000)\n"
                "  2. Account type     (Savings / Current)\n"
                "Example: 'Deposit Rs 20,000 into my current account'")

    if intent == "loan" and warnings:
        return ("HSBC offers the following loans:\n"
                "  • Personal Loan   — up to PKR 5,000,000\n"
                "  • Home Loan       — up to PKR 50,000,000\n"
                "  • Auto Loan       — up to PKR 10,000,000\n"
                "  • Business Loan   — up to PKR 30,000,000\n"
                "Please specify loan type and amount needed.")

    if intent == "fixed_deposit" and warnings:
        return ("Please mention the amount for your Fixed Deposit.\n"
                "Minimum FD amount at HSBC: PKR 10,000\n"
                "Example: 'I want a fixed deposit of Rs 100,000 for 1 year'")

    if intent == "credit_card_bill" and warnings:
        return ("How much would you like to pay towards your credit card bill?\n"
                "  A) Full outstanding amount\n"
                "  B) Minimum due only\n"
                "  C) Custom amount\n"
                "Please specify.")

    # ── Clean Responses ──

    if intent == "greeting":
        return ("Hello! Welcome to HSBC — The World's Local Bank. 🌍\n"
                "I'm your virtual banking assistant.\n"
                "I can help you with balance, transfers, loans, cards,\n"
                "exchange rates, fixed deposits, and much more.\n"
                "Type 'help' to see all available services.")

    if intent == "help":
        return ("╔══════════════════════════════════════════╗\n"
                "  HSBC VIRTUAL ASSISTANT — SERVICES MENU\n"
                "╚══════════════════════════════════════════╝\n"
                "  1.  Check Balance          → 'Check my balance'\n"
                "  2.  Fund Transfer          → 'Transfer Rs 5000 to account 9876543'\n"
                "  3.  International Transfer → 'Send $500 to IBAN GB29... in UK'\n"
                "  4.  Withdraw Cash          → 'Withdraw Rs 10,000 from savings'\n"
                "  5.  Deposit Money          → 'Deposit Rs 50,000 in current account'\n"
                "  6.  Loan Inquiry           → 'I need a home loan of Rs 2,000,000'\n"
                "  7.  Block Card             → 'Block my debit card'\n"
                "  8.  Unblock Card           → 'Unblock my credit card'\n"
                "  9.  Open Account           → 'Open a savings account'\n"
                "  10. Close Account          → 'I want to close my account'\n"
                "  11. Account Statement      → 'Show my last 30 days statement'\n"
                "  12. Change PIN             → 'I want to change my ATM PIN'\n"
                "  13. Exchange Rate          → 'What is USD to PKR rate today?'\n"
                "  14. Cheque Book            → 'Request a new cheque book'\n"
                "  15. Fixed Deposit          → 'Open FD of Rs 100,000 for 1 year'\n"
                "  16. Credit Card Bill       → 'Pay my credit card bill'\n"
                "  17. Account Details        → 'What is my IBAN number?'\n"
                "  18. Register Complaint     → 'I want to report unauthorized transaction'\n"
                "  19. Help Menu              → 'help'\n"
                "  20. Exit                   → 'exit'")

    if intent == "check_balance":
        return ("🔐 Identity verified via HSBC SecureKey.\n"
                "\n"
                "  ┌─────────────────────────────────────┐\n"
                "  │        ACCOUNT BALANCES              │\n"
                "  ├─────────────────────────────────────┤\n"
                "  │  Savings Account   : PKR 142,350.00 │\n"
                "  │  Current Account   : PKR  58,750.50 │\n"
                "  │  USD Account       : USD   2,450.00 │\n"
                "  │  Credit Card Due   : PKR  12,000.00 │\n"
                "  └─────────────────────────────────────┘\n"
                "\n"
                "Would you like a detailed statement?")

    if intent == "transfer":
        return (f"✅ Transfer Request Received — HSBC FastPay\n"
                f"  Amount        : PKR {amount:,.0f}\n"
                f"  To Account    : {account}\n"
                f"  Transfer Fee  : PKR 0 (Free for HSBC-to-HSBC)\n"
                f"  Est. Time     : Instant\n"
                f"\nPlease enter your HSBC PIN or approve via HSBC Mobile App.")

    if intent == "international_transfer":
        return (f"🌍 HSBC International Transfer — SWIFT\n"
                f"  Amount           : {amount:,.0f} {currency or 'PKR'}\n"
                f"  Recipient IBAN   : {account or 'Not detected — please provide'}\n"
                f"  Transfer Fee     : PKR 2,500 (flat fee)\n"
                f"  Exchange Rate    : Live rate applied at processing\n"
                f"  Processing Time  : 1–3 business days\n"
                f"\nPlease visit your nearest HSBC branch or use HSBC Global app to confirm.")

    if intent == "withdraw":
        return (f"💵 Withdrawal Initiated — HSBC ATM Network\n"
                f"  Amount    : PKR {amount:,.0f}\n"
                f"  Daily Limit Remaining : PKR {100000 - amount:,.0f}\n"
                f"\nPlease proceed to any HSBC ATM and enter your PIN.\n"
                f"HSBC has 10,000+ ATMs worldwide.")

    if intent == "deposit":
        return (f"🏦 Deposit Request Confirmed\n"
                f"  Amount    : PKR {amount:,.0f}\n"
                f"  Credit To : Your Primary Savings Account\n"
                f"\nFunds will reflect within 2 working hours.\n"
                f"Receipt will be sent to your registered email.")

    if intent == "loan":
        if amount:
            return (f"📋 HSBC Loan Application — Pre-Screening\n"
                    f"  Loan Amount    : PKR {amount:,.0f}\n"
                    f"  Interest Rate  : 14% – 22% p.a. (based on credit score)\n"
                    f"  Max Tenure     : 5 years\n"
                    f"  Processing Fee : 1% of loan amount\n"
                    f"\nAn HSBC loan officer will contact you within 24 hours.\n"
                    f"Documents needed: CNIC, salary slips (last 3 months), bank statement.")
        return ("📋 HSBC Loan Products:\n"
                "  • Personal Loan   — 14% p.a. | up to PKR 5M  | 5 years\n"
                "  • Home Loan       — 12% p.a. | up to PKR 50M | 20 years\n"
                "  • Auto Loan       — 16% p.a. | up to PKR 10M | 7 years\n"
                "  • Business Loan   — 18% p.a. | up to PKR 30M | 10 years\n"
                "\nPlease specify loan type and amount to apply.")

    if intent == "block_card":
        return ("🔒 HSBC Card Blocked Successfully.\n"
                "  Status    : BLOCKED ✗\n"
                "  Time      : Effective immediately\n"
                "\nSMS confirmation sent to your registered number.\n"
                "To get a replacement card, visit any HSBC branch with your CNIC.\n"
                "HSBC 24/7 Card Helpline: 0800-4-HSBC (4722)")

    if intent == "unblock_card":
        return ("🔓 Card Unblock Request Received.\n"
                "For security, an OTP has been sent to your registered mobile.\n"
                "Please enter the OTP at the nearest HSBC branch or via HSBC App.\n"
                "Unblocking usually takes 15–30 minutes.")

    if intent == "open_account":
        return ("🏦 HSBC New Account Application\n"
                "\nAccount Types Available:\n"
                "  A) HSBC Savings Account   — Min balance PKR 10,000\n"
                "  B) HSBC Current Account   — Min balance PKR 25,000\n"
                "  C) HSBC Premier Account   — Min balance PKR 500,000\n"
                "  D) HSBC Business Account  — Min balance PKR 50,000\n"
                "\nRequired Documents:\n"
                "  • Original CNIC\n"
                "  • Recent utility bill (address proof)\n"
                "  • Initial deposit amount\n"
                "\nVisit any HSBC branch or apply at: hsbc.com.pk")

    if intent == "close_account":
        return ("⚠  HSBC Account Closure Request\n"
                "\nBefore closing your account, please note:\n"
                "  • All pending transactions will be settled first\n"
                "  • Remaining balance will be issued as a cheque or transfer\n"
                "  • Linked services (salary, auto-pay) will be cancelled\n"
                "\nTo proceed, please visit your nearest HSBC branch with:\n"
                "  • Your CNIC\n"
                "  • HSBC Debit/Credit Card\n"
                "  • Account closure form (available at branch)\n"
                "\nHSBC Customer Care: 0800-HSBC (4722)")

    if intent == "statement":
        return ("📄 HSBC Account Statement — Last 30 Days\n"
                "\n"
                "  ┌──────────────────────────────────────────┐\n"
                "  │  Date        Description         Amount  │\n"
                "  ├──────────────────────────────────────────┤\n"
                "  │  01-May-26   Salary Credit     +120,000  │\n"
                "  │  03-May-26   Online Transfer    -15,000  │\n"
                "  │  05-May-26   ATM Withdrawal     -10,000  │\n"
                "  │  08-May-26   Utility Bill        -3,500  │\n"
                "  │  10-May-26   Online Shopping     -2,100  │\n"
                "  └──────────────────────────────────────────┘\n"
                "\n  Total Debits  : PKR 30,600\n"
                "  Total Credits : PKR 120,000\n"
                "\nFull PDF statement sent to your registered email.")

    if intent == "change_pin":
        return ("🔐 HSBC PIN Change Request\n"
                "\nFor your security, PIN changes must be done:\n"
                "  Option A) At any HSBC ATM using your current PIN\n"
                "  Option B) Via HSBC Mobile App → Settings → Card PIN\n"
                "  Option C) Call HSBC 24/7 helpline: 0800-HSBC (4722)\n"
                "\n⚠  Never share your PIN with anyone, including HSBC staff.")

    if intent == "exchange_rate":
        curr = currency or "USD"
        rates = {
            "USD": "278.50", "EUR": "298.20", "GBP": "348.75",
            "AED": "75.85",  "SAR": "74.20",  "CAD": "204.30",
            "AUD": "181.60", "JPY": "1.85"
        }
        rate = rates.get(curr, "Contact branch for this rate")
        return (f"💱 HSBC Live Exchange Rate\n"
                f"\n"
                f"  1 {curr} = PKR {rate}\n"
                f"\n"
                f"  Other Major Rates Today:\n"
                f"  • 1 USD = PKR 278.50\n"
                f"  • 1 EUR = PKR 298.20\n"
                f"  • 1 GBP = PKR 348.75\n"
                f"  • 1 AED = PKR  75.85\n"
                f"  • 1 SAR = PKR  74.20\n"
                f"\nRates updated every 15 minutes. For forex transactions,\n"
                f"visit hsbc.com.pk/forex or call 0800-HSBC.")

    if intent == "cheque_book":
        return ("📒 HSBC Cheque Book Request\n"
                "  Leaves     : 25 pages (standard)\n"
                "  Delivery   : 5–7 working days\n"
                "  Address    : Your registered mailing address\n"
                "\nRequest confirmed! Tracking SMS will be sent.\n"
                "You can also collect from any HSBC branch.")

    if intent == "fixed_deposit":
        if amount:
            return (f"📈 HSBC Fixed Deposit — Term Plan\n"
                    f"\n"
                    f"  Deposit Amount : PKR {amount:,.0f}\n"
                    f"\n"
                    f"  Available Plans:\n"
                    f"  • 3 months  → 10.5% p.a.\n"
                    f"  • 6 months  → 11.0% p.a.\n"
                    f"  • 1 year    → 12.0% p.a.\n"
                    f"  • 2 years   → 12.5% p.a.\n"
                    f"  • 3 years   → 13.0% p.a.\n"
                    f"\nWhich tenure would you prefer?")
        return ("📈 HSBC Fixed Deposit Plans:\n"
                "  • Min amount  : PKR 10,000\n"
                "  • Max amount  : No limit\n"
                "  • Rates       : 10.5% – 13.0% p.a.\n"
                "  • Tenures     : 3 months to 3 years\n"
                "\nPlease provide the amount you wish to deposit.")

    if intent == "credit_card_bill":
        if amount:
            return (f"💳 HSBC Credit Card Payment\n"
                    f"  Payment Amount    : PKR {amount:,.0f}\n"
                    f"  Outstanding Before: PKR 45,200.00\n"
                    f"  Outstanding After : PKR {45200 - amount:,.0f}\n"
                    f"  Payment Date      : Today\n"
                    f"\nPayment processed. Confirmation SMS sent.")
        return ("💳 HSBC Credit Card Bill\n"
                "  Total Outstanding : PKR 45,200.00\n"
                "  Minimum Due       : PKR  2,260.00\n"
                "  Due Date          : 25th of this month\n"
                "\nHow much would you like to pay?")

    if intent == "account_details":
        return ("🔢 HSBC Account Information\n"
                "\n"
                "  Account Holder  : Abdullah Khan\n"
                "  Account Number  : XXXX-XXXX-7890 (masked)\n"
                "  IBAN            : PK36HBSE0000007890123456\n"
                "  SWIFT / BIC     : HBSEPKKA\n"
                "  Branch Code     : 0042\n"
                "  Branch Name     : HSBC Lahore Main Branch\n"
                "\n⚠  For security, full account number shown only in HSBC App.")

    if intent == "complaint":
        return ("📢 HSBC Complaint Registration\n"
                "\nYour complaint has been logged.\n"
                "  Reference No.  : HSBC-2026-08847\n"
                "  Priority       : High\n"
                "  Resolution SLA : 3–5 working days\n"
                "\nHSBC Complaint Channels:\n"
                "  • Phone    : 0800-HSBC (4722) — 24/7\n"
                "  • Email    : complaints.pk@hsbc.com\n"
                "  • Online   : hsbc.com.pk/complaints\n"
                "  • Branch   : Visit with CNIC for in-person complaint\n"
                "\nYou will receive an SMS update on your registered number.")

    # Unknown
    return ("I'm sorry, I didn't quite understand that. 🤔\n"
            "Please rephrase your request, or type 'help' to see\n"
            "all 20 available HSBC banking services.")


# ─────────────────────────────────────────
# STEP 6: SEMANTIC ANALYSIS DISPLAY
# ─────────────────────────────────────────

def display_analysis(message, intent, errors, ambiguities):
    """Prints the full semantic analysis breakdown."""

    amount  = extract_amount(message)
    account = extract_account_number(message)
    currency = extract_currency(message)

    print("\n" + "═" * 58)
    print("  SEMANTIC ANALYSIS REPORT — HSBC ASSISTANT")
    print("═" * 58)
    print(f"  Input Message   : \"{message}\"")
    print(f"  Detected Intent : {intent.upper()}")
    print(f"  Amount Found    : {('PKR ' + f'{amount:,.0f}') if amount is not None else 'Not found'}")
    print(f"  Account Found   : {account if account else 'Not found'}")
    print(f"  Currency Found  : {currency if currency else 'Not found'}")

    print("\n  ── Semantic Errors ──")
    if errors:
        for e in errors:
            print(f"  {e}")
    else:
        print("  ✓ No semantic errors found")

    print("\n  ── Ambiguity Check ──")
    if ambiguities:
        for a in ambiguities:
            print(f"  {a}")
    else:
        print("  ✓ No ambiguity detected")

    print("═" * 58)


# ─────────────────────────────────────────
# STEP 7: MAIN CHAT LOOP
# ─────────────────────────────────────────

def run_chatbot():
    """Interactive chat loop for HSBC Banking Assistant."""

    print("═" * 58)
    print("   HSBC — THE WORLD'S LOCAL BANK")
    print("   Virtual Banking Assistant")
    print("   (Rule-Based | Semantic Analysis Enabled)")
    print("═" * 58)
    print("   Type 'help' for services | 'exit' to quit\n")
    print("Bot: Hello! Welcome to HSBC Bank. 🌍")
    print("     How can I assist you today?\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Thank you for banking with HSBC. Goodbye!")
            break

        if user_input.lower() in ("exit", "quit", "bye", "goodbye"):
            print("Bot: Thank you for using HSBC Virtual Assistant.")
            print("     Have a wonderful day! 👋")
            break

        if not user_input:
            print("Bot: Please type your request.\n")
            continue

        intent      = detect_intent(user_input)
        errors      = check_semantic_errors(user_input, intent)
        ambiguities = check_ambiguity(user_input, intent)
        response    = generate_response(user_input, intent, errors, ambiguities)

        display_analysis(user_input, intent, errors, ambiguities)
        print(f"\nBot: {response}\n")


# ─────────────────────────────────────────
# STEP 8: DEMO TEST CASES (20 tests)
# ─────────────────────────────────────────

def run_demo_tests():
    """Runs 20 test cases covering all intents and error types."""

    test_cases = [
        ("Hello",                                          "Greeting"),
        ("help",                                           "Help menu"),
        ("Check my account balance",                       "Clean balance check"),
        ("Transfer Rs 8000 to account 3456789012",         "Clean transfer"),
        ("Send money to account 99887",                    "Transfer - missing amount"),
        ("Transfer minus 500 to account 11223344",         "Transfer - negative amount"),
        ("Withdraw 500000 from savings",                   "Withdraw - limit exceeded"),
        ("Deposit Rs 25000 in my current account",         "Clean deposit"),
        ("I need a home loan of Rs 3000000",               "Clean loan"),
        ("I want loan",                                    "Loan - too vague"),
        ("Block it",                                       "Block card - ambiguous pronoun"),
        ("Block my card",                                  "Block card - missing type"),
        ("Unblock my debit card",                          "Unblock card"),
        ("Open a savings account",                         "Open account"),
        ("Show my last month statement",                   "Statement"),
        ("What is USD to PKR rate today",                  "Exchange rate"),
        ("Send $2000 abroad to UK",                        "International transfer"),
        ("I want to change my ATM PIN",                    "Change PIN"),
        ("I want to report an unauthorized transaction",   "Complaint"),
        ("Send some money to account 55667788",            "Vague quantifier"),
    ]

    print("═" * 58)
    print("   HSBC ASSISTANT — DEMO TEST MODE (20 CASES)")
    print("═" * 58)

    for i, (msg, label) in enumerate(test_cases, 1):
        print(f"\n{'═'*58}")
        print(f"  TEST {i:02d} [{label}]")
        print(f"  Input: \"{msg}\"")

        intent      = detect_intent(msg)
        errors      = check_semantic_errors(msg, intent)
        ambiguities = check_ambiguity(msg, intent)
        response    = generate_response(msg, intent, errors, ambiguities)

        display_analysis(msg, intent, errors, ambiguities)
        print(f"\n  Bot Reply:\n  {response.replace(chr(10), chr(10)+'  ')}")

    print("\n" + "═" * 58)
    print("  All 20 tests complete.")
    print("═" * 58)


# ─────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────

if __name__ == "__main__":
    print("\n  HSBC Banking Assistant")
    print("  ──────────────────────")
    print("  1 → Interactive Chat")
    print("  2 → Run 20 Demo Tests")

    choice = input("\n  Enter 1 or 2: ").strip()

    if choice == "2":
        run_demo_tests()
    else:
        run_chatbot()