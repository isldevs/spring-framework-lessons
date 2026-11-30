package lesson.injection;

import java.util.Objects;

public final class ConstructorPaymentService {
    private final PaymentGateway gateway;

    public ConstructorPaymentService(PaymentGateway gateway) {
        // This explicit check rejects null. Constructor injection alone does not.
        this.gateway = Objects.requireNonNull(gateway, "gateway");
    }

    public String pay(int cents) { return gateway.charge(cents); }
    public PaymentGateway gateway() { return gateway; }
}
