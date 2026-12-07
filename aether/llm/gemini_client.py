import os
from aether.config_loader import load_settings
from aether.storage.db import record_api_call,record_tokens

_CALLS_THIS_PULSE=0
_TOKENS_THIS_PULSE=0


def reset_pulse_budget():
    global _CALLS_THIS_PULSE,_TOKENS_THIS_PULSE
    _CALLS_THIS_PULSE=0
    _TOKENS_THIS_PULSE=0


def generate(prompt,deep=False,response_schema=None):
    global _CALLS_THIS_PULSE,_TOKENS_THIS_PULSE
    settings=load_settings()
    runtime=settings["runtime"]
    if not os.getenv("GEMINI_API_KEY"):
        raise RuntimeError("GEMINI_API_KEY is not configured")
    if _CALLS_THIS_PULSE>=runtime["max_api_calls_per_pulse"]:
        raise RuntimeError("Aether per-pulse API call budget exhausted")
    if _TOKENS_THIS_PULSE>=runtime["max_tokens_per_pulse"]:
        raise RuntimeError("Aether per-pulse token budget exhausted")
    from google import genai
    model=os.getenv("AETHER_DEEP_MODEL" if deep else "AETHER_FAST_MODEL",
                    runtime["deep_model"] if deep else runtime["fast_model"])
    _CALLS_THIS_PULSE+=1
    try:
        client=genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        config={"response_mime_type":"application/json","response_schema":response_schema} if response_schema else None
        response=client.models.generate_content(model=model,contents=prompt,config=config)
    except Exception:
        _CALLS_THIS_PULSE-=1
        raise
    usage=getattr(response,"usage_metadata",None)
    tokens=max(0,int(getattr(usage,"total_token_count",0) or 0)) if usage else 0
    _TOKENS_THIS_PULSE+=tokens
    record_api_call()
    record_tokens(tokens)
    return response.text or ""
