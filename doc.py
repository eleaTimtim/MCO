# Delta Processing & Matching Cluster Management

## 1. Overview

The delta processing mechanism is responsible for handling updates to existing corporate entities while maintaining the consistency of entity data, matching relationships and source-specific clusters.

Depending on the nature of the detected changes, two processing scenarios are distinguished:

- **Matching Update:** requires the matching process to be replayed against external data sources.
- **Identification Update:** requires entity information to be updated without replaying the matching process.

Both scenarios involve the historization of existing records. However, the subsequent processing differs depending on whether the changes affect the matching criteria.

## 2. Matching Cluster Management

### 2.1. Source-specific clusters

Following the matching process, matching outputs are used to compute clusters of related identifiers.

In the current implementation, clusters are computed independently for each external data source:

- Orbis clusters: relationships between TPN IDs and Orbis IDs.
- Refinitiv clusters: relationships between TPN IDs and Refinitiv IDs.

There is currently no unified cluster combining Orbis and Refinitiv matching relationships.

Consequently, a given TPN ID may belong to multiple source-specific clusters.

*Insert Diagram 1 — Source-Specific Clusters.*

### 2.2. Cluster Hash

Each cluster is associated with a unique cluster hash, referred to as **H**, calculated from the identifiers belonging to the cluster.

The cluster hash represents the composition of the cluster and is used to detect changes in its membership following a matching replay.

When the composition of a cluster changes, its hash must be recalculated.

When its composition remains unchanged, the existing hash is retained.

### 2.3. Cluster lifecycle and consistency

Under normal processing conditions, all matching records belonging to the same cluster version should have a consistent lifecycle status.

A cluster version should be either:

- **Active:** all its matching records are open.
- **Archived:** all its matching records are closed.

A partially closed cluster, containing both open and closed records within the same version, represents an inconsistent intermediate state.

This rule applies to a cluster version rather than to all historical records sharing the same cluster hash.

## 3. Initial Delta Processing — Record Archiving

When a delta is received for an existing entity, the first processing step consists of closing its existing records.

This operation includes:

- Archiving the existing entity records in the main BigEntity table.
- Archiving relevant records in associated entity tables.
- Closing existing matching records associated with the impacted TPN ID.

For example, consider the following Orbis cluster.

**Initial matching table state**

| TPN ID | Orbis ID | Cluster Hash | Status |
|---|---|---|---|
| TPN_001 | ORB_A | H1 | OPEN |
| TPN_002 | ORB_A | H1 | OPEN |
| TPN_003 | ORB_A | H1 | OPEN |

When a delta is received for TPN_001, the corresponding matching record is closed.

**Matching table state after archiving**

| TPN ID | Orbis ID | Cluster Hash | Status |
|---|---|---|---|
| TPN_001 | ORB_A | H1 | CLOSED |
| TPN_002 | ORB_A | H1 | OPEN |
| TPN_003 | ORB_A | H1 | OPEN |

The other matching records belonging to the same cluster remain open.

## 4. Temporary Cluster Inconsistency

The initial archiving operation may introduce a temporary inconsistency within the impacted clusters.

Although the remaining active records are still associated with the original cluster hash, the active composition of the cluster has changed.

Therefore, the existing hash no longer accurately represents the identifiers currently associated with the active cluster.

Under normal conditions, the cluster should be recomputed immediately to restore consistency.

However, in the current implementation, this intermediate inconsistency is deliberately tolerated.

**Cluster recomputation is not triggered during the initial record archiving phase.**

For a Matching Update, the recomputation is deferred until the matching process has been replayed and the new matching outputs are available.

This avoids recomputing a cluster based on an intermediate and potentially incomplete set of matching relationships.

*Insert Diagram 2 — Temporary Cluster Inconsistency.*

## 5. Delta Classification

Following the initial archiving phase, the processing strategy depends on the type of delta.

