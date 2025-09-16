package com.example.order;

import org.apache.thrift.server.TServer;
import org.apache.thrift.server.TThreadPoolServer;
import org.apache.thrift.transport.TServerSocket;
import org.apache.thrift.transport.TTransportException;
import org.apache.thrift.protocol.TBinaryProtocol;
import org.apache.thrift.protocol.TProtocolFactory;

public class OrderServer {
    public static void main(String[] args) {
        try {
            // Создание обработчика
            OrderServiceHandler handler = new OrderServiceHandler();
            OrderService.Processor<OrderServiceHandler> processor = 
                new OrderService.Processor<>(handler);

            // Настройка сервера
            TServerSocket serverTransport = new TServerSocket(9090);
            TProtocolFactory protocolFactory = new TBinaryProtocol.Factory();
            
            TThreadPoolServer.Args serverArgs = new TThreadPoolServer.Args(serverTransport)
                .processor(processor)
                .protocolFactory(protocolFactory);
            
            TServer server = new TThreadPoolServer(serverArgs);
            
            System.out.println("Starting Order Service server on port 9090...");
            server.serve();
            
        } catch (TTransportException e) {
            e.printStackTrace();
        }
    }
}