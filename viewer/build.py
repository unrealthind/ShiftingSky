from pathlib import Path
p=Path(__file__).resolve().parent
encoder=(p/'encoder.js').read_text()
s=(p/'pro.in').read_text().replace('@@ENCODER@@',"$('save').onclick="+encoder).replace('@@FIGURES@@',(p/'figures.json').read_text()).replace('@@DATA@@',(p/'tracks.txt').read_text()).replace('@@MUX@@','/*'+(p/'package/LICENSE').read_text()+'*/\n'+(p/'package/build/mp4-muxer.js').read_text())
s=s.replace('</style>',(p/'workspace.css').read_text()+'\n</style>').replace('</script></html>',(p/'workspace.js').read_text()+'\n</script></html>')
(p.parent/'docs/index.html').write_text(s)