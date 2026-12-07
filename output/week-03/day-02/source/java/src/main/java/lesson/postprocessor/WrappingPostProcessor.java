package lesson.postprocessor;

import org.springframework.beans.factory.config.BeanPostProcessor;

/** Filter carefully so that infrastructure and other application beans are untouched. */
public final class WrappingPostProcessor implements BeanPostProcessor {
    @Override public Object postProcessBeforeInitialization(Object bean, String name) {
        if ("messageService".equals(name) && bean instanceof DefaultMessageService target) {
            Trace trace = target.trace();
            trace.beforeReference = bean;
            trace.initializedBefore = target.initialized();
            trace.record("before-init");
        }
        return bean;
    }

    @Override public Object postProcessAfterInitialization(Object bean, String name) {
        if ("messageService".equals(name) && bean instanceof DefaultMessageService target) {
            Trace trace = target.trace();
            trace.afterReference = bean;
            trace.initializedAfter = target.initialized();
            trace.record("after-init");
            return new WrappedMessageService(target);
        }
        return bean;
    }
}
