package lesson.postprocessor;

import org.springframework.beans.factory.config.BeanFactoryPostProcessor;
import org.springframework.beans.factory.config.ConfigurableListableBeanFactory;

/** A metadata-only control: deliberately never calls getBean(). */
public final class DefinitionMarker implements BeanFactoryPostProcessor {
    boolean targetDefinitionPresent;
    boolean targetSingletonExisted;

    @Override public void postProcessBeanFactory(ConfigurableListableBeanFactory factory) {
        targetDefinitionPresent = factory.containsBeanDefinition("messageService");
        targetSingletonExisted = factory.containsSingleton("messageService");
        factory.getBeanDefinition("messageService")
                .setAttribute("markedByFactoryProcessor", "metadata-only");
    }
}
