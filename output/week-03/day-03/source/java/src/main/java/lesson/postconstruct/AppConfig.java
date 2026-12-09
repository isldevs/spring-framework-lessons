package lesson.postconstruct;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Import;
import org.springframework.context.annotation.Lazy;

@Configuration(proxyBeanMethods = false)
@Import(PaymentClient.class)
public class AppConfig {
    @Bean public Trace trace() { return new Trace(); }
    @Bean public Settings settings() { return new Settings("https://payments.example.test"); }
    @Bean @Lazy public UnrelatedBean unrelatedBean(Trace trace) { return new UnrelatedBean(trace); }
}
