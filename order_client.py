#!/usr/bin/env python3

import sys
import os
import logging

# Добавляем путь к сгенерированному коду
sys.path.append(os.path.join(os.path.dirname(__file__), 'gen-py'))

from order_service import OrderProcessor
from order_service.ttypes import *
from thrift import Thrift
from thrift.transport import TSocket
from thrift.transport import TTransport
from thrift.protocol import TBinaryProtocol

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def main():
    try:
        # Создание соединения с сервером
        transport = TSocket.TSocket('127.0.0.1', 9090)
        transport = TTransport.TBufferedTransport(transport)
        protocol = TBinaryProtocol.TBinaryProtocol(transport)
        client = OrderProcessor.Client(protocol)
        
        # Открытие соединения
        transport.open()
        logger.info("Connected to Order Service")
        
        # Создание нового заказа
        logger.info("Creating new order...")
        new_order = NewOrder(
            customer_name="John Doe",
            items=["Pizza", "Coke", "Ice Cream"],
            total_amount=25.50
        )
        
        order_id = client.createOrder(new_order)
        logger.info(f"Created order with ID: {order_id}")
        
        # Получение информации о заказе
        logger.info("Retrieving order information...")
        order = client.getOrder(order_id)
        logger.info(f"Order details: ID={order.id}, Customer={order.customer_name}, "
                    f"Items={order.items}, Total={order.total_amount}, Status={order.status}")
        
        # Обновление статуса заказа
        logger.info("Updating order status...")
        client.updateOrderStatus(order_id, "CONFIRMED")
        logger.info("Order status updated to CONFIRMED")
        
        # Повторное получение информации о заказе для проверки обновления статуса
        updated_order = client.getOrder(order_id)
        logger.info(f"Updated order status: {updated_order.status}")
        
        # Создание еще одного заказа для того же клиента
        logger.info("Creating another order for the same customer...")
        new_order2 = NewOrder(
            customer_name="John Doe",
            items=["Burger", "Fries"],
            total_amount=12.75
        )
        
        order_id2 = client.createOrder(new_order2)
        logger.info(f"Created second order with ID: {order_id2}")
        
        # Получение всех заказов клиента
        logger.info("Retrieving all orders for customer...")
        customer_orders = client.getOrdersByCustomer("John Doe")
        logger.info(f"Found {len(customer_orders)} orders for John Doe")
        
        for order in customer_orders:
            logger.info(f"Order ID: {order.id}, Status: {order.status}, Total: ${order.total_amount}")
        
        # Закрытие соединения
        transport.close()
        logger.info("Disconnected from Order Service")
        
    except OrderException as e:
        logger.error(f"Order Exception: {e.message}")
    except Thrift.TException as e:
        logger.error(f"Thrift Exception: {e.message}")
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")

if __name__ == '__main__':
    main()