package lesson.injection;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class ConstructorPaymentTest {
    private static final class FakeGateway implements PaymentGateway {
        int calls;
        int lastCents;
        @Override public String charge(int cents) {
            calls++;
            lastCents = cents;
            return "fake-paid:" + cents;
        }
    }

    @Test
    void constructWithFakeWithoutLoadingSpring() {
        assertThrows(ClassNotFoundException.class,
                () -> Class.forName("org.springframework.context.ApplicationContext"));
        FakeGateway fake = new FakeGateway();
        ConstructorPaymentService service = new ConstructorPaymentService(fake);
        assertSame(fake, service.gateway());
        assertEquals("fake-paid:2500", service.pay(2500));
        assertEquals(1, fake.calls);
        assertEquals(2500, fake.lastCents);
        System.out.println("isolated result: fake-paid:2500");
        System.out.println("isolated gateway calls: 1");
        System.out.println("isolated charged cents: 2500");
        System.out.println("isolated Spring class absent: true");
    }

    @Test
    void explicitGuardRejectsNull() {
        NullPointerException failure = assertThrows(NullPointerException.class,
                () -> new ConstructorPaymentService(null));
        assertEquals("gateway", failure.getMessage());
        System.out.println("explicit null guard: rejected");
    }
}
