namespace java com.example.order
namespace py order_service

// Структура заказа
struct Order {
  1: i32 id,
  2: string customerName,
  3: list<string> items,
  4: double totalAmount,
  5: string status
}

// Структура для создания нового заказа
struct NewOrderRequest {
  1: string customerName,
  2: list<string> items,
  3: double totalAmount
}

// Исключение для обработки ошибок
exception OrderException {
  1: string message
}

// Сервис обработки заказов
service OrderService {
  // Создание нового заказа
  i32 createOrder(1: NewOrderRequest request) throws (1: OrderException ex),
  
  // Получение информации о заказе
  Order getOrder(1: i32 orderId) throws (1: OrderException ex),
  
  // Обновление статуса заказа
  bool updateOrderStatus(1: i32 orderId, 2: string status) throws (1: OrderException ex),
  
  // Получение всех заказов клиента
  list<Order> getOrdersByCustomer(1: string customerName) throws (1: OrderException ex)
}