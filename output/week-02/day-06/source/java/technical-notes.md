# Technical scope

- Both CardPaymentGateway and BankPaymentGateway implement PaymentGateway; every test registers two compatible candidates.
- Ambiguity is a required constructor-injection startup failure, not merely an ambiguous getBean(type) after a ready context.
- Primary preference applies to the demonstrated single-valued dependency among eligible candidates. It is not "always wins" and does not remove the other bean.
- The bank qualifier is semantic @Qualifier("bank") metadata. It is distinct from the bankGateway bean ID and narrows the injection candidates. Card remains a registered primary bean while the bank-qualified argument receives bank.
- Configurations are separate fresh contexts, not a mutation of an already initialized container.
- Parameter name dependency is retained by -parameters and asserted not to match either bean ID; no accidental name matching supplies the selection.
- Selected runtime implementation, exact managed singleton identity, context state and candidate definition count are genuinely asserted.
- Official current reference documentation is clearly distinguished from version-pinned6.2.11 API documentation. The exact tested behavior supplies version-specific evidence. Qualifier annotations are not treated as simple direct name lookups.
- Full actual negative exception chain and expected Spring refresh warning are captured. No payment or comprehensive business-logic test is performed.
