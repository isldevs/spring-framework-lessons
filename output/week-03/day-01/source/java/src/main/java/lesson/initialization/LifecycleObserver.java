package lesson.initialization;

import org.springframework.beans.factory.config.BeanPostProcessor;

/** This processor observes the target and returns it unchanged; wrapping is not universal. */
public final class LifecycleObserver implements BeanPostProcessor {
    @Override
    public Object postProcessBeforeInitialization(Object bean, String beanName) {
        if (bean instanceof LifecycleBean target) target.record("before-init");
        return bean;
    }

    @Override
    public Object postProcessAfterInitialization(Object bean, String beanName) {
        if (bean instanceof LifecycleBean target) target.record("after-init");
        return bean;
    }
}
