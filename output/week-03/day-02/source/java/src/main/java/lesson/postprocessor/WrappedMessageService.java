package lesson.postprocessor;

/** An ordinary handwritten wrapper; not a JDK/CGLIB or Spring AOP proxy. */
public final class WrappedMessageService implements MessageService {
    private final DefaultMessageService delegate;

    public WrappedMessageService(DefaultMessageService delegate) {
        this.delegate = delegate;
        Trace trace = delegate.trace();
        trace.wrapperCreations++;
        trace.wrapper = this;
        trace.record("wrapper-created");
    }

    @Override public String message() {
        Trace trace = delegate.trace();
        trace.wrapperCalls++;
        trace.record("wrapper-call");
        return "wrapped:" + delegate.message();
    }

    public DefaultMessageService delegate() { return delegate; }
}
