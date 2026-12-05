package lesson.initialization;

import java.util.ArrayList;
import java.util.List;

/** Only the illustrated application bean is recorded, not every container event. */
public final class Trace {
    public record Event(String stage, boolean dependencyPresent, boolean initialized) {
        @Override public String toString() {
            return stage + " | dependency=" + dependencyPresent + " | initialized=" + initialized;
        }
    }

    private final List<Event> events = new ArrayList<>();
    LifecycleBean constructedBean;

    void record(String stage, boolean dependencyPresent, boolean initialized) {
        events.add(new Event(stage, dependencyPresent, initialized));
    }

    public List<Event> events() { return List.copyOf(events); }
    public List<String> stages() { return events.stream().map(Event::stage).toList(); }
}
