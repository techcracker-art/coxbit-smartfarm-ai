# User roles and access boundaries

## Farmer
Can manage their own profile, farms and fields; submit crop observations; view their own screening cases and reports; and request expert review.

## Agricultural expert
Can access cases assigned to them or explicitly shared for review; add an assessment and request more information. Expert access must be authenticated and auditable.

## Researcher
Can access only approved research datasets and de-identified records under the applicable consent and governance rules. Research access must not automatically grant access to farmer profiles or direct identifiers.

## Administrator
A future operational role for managing users, role assignments and system configuration. Administrative actions should be logged.

## Security principles
- Enforce permissions in the backend, not only by hiding frontend links.
- Apply least-privilege access.
- Do not commit credentials, private images or identifiable farmer records to Git.
- Define consent, retention and deletion rules before collecting real field data.
- Record who reviewed or changed a case and when.
