import json
from aether.core import loop as loop_module


def test_owner_turn_uses_archival_memory_and_hypergraph_context(tmp_path,monkeypatch):
    drives=tmp_path/"homeostasis.json"
    drives.write_text(json.dumps({"curiosity":.5,"coherence":.5,"efficiency":.5,"reverse_mastery":.5}),encoding="utf-8")
    monkeypatch.setattr(loop_module,"DRIVES_PATH",drives)
    monkeypatch.setattr(loop_module,"reset_pulse_budget",lambda:None)
    monkeypatch.setattr(loop_module,"load_core_memory",lambda:{"owner_context":"Prefers concise answers","active_focus":[]})
    monkeypatch.setattr(loop_module,"run_reverse",lambda _:{"status":"completed"})
    monkeypatch.setattr(loop_module,"load_settings",lambda:{"runtime":{"global_workspace_capacity":3}})
    monkeypatch.setattr(loop_module,"generate_codelets",lambda *args:[])
    monkeypatch.setattr(loop_module,"update_drives",lambda *args,**kwargs:{"curiosity":.5,"coherence":.5,"efficiency":.5,"reverse_mastery":.5})
    monkeypatch.setattr(loop_module,"load_graph",lambda:{"nodes":[{"id":"memory","name":"Memory"}],"hyperedges":[]})
    monkeypatch.setattr(loop_module,"spreading_activation",lambda seeds,**kwargs:[{"id":"memory","activation":1.0}])
    monkeypatch.setattr(loop_module,"archival_memory_search",lambda query,limit:[{"content":"Previously discussed memory persistence"}])
    monkeypatch.setattr(loop_module,"web_search",lambda query:{"status":"skipped","content":""})
    monkeypatch.setattr(loop_module,"has_api_key",lambda:True)
    monkeypatch.setattr(loop_module,"apply_memory_actions",lambda actions:[{"status":"applied"}])
    monkeypatch.setattr(loop_module,"load_core_memory",lambda:{"owner_context":"Prefers concise answers","active_focus":[]})
    monkeypatch.setattr(loop_module,"remember",lambda *args:None)
    captured={}
    def fake_generate(prompt,**kwargs):
        captured["prompt"]=prompt
        return json.dumps({"reply":"Memory context was used.","memory_actions":[]})
    monkeypatch.setattr(loop_module,"generate",fake_generate)

    result=loop_module.pulse("memory",owner_message=True,conversation_context="earlier turn")

    assert result["owner_response"]=="Memory context was used."
    assert result["archival_memory_hits"]==1
    assert result["knowledge_context"][0]["id"]=="memory"
    assert "Previously discussed memory persistence" in captured["prompt"]
    assert '"activation": 1.0' in captured["prompt"]
