// OrderProcessingService.thrift
// Thrift IDL definition for an order processing service

namespace java com.example.order
namespace py order_service

// Structure representing an order item
struct OrderItem {
  1: string productId,
  2: string productName,
  3: i32 quantity,
  4: double price
}

// Structure representing an order
struct Order {
  1: string orderId,
  2: string customerId,
  3: list<OrderItem> items,
  4: double totalAmount,
  5: string status,
  6: i64 timestamp
}

// Exception for invalid orders
exception InvalidOrderException {
  1: string message
}

// Exception for order not found
exception OrderNotFoundException {
  1: string message
}

// Service interface for processing orders
service OrderProcessingService {
  // Create a new order
  string createOrder(1: Order order) throws (1: InvalidOrderException ex),
  
  // Get order details by ID
  Order getOrder(1: string orderId) throws (1: OrderNotFoundException ex),
  
  // Update order status
  bool updateOrderStatus(1: string orderId, 2: string status) throws (1: OrderNotFoundException ex),
  
  // Cancel an order
  bool cancelOrder(1: string orderId) throws (1: OrderNotFoundException ex),
  
  // Get all orders for a customer
  list<Order> getOrdersByCustomer(1: string customerId)
}