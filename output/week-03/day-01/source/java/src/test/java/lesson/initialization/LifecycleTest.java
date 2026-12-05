package lesson.initialization;

import static org.junit.jupiter.api.Assertions.*;
import java.util.List;
import org.junit.jupiter.api.Test;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;

public class LifecycleTest {
    private static List<Trace.Event> initializationEvents() {
        return List.of(
            new Trace.Event("instantiated", false, false),
            new Trace.Event("populated", true, false),
            new Trace.Event("before-init", true, false),
            new Trace.Event("initialized", true, true),
            new Trace.Event("after-init", true, true));
    }

    @Test
    void recordsSetterPopulationBeforeInitializationAndUse() {
        try (var context = new AnnotationConfigApplicationContext()) {
            context.register(LifecycleConfig.class);
            context.refresh();
            var trace = context.getBean(Trace.class);
            assertEquals(initializationEvents(), trace.events());
            var bean = context.getBean(LifecycleBean.class);
            assertSame(trace.constructedBean, bean);
            assertSame(context.getBean(Repository.class), bean.repository());
            assertTrue(bean.initialized());
            assertEquals(5, trace.events().size(), "Lookup must not repeat initialization");
            assertEquals("ready:repository", bean.use());
            assertEquals(new Trace.Event("used", true, true), trace.events().get(5));
            assertEquals(List.of("instantiated", "populated", "before-init", "initialized", "after-init", "used"), trace.stages());
            System.out.println("lifecycle order: " + String.join(" > ", trace.stages()));
            System.out.println("constructor repository absent: " + !trace.events().get(0).dependencyPresent());
            System.out.println("before init repository present: " + trace.events().get(2).dependencyPresent());
            System.out.println("before init initialized: " + trace.events().get(2).initialized());
            System.out.println("after init initialized: " + trace.events().get(4).initialized());
            System.out.println("lookup returns original: " + (bean == trace.constructedBean));
            System.out.println("normal use result: ready:repository");
        }
    }

    @Test
    void lazyBeanDefersThisLifecycleUntilRequested() {
        try (var context = new AnnotationConfigApplicationContext()) {
            context.register(LazyConfig.class);
            context.refresh();
            var trace = context.getBean(Trace.class);
            assertFalse(context.getBeanFactory().containsSingleton("lifecycleBean"));
            assertTrue(trace.events().isEmpty());
            System.out.println("lazy lifecycle events after refresh: " + trace.events().size());
            var bean = context.getBean(LifecycleBean.class);
            assertTrue(bean.initialized());
            assertTrue(context.getBeanFactory().containsSingleton("lifecycleBean"));
            assertEquals(initializationEvents(), trace.events());
            System.out.println("lazy lifecycle events after lookup: " + trace.events().size());
        }
    }

    @Test
    void constructorDependencyIsAvailableDuringConstruction() {
        try (var context = new AnnotationConfigApplicationContext(ConstructorConfig.class)) {
            var bean = context.getBean(ConstructorInjectedBean.class);
            assertTrue(bean.dependencyAvailableInsideConstructor());
            assertSame(context.getBean(Repository.class), bean.repository());
            assertEquals(List.of(new Trace.Event("constructor-injected", true, false)), context.getBean(Trace.class).events());
            System.out.println("constructor dependency available inside constructor: " + bean.dependencyAvailableInsideConstructor());
        }
    }
}
