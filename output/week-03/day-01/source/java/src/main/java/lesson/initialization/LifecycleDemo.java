package lesson.initialization;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;

public final class LifecycleDemo {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext()) {
            context.register(LifecycleConfig.class);
            context.refresh();
            var trace = context.getBean(Trace.class);
            System.out.println("events before lookup: " + trace.events().size());
            var bean = context.getBean(LifecycleBean.class);
            System.out.println("lookup returns original: " + (bean == trace.constructedBean));
            System.out.println("use result: " + bean.use());
            trace.events().forEach(System.out::println);
        }
    }
}
