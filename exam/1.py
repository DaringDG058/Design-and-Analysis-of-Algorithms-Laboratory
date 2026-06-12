from reportlab.lib.pagesizes import A4
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                 TableStyle, HRFlowable, KeepTogether)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_CENTER, TA_LEFT

doc = SimpleDocTemplate(
    "DAA_Unit4_5_ExamPrep.pdf",
    pagesize=A4,
    topMargin=1.8*cm, bottomMargin=1.8*cm,
    leftMargin=2*cm, rightMargin=2*cm
)

styles = getSampleStyleSheet()

# Custom styles
title_style = ParagraphStyle('Title2', parent=styles['Title'],
    fontSize=18, textColor=colors.HexColor('#1a237e'), spaceAfter=6)

subtitle_style = ParagraphStyle('Subtitle', parent=styles['Normal'],
    fontSize=11, textColor=colors.HexColor('#455a64'), spaceAfter=12, alignment=TA_CENTER)

h1_style = ParagraphStyle('H1', parent=styles['Heading1'],
    fontSize=13, textColor=colors.white,
    backColor=colors.HexColor('#1a237e'),
    borderPadding=(6,8,6,8), spaceAfter=8, spaceBefore=14)

h2_style = ParagraphStyle('H2', parent=styles['Heading2'],
    fontSize=11, textColor=colors.white,
    backColor=colors.HexColor('#283593'),
    borderPadding=(4,6,4,6), spaceAfter=6, spaceBefore=10)

h3_style = ParagraphStyle('H3', parent=styles['Heading3'],
    fontSize=10.5, textColor=colors.HexColor('#1a237e'),
    spaceAfter=4, spaceBefore=8)

body_style = ParagraphStyle('Body', parent=styles['Normal'],
    fontSize=9.5, leading=14, spaceAfter=3)

bullet_style = ParagraphStyle('Bullet', parent=styles['Normal'],
    fontSize=9.5, leading=14, leftIndent=14, spaceAfter=2,
    bulletIndent=4)

note_style = ParagraphStyle('Note', parent=styles['Normal'],
    fontSize=9, textColor=colors.HexColor('#b71c1c'),
    backColor=colors.HexColor('#fff3e0'),
    borderPadding=(4,6,4,6), leading=13, spaceAfter=6)

hot_style = ParagraphStyle('Hot', parent=styles['Normal'],
    fontSize=9.5, textColor=colors.HexColor('#1b5e20'),
    backColor=colors.HexColor('#e8f5e9'),
    borderPadding=(4,6,4,6), leading=13, spaceAfter=6)

tag_new = '<font color="#c62828"><b>[NEW IN SYLLABUS]</b></font>'
tag_hot = '<font color="#e65100"><b>[HIGH FREQUENCY]</b></font>'
tag_def = '<font color="#1565c0"><b>[DEFINITION/THEORY]</b></font>'
tag_tc  = '<font color="#6a1b9a"><b>[TIME COMPLEXITY]</b></font>'

story = []

# ─── HEADER ───
story.append(Spacer(1, 0.3*cm))
story.append(Paragraph("DAA — Unit 4 &amp; 5 Exam Prep", title_style))
story.append(Paragraph("IS43 | Ramaiah Institute of Technology | Internal Assessment – II", subtitle_style))
story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#1a237e')))
story.append(Spacer(1, 0.4*cm))

story.append(Paragraph(
    '<b>Portions:</b> L17–L42 &nbsp;|&nbsp; <b>Max Marks:</b> 30 &nbsp;|&nbsp; '
    '<b>Pattern:</b> Answer any 2 full questions (15×2 = 30) &nbsp;|&nbsp; '
    '<b>Each sub-question:</b> 5 marks',
    body_style))
story.append(Spacer(1, 0.3*cm))

story.append(Paragraph(
    '⚠️  <b>Note on PYQs:</b> Old papers (2024) followed a different syllabus. '
    'New Unit 4 adds Matrix Chain Multiplication, LCS, OBST, Activity Selection, Prim\'s. '
    'New Unit 5 adds Bellman-Ford, Floyd-Warshall, SCCs, Max Flow, Johnson\'s Algorithm. '
    'Warshall\'s / Dijkstra\'s were in old syllabus too — still very relevant.',
    note_style))

story.append(Spacer(1, 0.2*cm))