| Delta Type | Description | Matching Replay |
|---|---|---|
| Matching Update | Changes affecting attributes used by the matching process. | Required |
| Identification Update | Changes affecting entity information without requiring a new matching execution. | Not required |

## 6. Matching Update

### 6.1. Matching replay

When a delta is classified as a Matching Update, the matching process must be replayed using the updated entity information.

The entity's existing records and matching relationships are archived as part of the initial delta processing.

The updated entity is then processed against the relevant external data sources, including Orbis and Refinitiv.

This operation generates a new set of matching outputs.

### 6.2. Retrieval of existing active matching records

The new matching outputs alone are not sufficient to recompute the impacted clusters.

Existing matching relationships associated with other entities may still be active and must be taken into account.

The cluster recomputation process therefore retrieves:

- Existing open matching records belonging to the impacted clusters.
- Newly generated matching records resulting from the matching replay.

The scope of the recomputation must account for both previously impacted clusters and any existing clusters connected to the new matching outputs.

Previously closed matching records are excluded from the new cluster computation.

### 6.3. Matching output consolidation

The remaining open matching records are merged with the newly generated matching outputs.

The resulting consolidated dataset represents the updated set of matching relationships used for cluster recomputation.

Cluster computation is performed independently for each external source.

*Insert Diagram 3 — Matching Output Consolidation.*

### 6.4. Cluster recomputation and hash comparison

For each impacted cluster, a new hash is calculated based on its recomputed composition.

The newly calculated cluster hash is compared with the previous cluster hash to determine whether the composition has changed.

Two scenarios are distinguished.

#### Scenario A — Cluster composition remains unchanged

When the recomputed cluster contains the same identifiers as the previous cluster:

H_new = H_old

The existing cluster hash is retained.

The remaining open matching records do not need to be archived solely because the matching process has been replayed.

The new matching records are persisted using the existing cluster hash, while previously closed records remain available for historical tracking.

**Example**

| TPN ID | Orbis ID | Cluster Hash | Status |
|---|---|---|---|
| TPN_001 | ORB_A | H1 | CLOSED |
| TPN_002 | ORB_A | H1 | OPEN |
| TPN_003 | ORB_A | H1 | OPEN |
| TPN_001 | ORB_A | H1 | OPEN |

The active composition of the cluster is restored without changing its hash.

Historical and active matching records may share the same hash because the hash identifies the cluster composition rather than the individual lifecycle version.

*Insert Diagram 4 — Unchanged Cluster Hash.*

#### Scenario B — Cluster composition has changed

When the recomputed cluster contains a different set of identifiers:

H_new ≠ H_old

The previous cluster hash is no longer representative of the updated cluster composition.

The remaining open records associated with the obsolete cluster are closed.

The recomputed matching relationships are then persisted with their new cluster hashes.

Depending on the matching results, this operation may lead to:

- Cluster extension.
- Cluster reduction.
- Cluster split.
- Cluster merge.
- Cluster creation.
- Cluster removal.

**Example**

Initially, TPN_001, TPN_002 and TPN_003 are associated with ORB_A under cluster H1.

Following the matching replay, TPN_001 is associated with ORB_B instead of ORB_A.

The original cluster is split into two new clusters.

**Final matching table state**

| TPN ID | Orbis ID | Cluster Hash | Status |
|---|---|---|---|
| TPN_001 | ORB_A | H1 | CLOSED |
| TPN_002 | ORB_A | H1 | CLOSED |
| TPN_003 | ORB_A | H1 | CLOSED |
| TPN_002 | ORB_A | H2 | OPEN |
| TPN_003 | ORB_A | H2 | OPEN |
| TPN_001 | ORB_B | H3 | OPEN |

The previous cluster is fully archived, and the new clusters become active.

*Insert Diagram 5 — Changed Cluster Hash.*

## 7. Identification Update

### 7.1. Overview

An Identification Update corresponds to a modification of entity information that does not require the matching process to be replayed.

Unlike a Matching Update, the modification does not require the entity to be matched again against external data sources.

