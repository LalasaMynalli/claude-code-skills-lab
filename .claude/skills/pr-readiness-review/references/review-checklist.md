# Review checklist

## Correctness
- Requirement or intended behavior is clear.
- Boundary conditions and invalid inputs are handled.
- Existing behavior is not unintentionally changed.

## Input validation

For changed business logic, inspect:

- zero values
- negative values
- empty values
- null/missing values where applicable
- boundary conditions
- invalid business states

## Testing
- New business logic has unit tests.
- Integration boundaries are identified. [E.g. Developer mentions what others modules are impacted and changed accordingly]
- Regression impact is described. [E.g. - Developer mentions that this change affects only module 1 leaving module 2 and module 3 intact]
- Test claims are backed by command output.


## Delivery risk
High-risk signals include authentication, authorization, payment, schema migration, destructive operations, secrets, public API contracts, and failed CI checks.
