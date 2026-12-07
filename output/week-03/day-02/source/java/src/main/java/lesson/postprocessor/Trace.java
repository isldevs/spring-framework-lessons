package lesson.postprocessor;

import java.util.ArrayList;
import java.util.List;

/** Application-owned instrumentation for this one demonstration bean. */
public final class Trace {
    private final List<String> events = new ArrayList<>();
    DefaultMessageService target;
    WrappedMessageService wrapper;
    Object beforeReference;
    Object afterReference;
    AuxiliaryBean auxiliary;
    boolean initializedBefore;
    boolean initializedAfter;
    int wrapperCreations;
    int wrapperCalls;
    int targetCalls;

    public void record(String event) { events.add(event); }
    public List<String> events() { return List.copyOf(events); }
    public String joinedEvents() { return String.join(" > ", events); }
}
