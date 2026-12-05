## Purpose

Provide a faithful, testable representation of Polar AccessLink v3 request and response types derived from the published OpenAPI contract.

## ADDED Requirements

### Requirement: Contract fidelity

The repository MUST vendor the official Polar `swagger.yaml` and MUST generate request and response models from it. Model tests MUST validate the anonymized `exercise.json` fixture.

#### Scenario: Full exercise payload validates

- **WHEN** the generated `Exercise` model parses `exercise.json`
- **THEN** validation succeeds with no missing required fields

#### Scenario: Spec drift is detected

- **WHEN** CI runs the codegen check mode
- **THEN** regenerated models are identical to the committed models

### Requirement: Fixture coverage

Each AccessLink v3 endpoint family MUST have at least one recorded fixture that the generated models parse.

#### Scenario: Family fixture parses

- **WHEN** the test suite runs for a family fixture
- **THEN** every response model in that family validates
