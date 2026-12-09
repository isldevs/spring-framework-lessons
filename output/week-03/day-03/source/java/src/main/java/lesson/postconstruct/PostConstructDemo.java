package lesson.postconstruct;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;

public final class PostConstructDemo {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext()) {
            context.register(AppConfig.class);
            context.refresh();
            Trace trace = context.getBean(Trace.class);
            System.out.println("events before lookup: " + trace.events().size());
            PaymentClient client = context.getBean(PaymentClient.class);
            System.out.println("same bean on repeated lookup: " + (client == context.getBean(PaymentClient.class)));
            System.out.println("callback calls: " + client.callbackCalls());
            System.out.println("dependency available in callback: " + trace.events().get(2).dependencyPresent());
            System.out.println("configuration validated: " + client.validated());
            System.out.println("unrelated lazy creations before use: " + trace.unrelatedCreations());
            System.out.println("use result: " + client.use());
            System.out.println("trace: " + String.join(" > ", trace.stages()));
            for (Trace.Event event : trace.events()) {
                System.out.println(event.stage() + " | dependency=" + event.dependencyPresent() + " | validated=" + event.validated());
            }
            context.getBean(UnrelatedBean.class);
            System.out.println("unrelated lazy creations after lookup: " + trace.unrelatedCreations());
        }
    }
}
