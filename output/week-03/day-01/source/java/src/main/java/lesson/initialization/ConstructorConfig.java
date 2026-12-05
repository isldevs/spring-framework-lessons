package lesson.initialization;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Import;

@Configuration(proxyBeanMethods = false)
@Import(ConstructorInjectedBean.class)
public class ConstructorConfig {
    @Bean public Trace trace() { return new Trace(); }
    @Bean public Repository repository() { return new Repository(); }
}
