package lesson.initfailure;

import java.io.PrintWriter;
import java.io.StringWriter;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.BeanCreationException;
import static org.junit.jupiter.api.Assertions.*;

public final class InitializationFailureTest {
    private static void capture(BeanCreationException exception, String filename) throws Exception {
        var writer = new StringWriter();
        exception.printStackTrace(new PrintWriter(writer));
        Files.createDirectories(Path.of("../evidence"));
        Files.writeString(Path.of("../evidence", filename), writer.toString());
    }
    private static void assertInvalidCause(BeanCreationException exception) {
        assertEquals("configValidator", exception.getBeanName());
        assertInstanceOf(IllegalStateException.class, exception.getMostSpecificCause());
        assertEquals("endpoint must use https and include a host", exception.getMostSpecificCause().getMessage());
    }

    @Test
    void eagerInitializationFailureAbortsContextRefresh() throws Exception {
        var trace = new Trace();
        try (var context = Contexts.unrefreshed(DemoConfigs.EagerInvalid.class, trace)) {
            // Configuration processing registers this @Bean definition during refresh.
            var exception = assertThrows(BeanCreationException.class, context::refresh);
            assertInvalidCause(exception);
            assertFalse(context.isActive());
            assertEquals(List.of("constructed", "initializing", "rejected"), trace.events());
            assertEquals(1, trace.callbackCalls());
            assertFalse(context.getBeanFactory().getBeanDefinition("configValidator").isLazyInit());
            assertTrue(context.getBeanFactory().getBeanDefinition("configValidator").isSingleton());
            capture(exception, "java-eager-refresh-stacktrace.txt");
            System.out.println("eager refresh failed: true");
            System.out.println("eager exception: " + exception.getClass().getSimpleName());
            System.out.println("eager root cause: " + exception.getMostSpecificCause().getClass().getSimpleName());
            System.out.println("eager root message: " + exception.getMostSpecificCause().getMessage());
            System.out.println("eager context active: " + context.isActive());
            System.out.println("eager trace: " + trace.joined());
        }
    }

    @Test
    void correctedConfigurationInitializesInAFreshContext() {
        var trace = new Trace();
        try (var context = Contexts.unrefreshed(DemoConfigs.Valid.class, trace)) {
            context.refresh();
            assertTrue(context.isActive());
            assertEquals(List.of("constructed", "initializing", "initialized"), trace.events());
            assertFalse(context.getBeanFactory().getBeanDefinition("configValidator").isLazyInit());
            var validator = context.getBean(ConfigValidator.class);
            assertSame(validator, context.getBean(ConfigValidator.class));
            assertTrue(validator.initialized());
            assertEquals("ready:api.example.test", validator.use());
            assertEquals(1, trace.callbackCalls());
            assertEquals(List.of("constructed", "initializing", "initialized", "used"), trace.events());
            System.out.println("corrected refresh passed: true");
            System.out.println("corrected context active: " + context.isActive());
            System.out.println("corrected result: ready:api.example.test");
            System.out.println("corrected callback calls: " + trace.callbackCalls());
            System.out.println("corrected trace: " + trace.joined());
        }
    }

    @Test
    void lazyLookupFailureDoesNotDeactivateAlreadyRunningContext() throws Exception {
        var trace = new Trace();
        try (var context = Contexts.unrefreshed(DemoConfigs.LazyInvalid.class, trace)) {
            context.refresh();
            assertTrue(context.isActive());
            assertTrue(context.getBeanFactory().getBeanDefinition("configValidator").isLazyInit());
            assertEquals(List.of(), trace.events());
            assertEquals(0, trace.callbackCalls());
            var healthy = context.getBean(HealthyBean.class);
            var exception = assertThrows(BeanCreationException.class, () -> context.getBean(ConfigValidator.class));
            assertInvalidCause(exception);
            assertTrue(context.isActive());
            assertFalse(context.getBeanFactory().containsSingleton("configValidator"));
            assertSame(healthy, context.getBean(HealthyBean.class));
            assertEquals("healthy", healthy.ping());
            assertEquals(List.of("constructed", "initializing", "rejected"), trace.events());
            assertEquals(1, trace.callbackCalls());
            capture(exception, "java-lazy-lookup-stacktrace.txt");
            System.out.println("lazy refresh passed: true");
            System.out.println("lazy callback calls after refresh: 0");
            System.out.println("lazy lookup failed: true");
            System.out.println("lazy context active after failure: " + context.isActive());
            System.out.println("healthy bean result after failure: " + healthy.ping());
            System.out.println("lazy trace: " + trace.joined());
        }
    }
}
