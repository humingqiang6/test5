package com.example.order;

import org.apache.thrift.TException;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicInteger;

public class OrderServiceHandler implements OrderService.Iface {
    private final Map<Integer, Order> orders = new ConcurrentHashMap<>();
    private final Map<String, List<Integer>> customerOrders = new ConcurrentHashMap<>();
    private final AtomicInteger orderIdGenerator = new AtomicInteger(1);

    @Override
    public int createOrder(NewOrderRequest request) throws OrderException, TException {
        // Валидация запроса
        if (request.getCustomerName() == null || request.getCustomerName().isEmpty()) {
            throw new OrderException("Customer name is required");
        }
        
        if (request.getItems() == null || request.getItems().isEmpty()) {
            throw new OrderException("Order must contain at least one item");
        }
        
        if (request.getTotalAmount() <= 0) {
            throw new OrderException("Total amount must be positive");
        }

        // Создание нового заказа
        int orderId = orderIdGenerator.getAndIncrement();
        Order order = new Order();
        order.setId(orderId);
        order.setCustomerName(request.getCustomerName());
        order.setItems(request.getItems());
        order.setTotalAmount(request.getTotalAmount());
        order.setStatus("CREATED");

        // Сохранение заказа
        orders.put(orderId, order);
        
        // Добавление заказа к списку заказов клиента
        customerOrders.computeIfAbsent(request.getCustomerName(), k -> new ArrayList<>()).add(orderId);
        
        System.out.println("Created order #" + orderId + " for customer " + request.getCustomerName());
        return orderId;
    }

    @Override
    public Order getOrder(int orderId) throws OrderException, TException {
        Order order = orders.get(orderId);
        if (order == null) {
            throw new OrderException("Order #" + orderId + " not found");
        }
        return order.deepCopy();
    }

    @Override
    public boolean updateOrderStatus(int orderId, String status) throws OrderException, TException {
        Order order = orders.get(orderId);
        if (order == null) {
            throw new OrderException("Order #" + orderId + " not found");
        }
        
        if (status == null || status.isEmpty()) {
            throw new OrderException("Status cannot be empty");
        }
        
        order.setStatus(status);
        System.out.println("Updated order #" + orderId + " status to " + status);
        return true;
    }

    @Override
    public List<Order> getOrdersByCustomer(String customerName) throws OrderException, TException {
        if (customerName == null || customerName.isEmpty()) {
            throw new OrderException("Customer name is required");
        }
        
        List<Integer> orderIds = customerOrders.getOrDefault(customerName, new ArrayList<>());
        List<Order> customerOrdersList = new ArrayList<>();
        
        for (Integer orderId : orderIds) {
            Order order = orders.get(orderId);
            if (order != null) {
                customerOrdersList.add(order.deepCopy());
            }
        }
        
        return customerOrdersList;
    }
}