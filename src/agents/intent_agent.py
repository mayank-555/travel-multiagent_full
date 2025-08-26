def parse_intent(user_input: str) -> dict:
    text = user_input.lower()
    if "flight" in text and "hotel" in text:
        return {"intent": "both"}
    elif "flight" in text:
        return {"intent": "flight"}
    elif "hotel" in text:
        return {"intent": "hotel"}
    return {"intent": "unknown"}
