## 3. External Sources Matching

### 3.1. General Principle

Unlike internal sources, which are intended for legal entity registration, external sources aim to enrich existing legal entities within the Identification Database.

The external sources matching process identifies associations between external records and existing entities stored in the main `LEGAL ENTITY` table.

For example, an external source may provide a VAT identification number that can be associated with an existing legal entity.

**The main business rule is that external sources matching enriches existing legal entities without creating new ones.**

### 3.2. Matching Triggers and Scope

The external sources matching process is triggered in two distinct scenarios. Depending on the triggering event, the extraction scope of both datasets is different.

#### Scenario 1 – External Source Update

When a new delivery is received from an external data provider, only the records included in the incoming delivery are selected for matching.

These records are compared against the entire `LEGAL ENTITY` table.

| Dataset | Matching scope |
|---|---|
| External source | Delta – Newly received records |
| LEGAL ENTITY | Full Stock – All existing legal entities |

**Matching strategy: External Source Delta × LEGAL ENTITY Full Stock**

This approach ensures that newly received external information can be associated with any existing legal entity within the Identification Database.

#### Scenario 2 – Internal Source Update

Following the execution of the internal sources matching and integration process, external sources matching is triggered to identify potential enrichment opportunities.

In this scenario, only the legal entities impacted by the internal source update are retrieved from the `LEGAL ENTITY` table.

These entities are compared against the entire available external sources stock.

| Dataset | Matching scope |
|---|---|
| LEGAL ENTITY | Delta – Entities impacted by the internal source update |
| External sources | Full Stock – All available external records |

**Matching strategy: LEGAL ENTITY Delta × External Sources Full Stock**

This approach ensures that newly registered or updated legal entities can benefit from external information already available within the system.

### 3.3. Matching Scope Summary

| Triggering event | LEGAL ENTITY | External Sources |
|---|---|---|
| External Source Update | Full Stock | Delta |
| Internal Source Update | Delta | Full Stock |

*Figure 4 – External Sources Matching Workflow*

This incremental matching strategy ensures that enrichment opportunities are identified whenever either dataset is updated, without systematically reprocessing both complete datasets.

### 3.4. Expected Outcomes

Regardless of the triggering scenario, the external sources matching process follows the same business rules.

| Matching outcome | Expected action |
|---|---|
| Matched external record | Enrichment of an existing legal entity |
| Unmatched external record | No new legal entity registration |

