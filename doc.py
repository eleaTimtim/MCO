
<mxGraphModel dx="400" dy="420" grid="0" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="400" pageHeight="420" background="#FFFFFF">
  <root>
    <mxCell id="0"/>
    <mxCell id="1" parent="0"/>

    <!-- Incoming RMPM Source -->
    <mxCell id="A"
      value="&lt;b&gt;Incoming RMPM Source&lt;/b&gt;&lt;br&gt;N entities"
      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#EDF2FC;strokeColor=#3975FF;fontColor=#14294B;fontSize=12;arcSize=12;"
      vertex="1" parent="1">
      <mxGeometry x="10" y="10" width="180" height="60" as="geometry"/>
    </mxCell>

    <!-- Entity Table -->
    <mxCell id="B"
      value="&lt;b&gt;Entity Table&lt;/b&gt;&lt;br&gt;RMPM entities only&lt;br&gt;Before filtering"
      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F1F2F4;strokeColor=#8190A5;fontColor=#14294B;fontSize=12;arcSize=12;"
      vertex="1" parent="1">
      <mxGeometry x="210" y="10" width="180" height="60" as="geometry"/>
    </mxCell>

    <!-- Exclude RMPM entities -->
    <mxCell id="C"
      value="Exclude RMPM entities"
      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FAF3E9;strokeColor=#E58A32;fontColor=#14294B;fontSize=12;fontStyle=1;arcSize=15;"
      vertex="1" parent="1">
      <mxGeometry x="210" y="90" width="180" height="35" as="geometry"/>
    </mxCell>

    <!-- Empty candidate dataset -->
    <mxCell id="D"
      value="&lt;b&gt;Empty candidate dataset&lt;/b&gt;&lt;br&gt;0 entities"
      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F1F2F4;strokeColor=#8190A5;fontColor=#14294B;fontSize=12;arcSize=12;"
      vertex="1" parent="1">
      <mxGeometry x="210" y="145" width="180" height="50" as="geometry"/>
    </mxCell>

    <!-- Matching -->
    <mxCell id="E"
      value="Matching: N entities vs 0 entities"
      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#EDF2FC;strokeColor=#3975FF;fontColor=#14294B;fontSize=12;fontStyle=1;arcSize=15;"
      vertex="1" parent="1">
      <mxGeometry x="65" y="230" width="270" height="36" as="geometry"/>
    </mxCell>

    <!-- Unmatched entities -->
    <mxCell id="F"
      value="N unmatched entities"
      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F1F2F4;strokeColor=#8190A5;fontColor=#14294B;fontSize=12;fontStyle=1;arcSize=15;"
      vertex="1" parent="1">
      <mxGeometry x="65" y="285" width="270" height="28" as="geometry"/>
    </mxCell>

    <!-- Forward to registration -->
    <mxCell id="G"
      value="Forward to registration"
      style="rounded=1;whiteSpace=wrap;html=1;fillColor=#EAF7EF;strokeColor=#25AB58;fontColor=#14294B;fontSize=12;fontStyle=1;arcSize=15;"
      vertex="1" parent="1">
      <mxGeometry x="65" y="332" width="270" height="30" as="geometry"/>
    </mxCell>

    <!-- Entity Table to Filter -->
    <mxCell id="e1"
      style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#8793A4;strokeWidth=1.5;endArrow=block;endFill=1;exitX=0.5;exitY=1;entryX=0.5;entryY=0;"
      edge="1" parent="1" source="B" target="C">
      <mxGeometry relative="1" as="geometry"/>
    </mxCell>

    <!-- Filter to Empty Dataset -->
    <mxCell id="e2"
      style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#8793A4;strokeWidth=1.5;endArrow=block;endFill=1;exitX=0.5;exitY=1;entryX=0.5;entryY=0;"
      edge="1" parent="1" source="C" target="D">
      <mxGeometry relative="1" as="geometry"/>
    </mxCell>

    <!-- Left branch -->
    <mxCell id="e3"
      style="edgeStyle=segmentEdgeStyle;rounded=0;html=1;strokeColor=#8793A4;strokeWidth=1.5;endArrow=none;exitX=0.5;exitY=1;"
      edge="1" parent="1" source="A">
      <mxGeometry relative="1" as="geometry">
        <mxPoint x="200" y="210" as="targetPoint"/>
        <Array as="points">
          <mxPoint x="100" y="210"/>
        </Array>
      </mxGeometry>
    </mxCell>

    <!-- Right branch -->
    <mxCell id="e4"
      style="edgeStyle=segmentEdgeStyle;rounded=0;html=1;strokeColor=#8793A4;strokeWidth=1.5;endArrow=none;exitX=0.5;exitY=1;"
      edge="1" parent="1" source="D">
      <mxGeometry relative="1" as="geometry">
        <mxPoint x="200" y="210" as="targetPoint"/>
        <Array as="points">
          <mxPoint x="300" y="210"/>
        </Array>
      </mxGeometry>
    </mxCell>

    <!-- Junction to Matching -->
    <mxCell id="e5"
      style="rounded=0;html=1;strokeColor=#8793A4;strokeWidth=1.5;endArrow=block;endFill=1;entryX=0.5;entryY=0;"
      edge="1" parent="1" target="E">
      <mxGeometry relative="1" as="geometry">
        <mxPoint x="200" y="210" as="sourcePoint"/>
      </mxGeometry>
    </mxCell>

    <!-- Matching to Unmatched -->
    <mxCell id="e6"
      style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#8793A4;strokeWidth=1.5;endArrow=block;endFill=1;exitX=0.5;exitY=1;entryX=0.5;entryY=0;"
      edge="1" parent="1" source="E" target="F">
      <mxGeometry relative="1" as="geometry"/>
    </mxCell>

    <!-- Unmatched to Registration -->
    <mxCell id="e7"
      style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;strokeColor=#8793A4;strokeWidth=1.5;endArrow=block;endFill=1;exitX=0.5;exitY=1;entryX=0.5;entryY=0;"
      edge="1" parent="1" source="F" target="G">
      <mxGeometry relative="1" as="geometry"/>
    </mxCell>

    <!-- Horizontal separator -->
    <mxCell id="separator"
      value=""
      style="shape=line;strokeColor=#DCE1E8;strokeWidth=1;"
      vertex="1" parent="1">
      <mxGeometry x="15" y="379" width="370" height="1" as="geometry"/>
    </mxCell>

    <!-- KPI: Matched -->
    <mxCell id="KPI1"
      value="Matched&lt;br&gt;&lt;b style='font-size:16px'&gt;0%&lt;/b&gt;"
      style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;fontColor=#14294B;fontSize=10;"
      vertex="1" parent="1">
      <mxGeometry x="15" y="383" width="110" height="35" as="geometry"/>
    </mxCell>

    <!-- KPI: Unmatched -->
    <mxCell id="KPI2"
      value="Unmatched&lt;br&gt;&lt;b style='font-size:16px'&gt;100%&lt;/b&gt;"
      style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;fontColor=#14294B;fontSize=10;"
      vertex="1" parent="1">
      <mxGeometry x="145" y="383" width="110" height="35" as="geometry"/>
    </mxCell>

    <!-- KPI: Registration flow -->
    <mxCell id="KPI3"
      value="Registration flow&lt;br&gt;&lt;b style='font-size:16px'&gt;100%&lt;/b&gt;"
      style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;fontColor=#14294B;fontSize=10;"
      vertex="1" parent="1">
      <mxGeometry x="275" y="383" width="110" height="35" as="geometry"/>
    </mxCell>

  </root>
</mxGraphModel>
