import argparse
import json
import os
from aether.comms.github_issues import authorized,parse_command,fetch_issue,publish_comment
from aether.core.loop import pulse
from aether.core.sleep_engine import sleep_cycle
from aether.core.experiment import propose_hypothesis
from aether.core.memory import load_core_memory,archival_memory_search
from aether.core.hypergraph import load_graph,spreading_activation
from aether.storage.db import budget_snapshot


def status_report(query=""):
    graph=load_graph()
    return {"status":"ready","core_memory":load_core_memory(),"memory":archival_memory_search(query,5),
            "knowledge_graph":{"nodes":len(graph["nodes"]),"hyperedges":len(graph["hyperedges"])},
            "api_budget_today":budget_snapshot()}


def main():
    parser=argparse.ArgumentParser(description="Aether cognitive kernel")
    parser.add_argument("--mode",choices=["pulse","sleep","experiment","status"],default="status")
    parser.add_argument("--issue-number",type=int)
    parser.add_argument("--stimulus",default="")
    parser.add_argument("--sender",default=os.getenv("AETHER_EVENT_SENDER",""))
    parser.add_argument("--actor",default=os.getenv("AETHER_EVENT_ACTOR",""))
    parser.add_argument("--owner",default=os.getenv("GITHUB_REPOSITORY_OWNER",""))
    parser.add_argument("--dry-run",action="store_true")
    args=parser.parse_args()
    if args.issue_number and not authorized(args.sender,args.owner,args.actor):
        print(json.dumps({"status":"rejected","reason":"sender.login must equal repository_owner"}))
        return 2
    command,stimulus=parse_command(args.stimulus)
    issue=None
    conversation_context=""
    if args.issue_number:
        issue=fetch_issue(args.issue_number,args.sender,args.owner,args.actor)
        if not issue.get("ok"):
            print(json.dumps(issue,ensure_ascii=False))
            return 2
        comments=issue["issue"].get("comments") or []
        recent=comments[-10:]
        conversation_context="\n".join(
            f"{item.get('author',{}).get('login','unknown')}: {item.get('body','')}"
            for item in recent
        )
        if not stimulus:
            body=issue["issue"].get("body") or ""
            latest=comments[-1].get("body","") if comments else ""
            command,stimulus=parse_command(latest or body)
        from aether.storage.db import connect
        with connect() as db:
            db.execute("INSERT INTO issue_conversations(issue_number,role,content) VALUES(?,?,?)",
                       (args.issue_number,"owner",args.stimulus or stimulus))
    if command=="/status" or args.mode=="status": result=status_report(stimulus)
    elif command=="/sleep" or args.mode=="sleep": result=sleep_cycle(args.dry_run)
    elif command=="/experiment" or args.mode=="experiment": result=propose_hypothesis(stimulus,args.dry_run)
    elif command=="/graph":
        graph=load_graph()
        terms={w.casefold() for w in stimulus.split() if len(w)>2}
        seeds=[n["id"] for n in graph["nodes"] if n["id"].casefold() in terms or n["name"].casefold() in terms]
        result={"graph":spreading_activation(seeds)}
    else:
        result=pulse(stimulus,bool(args.issue_number),args.dry_run,conversation_context)
    result["command"]=command
    rendered=json.dumps(result,indent=2,ensure_ascii=False)
    print(rendered)
    if args.issue_number and not args.dry_run:
        response=result.get("owner_response")
        body="## Aether\n\n"+(response+"\n\n" if response else "")+rendered[:6000]
        publish_comment(args.issue_number,body,args.sender,args.owner,args.actor)
    return 0


if __name__=="__main__":
    raise SystemExit(main())
