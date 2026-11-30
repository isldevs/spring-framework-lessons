package lesson.injection;

import org.springframework.beans.factory.annotation.Autowired;

public final class FieldPaymentService {
    @Autowired
    private PaymentGateway gateway;

    public String pay(int cents) { return gateway.charge(cents); }
    public PaymentGateway gateway() { return gateway; }
}
