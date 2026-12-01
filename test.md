# Entity Matching – Functional & Technical Documentation

## 1. Context and Objectives

The entity matching process aims to identify legal entities shared across different data sources and the Identification Database, ensuring entity consistency and uniqueness within the legal entity repository.

Two types of matching processes are distinguished, depending on the nature and purpose of the incoming data source:

- **Internal Sources Matching:** matching of entities originating from internal sources intended for registration within the Identification Database, such as RMPM and RCX.
- **External Sources Matching:** matching of entities originating from external data providers against existing entities within the Identification Database.

Each matching process follows specific business rules, data selection criteria and processing workflows.

## 2. Internal Sources Matching

### 2.1. General Principle

The internal sources matching process relies on two input datasets:

- **Incoming Source Dataset:** entities provided by an internal source, such as RMPM or RCX.
- **Identification Dataset:** eligible entities retrieved from the main `Entity` table of the Identification Database.

The matching engine compares these two datasets to identify entities that already exist within the repository.

Two outcomes are possible:

| Matching outcome | Expected action |
|---|---|
| Matched entity | Association with an existing entity |
| Unmatched entity | Registration within the Identification Database |

### 2.2. RMPM Existence Flag

The main `Entity` table contains a field named `RMPM existence flag`, which indicates whether an entity originates from RMPM.

| Registration source | RMPM existence flag |
|---|---|
| RMPM | `in RMPM` |
| RMPM Stock | `in RMPM stock` |
| RCX | Empty |

This field is used to determine which existing entities are eligible for internal sources matching.

### 2.3. RMPM Specific Business Rule

**Business requirement:** RMPM entities must be systematically integrated into the Identification Database.

To address this requirement, an enhancement has been introduced in the internal sources matching workflow.

When retrieving entities from the `Entity` table, entities previously registered from RMPM are excluded from the matching candidate dataset.

Consequently, entities with one of the following `RMPM existence flag` values are excluded:

- `in RMPM`
- `in RMPM stock`

Only entities that are not flagged as originating from RMPM remain eligible for matching.

It is important to note that this filtering applies exclusively to the matching candidate dataset. Existing RMPM entities remain stored within the Identification Database.

### 2.4. Current Behaviour – RMPM Only

As of today, RMPM is the only internal source integrated into the process.

Since the existing entities within the Identification Database originate exclusively from RMPM, applying the filtering rule described above results in an empty matching candidate dataset.

The matching engine therefore compares the incoming RMPM dataset against an empty Identification Dataset.

As a result:

- No matching candidates are available.
- No matches are identified.
- All incoming RMPM entities are classified as unmatched.
- All unmatched entities are forwarded to the registration process.

| Indicator | Expected result |
|---|---|
| Eligible existing entities | 0 |
| Matching rate | 0% |
| Unmatched rate | 100% |
| Entities forwarded for registration | 100% |

**Expected behaviour:** A 0% matching rate in the current RMPM-only configuration is not an anomaly. It is the expected consequence of the implemented business rule.

### 2.5. Key Technical Considerations

- The filtering rule is applied during data extraction from the `Entity` table.
- An empty matching candidate dataset does not mean that the Identification Database is empty.
- Existing RMPM entities are excluded from matching, not deleted from the repository.
- The current behaviour may evolve when additional internal sources, such as RCX, are integrated.
- The management of existing RMPM records and subsequent updates is addressed separately in the RMPM Delta section.

## 3. External Sources Matching

*To be documented.*

## 4. Matching Trigger and Execution

*To be documented.*

## 5. RMPM Delta Management

*To be documented.*

## 6. Internal Sources Delta Management

*To be documented.*

## 7. External Sources Delta Management

*To be documented.*

## 8. User Interface (UI) Design

*To be documented.*




<img width="400" height="420" alt="image" src="https://github.com/user-attachments/assets/9b7848c6-52e2-4e36-b4aa-03687d9f44ce" />