The objective is to update the relevant entity information through an upsert mechanism.

### 7.2. Record archiving

As part of the initial delta processing, the existing records associated with the impacted entity are closed, including its existing matching records.

No new matching execution is triggered in this scenario.

### 7.3. Entity upsert

The updated entity information is processed through an upsert operation targeting the main BigEntity table and its associated tables.

Depending on the updated information, the operation may impact the following data domains:

| Table / Data Domain | Description |
|---|---|
| BigEntity | Main corporate entity information |
| ISIN | International Securities Identification Numbers |
| VAT | Value Added Tax identifiers |
| Tax ID | Tax identification numbers |
| Other associated tables | Additional corporate entity information |

The purpose of this approach is to avoid unnecessary matching executions when the updated attributes do not require a matching replay.

*Insert Diagram 6 — Identification Update Workflow.*

### 7.4. Matching relationship preservation — Open point

Since the existing matching records are closed during the initial archiving phase and no matching replay is performed, the mechanism used to preserve existing matching relationships must be clarified.

In particular, it must be confirmed whether:

- Existing matching relationships are reinserted with their original cluster hashes.
- Existing matching records remain closed until a subsequent processing operation.

This clarification is required to determine the final cluster consistency state after an Identification Update.

## 8. End-to-End Delta Processing Workflow

The complete delta processing workflow consists of a common initial archiving phase followed by two distinct processing branches.

A Matching Update triggers matching replay, consolidation of matching outputs, cluster recomputation and hash comparison.

An Identification Update triggers entity upsert operations without replaying the matching process.

*Insert Diagram 7 — End-to-End Delta Processing Workflow.*

## 9. Processing Summary

| Processing Step | Matching Update | Identification Update |
|---|---|---|
| Archive existing entity records | Yes | Yes |
| Close existing matching records | Yes | Yes |
| Replay external matching | Yes | No |
| Retrieve remaining open matching records | Yes | To be confirmed |
| Consolidate matching outputs | Yes | No |
| Recompute impacted clusters | Yes | To be confirmed |
| Calculate new cluster hashes | Yes | To be confirmed |
| Retain unchanged cluster hashes | Yes | To be confirmed |
| Archive obsolete clusters | Yes | To be confirmed |
| Update BigEntity | Yes | Yes |
| Update associated entity tables | Yes | Yes |

## 10. Key Design Principles

- Source-specific cluster computation.
- Historization of entity data and matching relationships.
- Deferred cluster recomputation during the initial archiving phase.
- Matching replay only when required.
- Consolidation of existing active relationships and new matching outputs.
- Hash-based detection of cluster composition changes.
- Preservation of unchanged clusters.
- Archiving of obsolete cluster relationships.
- Traceability of historical matching decisions.
- Avoidance of unnecessary matching executions.



  flowchart LR

    subgraph BEFORE["Before Delta - Cluster H1"]
        direction TB

        A1["TPN_001 / ORB_A - OPEN"]
        A2["TPN_002 / ORB_A - OPEN"]
        A3["TPN_003 / ORB_A - OPEN"]
    end

    D["Delta received for TPN_001"]

    subgraph AFTER["After Archiving - Cluster H1"]
        direction TB

        B1["TPN_001 / ORB_A - CLOSED"]
        B2["TPN_002 / ORB_A - OPEN"]
        B3["TPN_003 / ORB_A - OPEN"]
    end

    BEFORE --> D
    D --> AFTER

    AFTER --> W["Temporary Cluster Inconsistency"]
    W --> X["Cluster recomputation deferred"]

    classDef active fill:#D5F5E3,stroke:#239B56,color:#145A32
    classDef closed fill:#FADBD8,stroke:#C0392B,color:#922B21
    classDef process fill:#D6EAF8,stroke:#2874A6,color:#154360
    classDef warning fill:#FCF3CF,stroke:#D4AC0D,color:#7D6608

    class A1,A2,A3,B2,B3 active
    class B1 closed
    class D,X process
    class W warning
