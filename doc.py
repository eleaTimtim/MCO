
# ============================================================
# FILE: duplicate_cluster_processing.py
# ============================================================

import logging

logger = logging.getLogger(__name__)


class DuplicateClusterProcessing:

    EXTERNAL_SOURCES = {"ORBIS", "REFINITIV"}
    INTERNAL_SOURCES = {"RMPM", "RTX"}

    def __init__(self, repository, matching_service):
        self.repository = repository
        self.matching_service = matching_service

    def process(
        self,
        source,
        cluster_id,
        job_execution_id
    ):
        source = source.upper()

        logger.info(
            "Processing duplicate cluster: "
            "source=%s, cluster_id=%s, job_execution_id=%s",
            source,
            cluster_id,
            job_execution_id
        )

        if source in self.EXTERNAL_SOURCES:
            self._process_external_source(
                source,
                cluster_id,
                job_execution_id
            )

        elif source in self.INTERNAL_SOURCES:
            self._process_internal_source(
                source,
                cluster_id,
                job_execution_id
            )

        else:
            raise ValueError(
                f"Unsupported source: {source}"
            )

    # ========================================================
    # EXTERNAL SOURCES: ORBIS / REFINITIV
    # ========================================================

    def _process_external_source(
        self,
        source,
        cluster_id,
        job_execution_id
    ):
        arbitrations = self.repository.fetch_all(
            "get_cluster_arbitration",
            source=source,
            cluster_id=cluster_id
        )

        for arbitration in arbitrations:

            # Ignore rejected and pending arbitrations
            if arbitration["arbitration"] is not True:
                continue

            matching = self.repository.fetch_one(
                "get_validated_external_matching",
                source=source,
                cluster_id=cluster_id,
                matching_id=arbitration["matching_id"]
            )

            if matching is None:
                continue

            # VAT processing
            self.matching_service.process_vat(
                source=source,
                local_id=matching["local_id"],
                identifier=matching["identifier"],
                job_execution_id=job_execution_id
            )

            # Prioritization processing
            self.matching_service.process_prioritization(
                source=source,
                local_id=matching["local_id"],
                identifier=matching["identifier"],
                job_execution_id=job_execution_id
            )

    # ========================================================
    # INTERNAL SOURCES: RMPM / RTX
    # ========================================================

    def _process_internal_source(
        self,
        source,
        cluster_id,
        job_execution_id
    ):
        local_ids = self.repository.fetch_all(
            "get_cluster_local_ids",
            source=source,
            cluster_id=cluster_id
        )

        for row in local_ids:

            self._process_internal_local_id(
                source=source,
                cluster_id=cluster_id,
                local_id=row["local_id"],
                job_execution_id=job_execution_id
            )

    # ========================================================
    # INTERNAL LOCAL ID PROCESSING
    # ========================================================

    def _process_internal_local_id(
        self,
        source,
        cluster_id,
        local_id,
        job_execution_id
    ):
        params = {
            "source": source,
            "cluster_id": cluster_id,
            "local_id": local_id
        }

        # ----------------------------------------------------
        # CASE 1: At least one validated matching
        # ----------------------------------------------------

        validated = self.repository.fetch_one(
            "has_validated_matching_by_local_id",
            **params
        )

        if validated["has_validated"]:

            identifiers = self.repository.fetch_all(
                "get_validated_identifier",
                **params
            )

            for row in identifiers:

                self.matching_service.process_campaign_identifier(
                    source=source,
                    local_id=local_id,
                    identifier=row["identifier"],
                    job_execution_id=job_execution_id
                )

            logger.info(
                "Campaign identifier triggered for local_id=%s",
                local_id
            )

            return

        # ----------------------------------------------------
        # CASE 2: At least one pending arbitration
        # ----------------------------------------------------

        pending = self.repository.fetch_one(
            "has_pending_matching_by_local_id",
            **params
        )

        if pending["has_pending"]:

            logger.info(
                "Pending arbitration for local_id=%s",
                local_id
            )

            return

        # ----------------------------------------------------
        # CASE 3: All matchings are rejected
        # ----------------------------------------------------

        rejected = self.repository.fetch_one(
            "is_local_id_fully_rejected",
            **params
        )

        if rejected["fully_rejected"]:

            self.matching_service.process_registration(
                source=source,
                local_id=local_id,
                job_execution_id=job_execution_id
            )

            logger.info(
                "Registration triggered for local_id=%s",
                local_id
            )


