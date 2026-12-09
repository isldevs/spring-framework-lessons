package lesson.postconstruct;

import static org.junit.jupiter.api.Assertions.*;
import java.io.PrintWriter;
import java.io.StringWriter;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.BeanCreationException;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;

class PostConstructTest {
    @Test
    void validatesInjectedDependencyAfterConstructionAndBeforeUse() {
        try (var context = new AnnotationConfigApplicationContext()) {
            context.register(AppConfig.class);
            context.refresh();
            Trace trace = context.getBean(Trace.class);
            assertEquals(List.of("constructed", "injected", "post-construct", "validated"), trace.stages());
            assertEquals(List.of(
                new Trace.Event("constructed", false, false),
                new Trace.Event("injected", true, false),
                new Trace.Event("post-construct", true, false),
                new Trace.Event("validated", true, true)), trace.events());
            PaymentClient client = context.getBean(PaymentClient.class);
            assertSame(client, context.getBean(PaymentClient.class));
            assertSame(context.getBean(Settings.class), client.settings());
            assertEquals(1, client.callbackCalls());
            assertTrue(client.validated());
            assertEquals(4, trace.events().size());
            assertEquals(0, trace.unrelatedCreations());
            String result = client.use();
            assertEquals("ready:payments.example.test", result);
            assertEquals(List.of("constructed", "injected", "post-construct", "validated", "used"), trace.stages());
            System.out.println("lifecycle order: " + String.join(" > ", trace.stages()));
            System.out.println("constructor dependency present: " + trace.events().get(0).dependencyPresent());
            System.out.println("callback dependency present: " + trace.events().get(2).dependencyPresent());
            System.out.println("configuration validated: " + client.validated());
            System.out.println("callback calls: " + client.callbackCalls());
            System.out.println("use result: " + result);
            System.out.println("unrelated lazy creations during target callback: " + trace.unrelatedCreations());
            context.getBean(UnrelatedBean.class);
            assertEquals(1, trace.unrelatedCreations());
            System.out.println("unrelated lazy creations after lookup: " + trace.unrelatedCreations());
        }
    }

    @Test
    void invalidConfigurationFailsDuringPostConstruct() throws Exception {
        try (var context = new AnnotationConfigApplicationContext()) {
            context.register(InvalidConfig.class);
            BeanCreationException failure = assertThrows(BeanCreationException.class, context::refresh);
            Throwable root = failure;
            while (root.getCause() != null) root = root.getCause();
            assertInstanceOf(IllegalStateException.class, root);
            assertEquals("endpoint must use https and include a host", root.getMessage());
            assertFalse(context.isActive());
            StringWriter raw = new StringWriter();
            failure.printStackTrace(new PrintWriter(raw));
            Files.writeString(Path.of("../evidence/java-invalid-context-stacktrace.txt"), raw.toString());
            System.out.println("invalid exception: " + failure.getClass().getSimpleName());
            System.out.println("invalid nested cause: " + root.getClass().getSimpleName());
            System.out.println("invalid cause message: " + root.getMessage());
            System.out.println("invalid context active: " + context.isActive());
        }
    }

    @Test
    void plainNewDoesNotInjectOrInvokeAnnotatedCallback() {
        Trace trace = new Trace();
        PaymentClient client = new PaymentClient(trace);
        assertNull(client.settings());
        assertFalse(client.validated());
        assertEquals(0, client.callbackCalls());
        assertEquals(List.of("constructed"), trace.stages());
        IllegalStateException failure = assertThrows(IllegalStateException.class, client::use);
        assertEquals("client has not been initialized", failure.getMessage());
        System.out.println("plain new dependency present: " + (client.settings() != null));
        System.out.println("plain new callback calls: " + client.callbackCalls());
        System.out.println("plain new validated: " + client.validated());
    }
}
