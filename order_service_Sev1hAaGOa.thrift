// Order Processing Service Definition
// Thrift IDL file for handling customer orders

namespace java com.example.orderservice
namespace py order_service

// Enumeration for order status
enum OrderStatus {
  PENDING = 1,
  CONFIRMED = 2,
  PROCESSING = 3,
  SHIPPED = 4,
  DELIVERED = 5,
  CANCELLED = 6
}

// Exception for invalid orders
exception InvalidOrderException {
  1: string message,
  2: i32 errorCode
}

// Order structure
struct Order {
  1: required string orderId,
  2: required string customerId,
  3: required list<OrderItem> items,
  4: optional string notes,
  5: optional OrderStatus status = OrderStatus.PENDING,
  6: optional double totalAmount
}

// Order item structure
struct OrderItem {
  1: required string productId,
  2: required i32 quantity,
  3: required double price
}

// Service interface for order processing
service OrderService {
  // Create a new order
  string createOrder(1: Order order) throws (1: InvalidOrderException ex),
  
  // Get order by ID
  Order getOrder(1: string orderId) throws (1: InvalidOrderException ex),
  
  // Update order status
  bool updateOrderStatus(1: string orderId, 2: OrderStatus status) throws (1: InvalidOrderException ex),
  
  // Cancel an order
  bool cancelOrder(1: string orderId) throws (1: InvalidOrderException ex),
  
  // Get all orders for a customer
  list<Order> getOrdersByCustomer(1: string customerId)
}