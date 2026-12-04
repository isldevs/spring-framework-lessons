package lesson.unittest;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration(proxyBeanMethods = false)
public class OrderConfig {
    @Bean
    PaymentGateway gateway() {
        return cents -> "demo-paid:" + cents;
    }

    @Bean
    OrderService orderService(PaymentGateway gateway) {
        return new OrderService(gateway);
    }
}
