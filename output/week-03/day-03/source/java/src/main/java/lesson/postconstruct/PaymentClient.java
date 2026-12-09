package lesson.postconstruct;

import jakarta.annotation.PostConstruct;
import java.net.URI;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

@Component
public final class PaymentClient {
    private final Trace trace;
    private Settings settings;
    private boolean validated;
    private int callbackCalls;
    private URI endpoint;

    // Trace is constructor-supplied instrumentation; Settings is the illustrated setter dependency.
    public PaymentClient(Trace trace) {
        this.trace = trace;
        trace.record("constructed", settings != null, validated);
    }

    @Autowired
    public void setSettings(Settings settings) {
        this.settings = settings;
        trace.record("injected", settings != null, validated);
    }

    @PostConstruct
    public void validate() {
        callbackCalls++;
        trace.record("post-construct", settings != null, validated);
        endpoint = URI.create(settings.endpoint());
        if (!"https".equals(endpoint.getScheme()) || endpoint.getHost() == null) {
            throw new IllegalStateException("endpoint must use https and include a host");
        }
        validated = true;
        trace.record("validated", settings != null, validated);
    }

    public String use() {
        if (!validated) throw new IllegalStateException("client has not been initialized");
        trace.record("used", settings != null, validated);
        return "ready:" + endpoint.getHost();
    }

    public Settings settings() { return settings; }
    public boolean validated() { return validated; }
    public int callbackCalls() { return callbackCalls; }
}