# Legend
legend_data = [
    [Paragraph(tag_hot, body_style), Paragraph('Asked 2+ times across PYQs', body_style),
     Paragraph(tag_new, body_style), Paragraph('New topic, no direct PYQ yet', body_style)],
    [Paragraph(tag_def, body_style), Paragraph('Definition/Theory question likely', body_style),
     Paragraph(tag_tc, body_style), Paragraph('Time complexity commonly asked', body_style)],
]
leg_table = Table(legend_data, colWidths=[3.8*cm, 6.2*cm, 3.8*cm, 5.2*cm])
leg_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0),(-1,-1), colors.HexColor('#f5f5f5')),
    ('BOX', (0,0),(-1,-1), 1, colors.grey),
    ('INNERGRID', (0,0),(-1,-1), 0.3, colors.lightgrey),
    ('VALIGN', (0,0),(-1,-1), 'MIDDLE'),
    ('TOPPADDING', (0,0),(-1,-1), 4),
    ('BOTTOMPADDING', (0,0),(-1,-1), 4),
]))
story.append(leg_table)
story.append(Spacer(1, 0.5*cm))

# ═══════════════════════════════════════════════
# UNIT 4
# ═══════════════════════════════════════════════
story.append(Paragraph("UNIT 4 — Dynamic Programming &amp; Greedy Algorithms", h1_style))

# ── 4A: Dynamic Programming ──
story.append(Paragraph("A. Dynamic Programming", h2_style))

# Matrix Chain Multiplication
story.append(Paragraph("1. Matrix Chain Multiplication (MCM)", h3_style))
story.append(Paragraph('<b>What gets asked beyond solving:</b>', body_style))
items = [
    f'{tag_def} Define the Principle of Optimality. How does DP exploit it?',
    f'{tag_tc} Time complexity of MCM: O(n<super>3</super>) — must know and derive/state.',
    f'{tag_def} What is the difference between naive recursive and DP approach? (Overlapping subproblems, memoization)',
    f'{tag_new} Why can\'t Greedy work for MCM? (conceptual question)',
    '<b>Table filling order</b> matters — examiners may ask you to show the m[i][j] table partially.',
]
for it in items:
    story.append(Paragraph(f'• {it}', bullet_style))
story.append(Spacer(1, 0.2*cm))

# LCS
story.append(Paragraph("2. Longest Common Subsequence (LCS)", h3_style))
story.append(Paragraph('<b>What gets asked beyond solving:</b>', body_style))
items = [
    f'{tag_def} Define LCS. Difference between subsequence and substring.',
    f'{tag_tc} Time &amp; Space complexity: O(mn) time, O(mn) space.',
    f'{tag_new} How do you reconstruct the actual LCS string from the table? (traceback arrows)',
    'How many subproblems exist? (m×n table cells)',
    f'{tag_def} Recurrence relation: LCS[i][j] = LCS[i-1][j-1]+1 if match, else max(LCS[i-1][j], LCS[i][j-1])',
]
for it in items:
    story.append(Paragraph(f'• {it}', bullet_style))
story.append(Spacer(1, 0.2*cm))

# OBST
story.append(Paragraph("3. Optimal Binary Search Tree (OBST)", h3_style))
story.append(Paragraph('<b>What gets asked beyond solving:</b>', body_style))
items = [
    f'{tag_def} Define OBST. Why is it "optimal"? (minimises expected search cost)',
    'What are successful and unsuccessful search probabilities (p[i] and q[i])?',
    f'{tag_tc} Time complexity: O(n<super>3</super>).',
    f'{tag_new} Recurrence: C[i,j] = min<sub>i≤r≤j</sub>[ C[i,r-1] + C[r+1,j] ] + W[i,j]',
    'Difference between OBST and a normal BST.',
]
for it in items:
    story.append(Paragraph(f'• {it}', bullet_style))
story.append(Spacer(1, 0.3*cm))

# ── 4B: Greedy ──
story.append(Paragraph("B. Greedy Algorithms", h2_style))

# Activity Selection
story.append(Paragraph("4. Activity Selection Problem", h3_style))
story.append(Paragraph('<b>What gets asked beyond solving:</b>', body_style))
items = [
    f'{tag_def} State the Greedy Choice Property for Activity Selection.',
    'Why sort by finish time (not start time)? Justify.',
    f'{tag_tc} Time complexity: O(n log n) for sorting + O(n) selection = O(n log n).',
    f'{tag_new} Prove correctness using exchange argument (brief).',
    'How many activities are selected at most? (depends on input)',
]
for it in items:
    story.append(Paragraph(f'• {it}', bullet_style))
story.append(Spacer(1, 0.2*cm))

# Huffman
story.append(Paragraph("5. Huffman Codes", h3_style))
story.append(Paragraph('<b>What gets asked beyond solving:</b>', body_style))
items = [
    f'{tag_hot} {tag_def} Define Huffman coding. What is a prefix-free code?',
    f'{tag_hot} Encode a given text using the Huffman tree.',
    f'{tag_hot} Decode a binary string using the Huffman tree.',
    f'{tag_tc} Time complexity: O(n log n) using a min-heap.',
    'What property guarantees optimality of Huffman coding?',
    'Why is Huffman coding a Greedy algorithm? (always picks two lowest-freq nodes)',
    'What is the average code length? How to compute it (sum of prob × code_length).',
]
for it in items:
    story.append(Paragraph(f'• {it}', bullet_style))
