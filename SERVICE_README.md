# Order Service (Python)

This is a simple order processing service implemented using Apache Thrift.

## Files

- `order_service.thrift` - Thrift interface definition
- `gen-py/` - Generated Python code from the Thrift definition
- `order_server.py` - Server implementation
- `order_client.py` - Client implementation for testing
- `run_server.sh` - Script to start the server

## Running the Service

1. Start the server:
   ```bash
   ./run_server.sh
   ```

2. In another terminal, run the client to test:
   ```bash
   python3 order_client.py
   ```

## Service Methods

- `createOrder(NewOrder order)` - Creates a new order and returns its ID
- `getOrder(i32 orderId)` - Retrieves order information by ID
- `updateOrderStatus(i32 orderId, string status)` - Updates the status of an order
- `getOrdersByCustomer(string customerName)` - Retrieves all orders for a specific customer

## Data Structures

### Order
- `id` (i32) - Unique order identifier
- `customer_name` (string) - Name of the customer
- `items` (list<string>) - List of items in the order
- `total_amount` (double) - Total amount of the order
- `status` (string) - Current status of the order

### NewOrder
- `customer_name` (string) - Name of the customer
- `items` (list<string>) - List of items in the order
- `total_amount` (double) - Total amount of the order

### OrderException
- `message` (string) - Error message