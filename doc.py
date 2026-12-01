flowchart TD

    A["Incoming Delta"]

    A --> B["Identify Impacted Entity"]

    B --> C{"Delta Type?"}

    subgraph MATCHING["Matching Update"]
        direction TB

        M1["Archive Existing Entity Records"]

        M1 --> M2["Close Existing Matching Records"]

        M2 --> M3["Potential Temporary Cluster Inconsistency"]

        M3 --> M4["Replay Matching Against External Sources"]

        M4 --> M5["Orbis Matching Outputs"]
        M4 --> M6["Refinitiv Matching Outputs"]

        DB[("Existing Matching Table")]

        DB --> M7["Retrieve Remaining Open Records"]

        M5 --> M8["Merge Existing Open Records and New Outputs"]
        M6 --> M8
        M7 --> M8

        M8 --> M9["Recompute Impacted Clusters by Source"]

        M9 --> M10["Calculate New Cluster Hashes"]

        M10 --> M11{"Has Cluster Hash Changed?"}

        M11 -->|Yes| M12["Close Remaining Records of Obsolete Clusters"]

        M12 --> M13["Persist Recomputed Clusters with New Hashes"]

        M11 -->|No| M14["Retain Existing Cluster Hash"]

        M14 --> M15["Persist New Matching Records"]

        M13 --> M16["Matching Table Updated"]
        M15 --> M16

    end

    subgraph IDENTIFICATION["Identification Update"]
        direction TB

        I1["Entity Upsert"]

        I1 --> I2[("BigEntity")]
        I1 --> I3[("ISIN")]
        I1 --> I4[("VAT")]
        I1 --> I5[("Tax ID")]
        I1 --> I6[("Other Associated Tables")]

        I2 --> I7["Updated Entity Information"]
        I3 --> I7
        I4 --> I7
        I5 --> I7
        I6 --> I7

        I7 --> I8["Matching Table Unchanged"]

        I8 --> I9["Existing Clusters and Hashes Preserved"]

    end

    C -->|Matching Update| M1
    C -->|Identification Update| I1

    classDef process fill:#D6EAF8,stroke:#2874A6,color:#154360
    classDef archive fill:#FADBD8,stroke:#C0392B,color:#922B21
    classDef decision fill:#FCF3CF,stroke:#D4AC0D,color:#7D6608
    classDef cluster fill:#E8DAEF,stroke:#884EA0,color:#512E5F
    classDef result fill:#D5F5E3,stroke:#239B56,color:#145A32
    classDef database fill:#EBEDEF,stroke:#566573,color:#273746

    class A,B,M4,M5,M6,M7,M8,I1 process
    class M1,M2,M12 archive
    class C,M3,M11 decision
    class M9,M10 cluster
    class M13,M14,M15,M16,I7,I8,I9 result
    class DB,I2,I3,I4,I5,I6 database

    style MATCHING fill:#F8F9F9,stroke:#2874A6,stroke-width:2px
    style IDENTIFICATION fill:#F8F9F9,stroke:#239B56,stroke-width:2px