story.append(Paragraph(
    '📌 PYQs: CIE-2 2025 Q3b — encode RAMA_RAMA, decode 1000101 | SEE 2024 Q6b — encode ABACABAD, decode 100010111001010 | SEE 2025 Q5b',
    hot_style))

# Kruskal & Prim
story.append(Paragraph("6. Minimum Spanning Trees — Kruskal's &amp; Prim's", h3_style))
story.append(Paragraph('<b>What gets asked beyond solving:</b>', body_style))
items = [
    f'{tag_hot} {tag_def} Define Minimum Spanning Tree. What properties must it satisfy?',
    f'{tag_hot} <b>Kruskal\'s:</b> {tag_tc} O(E log E). Uses Union-Find data structure — name it.',
    f'{tag_new} <b>Prim\'s:</b> Time complexity O(E log V) with binary heap, O(V<super>2</super>) with adjacency matrix.',
    'Comparison: Kruskal vs Prim — when to prefer which? (Kruskal better for sparse graphs)',
    'What is a cut property / cycle property in MST? (short definition)',
    'Can there be multiple MSTs for a graph? (Yes, if edge weights are not unique)',
    'State the Greedy choice for Kruskal\'s (pick cheapest edge that doesn\'t form cycle).',
]
for it in items:
    story.append(Paragraph(f'• {it}', bullet_style))
story.append(Paragraph(
    '📌 PYQs: CIE-2 2025 Q2a &amp; CIE-2 2024 Q2a &amp; SEE 2025 Q5a — all use the same graph! Very high repeat.',
    hot_style))

# Dijkstra
story.append(Paragraph("7. Dijkstra's Algorithm (Unit 4 — Greedy context)", h3_style))
story.append(Paragraph('<b>What gets asked beyond solving:</b>', body_style))
items = [
    f'{tag_hot} {tag_tc} Time complexity: O(V<super>2</super>) with array, O((V+E) log V) with min-heap.',
    f'{tag_def} Why does Dijkstra\'s fail on negative edge weights? Give example.',
    'What data structure is used in the efficient version? (Min-priority queue)',
    'Dijkstra is greedy — state the greedy choice property.',
    f'{tag_hot} Show the distance table step by step (this IS the solve, but also theory).',
]
for it in items:
    story.append(Paragraph(f'• {it}', bullet_style))
story.append(Paragraph(
    '📌 PYQs: CIE-2 2025 Q3a (L4-Analyze, same graph) | CIE-2 2024 Q3a | SEE 2024 Q5b | SEE 2025 Q6a — most repeated topic.',
    hot_style))

story.append(Spacer(1, 0.3*cm))

# ── Unit 4 Most Asked Summary ──
story.append(Paragraph("Unit 4 — Most Asked / Highest Priority Questions", h3_style))
freq_data = [
    ['Topic', 'Frequency in PYQs', 'Type of question'],
    ['Kruskal\'s MST', '4× (CIE+SEE)', 'Apply algorithm on graph + define MST'],
    ['Huffman Coding', '3× (CIE+SEE)', 'Build tree + encode text + decode bits'],
    ['Dijkstra\'s Algorithm', '4× (CIE+SEE)', 'Apply + time complexity + failure on neg weights'],
    ['Matrix Chain Multiplication', '0 direct (NEW)', 'Apply + state recurrence + time complexity'],
    ['LCS', '0 direct (NEW)', 'Apply + recurrence + trace back LCS string'],
    ['OBST', '0 direct (NEW)', 'Apply + define + time complexity'],
    ['Activity Selection', '0 direct (NEW)', 'Apply + greedy choice property + complexity'],
    ['Prim\'s MST', '0 direct (NEW)', 'Apply + compare with Kruskal'],
]
ft = Table(freq_data, colWidths=[5.5*cm, 4.5*cm, 8*cm])
ft.setStyle(TableStyle([
    ('BACKGROUND', (0,0),(-1,0), colors.HexColor('#283593')),
    ('TEXTCOLOR', (0,0),(-1,0), colors.white),
    ('FONTNAME', (0,0),(-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0),(-1,-1), 9),
    ('ROWBACKGROUNDS', (0,1),(-1,-1), [colors.white, colors.HexColor('#f3f4ff')]),
    ('BOX', (0,0),(-1,-1), 1, colors.HexColor('#283593')),
    ('INNERGRID', (0,0),(-1,-1), 0.3, colors.HexColor('#c5cae9')),
    ('TOPPADDING', (0,0),(-1,-1), 4),
    ('BOTTOMPADDING', (0,0),(-1,-1), 4),
    ('VALIGN', (0,0),(-1,-1), 'MIDDLE'),
]))
story.append(ft)
story.append(Spacer(1, 0.5*cm))

