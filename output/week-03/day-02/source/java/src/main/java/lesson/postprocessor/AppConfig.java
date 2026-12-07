package lesson.postprocessor;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration(proxyBeanMethods = false)
public class AppConfig {
    @Bean public Trace trace() { return new Trace(); }
    @Bean public DefaultMessageService messageService(Trace trace) {
        return new DefaultMessageService(trace);
    }
    @Bean public AuxiliaryBean auxiliaryBean(Trace trace) { return new AuxiliaryBean(trace); }

    // Static and dependency-free: register processors without creating regular beans early.
    @Bean public static WrappingPostProcessor wrappingPostProcessor() {
        return new WrappingPostProcessor();
    }
    @Bean public static DefinitionMarker definitionMarker() { return new DefinitionMarker(); }
}
