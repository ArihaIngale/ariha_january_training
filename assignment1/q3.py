def save_error(error, errors=None):
    # If no list is passed, create a new empty list
    if errors is None:
        errors = []
    
    # Add the error to the list
    errors.append(error)
    
    # Return the updated error list
    return errors
print(save_error("Error 404"))
print(save_error("Error 500"))
