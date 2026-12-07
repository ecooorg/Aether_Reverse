import os
from aether.config_loader import load_settings
from aether.storage.db import budget_snapshot,record_tokens,reserve_api_call


def generate(prompt,deep=False):
    settings=load_settings()
    runtime=settings["runtime"]
    if not os.getenv("GEMINI_API_KEY"): raise RuntimeError("GEMINI_API_KEY is not configured")
    budget=budget_snapshot()
    if budget["calls"]>=runtime["max_api_calls_per_pulse"] or budget["tokens"]>=runtime["max_tokens_per_pulse"]:
        raise RuntimeError("Aether daily API budget exhausted")
    if not reserve_api_call(runtime["max_api_calls_per_pulse"],runtime["max_tokens_per_pulse"]):
        raise RuntimeError("Aether daily API budget exhausted")
    from google import genai
    client=genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    model=os.getenv("AETHER_DEEP_MODEL" if deep else "AETHER_FAST_MODEL",
                    runtime["deep_model"] if deep else runtime["fast_model"])
    response=client.models.generate_content(model=model,contents=prompt)
    usage=getattr(response,"usage_metadata",None)
    record_tokens(getattr(usage,"total_token_count",0) if usage else 0)
    return response.text or ""
