namespace java com.example.order
namespace py order_service

// Структура данных для заказа
struct Order {
  1: i64 orderId,
  2: string customerName,
  3: string customerEmail,
  4: list<OrderItem> items,
  5: double totalAmount,
  6: string status,
  7: i64 timestamp
}

// Структура для элемента заказа
struct OrderItem {
  1: i64 itemId,
  2: string productName,
  3: i32 quantity,
  4: double price
}

// Структура для запроса создания заказа
struct CreateOrderRequest {
  1: string customerName,
  2: string customerEmail,
  3: list<OrderItem> items
}

// Структура для ответа на создание заказа
struct CreateOrderResponse {
  1: bool success,
  2: string message,
  3: Order order
}

// Структура для запроса получения заказа
struct GetOrderRequest {
  1: i64 orderId
}

// Исключение для случая, когда заказ не найден
exception OrderNotFoundException {
  1: string message
}

// Сервис для обработки заказов
service OrderService {
  // Создание нового заказа
  CreateOrderResponse createOrder(1: CreateOrderRequest request),
  
  // Получение информации о заказе по ID
  Order getOrder(1: GetOrderRequest request) throws (1: OrderNotFoundException notFound),
  
  // Обновление статуса заказа
  bool updateOrderStatus(1: i64 orderId, 2: string status) throws (1: OrderNotFoundException notFound),
  
  // Получение всех заказов клиента
  list<Order> getOrdersByCustomer(1: string customerEmail)
}