# ═══════════════════════════════════════════════
# UNIT 5
# ═══════════════════════════════════════════════
story.append(Paragraph("UNIT 5 — Graph Traversals, Shortest Paths, Max Flow &amp; Complexity", h1_style))

# ── 5A: Graph Traversals ──
story.append(Paragraph("A. Graph Traversals", h2_style))

story.append(Paragraph("1. BFS &amp; DFS", h3_style))
story.append(Paragraph('<b>What gets asked beyond solving:</b>', body_style))
items = [
    f'{tag_hot} {tag_def} Comparison table: BFS vs DFS — data structure used, order, applications, complexity.',
    f'{tag_tc} Both: O(V+E) for adjacency list, O(V<super>2</super>) for matrix.',
    'Applications of BFS: shortest path (unweighted), level-order. Applications of DFS: cycle detection, topological sort, SCC.',
    'What does BFS produce? (BFS tree / shortest path tree in unweighted graph)',
    'What does DFS produce? (DFS tree, discovery/finish times)',
]
for it in items:
    story.append(Paragraph(f'• {it}', bullet_style))
story.append(Paragraph(
    '📌 PYQs: CIE-2 2025 Q1b — compare BFS &amp; DFS with example | CIE-2 2024 Q2b — DFS traversal | SEE 2024 Q8a | SEE 2025 Q7b',
    hot_style))

story.append(Paragraph("2. Topological Sorting", h3_style))
story.append(Paragraph('<b>What gets asked beyond solving:</b>', body_style))
items = [
    f'{tag_hot} {tag_def} Define topological sort. On what type of graph? (DAG only)',
    'Two methods: Source Removal (Kahn\'s BFS-based) vs DFS-based. Know both.',
    f'{tag_tc} Both methods: O(V+E).',
    'Is topological order unique? (Not necessarily)',
    'What happens if graph has a cycle? (Topological sort is not possible)',
    'Application: task scheduling, build systems, dependency resolution.',
]
for it in items:
    story.append(Paragraph(f'• {it}', bullet_style))
story.append(Paragraph(
    '📌 PYQs: CIE-2 2025 Q2b — source removal | CIE-2 2024 Q2b | SEE 2024 Q7b | SEE 2025 Q8c — repeated every exam.',
    hot_style))

story.append(Paragraph("3. Strongly Connected Components (SCCs)", h3_style))
story.append(Paragraph('<b>What gets asked beyond solving:</b>', body_style))
items = [
    f'{tag_new} {tag_def} Define SCC. A strongly connected component is a maximal set of vertices such that there is a path from each vertex to every other vertex.',
    'Algorithms for SCC: Kosaraju\'s (2-pass DFS) and Tarjan\'s (1-pass DFS).',
    f'{tag_tc} Both: O(V+E).',
    'Steps of Kosaraju\'s: (1) DFS on original graph, record finish times; (2) Transpose graph; (3) DFS in decreasing finish time order.',
    'Difference between connected components (undirected) and SCCs (directed).',
]
for it in items:
    story.append(Paragraph(f'• {it}', bullet_style))
story.append(Spacer(1, 0.2*cm))

# ── 5B: Shortest Paths ──
story.append(Paragraph("B. Shortest Path Algorithms", h2_style))

story.append(Paragraph("4. Bellman-Ford Algorithm", h3_style))
story.append(Paragraph('<b>What gets asked beyond solving:</b>', body_style))
items = [
    f'{tag_new} {tag_def} What problem does Bellman-Ford solve that Dijkstra\'s cannot? (Handles negative edge weights)',
    f'{tag_tc} Time complexity: O(VE) — significantly slower than Dijkstra\'s.',
    'How does Bellman-Ford detect negative weight cycles? (If distance still updates after V-1 iterations)',
    'How many relaxation passes are done? (V-1 passes over all edges)',
    'Comparison: Bellman-Ford vs Dijkstra\'s — when to use which.',
    'State the relaxation condition: if d[u] + w(u,v) &lt; d[v], update d[v].',
]
for it in items:
    story.append(Paragraph(f'• {it}', bullet_style))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph("5. Dijkstra's Algorithm (Unit 5 — revisited)", h3_style))
story.append(Paragraph(
    'Same as Unit 4 coverage. In Unit 5 context, focus on comparing it with Bellman-Ford and Floyd-Warshall.',
    body_style))
story.append(Spacer(1, 0.2*cm))

story.append(Paragraph("6. Floyd-Warshall Algorithm (All-Pairs Shortest Path)", h3_style))
story.append(Paragraph('<b>What gets asked beyond solving:</b>', body_style))
items = [
    f'{tag_hot} {tag_def} Warshall\'s algorithm gives transitive closure; Floyd-Warshall gives all-pairs shortest paths — know the distinction.',
    f'{tag_tc} Time complexity: O(V<super>3</super>). Space: O(V<super>2</super>).',
    'Recurrence: D<super>(k)</super>[i][j] = min(D<super>(k-1)</super>[i][j], D<super>(k-1)</super>[i][k] + D<super>(k-1)</super>[k][j])',
    'Can handle negative edges (but NOT negative cycles).',
    'How many iterations (k loops from 1 to V).',
    'Comparison with running Dijkstra\'s from each vertex: Floyd-Warshall is simpler to implement.',
]
for it in items:
    story.append(Paragraph(f'• {it}', bullet_style))
