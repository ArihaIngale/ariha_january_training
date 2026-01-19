def count_message(msg, count=0):
    # Increment the count
    count += 1
    # Print the message with the count
    print(f"Message: {msg}, Count: {count}")
    # Return the updated count
    return count
count_message("heya")
count_message("hello")
count_message("welcome")
