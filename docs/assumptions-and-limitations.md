# Assumptions and limitations

## Assumptions
- The supplied data is fictional practice data, as stated in the SWYNEX task brief.
- `component` values are limited to compute, network, and storage because these are the values present in the supplied practice data.
- `environment` values are limited to local and preview because these are the values present in the supplied practice data.
- `requests` and `unit_cost` must be numeric and non-negative for this demo.
- `storage_gb` must be numeric and between 0 and 10. The upper bound is a validation rule chosen from the supplied dataset's observed maximum; it is not a provider quota.
- Missing values are rejected and not silently filled.
- The architecture is a logical test design. No real cloud deployment is performed.

## Decisions
- Preserve all original supplied files unchanged.
- Store processed data separately from original input.
- Use Python/pandas for repeatable schema and constraint validation.
- Represent identity, network, and storage as separate architecture boundaries.
- Keep `unit_cost` unchanged because the dictionary does not specify currency, billing period, or calculation formula.

## Limitations
- The task pack does not specify a cloud provider, application framework, availability target, or real traffic profile.
- No live IAM, VPC, firewall, object-storage bucket, or HTTPS endpoint is provisioned.
- The architecture diagram is conceptual and requires provider-specific implementation details before a real deployment.
- Validation evidence is reproducible local test output, not evidence of a live cloud deployment.
