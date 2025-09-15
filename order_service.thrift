namespace py order_service

// Структура заказа
struct Order {
    1: i32 id,
    2: string customer_name,
    3: list<string> items,
    4: double total_amount,
    5: string status
}

// Структура для создания нового заказа
struct NewOrder {
    1: string customer_name,
    2: list<string> items,
    3: double total_amount
}

// Исключение для обработки ошибок
exception OrderException {
    1: string message
}

// Сервис для обработки заказов
service OrderProcessor {
    // Создание нового заказа
    i32 createOrder(1: NewOrder order) throws (1: OrderException ex),
    
    // Получение информации о заказе по ID
    Order getOrder(1: i32 orderId) throws (1: OrderException ex),
    
    // Обновление статуса заказа
    void updateOrderStatus(1: i32 orderId, 2: string status) throws (1: OrderException ex),
    
    // Получение всех заказов клиента
    list<Order> getOrdersByCustomer(1: string customerName) throws (1: OrderException ex)
}