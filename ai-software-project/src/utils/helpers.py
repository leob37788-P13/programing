def log_message(message):
    print(f"[LOG] {message}")

def validate_input(input_data, expected_type):
    if not isinstance(input_data, expected_type):
        raise ValueError(f"Expected input of type {expected_type}, got {type(input_data)}")
    return True

def format_response(data):
    return {"status": "success", "data": data}

def handle_error(error_message):
    return {"status": "error", "message": error_message}