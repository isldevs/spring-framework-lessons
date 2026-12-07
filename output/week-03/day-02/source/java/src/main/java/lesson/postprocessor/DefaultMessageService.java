package lesson.postprocessor;

import org.springframework.beans.factory.InitializingBean;

public final class DefaultMessageService implements MessageService, InitializingBean {
    private final Trace trace;
    private boolean initialized;

    public DefaultMessageService(Trace trace) {
        this.trace = trace;
        trace.target = this;
        trace.record("constructed");
    }

    @Override public void afterPropertiesSet() {
        initialized = true;
        trace.record("initialized");
    }

    @Override public String message() {
        if (!initialized) throw new IllegalStateException("Target has not initialized");
        trace.targetCalls++;
        trace.record("target-call");
        return "hello";
    }

    public boolean initialized() { return initialized; }
    Trace trace() { return trace; }
}
