package lesson.initfailure;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;

/** Each demonstration gets an independent context and trace. */
public final class Contexts {
    private Contexts() { }
    public static AnnotationConfigApplicationContext unrefreshed(Class<?> config, Trace trace) {
        var context = new AnnotationConfigApplicationContext();
        // The pre-created Trace is observation instrumentation, registered by supplier.
        context.registerBean("trace", Trace.class, () -> trace);
        context.registerBean(HealthyBean.class);
        context.register(config);
        return context;
    }
}
