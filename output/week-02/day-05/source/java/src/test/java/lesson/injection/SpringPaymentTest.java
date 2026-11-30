package lesson.injection;

import org.junit.jupiter.api.Test;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.core.SpringVersion;
import static org.junit.jupiter.api.Assertions.*;

class SpringPaymentTest {
    @Test
    void bothManagedImplementationsUseTheSameGatewayAndWork() {
        try (var context = new AnnotationConfigApplicationContext()) {
            context.register(PaymentConfig.class);
            context.refresh();
            assertTrue(context.isActive());
            assertEquals("6.2.11", SpringVersion.getVersion());
            PaymentGateway gateway = context.getBean(PaymentGateway.class);
            FieldPaymentService field = context.getBean(FieldPaymentService.class);
            ConstructorPaymentService constructor = context.getBean(ConstructorPaymentService.class);
            assertSame(gateway, field.gateway());
            assertSame(gateway, constructor.gateway());
            assertEquals("demo-paid:2500", field.pay(2500));
            assertEquals("demo-paid:2500", constructor.pay(2500));
            System.out.println("managed field: demo-paid:2500");
            System.out.println("managed constructor: demo-paid:2500");
            System.out.println("managed gateways same: true");
        }
    }

    @Test
    void plainJavaConstructionLeavesTheAnnotatedFieldUnset() throws Exception {
        FieldPaymentService service = new FieldPaymentService();
        assertEquals(0, FieldPaymentService.class.getDeclaredConstructors()[0].getParameterCount());
        assertNull(service.gateway());
        NullPointerException failure = assertThrows(NullPointerException.class, () -> service.pay(2500));
        System.out.println("manual field null: true");
        System.out.println("manual field pay: " + failure.getClass().getSimpleName());
    }
}
