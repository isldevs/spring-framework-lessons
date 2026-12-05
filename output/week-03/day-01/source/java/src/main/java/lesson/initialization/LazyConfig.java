package lesson.initialization;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Lazy;

@Configuration(proxyBeanMethods = false)
public class LazyConfig {
    @Bean public Trace trace() { return new Trace(); }
    @Bean public Repository repository() { return new Repository(); }
    @Lazy @Bean public LifecycleBean lifecycleBean(Trace trace) { return new LifecycleBean(trace); }
    @Bean public static LifecycleObserver lifecycleObserver() { return new LifecycleObserver(); }
}
