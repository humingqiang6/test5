#!/usr/bin/env python3

import sys
import os
import logging

# Добавляем путь к сгенерированному коду
sys.path.append(os.path.join(os.path.dirname(__file__), 'gen-py'))

from order_service import OrderProcessor
from order_service.ttypes import *
from thrift.transport import TSocket
from thrift.transport import TTransport
from thrift.protocol import TBinaryProtocol
from thrift.server import TServer

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class OrderHandler:
    def __init__(self):
        self.orders = {}
        self.next_order_id = 1
    
    def createOrder(self, order):
        """
        Создание нового заказа
        """
        logger.info(f"Creating order for customer: {order.customer_name}")
        
        new_order = Order()
        new_order.id = self.next_order_id
        new_order.customer_name = order.customer_name
        new_order.items = order.items
        new_order.total_amount = order.total_amount
        new_order.status = "CREATED"
        
        self.orders[self.next_order_id] = new_order
        order_id = self.next_order_id
        self.next_order_id += 1
        
        logger.info(f"Order created with ID: {order_id}")
        return order_id
    
    def getOrder(self, orderId):
        """
        Получение информации о заказе по ID
        """
        logger.info(f"Retrieving order with ID: {orderId}")
        
        if orderId not in self.orders:
            raise OrderException(message=f"Order with ID {orderId} not found")
        
        return self.orders[orderId]
    
    def updateOrderStatus(self, orderId, status):
        """
        Обновление статуса заказа
        """
        logger.info(f"Updating order {orderId} status to: {status}")
        
        if orderId not in self.orders:
            raise OrderException(message=f"Order with ID {orderId} not found")
        
        self.orders[orderId].status = status
        logger.info(f"Order {orderId} status updated to: {status}")
    
    def getOrdersByCustomer(self, customerName):
        """
        Получение всех заказов клиента
        """
        logger.info(f"Retrieving orders for customer: {customerName}")
        
        customer_orders = [
            order for order in self.orders.values() 
            if order.customer_name == customerName
        ]
        
        return customer_orders

if __name__ == '__main__':
    handler = OrderHandler()
    processor = OrderProcessor.Processor(handler)
    transport = TSocket.TServerSocket(host='127.0.0.1', port=9090)
    tfactory = TTransport.TBufferedTransportFactory()
    pfactory = TBinaryProtocol.TBinaryProtocolFactory()
    
    server = TServer.TSimpleServer(processor, transport, tfactory, pfactory)
    
    logger.info("Starting Order Service server on port 9090...")
    server.serve()