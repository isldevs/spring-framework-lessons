package lesson.postprocessor;

/** A non-target bean used to assert the processor's filter. */
public final class AuxiliaryBean {
    public AuxiliaryBean(Trace trace) { trace.auxiliary = this; }
}
