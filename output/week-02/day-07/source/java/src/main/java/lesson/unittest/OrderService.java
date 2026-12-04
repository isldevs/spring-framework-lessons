package lesson.unittest;

import java.util.Objects;

public final class OrderService {
    private final PaymentGateway gateway;

    public OrderService(PaymentGateway gateway) {
        this.gateway = Objects.requireNonNull(gateway, "gateway");
    }

    public String placeOrder(int unitCents, int quantity) {
        if (unitCents <= 0 || quantity <= 0) {
            throw new IllegalArgumentException("Price and quantity must be positive");
        }
        int totalCents = Math.multiplyExact(unitCents, quantity);
        return "order:" + gateway.charge(totalCents);
    }

    PaymentGateway gateway() {
        return gateway;
    }
}