story.append(Paragraph(
    '📌 PYQs: CIE-2 2025 Q1a &amp; CIE-2 2024 Q1a — Warshall\'s transitive closure (same graph type) | SEE 2025 Q6b. Very repeated.',
    hot_style))

story.append(Paragraph("7. Johnson's Algorithm", h3_style))
story.append(Paragraph('<b>What gets asked beyond solving:</b>', body_style))
items = [
    f'{tag_new} {tag_def} What does Johnson\'s algorithm solve? (All-pairs shortest path on sparse graphs with possible negative edges)',
    'Steps: (1) Add virtual source vertex; (2) Run Bellman-Ford to get reweighting function h(v); (3) Reweight all edges to non-negative; (4) Run Dijkstra\'s from every vertex.',
    f'{tag_tc} Time complexity: O(V<super>2</super> log V + VE) — better than Floyd-Warshall for sparse graphs.',
    'Why reweighting? To make all edge weights non-negative for Dijkstra\'s.',
    'Johnson\'s vs Floyd-Warshall: Floyd-Warshall simpler O(V<super>3</super>); Johnson\'s faster on sparse graphs.',
]
for it in items:
    story.append(Paragraph(f'• {it}', bullet_style))
story.append(Spacer(1, 0.2*cm))

# ── 5C: Maximum Flow ──
story.append(Paragraph("C. Maximum Flow", h2_style))

story.append(Paragraph("8. Ford-Fulkerson &amp; Edmonds-Karp", h3_style))
story.append(Paragraph('<b>What gets asked beyond solving:</b>', body_style))
items = [
    f'{tag_new} {tag_def} Define: Flow network, source (s), sink (t), capacity, flow, residual graph, augmenting path.',
    f'{tag_new} {tag_def} State the Max-Flow Min-Cut theorem.',
    '<b>Ford-Fulkerson:</b> Uses DFS to find augmenting paths. Time: O(E × max_flow) — can be non-polynomial for irrational capacities.',
    '<b>Edmonds-Karp:</b> Ford-Fulkerson but uses BFS for shortest augmenting path. Time: O(VE<super>2</super>) — polynomial guarantee.',
    'What is a residual graph? How are residual capacities computed? (c<sub>f</sub>(u,v) = c(u,v) - f(u,v))',
    'When does the algorithm stop? (No augmenting path from s to t in residual graph)',
    'Comparison: Ford-Fulkerson vs Edmonds-Karp.',
]
for it in items:
    story.append(Paragraph(f'• {it}', bullet_style))
story.append(Spacer(1, 0.2*cm))

# ── 5D: Complexity ──
story.append(Paragraph("D. Computational Complexity", h2_style))

story.append(Paragraph("9. P, NP, NP-Completeness, Approximation Algorithms", h3_style))
story.append(Paragraph('<b>What gets asked beyond solving:</b>', body_style))
items = [
    f'{tag_hot} {tag_def} Define P: problems solvable in polynomial time. Example: sorting, shortest path.',
    f'{tag_hot} {tag_def} Define NP: problems whose solution can be VERIFIED in polynomial time. Example: SAT, Hamiltonian path.',
    f'{tag_hot} {tag_def} Define NP-Complete: a problem in NP that every NP problem reduces to in polynomial time. Example: 3-SAT, Clique, Vertex Cover, TSP (decision).',
    'Is P = NP? (Open question — biggest unsolved problem in CS)',
    f'{tag_def} Define NP-Hard: at least as hard as NP-Complete but not necessarily in NP. Example: TSP (optimisation version), Halting problem.',
    'What is a polynomial-time reduction? Why is it important in proving NP-completeness?',
    f'{tag_def} Approximation Algorithms: algorithms that give a solution within a factor of the optimum. Example: 2-approximation for TSP with triangle inequality.',
    'Why can\'t we solve NP-Complete problems efficiently? (No known polynomial algorithm; would imply P=NP)',
    'Relationship: P ⊆ NP, NP-Complete ⊆ NP, NP-Hard ⊇ NP-Complete.',
]
for it in items:
    story.append(Paragraph(f'• {it}', bullet_style))
story.append(Paragraph(
    '📌 PYQs: CIE-2 2025 Q3c | CIE-2 2024 implicit | SEE 2024 Q10b | SEE 2025 Q9b — P/NP definitions asked in every single exam.',
    hot_style))
story.append(Spacer(1, 0.3*cm))

