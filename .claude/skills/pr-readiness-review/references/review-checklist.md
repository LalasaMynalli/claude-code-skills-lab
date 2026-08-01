# Review checklist

## Correctness
- Requirement or intended behavior is clear.
- Boundary conditions and invalid inputs are handled.
- Existing behavior is not unintentionally changed.

## Testing
- New business logic has unit tests.
- Integration boundaries are identified.
- Regression impact is described.
- Test claims are backed by command output.

## Delivery risk
High-risk signals include authentication, authorization, payment, schema migration, destructive operations, secrets, public API contracts, and failed CI checks.
