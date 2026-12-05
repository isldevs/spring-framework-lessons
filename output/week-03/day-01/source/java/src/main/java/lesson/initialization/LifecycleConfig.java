package lesson.initialization;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration(proxyBeanMethods = false)
public class LifecycleConfig {
    @Bean public Trace trace() { return new Trace(); }
    @Bean public Repository repository() { return new Repository(); }
    @Bean public LifecycleBean lifecycleBean(Trace trace) { return new LifecycleBean(trace); }

    // Static and dependency-free: do not instantiate the configuration/ordinary beans early.
    @Bean public static LifecycleObserver lifecycleObserver() { return new LifecycleObserver(); }
}
