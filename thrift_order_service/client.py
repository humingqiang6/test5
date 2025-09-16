#!/usr/bin/env python3

import sys
sys.path.append('gen-py')

from order_service import OrderService
from order_service.ttypes import *

from thrift import Thrift
from thrift.transport import TSocket
from thrift.transport import TTransport
from thrift.protocol import TBinaryProtocol

import logging
logging.basicConfig(level=logging.INFO)

def main():
    # Создаем подключение к серверу
    transport = TSocket.TSocket('localhost', 9090)
    transport = TTransport.TBufferedTransport(transport)
    protocol = TBinaryProtocol.TBinaryProtocol(transport)
    client = OrderService.Client(protocol)
    
    # Открываем соединение
    transport.open()
    
    try:
        # Создаем тестовый заказ
        item1 = OrderItem(
            itemId=1,
            productName="Laptop",
            quantity=1,
            price=1200.00
        )
        
        item2 = OrderItem(
            itemId=2,
            productName="Mouse",
            quantity=2,
            price=25.00
        )
        
        request = CreateOrderRequest(
            customerName="John Doe",
            customerEmail="john.doe@example.com",
            items=[item1, item2]
        )
        
        # Вызываем сервис создания заказа
        response = client.createOrder(request)
        print(f"Created order: {response.message}")
        print(f"Order ID: {response.order.orderId}")
        print(f"Total amount: ${response.order.totalAmount}")
        
        # Получаем созданный заказ
        get_request = GetOrderRequest(orderId=response.order.orderId)
        order = client.getOrder(get_request)
        print(f"\nRetrieved order: {order.orderId} with status {order.status}")
        
        # Обновляем статус заказа
        success = client.updateOrderStatus(order.orderId, "PROCESSING")
        if success:
            print(f"\nUpdated order status to PROCESSING")
            
            # Проверяем обновление
            updated_order = client.getOrder(get_request)
            print(f"Confirmed status: {updated_order.status}")
        
        # Получаем все заказы клиента
        customer_orders = client.getOrdersByCustomer("john.doe@example.com")
        print(f"\nCustomer has {len(customer_orders)} order(s)")
        
    except OrderNotFoundException as e:
        print(f"Order not found: {e.message}")
    except Thrift.TException as tx:
        print(f"Thrift exception: {tx.message}")
    finally:
        # Закрываем соединение
        transport.close()

if __name__ == '__main__':
    main()