def simulate_orders():
    time.sleep(1)

    with lock:
        for order_id in orders:
            orders[order_id] = "cooking"
            for client_queue in clients.get(order_id, []):
                client_queue.put("cooking")

    time.sleep(1)

    with lock:
        for order_id in orders:
            orders[order_id] = "ready"
            for client_queue in clients.get(order_id, []):
                client_queue.put("ready")