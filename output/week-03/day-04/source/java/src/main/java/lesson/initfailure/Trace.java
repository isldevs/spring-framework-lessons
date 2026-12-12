package lesson.initfailure;

import java.util.ArrayList;
import java.util.List;

/** Application-owned instrumentation, not a universal Spring state machine. */
public final class Trace {
    private final List<String> events = new ArrayList<>();
    private int callbacks;
    public void record(String event) { events.add(event); }
    public void callback() { callbacks++; }
    public int callbackCalls() { return callbacks; }
    public List<String> events() { return List.copyOf(events); }
    public String joined() { return String.join(" > ", events); }
}
