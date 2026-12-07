package lesson.postprocessor;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;

public final class PostProcessorDemo {
    public static void main(String[] args) {
        try (var context = new AnnotationConfigApplicationContext()) {
            context.register(AppConfig.class);
            context.refresh();
            Trace trace = context.getBean(Trace.class);
            System.out.println("events before lookup: " + trace.events().size());
            MessageService exposed = context.getBean(MessageService.class);
            trace.record("caller-received-wrapper");
            var wrapper = (WrappedMessageService) exposed;
            System.out.println("exposed class: " + exposed.getClass().getSimpleName());
            System.out.println("exposed is original: " + (exposed == trace.target));
            System.out.println("wrapper delegates original: " + (wrapper.delegate() == trace.target));
            System.out.println("before init initialized: " + trace.initializedBefore);
            System.out.println("after init initialized: " + trace.initializedAfter);
            System.out.println("use result: " + exposed.message());
            System.out.println("wrapper calls: " + trace.wrapperCalls);
            System.out.println("target calls: " + trace.targetCalls);
            System.out.println("trace: " + trace.joinedEvents());
            DefinitionMarker marker = context.getBean(DefinitionMarker.class);
            System.out.println("factory callback saw definition: " + marker.targetDefinitionPresent);
            System.out.println("factory callback saw target singleton: " + marker.targetSingletonExisted);
            System.out.println("factory attribute: " + context.getBeanFactory()
                    .getBeanDefinition("messageService").getAttribute("markedByFactoryProcessor"));
            System.out.println("non-target unchanged: " +
                    (context.getBean(AuxiliaryBean.class) == trace.auxiliary));
        }
    }
}
