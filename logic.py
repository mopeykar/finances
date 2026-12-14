from decimal import Decimal, InvalidOperation

def parse_amount(raw_amount):
    cleaned_amount = raw_amount.strip()
    if "," in cleaned_amount:
        raise ValueError ("Commas are not allowed in amounts!")
    
    try:
        amount = Decimal(cleaned_amount)
    except InvalidOperation:
        raise ValueError (f"Invalid amount: {raw_amount!r}")
    
    if amount <=0 or not amount.is_finite():
        raise ValueError ("Enter positive amount!")
    
    return amount
    