External sources matching must not result in the creation of new legal entities within the Identification Database.




  
<mxGraphModel grid="0" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="800" pageHeight="530" background="#FFFFFF">
  <root>
    <mxCell id="0"/>
    <mxCell id="1" parent="0"/>

    <!-- Main title -->
    <mxCell id="title"
      value="External Sources Matching"
      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F1F2F4;strokeColor=#8190A5;fontColor=#14294B;fontSize=16;fontStyle=1;"
      vertex="1" parent="1">
      <mxGeometry x="225" y="10" width="350" height="45" as="geometry"/>
    </mxCell>

    <!-- Scenario 1 -->
    <mxCell id="S1"
      value="&lt;b&gt;Scenario 1&lt;/b&gt;&lt;br&gt;External Source Update"
      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#EDF2FC;strokeColor=#3975FF;fontColor=#14294B;fontSize=14;"
      vertex="1" parent="1">
      <mxGeometry x="20" y="90" width="360" height="55" as="geometry"/>
    </mxCell>

    <!-- Scenario 2 -->
    <mxCell id="S2"
      value="&lt;b&gt;Scenario 2&lt;/b&gt;&lt;br&gt;Internal Source Update"
      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#EDF2FC;strokeColor=#3975FF;fontColor=#14294B;fontSize=14;"
      vertex="1" parent="1">
      <mxGeometry x="420" y="90" width="360" height="55" as="geometry"/>
    </mxCell>

    <!-- External Source Delta -->
    <mxCell id="A"
      value="&lt;b&gt;External Source&lt;/b&gt;&lt;br&gt;&lt;br&gt;&lt;font color='#B76A19' size='4'&gt;&lt;b&gt;DELTA&lt;/b&gt;&lt;/font&gt;&lt;br&gt;Incoming delivery"
      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FAF3E9;strokeColor=#E58A32;fontColor=#14294B;fontSize=12;"
      vertex="1" parent="1">
      <mxGeometry x="20" y="185" width="170" height="85" as="geometry"/>
    </mxCell>

    <!-- LEGAL ENTITY Full Stock -->
    <mxCell id="B"
      value="&lt;b&gt;LEGAL ENTITY&lt;/b&gt;&lt;br&gt;&lt;br&gt;&lt;font size='4'&gt;&lt;b&gt;FULL STOCK&lt;/b&gt;&lt;/font&gt;&lt;br&gt;Entire table"
      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F1F2F4;strokeColor=#8190A5;fontColor=#14294B;fontSize=12;"
      vertex="1" parent="1">
      <mxGeometry x="210" y="185" width="170" height="85" as="geometry"/>
    </mxCell>

    <!-- LEGAL ENTITY Delta -->
    <mxCell id="C"
      value="&lt;b&gt;LEGAL ENTITY&lt;/b&gt;&lt;br&gt;&lt;br&gt;&lt;font color='#B76A19' size='4'&gt;&lt;b&gt;DELTA&lt;/b&gt;&lt;/font&gt;&lt;br&gt;Impacted entities"
      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FAF3E9;strokeColor=#E58A32;fontColor=#14294B;fontSize=12;"
      vertex="1" parent="1">
      <mxGeometry x="420" y="185" width="170" height="85" as="geometry"/>
    </mxCell>

    <!-- External Sources Full Stock -->
    <mxCell id="D"
      value="&lt;b&gt;External Sources&lt;/b&gt;&lt;br&gt;&lt;br&gt;&lt;font size='4'&gt;&lt;b&gt;FULL STOCK&lt;/b&gt;&lt;/font&gt;&lt;br&gt;All external records"
      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F1F2F4;strokeColor=#8190A5;fontColor=#14294B;fontSize=12;"
      vertex="1" parent="1">
      <mxGeometry x="610" y="185" width="170" height="85" as="geometry"/>
    </mxCell>

    <!-- Matching Engine - Scenario 1 -->
    <mxCell id="M1"
      value="&lt;b&gt;Matching Engine&lt;/b&gt;&lt;br&gt;External Delta × LEGAL ENTITY Stock"
      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#EDF2FC;strokeColor=#3975FF;fontColor=#14294B;fontSize=13;"
      vertex="1" parent="1">
      <mxGeometry x="20" y="315" width="360" height="60" as="geometry"/>
    </mxCell>

    <!-- Matching Engine - Scenario 2 -->
    <mxCell id="M2"
      value="&lt;b&gt;Matching Engine&lt;/b&gt;&lt;br&gt;LEGAL ENTITY Delta × External Stock"
      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#EDF2FC;strokeColor=#3975FF;fontColor=#14294B;fontSize=13;"
      vertex="1" parent="1">
      <mxGeometry x="420" y="315" width="360" height="60" as="geometry"/>
    </mxCell>

    <!-- Common outcome -->
    <mxCell id="RESULT"
      value="&lt;b&gt;Enrichment of Existing Legal Entities&lt;/b&gt;&lt;br&gt;Example: VAT identification number&lt;br&gt;&lt;font color='#207640'&gt;&lt;b&gt;No new entity registration&lt;/b&gt;&lt;/font&gt;"
      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#EAF7EF;strokeColor=#25AB58;fontColor=#14294B;fontSize=14;"
      vertex="1" parent="1">
      <mxGeometry x="185" y="425" width="430" height="75" as="geometry"/>
    </mxCell>

    <!-- Title to Scenario 1 -->
    <mxCell id="e1" edge="1" parent="1" source="title" target="S1"
      style="edgeStyle=orthogonalEdgeStyle;rounded=0;strokeColor=#8793A4;strokeWidth=1.5;endArrow=block;endFill=1;exitX=0.5;exitY=1;entryX=0.5;entryY=0;">
      <mxGeometry relative="1" as="geometry">
        <Array as="points">
          <mxPoint x="400" y="72"/>
          <mxPoint x="200" y="72"/>
        </Array>
      </mxGeometry>
    </mxCell>

    <!-- Title to Scenario 2 -->
    <mxCell id="e2" edge="1" parent="1" source="title" target="S2"
      style="edgeStyle=orthogonalEdgeStyle;rounded=0;strokeColor=#8793A4;strokeWidth=1.5;endArrow=block;endFill=1;exitX=0.5;exitY=1;entryX=0.5;entryY=0;">
      <mxGeometry relative="1" as="geometry">
        <Array as="points">
          <mxPoint x="400" y="72"/>
          <mxPoint x="600" y="72"/>
        </Array>
      </mxGeometry>
    </mxCell>

    <!-- Scenario 1 inputs -->
    <mxCell id="e3" edge="1" parent="1" source="S1" target="A"
      style="edgeStyle=orthogonalEdgeStyle;rounded=0;strokeColor=#8793A4;strokeWidth=1.5;endArrow=block;endFill=1;exitX=0.5;exitY=1;entryX=0.5;entryY=0;">
      <mxGeometry relative="1" as="geometry"/>
    </mxCell>

    <mxCell id="e4" edge="1" parent="1" source="S1" target="B"
      style="edgeStyle=orthogonalEdgeStyle;rounded=0;strokeColor=#8793A4;strokeWidth=1.5;endArrow=block;endFill=1;exitX=0.5;exitY=1;entryX=0.5;entryY=0;">
      <mxGeometry relative="1" as="geometry"/>
    </mxCell>

    <!-- Scenario 2 inputs -->
    <mxCell id="e5" edge="1" parent="1" source="S2" target="C"
      style="edgeStyle=orthogonalEdgeStyle;rounded=0;strokeColor=#8793A4;strokeWidth=1.5;endArrow=block;endFill=1;exitX=0.5;exitY=1;entryX=0.5;entryY=0;">
      <mxGeometry relative="1" as="geometry"/>
    </mxCell>

    <mxCell id="e6" edge="1" parent="1" source="S2" target="D"
      style="edgeStyle=orthogonalEdgeStyle;rounded=0;strokeColor=#8793A4;strokeWidth=1.5;endArrow=block;endFill=1;exitX=0.5;exitY=1;entryX=0.5;entryY=0;">
      <mxGeometry relative="1" as="geometry"/>
    </mxCell>

    <!-- Scenario 1 matching junction -->
    <mxCell id="e7" edge="1" parent="1" source="A"
      style="edgeStyle=segmentEdgeStyle;rounded=0;strokeColor=#8793A4;strokeWidth=1.5;endArrow=none;exitX=0.5;exitY=1;">
      <mxGeometry relative="1" as="geometry">
        <mxPoint x="200" y="292" as="targetPoint"/>
        <Array as="points">
          <mxPoint x="105" y="292"/>
        </Array>
      </mxGeometry>
    </mxCell>

    <mxCell id="e8" edge="1" parent="1" source="B"
      style="edgeStyle=segmentEdgeStyle;rounded=0;strokeColor=#8793A4;strokeWidth=1.5;endArrow=none;exitX=0.5;exitY=1;">
      <mxGeometry relative="1" as="geometry">
        <mxPoint x="200" y="292" as="targetPoint"/>
        <Array as="points">
          <mxPoint x="295" y="292"/>
        </Array>
      </mxGeometry>
    </mxCell>

    <mxCell id="e9" edge="1" parent="1" target="M1"
      style="rounded=0;strokeColor=#8793A4;strokeWidth=1.5;endArrow=block;endFill=1;entryX=0.5;entryY=0;">
      <mxGeometry relative="1" as="geometry">
        <mxPoint x="200" y="292" as="sourcePoint"/>
      </mxGeometry>
    </mxCell>

    <!-- Scenario 2 matching junction -->
    <mxCell id="e10" edge="1" parent="1" source="C"
      style="edgeStyle=segmentEdgeStyle;rounded=0;strokeColor=#8793A4;strokeWidth=1.5;endArrow=none;exitX=0.5;exitY=1;">
      <mxGeometry relative="1" as="geometry">
        <mxPoint x="600" y="292" as="targetPoint"/>
        <Array as="points">
          <mxPoint x="505" y="292"/>
        </Array>
      </mxGeometry>
    </mxCell>

    <mxCell id="e11" edge="1" parent="1" source="D"
      style="edgeStyle=segmentEdgeStyle;rounded=0;strokeColor=#8793A4;strokeWidth=1.5;endArrow=none;exitX=0.5;exitY=1;">
      <mxGeometry relative="1" as="geometry">
        <mxPoint x="600" y="292" as="targetPoint"/>
        <Array as="points">
          <mxPoint x="695" y="292"/>
        </Array>
      </mxGeometry>
    </mxCell>

    <mxCell id="e12" edge="1" parent="1" target="M2"
      style="rounded=0;strokeColor=#8793A4;strokeWidth=1.5;endArrow=block;endFill=1;entryX=0.5;entryY=0;">
      <mxGeometry relative="1" as="geometry">
        <mxPoint x="600" y="292" as="sourcePoint"/>
      </mxGeometry>
    </mxCell>

    <!-- Common outcome junction -->
    <mxCell id="e13" edge="1" parent="1" source="M1"
      style="edgeStyle=segmentEdgeStyle;rounded=0;strokeColor=#8793A4;strokeWidth=1.5;endArrow=none;exitX=0.5;exitY=1;">
      <mxGeometry relative="1" as="geometry">
        <mxPoint x="400" y="400" as="targetPoint"/>
        <Array as="points">
          <mxPoint x="200" y="400"/>
        </Array>
      </mxGeometry>
    </mxCell>

    <mxCell id="e14" edge="1" parent="1" source="M2"
      style="edgeStyle=segmentEdgeStyle;rounded=0;strokeColor=#8793A4;strokeWidth=1.5;endArrow=none;exitX=0.5;exitY=1;">
      <mxGeometry relative="1" as="geometry">
        <mxPoint x="400" y="400" as="targetPoint"/>
        <Array as="points">
          <mxPoint x="600" y="400"/>
        </Array>
      </mxGeometry>
    </mxCell>

    <mxCell id="e15" edge="1" parent="1" target="RESULT"
      style="rounded=0;strokeColor=#8793A4;strokeWidth=1.5;endArrow=block;endFill=1;entryX=0.5;entryY=0;">
      <mxGeometry relative="1" as="geometry">
        <mxPoint x="400" y="400" as="sourcePoint"/>
      </mxGeometry>
    </mxCell>

  </root>
</mxGraphModel>
