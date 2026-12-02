package lesson.selection;
public final class OrderService {
    private final PaymentGateway gateway;
    public OrderService(PaymentGateway dependency) { gateway = dependency; }
    public PaymentGateway gateway() { return gateway; }
}
