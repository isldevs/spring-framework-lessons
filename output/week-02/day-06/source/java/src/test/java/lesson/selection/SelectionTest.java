package lesson.selection;

import java.util.Set;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.NoUniqueBeanDefinitionException;
import org.springframework.beans.factory.UnsatisfiedDependencyException;
import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.core.SpringVersion;
import static org.junit.jupiter.api.Assertions.*;

class SelectionTest {
    private AnnotationConfigApplicationContext context(Class<?> config) {
        var context = new AnnotationConfigApplicationContext();
        context.register(config);
        return context;
    }
    private void assertNoNameFallback(Class<?> service) {
        var parameter = service.getDeclaredConstructors()[0].getParameters()[0];
        assertEquals("dependency", parameter.getName());
        assertFalse(Set.of("cardGateway", "bankGateway").contains(parameter.getName()));
    }
    private Throwable deepest(Throwable failure) {
        while (failure.getCause() != null) failure = failure.getCause();
        return failure;
    }
    private void assertTwoCompatibleDefinitions(AnnotationConfigApplicationContext context) {
        assertEquals(Set.of("cardGateway", "bankGateway"), Set.of(context.getDefaultListableBeanFactory()
                .getBeanNamesForType(PaymentGateway.class, false, false)));
    }
    @Test
    void twoUnpreferredCandidatesFailRequiredConstructorInjection() {
        assertNoNameFallback(OrderService.class);
        try (var context = context(Configs.Ambiguous.class)) {
            var failure = assertThrows(UnsatisfiedDependencyException.class, context::refresh);
            var cause = deepest(failure);
            assertInstanceOf(NoUniqueBeanDefinitionException.class, cause);
            assertEquals(2, ((NoUniqueBeanDefinitionException) cause).getNumberOfBeansFound());
            assertFalse(context.isActive());
            assertTwoCompatibleDefinitions(context);
            System.out.println("ambiguous candidates: 2");
            System.out.println("ambiguous startup: failed");
            System.out.println("ambiguous exception: " + failure.getClass().getSimpleName());
            System.out.println("ambiguous root: " + cause.getClass().getSimpleName());
            failure.printStackTrace(System.out);
        }
    }
    @Test
    void primaryPrefersCardForUnqualifiedSingleDependency() {
        assertNoNameFallback(OrderService.class);
        try (var context = context(Configs.Preferred.class)) {
            context.refresh();
            assertEquals("6.2.11", SpringVersion.getVersion());
            assertTrue(context.isActive());
            assertTwoCompatibleDefinitions(context);
            PaymentGateway selected = context.getBean(OrderService.class).gateway();
            assertInstanceOf(CardPaymentGateway.class, selected);
            assertSame(context.getBean("cardGateway"), selected);
            assertEquals("card", selected.id());
            System.out.println("primary startup: started");
            System.out.println("primary selected: CardPaymentGateway");
            System.out.println("primary same reference: true");
        }
    }
    @Test
    void qualifierNarrowsToBankDespiteCardPrimary() {
        assertNoNameFallback(QualifiedOrderService.class);
        try (var context = context(Configs.Narrowed.class)) {
            context.refresh();
            assertTrue(context.isActive());
            assertTwoCompatibleDefinitions(context);
            assertTrue(context.getDefaultListableBeanFactory().getBeanDefinition("cardGateway").isPrimary());
            PaymentGateway selected = context.getBean(QualifiedOrderService.class).gateway();
            assertInstanceOf(BankPaymentGateway.class, selected);
            assertSame(context.getBean("bankGateway"), selected);
            assertEquals("bank", selected.id());
            System.out.println("qualified startup: started");
            System.out.println("qualified selected: BankPaymentGateway");
            System.out.println("card remains primary: true");
            System.out.println("qualified same reference: true");
            System.out.println("injection parameter: dependency");
            System.out.println("bean ids: cardGateway, bankGateway");
        }
    }
}
