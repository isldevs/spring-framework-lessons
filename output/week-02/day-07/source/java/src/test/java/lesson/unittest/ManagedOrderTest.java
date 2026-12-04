package lesson.unittest;

import org.junit.jupiter.api.Test;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import static org.junit.jupiter.api.Assertions.*;

class ManagedOrderTest {
    @Test
    void samePlainJavaServiceCanBeManagedBySpring() {
        try (var context = new AnnotationConfigApplicationContext(OrderConfig.class)) {
            OrderService service = context.getBean(OrderService.class);
            PaymentGateway gateway = context.getBean(PaymentGateway.class);
            assertSame(gateway, service.gateway());
            assertEquals("order:demo-paid:2500", service.placeOrder(1250, 2));
            assertTrue(context.isActive());
            System.out.println("managed context started: " + context.isActive());
            System.out.println("managed service result: " + service.placeOrder(1250, 2));
            System.out.println("managed gateway same reference: " + (gateway == service.gateway()));
        }
    }
}
