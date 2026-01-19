def add_order(order_id, orders=None):
    """
    Args:
        order_id (int): The ID of the order to add.
        orders (list, optional): The list of existing orders. Defaults to None, which creates a new list.
    """
    # Initialize orders list if not provided
    if orders is None:
        orders = []
    # Append the new order ID to the list
    orders.append(order_id)
    # Return the updated list
    return orders
print(add_order(101))
print(add_order(102))
print(add_order(103))