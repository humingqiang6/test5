namespace py order_service

// Статус заказа
enum OrderStatus {
  PENDING = 1,
  CONFIRMED = 2,
  SHIPPED = 3,
  DELIVERED = 4,
  CANCELLED = 5
}

// Элемент заказа
struct OrderItem {
  1: string product_id,
  2: string product_name,
  3: i32 quantity,
  4: double price
}

// Заказ
struct Order {
  1: string order_id,
  2: string customer_id,
  3: list<OrderItem> items,
  4: double total_amount,
  5: OrderStatus status,
  6: string shipping_address,
  7: string created_at
}

// Запрос на создание заказа
struct CreateOrderRequest {
  1: string customer_id,
  2: list<OrderItem> items,
  3: string shipping_address
}

// Ответ на создание заказа
struct CreateOrderResponse {
  1: bool success,
  2: string message,
  3: Order order
}

// Запрос на получение заказа
struct GetOrderRequest {
  1: string order_id
}

// Ответ на получение заказа
struct GetOrderResponse {
  1: bool success,
  2: string message,
  3: Order order
}

// Сервис обработки заказов
service OrderService {
  CreateOrderResponse createOrder(1: CreateOrderRequest request),
  GetOrderResponse getOrder(1: GetOrderRequest request),
  GetOrderResponse updateOrderStatus(1: string order_id, 2: OrderStatus new_status)
}