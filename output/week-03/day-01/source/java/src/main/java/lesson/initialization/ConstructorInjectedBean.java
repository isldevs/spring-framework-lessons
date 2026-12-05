package lesson.initialization;

import java.util.Objects;

public final class ConstructorInjectedBean {
    private final Repository repository;
    private final boolean dependencyAvailableInsideConstructor;

    public ConstructorInjectedBean(Repository repository, Trace trace) {
        this.repository = Objects.requireNonNull(repository, "repository");
        dependencyAvailableInsideConstructor = repository != null;
        trace.record("constructor-injected", dependencyAvailableInsideConstructor, false);
    }

    public Repository repository() { return repository; }
    public boolean dependencyAvailableInsideConstructor() { return dependencyAvailableInsideConstructor; }
}