# ============================================================
# FILE: duplicate_cluster_processing.sql
# Extract the SQL content below into the SQL file.
# ============================================================

SQL_QUERIES = """

-- ==========================================================
-- GET CLUSTER ARBITRATION
-- ==========================================================

-- name: get_cluster_arbitration

SELECT
    matching_id,
    cluster_id,
    local_id,
    identifier,
    arbitration
FROM matching_arbitration
WHERE source = :source
  AND cluster_id = :cluster_id;


-- ==========================================================
-- GET CLUSTER LOCAL IDS
-- ==========================================================

-- name: get_cluster_local_ids

SELECT DISTINCT
    local_id
FROM matching_arbitration
WHERE source = :source
  AND cluster_id = :cluster_id;


-- ==========================================================
-- CHECK VALIDATED MATCHING
-- ==========================================================

-- name: has_validated_matching_by_local_id

SELECT EXISTS (
    SELECT 1
    FROM matching_arbitration
    WHERE source = :source
      AND cluster_id = :cluster_id
      AND local_id = :local_id
      AND arbitration IS TRUE
) AS has_validated;


-- ==========================================================
-- CHECK PENDING MATCHING
-- ==========================================================

-- name: has_pending_matching_by_local_id

SELECT EXISTS (
    SELECT 1
    FROM matching_arbitration
    WHERE source = :source
      AND cluster_id = :cluster_id
      AND local_id = :local_id
      AND arbitration IS NULL
) AS has_pending;


-- ==========================================================
-- CHECK FULLY REJECTED LOCAL ID
-- ==========================================================

-- name: is_local_id_fully_rejected

SELECT
    COUNT(*) > 0
    AND COUNT(*) = COUNT(*) FILTER (
        WHERE arbitration IS FALSE
    ) AS fully_rejected
FROM matching_arbitration
WHERE source = :source
  AND cluster_id = :cluster_id
  AND local_id = :local_id;


-- ==========================================================
-- GET VALIDATED IDENTIFIER
-- ==========================================================

-- name: get_validated_identifier

SELECT DISTINCT
    identifier
FROM matching_arbitration
WHERE source = :source
  AND cluster_id = :cluster_id
  AND local_id = :local_id
  AND arbitration IS TRUE;


-- ==========================================================
-- GET VALIDATED EXTERNAL MATCHING
-- ==========================================================

-- name: get_validated_external_matching

SELECT
    matching_id,
    local_id,
    identifier
FROM matching_arbitration
WHERE source = :source
  AND cluster_id = :cluster_id
  AND matching_id = :matching_id
  AND arbitration IS TRUE;

"""


# ============================================================
# FILE: task_processor.py
# Integration into the existing TaskProcessor
# ============================================================

"""
from duplicate_cluster_processing import DuplicateClusterProcessing

# Add the following branch to the existing task processor:

elif task_type == "MATCHING_ARBITRATION":

    duplicate_cluster_processing = DuplicateClusterProcessing(
        repository=self.repository,
        matching_service=self.matching_service
    )

    duplicate_cluster_processing.process(
        source=source,
        cluster_id=cluster_id,
        job_execution_id=job_execution_id
    )
"""


# ============================================================
# BUSINESS RULES
# ============================================================

"""
EXTERNAL SOURCES: ORBIS / REFINITIV

    TRUE  -> VAT + Prioritization
    FALSE -> No action
    NULL  -> No action


INTERNAL SOURCES: RMPM / RTX

Processing independently for each local_id:

    [TRUE, TRUE]    -> Campaign identifier
    [TRUE, FALSE]   -> Campaign identifier
    [TRUE, NULL]    -> Campaign identifier
    [FALSE, NULL]   -> Wait
    [NULL, NULL]    -> Wait
    [FALSE, FALSE]  -> Registration
    [TRUE]          -> Campaign identifier
    [FALSE]         -> Registration
    [NULL]          -> Wait
    []              -> No action
"""