# ── Unit 5 Most Asked Summary ──
story.append(Paragraph("Unit 5 — Most Asked / Highest Priority Questions", h3_style))
freq_data2 = [
    ['Topic', 'Frequency in PYQs', 'Type of question'],
    ['Floyd-Warshall / Warshall\'s', '4× (CIE+SEE)', 'Apply on graph + transitive closure + complexity'],
    ['BFS vs DFS comparison', '4× (CIE+SEE)', 'Comparison table + example traversal'],
    ['Topological Sort', '4× (CIE+SEE)', 'Source removal + DFS method + definition'],
    ['P / NP / NP-Complete', '4× (CIE+SEE)', 'Definitions + examples + diagram'],
    ['SCCs', '1× (NEW emphasis)', 'Definition + Kosaraju steps + complexity'],
    ['Bellman-Ford', '0 direct (NEW)', 'Apply + negative cycles + vs Dijkstra'],
    ['Max Flow (Ford-Fulkerson)', '0 direct (NEW)', 'Definitions + augmenting path + apply'],
    ['Edmonds-Karp', '0 direct (NEW)', 'Complexity + vs Ford-Fulkerson'],
    ['Johnson\'s Algorithm', '0 direct (NEW)', 'Steps + complexity + when to use'],
]
ft2 = Table(freq_data2, colWidths=[5.5*cm, 4.5*cm, 8*cm])
ft2.setStyle(TableStyle([
    ('BACKGROUND', (0,0),(-1,0), colors.HexColor('#283593')),
    ('TEXTCOLOR', (0,0),(-1,0), colors.white),
    ('FONTNAME', (0,0),(-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0),(-1,-1), 9),
    ('ROWBACKGROUNDS', (0,1),(-1,-1), [colors.white, colors.HexColor('#f3f4ff')]),
    ('BOX', (0,0),(-1,-1), 1, colors.HexColor('#283593')),
    ('INNERGRID', (0,0),(-1,-1), 0.3, colors.HexColor('#c5cae9')),
    ('TOPPADDING', (0,0),(-1,-1), 4),
    ('BOTTOMPADDING', (0,0),(-1,-1), 4),
    ('VALIGN', (0,0),(-1,-1), 'MIDDLE'),
]))
story.append(ft2)
story.append(Spacer(1, 0.5*cm))

# ═══════════════════════════════════════════════
# TIME COMPLEXITY CHEAT SHEET
# ═══════════════════════════════════════════════
story.append(Paragraph("Time Complexity Quick-Reference (Must Memorise)", h1_style))

tc_data = [
    ['Algorithm', 'Best / Avg / Worst', 'Space', 'Notes'],
    ['Matrix Chain Multiplication', 'O(n³)', 'O(n²)', 'DP table'],
    ['LCS', 'O(mn)', 'O(mn)', 'DP table, m & n = string lengths'],
    ['OBST', 'O(n³)', 'O(n²)', 'DP approach'],
    ['Activity Selection', 'O(n log n)', 'O(1)', 'Sorting dominates'],
    ['Huffman Coding', 'O(n log n)', 'O(n)', 'Min-heap'],
    ["Kruskal's MST", 'O(E log E)', 'O(V)', 'Union-Find'],
    ["Prim's MST", 'O(E log V)', 'O(V)', 'Binary heap; O(V²) adj matrix'],
    ["Dijkstra's (array)", 'O(V²)', 'O(V)', ''],
    ["Dijkstra's (heap)", 'O((V+E) log V)', 'O(V)', 'Preferred'],
    ['Bellman-Ford', 'O(VE)', 'O(V)', 'Handles neg edges'],
    ['Floyd-Warshall', 'O(V³)', 'O(V²)', 'All-pairs'],
    ["Johnson's", 'O(V² log V + VE)', 'O(V²)', 'Sparse graphs'],
    ['BFS / DFS', 'O(V+E)', 'O(V)', 'Adj list; O(V²) adj matrix'],
    ['Topological Sort', 'O(V+E)', 'O(V)', 'DAG only'],
    ['Ford-Fulkerson', 'O(E × |f*|)', 'O(V+E)', '|f*| = max flow value'],
    ['Edmonds-Karp', 'O(VE²)', 'O(V+E)', 'BFS-based augmenting paths'],
]
tc_table = Table(tc_data, colWidths=[5.5*cm, 4*cm, 2.5*cm, 6*cm])
tc_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0),(-1,0), colors.HexColor('#1a237e')),
    ('TEXTCOLOR', (0,0),(-1,0), colors.white),
    ('FONTNAME', (0,0),(-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0),(-1,-1), 9),
    ('ROWBACKGROUNDS', (0,1),(-1,-1), [colors.white, colors.HexColor('#e8eaf6')]),
    ('BOX', (0,0),(-1,-1), 1, colors.HexColor('#1a237e')),
    ('INNERGRID', (0,0),(-1,-1), 0.3, colors.HexColor('#9fa8da')),
    ('TOPPADDING', (0,0),(-1,-1), 4),
    ('BOTTOMPADDING', (0,0),(-1,-1), 4),
    ('VALIGN', (0,0),(-1,-1), 'MIDDLE'),
    ('FONTNAME', (0,1),(0,-1), 'Helvetica-Bold'),
]))
story.append(tc_table)
story.append(Spacer(1, 0.5*cm))

