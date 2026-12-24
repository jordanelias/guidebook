import sqlite3,sys
c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True)
q="""SELECT s.slug,s.status,
 (SELECT count(DISTINCT ref_id) FROM source_slug_links l WHERE l.slug=s.slug) held,
 (SELECT count(*) FROM gaps g WHERE g.status LIKE 'OPEN%' AND (g.section=s.slug OR instr(g.description,s.slug)>0)) gaps,
 (SELECT count(*) FROM search_executions e WHERE e.slug=s.slug) srch,
 (SELECT count(*) FROM search_executions e WHERE e.slug=s.slug AND e.language='DE') de, s.topic_directory
FROM slugs s WHERE s.status IN ('ACTIVE','STUB') AND s.merged_into IS NULL ORDER BY held DESC,gaps DESC"""
for r in c.execute(q): print(r)
