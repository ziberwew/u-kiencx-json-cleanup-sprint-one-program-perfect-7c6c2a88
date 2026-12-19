"""Emit the Node cleanup program: first per id, numeric sort."""

import os

JS = '''let s="";
process.stdin.setEncoding("utf8");
process.stdin.on("data",c=>s+=c).on("end",()=>{
  const first=new Map();
  for(const r of JSON.parse(s))
    if(!first.has(r.id)) first.set(r.id,r);
  const out=[...first.values()].sort((a,b)=>a.id-b.id);
  console.log(JSON.stringify(out));
});
'''

assert 1 <= len(JS) <= 1000, len(JS)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(JS)
