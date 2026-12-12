package lesson.initfailure;

import java.net.URI;
import org.springframework.beans.factory.InitializingBean;

/** A singleton whose required configuration is checked during initialization. */
public final class ConfigValidator implements InitializingBean {
    private final Settings settings;
    private final Trace trace;
    private boolean initialized;
    private URI endpoint;

    public ConfigValidator(Settings settings, Trace trace) {
        this.settings = settings;
        this.trace = trace;
        trace.record("constructed");
    }

    @Override
    public void afterPropertiesSet() {
        trace.callback();
        trace.record("initializing");
        endpoint = URI.create(settings.endpoint());
        if (!"https".equals(endpoint.getScheme()) || endpoint.getHost() == null) {
            trace.record("rejected");
            throw new IllegalStateException("endpoint must use https and include a host");
        }
        initialized = true;
        trace.record("initialized");
    }

    public boolean initialized() { return initialized; }

    public String use() {
        if (!initialized) throw new IllegalStateException("validator is not initialized");
        trace.record("used");
        return "ready:" + endpoint.getHost();
    }
}
