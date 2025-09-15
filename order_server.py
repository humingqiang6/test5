#!/usr/bin/env python3

import sys
import uuid
from datetime import datetime
from thrift.transport import TSocket
from thrift.transport import TTransport
from thrift.protocol import TBinaryProtocol
from thrift.server import TServer

# Импортируем сгенерированные классы
sys.path.append('/workspace/generated')
from order_service import OrderService
from order_service.ttypes import *

# Простое хранилище заказов в памяти
class OrderHandler:
    def __init__(self):
        self.orders = {}

    def createOrder(self, request):
        # Создаем новый заказ
        order_id = str(uuid.uuid4())
        total_amount = sum(item.price * item.quantity for item in request.items)
        
        order = Order(
            order_id=order_id,
            customer_id=request.customer_id,
            items=request.items,
            total_amount=total_amount,
            status=OrderStatus.PENDING,
            shipping_address=request.shipping_address,
            created_at=datetime.now().isoformat()
        )
        
        # Сохраняем заказ
        self.orders[order_id] = order
        
        # Возвращаем ответ
        response = CreateOrderResponse(
            success=True,
            message="Order created successfully",
            order=order
        )
        return response

    def getOrder(self, request):
        # Получаем заказ по ID
        order_id = request.order_id
        if order_id in self.orders:
            response = GetOrderResponse(
                success=True,
                message="Order found",
                order=self.orders[order_id]
            )
        else:
            response = GetOrderResponse(
                success=False,
                message="Order not found",
                order=None
            )
        return response

    def updateOrderStatus(self, order_id, new_status):
        # Обновляем статус заказа
        if order_id in self.orders:
            self.orders[order_id].status = new_status
            response = GetOrderResponse(
                success=True,
                message="Order status updated",
                order=self.orders[order_id]
            )
        else:
            response = GetOrderResponse(
                success=False,
                message="Order not found",
                order=None
            )
        return response

if __name__ == '__main__':
    handler = OrderHandler()
    processor = OrderService.Processor(handler)
    transport = TSocket.TServerSocket(host='127.0.0.1', port=9090)
    tfactory = TTransport.TBufferedTransportFactory()
    pfactory = TBinaryProtocol.TBinaryProtocolFactory()
    
    server = TServer.TSimpleServer(processor, transport, tfactory, pfactory)
    
    print("Starting Thrift Order Service server on port 9090...")
    server.serve()