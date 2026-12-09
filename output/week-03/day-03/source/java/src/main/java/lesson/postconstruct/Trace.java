package lesson.postconstruct;

import java.util.ArrayList;
import java.util.List;

public final class Trace {
    public record Event(String stage, boolean dependencyPresent, boolean validated) {}
    private final List<Event> events = new ArrayList<>();
    private int unrelatedCreations;
    public void record(String stage, boolean dependencyPresent, boolean validated) {
        events.add(new Event(stage, dependencyPresent, validated));
    }
    public List<Event> events() { return List.copyOf(events); }
    public List<String> stages() { return events.stream().map(Event::stage).toList(); }
    public void unrelatedCreated() { unrelatedCreations++; }
    public int unrelatedCreations() { return unrelatedCreations; }
}
