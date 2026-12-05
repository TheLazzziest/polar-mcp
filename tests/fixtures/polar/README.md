# Polar fixtures

Every identifier, timestamp, and measurement in this directory is synthetic. The
payload shapes mirror the live AccessLink v3 responses so the generated models are
exercised, but no real user or health data is stored here.

When adding a fixture, anonymize it before committing:

- replace `polar_user` / user ids with a placeholder;
- replace exercise, sleep, or transaction ids with synthetic values;
- shift timestamps to a neutral date;
- replace heart rate, samples, zones, and training-load values with synthetic numbers.
