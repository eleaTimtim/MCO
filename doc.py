# RMPM Matching Remediation Strategy

## 1. Background and Problem Statement

In the previous implementation, RMPM entities were matched against the CleanEntity table.

When an update was received for an RMPM entity, the matching process could identify other RMPM entities as matching candidates.

As a result, RMPM-to-RMPM matching relationships were created and persisted in the Matching Table with an arbitration status.

Consequently, the impacted entities were no longer available in the CleanEntity table.

This behavior is no longer aligned with the expected matching strategy.

## 2. Matching Code Correction

The matching implementation has been corrected to prevent RMPM entities from being matched against other RMPM entities.

With the corrected implementation, the matching process retrieves an empty CleanEntity candidate dataset for this matching flow.

Consequently, no matching candidates are identified, and the impacted RMPM entities are processed as unmatched entities.

When a Matching Update is received for an impacted entity:

- Existing matching records are closed.
- The matching process is replayed using the corrected implementation.
- No RMPM matching candidate is identified.
- The previous RMPM matching relationship is not recreated.
- The entity is inserted into the CleanEntity table.

The corrected implementation therefore provides a natural remediation mechanism through the existing delta processing pipeline.

## 3. Natural Remediation Through Delta Processing

Previously impacted RMPM entities can be automatically remediated whenever a Matching Update is received.

However, relying exclusively on incoming business updates does not guarantee that all impacted entities will be corrected.

Some entities may not receive any updates for an extended period and may therefore remain in an incorrect state.

To ensure complete remediation, a dedicated execution must be triggered for the entire impacted population.

## 4. Proactive Remediation Strategy

The proposed approach consists of artificially triggering a delta for the impacted RMPM entities and leveraging the corrected matching implementation.

### 4.1. Identification of impacted entities

Identify all RMPM entities involved in incorrect RMPM-to-RMPM matching relationships within the Matching Table.

Extract the corresponding TPN IDs to establish the remediation scope.

### 4.2. Flagging impacted entities

Flag the identified entities using a dedicated execution functionality.

This functionality allows the impacted population to be selected and processed independently of standard business-driven updates.

### 4.3. Task Queue notification

Generate notifications in the Task Queue for the flagged entities.

These notifications must trigger a Matching Update to ensure that the matching process is replayed using the corrected implementation.

### 4.4. Execution of the remediation flow

Launch the dedicated execution to trigger the standard delta processing pipeline.

For each impacted entity, the pipeline performs the following operations:

1. Retrieve the entity to be processed.
2. Close its existing matching relationships.
3. Replay the matching process using the corrected implementation.
4. Retrieve an empty eligible CleanEntity candidate dataset.
5. Process the entity as unmatched.
6. Insert the entity into the CleanEntity table.

The impacted entities are therefore automatically restored in the CleanEntity table without requiring a dedicated matching correction algorithm.

### 4.5. Matching Table Cleanup

As part of the remediation process, all obsolete records corresponding to RMPM-to-RMPM matching relationships must be deleted from the Matching Table.

These relationships are no longer relevant under the corrected matching strategy and must not be retained in the Matching Table.

The cleanup operation must be restricted to obsolete RMPM matching relationships.

Matching relationships involving other valid matching sources, such as Orbis and Refinitiv, must remain unaffected.

### 4.6. RMPM Data Preservation

No deletion or modification of the RMPM source data is required as part of this remediation.

All existing records in the RMPM table must be preserved.

The remediation exclusively targets obsolete matching relationships and the restoration of impacted entities in the CleanEntity table.

## 5. Expected Data State

| Component | Before Remediation | After Remediation |
|---|---|---|
| RMPM Table | Existing RMPM source data | Unchanged |
| Matching Table | Obsolete RMPM-to-RMPM matching relationships | Obsolete RMPM matching relationships deleted |
| Arbitration | Impacted entities associated with incorrect matching relationships | Obsolete arbitration relationships removed |
| CleanEntity Table | Impacted RMPM entities missing | Impacted RMPM entities restored |
| Orbis Matching | Existing matching relationships | Unchanged |
| Refinitiv Matching | Existing matching relationships | Unchanged |
| Task Queue | No remediation notifications | Remediation notifications generated and processed |

## 6. Remediation Validation

Following the remediation execution, the following controls must be performed:

- Verify that all impacted TPN IDs have been processed.
- Verify that the impacted entities are available in the CleanEntity table.
- Verify that no obsolete RMPM-to-RMPM matching relationships remain in the Matching Table.
- Verify that no new RMPM-to-RMPM matching relationships have been generated.
- Verify that valid Orbis and Refinitiv matching relationships remain unaffected by the cleanup.
- Verify that the RMPM table remains unchanged.
- Verify that all remediation notifications have been successfully processed.
- Identify any failed entities requiring reprocessing.

## 7. Conclusion

The remediation strategy relies on the corrected matching implementation and the existing delta processing mechanism.

By identifying and flagging the impacted RMPM entities, generating Task Queue notifications and triggering a dedicated execution, the entities can be automatically restored in the CleanEntity table.

The remediation is completed by deleting obsolete RMPM-to-RMPM matching relationships from the Matching Table while preserving all RMPM source data.

No additional matching correction algorithm is required.
