package lesson.injection;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Import;

@Configuration
@Import({FieldPaymentService.class, ConstructorPaymentService.class})
public class PaymentConfig {
    @Bean
    PaymentGateway gateway() { return cents -> "demo-paid:" + cents; }
}
