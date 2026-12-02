package lesson.selection;
import org.springframework.beans.factory.annotation.Qualifier;
import org.springframework.context.annotation.*;
public final class Configs {
    @Configuration @Import(OrderService.class)
    public static class Ambiguous {
        @Bean @Qualifier("card") CardPaymentGateway cardGateway() { return new CardPaymentGateway(); }
        @Bean @Qualifier("bank") BankPaymentGateway bankGateway() { return new BankPaymentGateway(); }
    }
    @Configuration @Import(OrderService.class)
    public static class Preferred {
        @Bean @Primary @Qualifier("card") CardPaymentGateway cardGateway() { return new CardPaymentGateway(); }
        @Bean @Qualifier("bank") BankPaymentGateway bankGateway() { return new BankPaymentGateway(); }
    }
    @Configuration @Import(QualifiedOrderService.class)
    public static class Narrowed {
        @Bean @Primary @Qualifier("card") CardPaymentGateway cardGateway() { return new CardPaymentGateway(); }
        @Bean @Qualifier("bank") BankPaymentGateway bankGateway() { return new BankPaymentGateway(); }
    }
}
