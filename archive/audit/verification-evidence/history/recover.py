from pathlib import Path
import ast, json
from hashlib import sha256
import re
repo=Path('/home/stig/Documents/screen-medium-foundations')
base=repo/'docs/imports/2026-10-12-physical-screen-development/stateful-history-2026-10-29'
cells=json.loads((base/'source-shell-calculations.json').read_text())
def body(i):
    return cells[i]['content']['text'].split("<<'PY'\n",1)[1].split('\nPY\n',1)[0]
def write(name,s):
    Path(name).write_text(s.replace('/mnt/data/', './').replace("'/mnt/data'", "'.'")+'\n')
for i in [16,28,36,40,52,62,64,68]:
    name=re.search(r'cat > /mnt/data/(\w+\.py)',cells[i]['content']['text']).group(1)
    src=body(i)
    if i==16:
        # The final exporter copies only the functions and adds its six cases.
        edits=ast.parse(body(24)).body
        src=ast.literal_eval(edits[3].value.left)+src.split("if __name__=='__main__':")[0]+ast.literal_eval(edits[4].value)
        name='SSV_Experiment_30.py'
    for amend in {28:[34],52:[56],68:[70]}.get(i,[]):
        for item in ast.walk(ast.parse(body(amend))):
            if isinstance(item,ast.Call) and isinstance(item.func,ast.Attribute) and item.func.attr=='replace':
                old,new=map(ast.literal_eval,item.args)
                if old not in src:raise ValueError((i,old))
                src=src.replace(old,new)
    if i==52:src=src.replace('trials=300000','trials=1000000')
    write(name,src)
cells38=json.loads((base/'source-calculations.json').read_text())
write('SSV_Experiment_38.py','\n'.join(c['content']['text'] for c in cells38 if c['response_turn']==202 and c['role']=='assistant'))
