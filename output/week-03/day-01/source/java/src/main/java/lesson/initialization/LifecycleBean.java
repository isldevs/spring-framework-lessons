package lesson.initialization;

import java.util.Objects;
import org.springframework.beans.factory.InitializingBean;
import org.springframework.beans.factory.annotation.Autowired;

/** Repository uses setter injection; Trace is constructor-supplied instrumentation. */
public final class LifecycleBean implements InitializingBean {
    private final Trace trace;
    private Repository repository;
    private boolean initialized;

    public LifecycleBean(Trace trace) {
        this.trace = trace;
        trace.constructedBean = this;
        record("instantiated");
    }

    @Autowired
    public void setRepository(Repository repository) {
        this.repository = Objects.requireNonNull(repository, "repository");
        record("populated");
    }

    @Override
    public void afterPropertiesSet() {
        Objects.requireNonNull(repository, "repository must be populated before initialization");
        initialized = true;
        record("initialized");
    }

    void record(String stage) {
        trace.record(stage, repository != null, initialized);
    }

    public boolean initialized() { return initialized; }
    public Repository repository() { return repository; }

    public String use() {
        if (!initialized) throw new IllegalStateException("Not initialized");
        record("used");
        return "ready:" + repository.read();
    }
}
