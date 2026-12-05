# Technical claim boundaries

The lesson's instantiated→populated→before-init→initialized→after-init→used sequence is the observed target path for this setter-injected, non-lazy singleton using `InitializingBean.afterPropertiesSet`. Its repository field is null during construction and present before that callback; the initialized application flag is false before the callback and true afterward.

This does not imply every dependency is supplied after construction. The instrumentation Trace is already a constructor argument, and a separate actual constructor-injection test confirms a repository argument is available inside construction. Nor does it imply every bean initializes at refresh: the separate LazyConfig test has0targetevents at refresh and5after lookup.

The static, dependency-free BeanPostProcessor factory avoids early ordinary-bean creation for BPP registration. Its methods observe only LifecycleBean and return the original target. The identity assertion proves this selected processor chain returned the original for this example; it does not establish that all processors behave that way or that proxies are never created.

Spring's exact6.2.11 `doCreateBean` calls createBeanInstance, later populateBean, then initializeBean. `initializeBean` also invokes relevant Aware callbacks before its before/init/after phases; this target does not implement Aware. `@Autowired` setter processing occurs through AutowiredAnnotationBeanPostProcessor during property population. `InitializingBean.afterPropertiesSet` is invoked in invokeInitMethods. The example does not use @PostConstruct and does not generalize an ordering of every annotation callback relative to every custom processor.

The trace records application-visible target events, not every container operation. Recording state and asserting relevant ordering does not measure Spring runtime performance. Default singleton identity, lazy deferral and constructor timing are the tested boundaries; no circular-reference, early-reference, custom scope, destruction or full production-readiness claim is made.

Raw output, command lines, exit codes, XML reports, source hashes, exact framework-source provenance and official claim excerpts are retained in `../evidence/java-*`. Follow those actual records when presenting the video; do not invent additional logs or callback names.
