package lesson.initfailure;

import org.springframework.beans.factory.BeanCreationException;

public final class InitializationFailureDemo {
    public static void main(String[] args) {
        var eagerTrace = new Trace();
        try (var context = Contexts.unrefreshed(DemoConfigs.EagerInvalid.class, eagerTrace)) {
            try {
                context.refresh();
                throw new AssertionError("Eager invalid refresh unexpectedly succeeded");
            } catch (BeanCreationException exception) {
                System.out.println("eager refresh: failed");
                System.out.println("eager exception: " + exception.getClass().getSimpleName());
                System.out.println("eager root cause: " + exception.getMostSpecificCause().getClass().getSimpleName());
                System.out.println("eager root message: " + exception.getMostSpecificCause().getMessage());
                System.out.println("eager context active: " + context.isActive());
                System.out.println("eager trace: " + eagerTrace.joined());
            }
        }
        var validTrace = new Trace();
        try (var context = Contexts.unrefreshed(DemoConfigs.Valid.class, validTrace)) {
            context.refresh();
            System.out.println("corrected refresh: passed");
            System.out.println("corrected context active: " + context.isActive());
            System.out.println("corrected result: " + context.getBean(ConfigValidator.class).use());
            System.out.println("corrected callback calls: " + validTrace.callbackCalls());
            System.out.println("corrected trace: " + validTrace.joined());
        }
        var lazyTrace = new Trace();
        try (var context = Contexts.unrefreshed(DemoConfigs.LazyInvalid.class, lazyTrace)) {
            context.refresh();
            var healthy = context.getBean(HealthyBean.class);
            System.out.println("lazy refresh: passed");
            System.out.println("lazy events after refresh: " + lazyTrace.events().size());
            try {
                context.getBean(ConfigValidator.class);
                throw new AssertionError("Lazy invalid lookup unexpectedly succeeded");
            } catch (BeanCreationException exception) {
                System.out.println("lazy lookup: failed");
                System.out.println("lazy exception: " + exception.getClass().getSimpleName());
                System.out.println("lazy root cause: " + exception.getMostSpecificCause().getClass().getSimpleName());
                System.out.println("lazy context active after failure: " + context.isActive());
                System.out.println("healthy bean result after failure: " + healthy.ping());
                System.out.println("lazy trace: " + lazyTrace.joined());
            }
        }
    }
}
