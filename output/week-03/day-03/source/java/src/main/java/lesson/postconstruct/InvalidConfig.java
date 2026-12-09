package lesson.postconstruct;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Import;

@Configuration(proxyBeanMethods = false)
@Import(PaymentClient.class)
public class InvalidConfig {
    @Bean public Trace trace() { return new Trace(); }
    @Bean public Settings settings() { return new Settings("http://payments.example.test"); }
}