# ═══════════════════════════════════════════════
# KEY DEFINITIONS TO MEMORISE
# ═══════════════════════════════════════════════
story.append(Paragraph("Key Definitions &amp; Comparisons to Memorise", h1_style))

story.append(Paragraph("Greedy vs Dynamic Programming", h3_style))
comp_data = [
    ['Feature', 'Greedy', 'Dynamic Programming'],
    ['Choices', 'Locally optimal at each step', 'Considers all subproblems'],
    ['Subproblems', 'Does not revisit', 'Overlapping subproblems'],
    ['Optimal Substructure', 'Required', 'Required'],
    ['Correctness Proof', 'Exchange argument / greedy choice', 'Principle of Optimality'],
    ['Examples', 'Huffman, Kruskal, Dijkstra, Activity Selection', 'MCM, LCS, OBST, Knapsack'],
    ['Efficiency', 'Generally faster', 'Can be slower due to table filling'],
]
comp_table = Table(comp_data, colWidths=[4*cm, 6*cm, 8*cm])
comp_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0),(-1,0), colors.HexColor('#283593')),
    ('TEXTCOLOR', (0,0),(-1,0), colors.white),
    ('FONTNAME', (0,0),(-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0),(-1,-1), 9),
    ('ROWBACKGROUNDS', (0,1),(-1,-1), [colors.white, colors.HexColor('#f3f4ff')]),
    ('BOX', (0,0),(-1,-1), 1, colors.HexColor('#283593')),
    ('INNERGRID', (0,0),(-1,-1), 0.3, colors.HexColor('#c5cae9')),
    ('TOPPADDING', (0,0),(-1,-1), 4),
    ('BOTTOMPADDING', (0,0),(-1,-1), 4),
    ('VALIGN', (0,0),(-1,-1), 'MIDDLE'),
    ('FONTNAME', (0,1),(0,-1), 'Helvetica-Bold'),
]))
story.append(comp_table)
story.append(Spacer(1, 0.3*cm))

story.append(Paragraph("BFS vs DFS Comparison (Most Asked Table)", h3_style))
bfsdfs_data = [
    ['Feature', 'BFS', 'DFS'],
    ['Data Structure', 'Queue (FIFO)', 'Stack (LIFO) / Recursion'],
    ['Order', 'Level by level', 'Deep branch first'],
    ['Shortest Path?', 'Yes (unweighted)', 'No'],
    ['Space Complexity', 'O(V) — wide frontier', 'O(V) — recursion depth'],
    ['Cycle Detection', 'Yes', 'Yes'],
    ['Topological Sort', 'Yes (Kahn\'s)', 'Yes (DFS finish order)'],
    ['SCC', 'No (directly)', 'Yes (Kosaraju / Tarjan)'],
    ['Complete?', 'Yes (finite graph)', 'May not be (cycles)'],
    ['Applications', 'Shortest path, level-order, web crawl', 'Topological sort, SCC, maze solving'],
]
bfsdfs_table = Table(bfsdfs_data, colWidths=[4.5*cm, 6.5*cm, 7*cm])
bfsdfs_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0),(-1,0), colors.HexColor('#283593')),
    ('TEXTCOLOR', (0,0),(-1,0), colors.white),
    ('FONTNAME', (0,0),(-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0),(-1,-1), 9),
    ('ROWBACKGROUNDS', (0,1),(-1,-1), [colors.white, colors.HexColor('#f3f4ff')]),
    ('BOX', (0,0),(-1,-1), 1, colors.HexColor('#283593')),
    ('INNERGRID', (0,0),(-1,-1), 0.3, colors.HexColor('#c5cae9')),
    ('TOPPADDING', (0,0),(-1,-1), 4),
    ('BOTTOMPADDING', (0,0),(-1,-1), 4),
    ('VALIGN', (0,0),(-1,-1), 'MIDDLE'),
    ('FONTNAME', (0,1),(0,-1), 'Helvetica-Bold'),
]))
story.append(bfsdfs_table)
story.append(Spacer(1, 0.3*cm))

