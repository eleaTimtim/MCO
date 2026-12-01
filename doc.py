flowchart TD

    A["Updated Entity"]

    A --> B["Replay External Matching"]

    B --> C1["Orbis Matching Outputs"]
    B --> C2["Refinitiv Matching Outputs"]

    D[("Existing Matching Table")]

    D --> E1["Remaining Open Orbis Records"]
    D --> E2["Remaining Open Refinitiv Records"]

    C1 --> F1["Merge Orbis Records"]
    E1 --> F1

    C2 --> F2["Merge Refinitiv Records"]
    E2 --> F2

    F1 --> G1["Recompute Orbis Clusters"]
    F2 --> G2["Recompute Refinitiv Clusters"]

    G1 --> H1["Calculate Orbis Cluster Hashes"]
    G2 --> H2["Calculate Refinitiv Cluster Hashes"]

    classDef process fill:#D6EAF8,stroke:#2874A6,color:#154360
    classDef active fill:#D5F5E3,stroke:#239B56,color:#145A32
    classDef cluster fill:#E8DAEF,stroke:#884EA0,color:#512E5F
    classDef database fill:#EBEDEF,stroke:#566573,color:#273746

    class A,B,F1,F2 process
    class C1,C2,E1,E2 active
    class G1,G2,H1,H2 cluster
    class D database
