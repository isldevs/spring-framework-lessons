package lesson.unittest;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class OrderServiceUnitTest {
    static final class RecordingGateway implements PaymentGateway {
        int calls;
        int lastCents;

        @Override
        public String charge(int cents) {
            calls++;
            lastCents = cents;
            return "fake-paid:" + cents;
        }
    }

    @Test
    void calculatesTotalAndUsesSuppliedFakeWithoutSpring() {
        assertThrows(ClassNotFoundException.class,
                () -> Class.forName("org.springframework.context.ApplicationContext"));
        RecordingGateway fake = new RecordingGateway();
        OrderService service = new OrderService(fake);

        String result = service.placeOrder(1250, 2);

        assertEquals("order:fake-paid:2500", result);
        assertEquals(1, fake.calls);
        assertEquals(2500, fake.lastCents);
        assertSame(fake, service.gateway());
        System.out.println("isolated Spring class absent: true");
        System.out.println("isolated result: " + result);
        System.out.println("isolated gateway calls: " + fake.calls);
        System.out.println("isolated charged cents: " + fake.lastCents);
        System.out.println("isolated gateway same reference: " + (fake == service.gateway()));
    }

    @Test
    void rejectsInvalidQuantityBeforeCallingGateway() {
        assertThrows(ClassNotFoundException.class,
                () -> Class.forName("org.springframework.context.ApplicationContext"));
        RecordingGateway fake = new RecordingGateway();
        OrderService service = new OrderService(fake);

        IllegalArgumentException error = assertThrows(IllegalArgumentException.class,
                () -> service.placeOrder(1250, 0));

        assertEquals("Price and quantity must be positive", error.getMessage());
        assertEquals(0, fake.calls);
        System.out.println("invalid quantity: " + error.getClass().getSimpleName());
        System.out.println("invalid quantity gateway calls: " + fake.calls);
    }
}
