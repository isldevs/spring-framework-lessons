package lesson.postprocessor;

import java.util.List;
import org.junit.jupiter.api.Test;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import static org.junit.jupiter.api.Assertions.*;

class PostProcessorTest {
    private static final List<String> INITIAL_EVENTS = List.of(
            "constructed", "before-init", "initialized", "after-init", "wrapper-created");

    @Test void exposesCompatibleWrapperAfterInitializationAndDelegatesToOriginal() {
        try (var context = new AnnotationConfigApplicationContext(AppConfig.class)) {
            Trace trace = context.getBean(Trace.class);
            assertEquals(INITIAL_EVENTS, trace.events());
            MessageService exposed = context.getBean(MessageService.class);
            WrappedMessageService wrapper = assertInstanceOf(WrappedMessageService.class, exposed);
            assertNotSame(trace.target, exposed);
            assertSame(trace.target, wrapper.delegate());
            assertSame(trace.target, trace.beforeReference);
            assertSame(trace.target, trace.afterReference);
            assertFalse(trace.initializedBefore);
            assertTrue(trace.initializedAfter);
            assertSame(exposed, context.getBean("messageService", MessageService.class));
            assertSame(exposed, context.getBean(MessageService.class));
            assertEquals(1, trace.wrapperCreations);
            assertEquals(INITIAL_EVENTS, trace.events(), "Lookup must not rerun these callbacks");
            trace.record("caller-received-wrapper");
            assertEquals("wrapped:hello", exposed.message());
            assertEquals(1, trace.wrapperCalls);
            assertEquals(1, trace.targetCalls);
            assertEquals(List.of("constructed", "before-init", "initialized", "after-init",
                    "wrapper-created", "caller-received-wrapper", "wrapper-call", "target-call"),
                    trace.events());
            System.out.println("lifecycle order: " + trace.joinedEvents());
            System.out.println("context exposes wrapper: true");
            System.out.println("wrapper delegates same original: true");
            System.out.println("before init initialized: " + trace.initializedBefore);
            System.out.println("after init initialized: " + trace.initializedAfter);
            System.out.println("wrapper use result: wrapped:hello");
            System.out.println("wrapper and target calls: 1, 1");
        }
    }

    @Test void leavesNonTargetBeanUnchanged() {
        try (var context = new AnnotationConfigApplicationContext(AppConfig.class)) {
            Trace trace = context.getBean(Trace.class);
            AuxiliaryBean auxiliary = context.getBean(AuxiliaryBean.class);
            assertSame(trace.auxiliary, auxiliary);
            assertEquals(AuxiliaryBean.class, auxiliary.getClass());
            assertEquals(1, trace.wrapperCreations);
            assertEquals(INITIAL_EVENTS, trace.events());
            System.out.println("non-target unchanged: true");
        }
    }

    @Test void factoryProcessorChangesMetadataBeforeTargetSingletonExists() {
        try (var context = new AnnotationConfigApplicationContext(AppConfig.class)) {
            DefinitionMarker marker = context.getBean(DefinitionMarker.class);
            assertTrue(marker.targetDefinitionPresent);
            assertFalse(marker.targetSingletonExisted);
            assertEquals("metadata-only", context.getBeanFactory().getBeanDefinition("messageService")
                    .getAttribute("markedByFactoryProcessor"));
            assertInstanceOf(WrappedMessageService.class, context.getBean(MessageService.class));
            System.out.println("factory callback saw definition: true");
            System.out.println("factory callback saw target singleton: false");
            System.out.println("factory attribute: metadata-only");
        }
    }
}
