package lesson.selection;
import org.springframework.beans.factory.annotation.Qualifier;
public final class QualifiedOrderService {
    private final PaymentGateway gateway;
    public QualifiedOrderService(@Qualifier("bank") PaymentGateway dependency) { gateway = dependency; }
    public PaymentGateway gateway() { return gateway; }
}
