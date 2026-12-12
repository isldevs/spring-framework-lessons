package lesson.initfailure;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Lazy;

public final class DemoConfigs {
    private DemoConfigs() { }

    @Configuration(proxyBeanMethods = false)
    public static class EagerInvalid {
        @Bean public Settings settings() { return new Settings("http://api.example.test"); }
        @Bean @Lazy(false)
        public ConfigValidator configValidator(Settings settings, Trace trace) {
            return new ConfigValidator(settings, trace);
        }
    }

    @Configuration(proxyBeanMethods = false)
    public static class Valid {
        @Bean public Settings settings() { return new Settings("https://api.example.test"); }
        @Bean @Lazy(false)
        public ConfigValidator configValidator(Settings settings, Trace trace) {
            return new ConfigValidator(settings, trace);
        }
    }

    @Configuration(proxyBeanMethods = false)
    public static class LazyInvalid {
        @Bean public Settings settings() { return new Settings("http://api.example.test"); }
        @Bean @Lazy
        public ConfigValidator configValidator(Settings settings, Trace trace) {
            return new ConfigValidator(settings, trace);
        }
    }
}