story.append(Paragraph("P, NP, NP-Complete, NP-Hard — One-line Definitions", h3_style))
pnp_data = [
    ['Class', 'Definition', 'Example Problems'],
    ['P', 'Solvable in polynomial time', 'Sorting, BFS, MST, Dijkstra'],
    ['NP', 'Verifiable in polynomial time', 'SAT, Hamiltonian Path, Clique'],
    ['NP-Complete', 'In NP AND every NP problem reduces to it in poly time', '3-SAT, Vertex Cover, TSP (decision)'],
    ['NP-Hard', 'Every NP problem reduces to it; not necessarily in NP', 'TSP (optimization), Halting Problem'],
    ['P = NP?', 'Open question — most believe P ≠ NP', 'Million-dollar Millennium Prize Problem'],
]
pnp_table = Table(pnp_data, colWidths=[3*cm, 8*cm, 7*cm])
pnp_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0),(-1,0), colors.HexColor('#283593')),
    ('TEXTCOLOR', (0,0),(-1,0), colors.white),
    ('FONTNAME', (0,0),(-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0),(-1,-1), 9),
    ('ROWBACKGROUNDS', (0,1),(-1,-1), [colors.white, colors.HexColor('#f3f4ff')]),
    ('BOX', (0,0),(-1,-1), 1, colors.HexColor('#283593')),
    ('INNERGRID', (0,0),(-1,-1), 0.3, colors.HexColor('#c5cae9')),
    ('TOPPADDING', (0,0),(-1,-1), 4),
    ('BOTTOMPADDING', (0,0),(-1,-1), 4),
    ('VALIGN', (0,0),(-1,-1), 'MIDDLE'),
    ('FONTNAME', (0,1),(0,-1), 'Helvetica-Bold'),
]))
story.append(pnp_table)
story.append(Spacer(1, 0.4*cm))

# ═══════════════════════════════════════════════
# LAST-MINUTE CHECKLIST
# ═══════════════════════════════════════════════
story.append(Paragraph("Last-Minute Checklist — Things Beyond Solving", h1_style))

checklist = [
    ("Unit 4 — DP", [
        "State the Principle of Optimality",
        "Write the MCM recurrence relation",
        "Write the LCS recurrence relation",
        "Know how to trace back the actual LCS string",
        "Define OBST and its cost function",
    ]),
    ("Unit 4 — Greedy", [
        "State the Greedy Choice Property (general)",
        "Why sort by finish time in Activity Selection",
        "What makes Huffman coding optimal (prefix-free, greedy merging)",
        "How to compute average code length from Huffman tree",
        "Define MST (2 properties: spans all V vertices, minimum total weight, no cycles)",
        "Kruskal's vs Prim's — sparse vs dense graph preference",
        "Why Dijkstra's fails on negative edges — give a counterexample",
    ]),
    ("Unit 5 — Graph Traversals", [
        "BFS uses Queue, DFS uses Stack — never confuse these",
        "BFS gives shortest path on unweighted graphs",
        "Topological sort only on DAGs — state this",
        "Source removal method: repeatedly remove nodes with in-degree 0",
        "DFS topological sort: reverse of finish times",
        "SCC definition + Kosaraju's 3 steps",
    ]),
    ("Unit 5 — Shortest Paths", [
        "Bellman-Ford handles negative edges (V-1 passes)",
        "Floyd-Warshall is O(V³), all-pairs, DP-based",
        "Warshall's (transitive closure) vs Floyd-Warshall (shortest paths)",
        "Johnson's: add virtual vertex → Bellman-Ford → reweight → Dijkstra from each vertex",
    ]),
    ("Unit 5 — Max Flow", [
        "Define: flow network, capacity, flow conservation, residual graph",
        "Augmenting path = path from s to t in residual graph with available capacity",
        "Ford-Fulkerson uses DFS, Edmonds-Karp uses BFS (guaranteed poly time)",
        "Max-Flow Min-Cut theorem: max flow = min cut capacity",
        "Ford-Fulkerson time: O(E·|f*|), Edmonds-Karp: O(VE²)",
    ]),
    ("Unit 5 — Complexity", [
        "P ⊆ NP (every P problem is also in NP)",
        "All NP-Complete ⊆ NP ⊆ NP-Hard",
        "Approximation algorithm: gives guarantee within α-factor of optimal",
        "If you solve any NP-Complete in poly time → P = NP",
    ]),
]

for section, items in checklist:
    story.append(Paragraph(f'<b>{section}</b>', body_style))
    for item in items:
        story.append(Paragraph(f'☐  {item}', bullet_style))
    story.append(Spacer(1, 0.15*cm))

story.append(Spacer(1, 0.4*cm))
story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#9fa8da')))
story.append(Spacer(1, 0.2*cm))
story.append(Paragraph(
    '<b>All the best for your exam tomorrow! 🎯</b> — Focus on: Kruskal\'s, Huffman, Dijkstra\'s, Floyd-Warshall, BFS/DFS comparison, Topological Sort, and P/NP definitions. These are the most repeated topics.',
    ParagraphStyle('Footer', parent=styles['Normal'], fontSize=9.5,
                   textColor=colors.HexColor('#1a237e'), alignment=TA_CENTER, leading=14)
))

doc.build(story)
print("PDF created successfully!")