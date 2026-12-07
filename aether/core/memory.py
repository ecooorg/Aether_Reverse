import json
from pathlib import Path
from aether.storage.db import remember,recall
from aether.config_loader import load_settings

ROOT=Path(__file__).resolve().parents[2]
WORKSPACE=ROOT/"aether/state/workspace.json"
SECTIONS={"persona","owner_context","active_focus"}


def load_core_memory():
    return json.loads(WORKSPACE.read_text(encoding="utf-8"))


def _save(data):
    limit=int(load_settings()["runtime"]["workspace_token_limit"])*4
    serialized=json.dumps(data,ensure_ascii=False)
    if len(serialized)>limit:
        raise ValueError("CoreMemory exceeds configured approximate token limit")
    WORKSPACE.write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")


def core_memory_append(section,content):
    if section not in SECTIONS: raise ValueError("Unknown CoreMemory section")
    data=load_core_memory()
    if section=="active_focus": data[section]=(data.get(section,[])+[content])[-3:]
    else: data[section]=(data.get(section,"")+"\n"+content).strip()
    _save(data)
    remember(content,"core_memory")
    return data


def core_memory_replace(section,old_text,new_text):
    if section not in {"persona","owner_context"}: raise ValueError("Section cannot be replaced")
    data=load_core_memory()
    if old_text not in data.get(section,""): raise ValueError("old_text not found")
    data[section]=data[section].replace(old_text,new_text,1)
    _save(data)
    remember("CoreMemory revised: "+new_text,"core_memory")
    return data


def archival_memory_search(query,limit=10):
    return recall(query,limit)
